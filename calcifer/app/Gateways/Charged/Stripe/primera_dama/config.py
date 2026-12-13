"""
Primera Dama — Configuración
Todos los valores configurables del checker en un solo lugar.
"""

# ── URL del formulario de donación (GiveWP + Stripe) ──────────────────────
STRIPE_CHECKOUT_URL = "https://dropinthebucket.org/donate/"

# ── Monto de prueba ────────────────────────────────────────────────────────
DEFAULT_AMOUNT = 5.0

# ── Timeouts (en milisegundos) ─────────────────────────────────────────────
TIMEOUT_PAGE_LOAD    = 60_000
TIMEOUT_NEXT_BTN     = 12_000
TIMEOUT_STEP2        = 12_000  # esperar que cargue el formulario paso 2
TIMEOUT_PAY_BTN      = 15_000
WAIT_AFTER_LOAD      = 5_000
WAIT_AFTER_CC_CLICK  = 1_500
WAIT_AFTER_RECAPTCHA = 3_000
WAIT_AFTER_NEXT      = 5_000   # pausa para que carguen los iframes Stripe
WAIT_AFTER_FILL      = 1_500
WAIT_AFTER_CLICK     = 25_000

# ── Configuración del navegador ────────────────────────────────────────────
BROWSER_HEADLESS   = True
BROWSER_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)
BROWSER_LOCALE   = "en-US"
BROWSER_VIEWPORT = {"width": 1280, "height": 900}

# ── PASO 1: Selectores de la primera pantalla ──────────────────────────────

# Campo de monto personalizado (el cuadro $00.00 encerrado en azul)
SEL_AMOUNT = [
    'input#give-amount',
    'input[name="give-amount"]',
    'input[placeholder="$00.00"]',
    'input[placeholder="$0.00"]',
    '.give-donation-amount input',
]

# Botón/pestaña de tarjeta de crédito
SEL_CREDIT_CARD_TAB = [
    'button:has-text("Credit Card")',
    'button:has-text("Tarjeta de crédito")',
    'label:has-text("Credit Card")',
    'label:has-text("Tarjeta de crédito")',
    'input#give-gateway-option-stripe',
    '[data-gateway="stripe"]',
]

# reCAPTCHA
SEL_RECAPTCHA_IFRAME    = 'iframe[title="reCAPTCHA"]'
SEL_RECAPTCHA_CHECKBOX  = 'span.recaptcha-checkbox-border, #recaptcha-anchor'

# Botón "Next / Siguiente" (Paso 1 → Paso 2)
SEL_NEXT_BTN = (
    'button:has-text("Next"), '
    'button:has-text("Siguiente"), '
    'button#give-next-step, '
    'button.give-btn-next, '
    'input[type="submit"][value*="Next" i]'
)

# ── PASO 2: Selectores del formulario de facturación ──────────────────────
SEL_EMAIL_FORM = ['input#give-email', 'input[name="give_email"]', 'input[type="email"]']
SEL_FIRST_NAME = ['input#give-first', 'input[name="give_first"]', 'input[placeholder*="First name" i]']
SEL_LAST_NAME  = ['input#give-last',  'input[name="give_last"]',  'input[placeholder*="Last name" i]']
SEL_ADDRESS    = ['input#give-address','input[name="give_address"]','input[placeholder*="Address" i]']
SEL_CITY       = ['input#give-city',  'input[name="give_city"]',  'input[placeholder*="City" i]']
SEL_STATE      = ['input#give-state', 'input[name="give_state"]', 'input[placeholder*="State" i]']
SEL_ZIP        = ['input#give-zip',   'input[name="give_zip"]',   'input[placeholder*="ZIP" i]', 'input[placeholder*="Postal" i]']
SEL_COUNTRY    = ['select#give-country', 'select[name="give_country"]']
SEL_CARDHOLDER = ['input#give-card-name', 'input[name="give_card_name"]', 'input[placeholder*="Cardholder" i]']

# Botón final "Submit" (Paso 2)
# El texto puede ser "Submit", "Donate", "Processing payment..." o similares
SEL_SUBMIT_BTN = (
    'button#give-purchase-button, '
    'button.give-submit, '
    'button[type="submit"]:not([hidden]), '
    'input[type="submit"][value*="Submit" i], '
    'input[type="submit"][value*="Donat" i], '
    'button:has-text("Submit"), '
    'button:has-text("Donate"), '
    'button:has-text("Donar")'
)

# ── Selectores dentro del iframe de Stripe Elements ───────────────────────
SEL_CARD_NUMBER = [
    'input[name="cardnumber"]',
    'input[autocomplete="cc-number"]',
    'input[data-elements-stable-field-name="cardNumber"]',
    'input[placeholder*="Card number" i]',
]
SEL_EXPIRY = [
    'input[name="exp-date"]',
    'input[autocomplete="cc-exp"]',
    'input[data-elements-stable-field-name="cardExpiry"]',
    'input[placeholder*="MM" i]',
]
SEL_CVC = [
    'input[name="cvc"]',
    'input[autocomplete="cc-csc"]',
    'input[data-elements-stable-field-name="cardCvc"]',
    'input[placeholder*="CVC" i]',
]

# ── Señales de respuesta ───────────────────────────────────────────────────
SUCCESS_SIGNALS = [
    "success", "thank you", "gracias", "confirmed", "confirmado",
    "payment successful", "pago exitoso", "donation complete",
    "receipt", "transaction id",
]
DECLINE_SIGNALS = [
    "declined", "declin", "card was declined", "insufficient funds",
    "do_not_honor", "invalid card", "expired", "incorrect cvc",
    "your card", "tarjeta", "fondos insuficientes",
]
DECLINE_PATTERNS = [
    r"your card[^<.]{0,80}",
    r"declined[^<.]{0,60}",
    r"card was [^<.]{0,60}",
]
