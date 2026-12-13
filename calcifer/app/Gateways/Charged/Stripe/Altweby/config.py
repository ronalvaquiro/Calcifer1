"""
Altweby — Configuración
Todos los valores configurables del checker en un solo lugar.
"""

# ── URL del Stripe Payment Link ────────────────────────────────────────────
STRIPE_PAYMENT_LINK = "https://buy.stripe.com/4gMdR80Af2Yu1OGbdFfw60De"

# ── Monto fijo del payment link ($3.00 USD) ────────────────────────────────
DEFAULT_AMOUNT = 3.0

# ── Timeouts (en milisegundos) ─────────────────────────────────────────────
TIMEOUT_PAGE_LOAD   = 60_000
TIMEOUT_EMAIL_FIELD = 15_000
TIMEOUT_CARD_IFRAME = 15_000
TIMEOUT_PAY_BTN     = 20_000
WAIT_AFTER_LOAD     = 4_000
WAIT_AFTER_FILL     = 1_500
WAIT_AFTER_SUBMIT   = 15_000   # Reducido de 25s a 15s para no quedar colgado

# ── Configuración del navegador ────────────────────────────────────────────
BROWSER_HEADLESS   = True
BROWSER_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)
BROWSER_LOCALE   = "en-US"
BROWSER_VIEWPORT = {"width": 1280, "height": 900}

# ── Selectores del formulario Stripe Payment Link ──────────────────────────

# Campo de email
SEL_EMAIL = [
    'input#email',
    'input[name="email"]',
    'input[type="email"]',
    'input[autocomplete="email"]',
    'input[placeholder*="email" i]',
]

# Campo de nombre del titular (cardholder name)
SEL_CARDHOLDER = [
    'input[name="billingName"]',
    'input[autocomplete="cc-name"]',
    'input[placeholder*="Name on card" i]',
    'input[placeholder*="Full name" i]',
    'input[placeholder*="Cardholder" i]',
    'input[name="name"]',
]

# Campos de dirección
SEL_ADDRESS_LINE1 = [
    'input[name="billingAddressLine1"]',
    'input[autocomplete="address-line1"]',
    'input[placeholder*="Address line 1" i]',
    'input[placeholder*="Street" i]',
]
SEL_ADDRESS_CITY = [
    'input[name="billingLocality"]',
    'input[autocomplete="address-level2"]',
    'input[placeholder*="City" i]',
]
SEL_ADDRESS_STATE = [
    'input[name="billingAdministrativeArea"]',
    'input[autocomplete="address-level1"]',
    'select[name="billingAdministrativeArea"]',
    'input[placeholder*="State" i]',
]
SEL_ADDRESS_ZIP = [
    'input[name="billingPostalCode"]',
    'input[autocomplete="postal-code"]',
    'input[placeholder*="ZIP" i]',
    'input[placeholder*="Postal" i]',
]
SEL_ADDRESS_COUNTRY = [
    'select[name="billingCountry"]',
    'select[autocomplete="country"]',
]

# Botón de pago — selector basado en texto para evitar el "Pay button not found"
SEL_PAY_BTN = (
    'button:has-text("Pagar"), '
    'button:has-text("Pay"), '
    'button[data-testid="hosted-payment-submit-button"], '
    'button.SubmitButton, '
    'button[type="submit"]'
)

# ── Selectores dentro del iframe de Stripe Elements ───────────────────────
SEL_CARD_NUMBER = [
    'input[name="cardnumber"]',
    'input[autocomplete="cc-number"]',
    'input[data-elements-stable-field-name="cardNumber"]',
    'input[placeholder*="Card number" i]',
    'input[placeholder*="1234" i]',
]
SEL_EXPIRY = [
    'input[name="exp-date"]',
    'input[autocomplete="cc-exp"]',
    'input[data-elements-stable-field-name="cardExpiry"]',
    'input[placeholder*="MM" i]',
    'input[placeholder*="Expiry" i]',
]
SEL_CVC = [
    'input[name="cvc"]',
    'input[autocomplete="cc-csc"]',
    'input[data-elements-stable-field-name="cardCvc"]',
    'input[placeholder*="CVC" i]',
    'input[placeholder*="CVV" i]',
    'input[placeholder*="Security" i]',
]

# ── Señales de respuesta ───────────────────────────────────────────────────

# Éxito: solo señales reales (URL de confirmación o texto exacto)
# Más estricto para evitar falsos positivos
SUCCESS_SIGNALS = [
    "/success",
    "/confirmation",
    "thank you for your payment",
    "pago exitoso",
    "payment successful",
    "order complete",
    "receipt",
]

# Rechazo: señales de tarjeta declinada
DECLINE_SIGNALS = [
    "declined", "declin", "card was declined", "insufficient funds",
    "do_not_honor", "invalid card", "expired", "incorrect cvc",
    "your card", "tarjeta", "fondos insuficientes",
    "card number is incorrect",
]

# 3D Secure: cuando Stripe pide autenticación adicional del banco
# Prioridad alta — se detecta antes que CHARGED para evitar falsos positivos
SIGNALS_3DS = [
    "autenticar tu método",
    "authenticate your payment",
    "authentication",
    "3d secure",
    "3ds2",
    "verificación",
    "verify your",
    "challenge",
    "otp",
    "no podemos autenticar",
    "we cannot authenticate",
]
