"""
Iris — Configuración
Todos los valores configurables del checker en un solo lugar.
"""

# ── URL del checkout de Stripe ─────────────────────────────────────────────
STRIPE_CHECKOUT_URL = "https://buy.stripe.com/dRm14o6VcgbW6mP9ZB5wI03"

# ── Timeouts (en milisegundos) ─────────────────────────────────────────────
TIMEOUT_PAGE_LOAD   = 60_000   # esperar que cargue la página (Stripe puede tardar)
TIMEOUT_FIELD       = 15_000   # esperar que aparezca un campo
TIMEOUT_PAY_BTN     = 10_000   # esperar el botón de pago
WAIT_AFTER_LOAD     = 3_000    # pausa tras cargar la página
WAIT_AFTER_FILL     = 1_000    # pausa tras llenar campos
WAIT_AFTER_CLICK    = 15_000   # esperar respuesta tras hacer clic en pagar

# ── Configuración del navegador ────────────────────────────────────────────
BROWSER_HEADLESS    = True
BROWSER_USER_AGENT  = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)
BROWSER_LOCALE      = "en-US"
BROWSER_VIEWPORT    = {"width": 1280, "height": 800}

# ── Selectores CSS / atributos de los campos del formulario ───────────────
# Email
SEL_EMAIL = [
    'input[type="email"]',
    'input[name="email"]',
    'input[placeholder*="correo" i]',
    'input[placeholder*="email" i]',
]

# Número de tarjeta (dentro de iframe de Stripe)
SEL_CARD_NUMBER = [
    'input[name="cardnumber"]',
    'input[autocomplete="cc-number"]',
    'input[data-elements-stable-field-name="cardNumber"]',
]

# Expiración
SEL_EXPIRY = [
    'input[name="exp-date"]',
    'input[autocomplete="cc-exp"]',
    'input[data-elements-stable-field-name="cardExpiry"]',
    'input[placeholder*="MM" i]',
]

# CVC
SEL_CVC = [
    'input[name="cvc"]',
    'input[autocomplete="cc-csc"]',
    'input[data-elements-stable-field-name="cardCvc"]',
    'input[placeholder*="CVC" i]',
    'input[placeholder*="CVV" i]',
]

# Nombre del titular
SEL_NAME = [
    'input[name="billingName"]',
    'input[autocomplete="cc-name"]',
    'input[name="name"]',
    'input[placeholder*="Nombre" i]',
    'input[placeholder*="Name" i]',
]

# Botón de pago
SEL_PAY_BTN = (
    'button[type="submit"], '
    'button:has-text("Pagar"), '
    'button:has-text("Pay"), '
    'button:has-text("Subscribe")'
)

# ── Señales de respuesta ───────────────────────────────────────────────────
SUCCESS_SIGNALS = [
    "success", "thank you", "gracias", "confirmed", "confirmado",
    "order confirmed", "payment successful", "pago exitoso",
    "/success", "/confirmation", "/thanks",
]

DECLINE_SIGNALS = [
    "declined", "declin", "card was declined", "insufficient funds",
    "do_not_honor", "invalid card", "expired", "incorrect cvc",
    "your card", "tarjeta", "fondos insuficientes",
]

# Patrones regex para extraer el mensaje de error de Stripe
DECLINE_PATTERNS = [
    r"your card[^<.]{0,80}",
    r"declined[^<.]{0,60}",
    r"card was [^<.]{0,60}",
]
