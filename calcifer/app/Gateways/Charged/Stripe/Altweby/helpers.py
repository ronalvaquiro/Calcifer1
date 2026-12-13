"""
Altweby — Helpers
Generación de datos random para el formulario de Stripe Payment Link.
"""
import random
import string
import asyncio

FIRST_NAMES = [
    "James", "Michael", "Robert", "John", "David",
    "William", "Richard", "Thomas", "Charles", "Daniel",
    "Matthew", "Anthony", "Mark", "Donald", "Steven",
    "Carlos", "Luis", "Jorge", "Andres", "Juan",
    "Maria", "Laura", "Sofia", "Valentina", "Camila",
    "Emma", "Olivia", "Noah", "Liam", "Ethan",
]
LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones",
    "Garcia", "Miller", "Davis", "Wilson", "Taylor",
    "Rodriguez", "Martinez", "Lopez", "Gonzalez", "Hernandez",
    "Torres", "Ramirez", "Perez", "Sanchez", "Morales",
    "Anderson", "Jackson", "White", "Harris", "Martin",
]
EMAIL_DOMAINS = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "icloud.com"]

# Datos de dirección por país (para formulario de facturación de Stripe)
ADDRESS_DATA = {
    "Colombia": [
        {"address": "Cra. 7 # 71-21",    "city": "Bogotá",    "state": "Cundinamarca", "zip": "110111", "country": "CO"},
        {"address": "Cll. 50 # 45-20",   "city": "Medellín",  "state": "Antioquia",    "zip": "050001", "country": "CO"},
        {"address": "Cra. 8 # 19-45",    "city": "Girardot",  "state": "Cundinamarca", "zip": "252431", "country": "CO"},
    ],
    "Mexico": [
        {"address": "Av. Paseo de la Reforma 222", "city": "Ciudad de México", "state": "CDMX",       "zip": "06600", "country": "MX"},
        {"address": "Av. Revolución 123",          "city": "Guadalajara",      "state": "Jalisco",    "zip": "44100", "country": "MX"},
        {"address": "Av. Constitución 500",        "city": "Monterrey",        "state": "Nuevo León", "zip": "64000", "country": "MX"},
    ],
    "United States": [
        {"address": "350 5th Ave",       "city": "New York",    "state": "NY", "zip": "10001", "country": "US"},
        {"address": "123 Main St",       "city": "Los Angeles", "state": "CA", "zip": "90001", "country": "US"},
        {"address": "456 Michigan Ave",  "city": "Chicago",     "state": "IL", "zip": "60601", "country": "US"},
        {"address": "789 Peachtree St",  "city": "Atlanta",     "state": "GA", "zip": "30301", "country": "US"},
        {"address": "1600 Vine St",      "city": "Houston",     "state": "TX", "zip": "77002", "country": "US"},
    ],
    "Spain": [
        {"address": "Calle de Alcalá 50",  "city": "Madrid",    "state": "Madrid",   "zip": "28001", "country": "ES"},
        {"address": "Las Ramblas 100",     "city": "Barcelona", "state": "Cataluña", "zip": "08001", "country": "ES"},
        {"address": "Av. Constitución 1",  "city": "Sevilla",   "state": "Andalucía","zip": "41001", "country": "ES"},
    ],
    "Brazil": [
        {"address": "Av. Paulista 1000",   "city": "São Paulo",      "state": "SP", "zip": "01310-100", "country": "BR"},
        {"address": "Rua das Flores 200",  "city": "Rio de Janeiro", "state": "RJ", "zip": "20040-020", "country": "BR"},
        {"address": "Av. Amazonas 100",    "city": "Belo Horizonte", "state": "MG", "zip": "30180-100", "country": "BR"},
    ],
    "Argentina": [
        {"address": "Av. Corrientes 1234", "city": "Buenos Aires", "state": "CABA", "zip": "C1043", "country": "AR"},
        {"address": "Av. San Martín 500",  "city": "Córdoba",      "state": "CBA",  "zip": "5000",  "country": "AR"},
    ],
    "Chile": [
        {"address": "Av. Libertador 100",  "city": "Santiago",   "state": "RM",  "zip": "8320000", "country": "CL"},
        {"address": "Av. Alemania 1200",   "city": "Valparaíso", "state": "V",   "zip": "2340000", "country": "CL"},
    ],
    "Venezuela": [
        {"address": "Av. Libertador 500",  "city": "Caracas",    "state": "Distrito Capital", "zip": "1050", "country": "VE"},
        {"address": "Av. Bolívar 200",     "city": "Maracaibo",  "state": "Zulia",            "zip": "4001", "country": "VE"},
    ],
    "Peru": [
        {"address": "Av. Arequipa 1200",   "city": "Lima",       "state": "Lima",   "zip": "15001", "country": "PE"},
        {"address": "Av. Pardo 500",       "city": "Miraflores", "state": "Lima",   "zip": "15074", "country": "PE"},
    ],
    "Ecuador": [
        {"address": "Av. Amazonas N39-45", "city": "Quito",      "state": "Pichincha", "zip": "170150", "country": "EC"},
        {"address": "Av. 9 de Octubre 100","city": "Guayaquil",  "state": "Guayas",    "zip": "090101", "country": "EC"},
    ],
    "United Kingdom": [
        {"address": "221B Baker Street",   "city": "London",     "state": "England",    "zip": "NW1 6XE", "country": "GB"},
        {"address": "1 Princes St",        "city": "Edinburgh",  "state": "Scotland",   "zip": "EH2 2BY", "country": "GB"},
    ],
    "Canada": [
        {"address": "100 Queen St W",      "city": "Toronto",    "state": "ON", "zip": "M5H 2N2", "country": "CA"},
        {"address": "900 W Georgia St",    "city": "Vancouver",  "state": "BC", "zip": "V6C 2W6", "country": "CA"},
    ],
    "France": [
        {"address": "1 Rue de Rivoli",     "city": "Paris",      "state": "Île-de-France", "zip": "75001", "country": "FR"},
        {"address": "1 Canebière",         "city": "Marseille",  "state": "PACA",          "zip": "13001", "country": "FR"},
    ],
    "Germany": [
        {"address": "Unter den Linden 1",  "city": "Berlin",     "state": "Berlin",        "zip": "10117", "country": "DE"},
        {"address": "Leopoldstraße 10",    "city": "Munich",     "state": "Bavaria",       "zip": "80802", "country": "DE"},
    ],
    "Italy": [
        {"address": "Via del Corso 100",   "city": "Rome",       "state": "Lazio",         "zip": "00186", "country": "IT"},
        {"address": "Via Montenapoleone 1","city": "Milan",      "state": "Lombardy",      "zip": "20121", "country": "IT"},
    ],
    "Portugal": [
        {"address": "Rua Augusta 100",     "city": "Lisbon",     "state": "Lisboa",        "zip": "1100-048", "country": "PT"},
        {"address": "Rua de Santa Catarina","city": "Porto",     "state": "Porto",         "zip": "4000-449", "country": "PT"},
    ],
}

# Mapeo de nombres de país del BIN a clave en ADDRESS_DATA
COUNTRY_ALIASES = {
    "united states": "United States",
    "united states of america": "United States",
    "us": "United States",
    "usa": "United States",
    "colombia": "Colombia",
    "mexico": "Mexico",
    "méxico": "Mexico",
    "spain": "Spain",
    "españa": "Spain",
    "brazil": "Brazil",
    "brasil": "Brazil",
    "argentina": "Argentina",
    "chile": "Chile",
    "venezuela": "Venezuela",
    "peru": "Peru",
    "perú": "Peru",
    "ecuador": "Ecuador",
    "united kingdom": "United Kingdom",
    "uk": "United Kingdom",
    "great britain": "United Kingdom",
    "england": "United Kingdom",
    "canada": "Canada",
    "france": "France",
    "francia": "France",
    "germany": "Germany",
    "alemania": "Germany",
    "deutschland": "Germany",
    "italy": "Italy",
    "italia": "Italy",
    "portugal": "Portugal",
}


def get_fake_address(country_name: str) -> dict:
    """Retorna datos de dirección aleatoria según el país del BIN."""
    if not country_name:
        country_name = "United States"

    # Buscar coincidencia por alias
    key = COUNTRY_ALIASES.get(country_name.lower().strip())
    if not key:
        # Búsqueda flexible
        for k in ADDRESS_DATA:
            if k.lower() in country_name.lower() or country_name.lower() in k.lower():
                key = k
                break

    if not key or key not in ADDRESS_DATA:
        key = "United States"

    return random.choice(ADDRESS_DATA[key])


def random_email() -> str:
    user = "".join(random.choices(string.ascii_lowercase, k=random.randint(6, 9)))
    num = random.randint(10, 999)
    domain = random.choice(EMAIL_DOMAINS)
    return f"{user}{num}@{domain}"


def random_name() -> str:
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


def format_month(mes: str) -> str:
    return mes.strip().zfill(2)


def format_year(anio: str) -> str:
    anio = anio.strip()
    if len(anio) == 2:
        return "20" + anio
    return anio


def expiry_for_form(mes: str, anio: str) -> str:
    """Formato MM/YY para el campo de expiración."""
    return format_month(mes) + "/" + format_year(anio)[-2:]


# ── Funciones de humanización (movimiento de mouse y escritura humana) ────────

def _bezier_curve(p0, p1, p2, p3, t):
    """Calcula un punto en una curva de Bézier cúbica para movimiento realista."""
    x = (1-t)**3 * p0[0] + 3*(1-t)**2 * t * p1[0] + 3*(1-t) * t**2 * p2[0] + t**3 * p3[0]
    y = (1-t)**3 * p0[1] + 3*(1-t)**2 * t * p1[1] + 3*(1-t) * t**2 * p2[1] + t**3 * p3[1]
    return x, y


async def human_mouse_move(page, end_x: float, end_y: float, steps: int = 15):
    """Mueve el mouse en una trayectoria de Bézier desde un punto aleatorio hasta el destino."""
    start_x = random.randint(100, 500)
    start_y = random.randint(100, 500)
    cp1_x = start_x + random.randint(-100, 100)
    cp1_y = start_y + random.randint(-100, 100)
    cp2_x = end_x + random.randint(-100, 100)
    cp2_y = end_y + random.randint(-100, 100)
    for i in range(steps + 1):
        t = i / steps
        x, y = _bezier_curve(
            (start_x, start_y),
            (cp1_x, cp1_y),
            (cp2_x, cp2_y),
            (end_x, end_y),
            t,
        )
        await page.mouse.move(x, y)
        await asyncio.sleep(random.uniform(0.005, 0.015))


async def human_click(page, selector: str) -> bool:
    """
    Hace clic en un elemento usando movimiento de mouse humano (Bézier).
    Si el movimiento de mouse falla, intenta force=True como fallback.
    Retorna True si el clic fue exitoso, False si no encontró el elemento.
    """
    try:
        element = await page.wait_for_selector(selector, timeout=5000)
        box = await element.bounding_box()
        if not box:
            return False
        target_x = box["x"] + box["width"] / 2 + random.randint(-5, 5)
        target_y = box["y"] + box["height"] / 2 + random.randint(-5, 5)
        await human_mouse_move(page, target_x, target_y)
        await asyncio.sleep(random.uniform(0.1, 0.3))
        await page.mouse.down()
        await asyncio.sleep(random.uniform(0.05, 0.15))
        await page.mouse.up()
        return True
    except Exception:
        try:
            # Fallback: forzar el clic si un overlay/banner lo bloquea
            await page.locator(selector).first.click(force=True, timeout=3000)
            return True
        except Exception:
            return False


async def human_type(element, text: str):
    """
    Escribe texto carácter por carácter con delays aleatorios entre pulsaciones,
    simulando escritura humana para evadir detección de Stripe Radar.
    Si un banner o popup bloquea el campo, fuerza el clic.
    """
    try:
        # Intentar clic normal con timeout corto
        await element.click(timeout=3000)
    except Exception:
        # Si algo bloquea el campo (overlay, spinner), forzar el clic
        await element.click(force=True, timeout=3000)

    for char in text:
        await element.type(char)
        await asyncio.sleep(random.uniform(0.05, 0.15))
