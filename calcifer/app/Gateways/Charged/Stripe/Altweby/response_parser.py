"""
Altweby — Response Parser
Analiza la respuesta de la página de Stripe Payment Link para determinar
si la tarjeta fue aprobada (CHARGED), rechazada (DECLINED) o hubo error (ERROR).

Orden de prioridad:
  1. 3DS  → DECLINED (autenticación requerida, bot no puede completarla)
  2. URL de éxito real → CHARGED
  3. Señales de rechazo → DECLINED con mensaje
  4. Sin señal clara → DECLINED (evita falsos positivos)
"""
import re
from .config import SUCCESS_SIGNALS, DECLINE_SIGNALS, SIGNALS_3DS


# Patrones de respuesta con mensaje específico del banco/Stripe
DECLINE_PATTERNS = [
    r"your card[^<.]{0,100}",
    r"declined[^<.]{0,80}",
    r"card was [^<.]{0,80}",
    r"card number is incorrect[^<.]{0,80}",
    r"insufficient funds[^<.]{0,60}",
    r"do not honor[^<.]{0,60}",
    r"expired card[^<.]{0,60}",
    r"incorrect cvc[^<.]{0,60}",
    r"authentication required[^<.]{0,80}",
    r"card has been declined[^<.]{0,80}",
    r"no podemos autenticar[^<.]{0,100}",
    r"we cannot authenticate[^<.]{0,100}",
]

# URLs que indican éxito real en Stripe Payment Links
SUCCESS_URL_PATTERNS = [
    "/success",
    "/confirmation",
    "/confirmed",
    "thank-you",
    "thankyou",
    "order-confirmed",
    "payment-success",
]


def _extract_decline_message(text: str) -> str:
    """Intenta extraer el mensaje de rechazo específico del contenido de la página."""
    text_lower = text.lower()
    for pattern in DECLINE_PATTERNS:
        match = re.search(pattern, text_lower)
        if match:
            msg = match.group(0).strip()
            return msg[:120].capitalize()
    return ""


def parse_result(html_content: str, final_url: str) -> dict:
    """
    Analiza el contenido HTML y la URL final de Stripe Payment Link.

    Retorna:
        {
            "status":   "CHARGED" | "DECLINED" | "ERROR",
            "response": str (mensaje descriptivo),
        }
    """
    content_lower = html_content.lower()
    url_lower = final_url.lower()

    # ── 1. Detectar 3D Secure (Prioridad ALTA) ────────────────────────────
    # Cuando Stripe pide autenticación 3DS, el bot no puede completarla.
    # Se marca como DECLINED para evitar falsos positivos.
    is_3ds = any(s in content_lower for s in SIGNALS_3DS)
    if is_3ds:
        return {
            "status": "DECLINED",
            "response": "3DS Authentication Required",
        }

    # ── 2. URL de éxito real (Stripe redirige a /success o similar) ───────
    # Solo marcamos CHARGED si la URL cambió a una página de confirmación real
    for pattern in SUCCESS_URL_PATTERNS:
        if pattern in url_lower:
            return {
                "status": "CHARGED",
                "response": "Payment successful",
            }

    # ── 3. Señales de éxito en el HTML (texto exacto) ─────────────────────
    # Las señales son más estrictas ahora para evitar palabras genéricas
    for signal in SUCCESS_SIGNALS:
        if signal.lower() in content_lower:
            return {
                "status": "CHARGED",
                "response": "Payment successful",
            }

    # ── 4. Señales de rechazo en el HTML ──────────────────────────────────
    for signal in DECLINE_SIGNALS:
        if signal.lower() in content_lower:
            detail = _extract_decline_message(html_content)
            response = detail if detail else f"Card declined: {signal}"
            return {
                "status": "DECLINED",
                "response": response[:120],
            }

    # ── 5. Buscar mensajes de error de Stripe en el DOM ───────────────────
    error_patterns = [
        r'class="[^"]*error[^"]*"[^>]*>([^<]{5,120})<',
        r'data-testid="error[^"]*"[^>]*>([^<]{5,120})<',
        r'"error_message"\s*:\s*"([^"]{5,120})"',
        r'"message"\s*:\s*"(Your card[^"]{0,100})"',
        r'"message"\s*:\s*"(The card[^"]{0,100})"',
    ]
    for pattern in error_patterns:
        match = re.search(pattern, html_content, re.IGNORECASE)
        if match:
            msg = match.group(1).strip()
            msg_lower = msg.lower()
            if any(s in msg_lower for s in ["declined", "card", "insufficient", "expired", "cvc", "invalid"]):
                return {"status": "DECLINED", "response": msg[:120]}
            return {"status": "ERROR", "response": msg[:120]}

    # ── 6. Sin señal clara → timeout o respuesta desconocida ──────────────
    # Se devuelve DECLINED para evitar falsos positivos (antes devolvía CHARGED)
    return {
        "status": "DECLINED",
        "response": "Unknown response / Timeout",
    }
