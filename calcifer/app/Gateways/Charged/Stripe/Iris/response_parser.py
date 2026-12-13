"""
Iris — Response Parser
Analiza el contenido de la página tras el intento de pago
y determina el resultado: CHARGED / DECLINED / ERROR.
"""
import re
from .config import SUCCESS_SIGNALS, DECLINE_SIGNALS, DECLINE_PATTERNS


def parse_result(page_content: str, page_url: str) -> dict:
    """
    Recibe el HTML de la página (en minúsculas) y la URL final.
    Retorna un dict con:
        status   : "CHARGED" | "DECLINED" | "ERROR"
        response : mensaje legible del resultado
    """
    content = page_content.lower()
    url     = page_url.lower()

    is_success  = any(s in content or s in url for s in SUCCESS_SIGNALS)
    is_declined = any(s in content            for s in DECLINE_SIGNALS)

    # ── CHARGED ───────────────────────────────────────────────────────────
    if is_success and not is_declined:
        return {"status": "CHARGED", "response": "Approved"}

    # ── DECLINED ──────────────────────────────────────────────────────────
    if is_declined:
        # Intentar extraer el mensaje específico de Stripe
        for pattern in DECLINE_PATTERNS:
            match = re.search(pattern, content)
            if match:
                msg = match.group(0).strip().rstrip(".,;")
                return {
                    "status"  : "DECLINED",
                    "response": msg[:80].capitalize(),
                }
        return {"status": "DECLINED", "response": "Declined"}

    # ── Sin señal clara → DECLINED por defecto ────────────────────────────
    return {"status": "DECLINED", "response": "Declined"}
