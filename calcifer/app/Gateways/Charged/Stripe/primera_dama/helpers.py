"""
Primera Dama — Helpers
Generación de datos random para el formulario de GiveWP.
"""
import random
import string

FIRST_NAMES = [
    "James", "Michael", "Robert", "John", "David",
    "William", "Richard", "Thomas", "Charles", "Daniel",
    "Matthew", "Anthony", "Mark", "Donald", "Steven",
    "Carlos", "Luis", "Jorge", "Andres", "Juan",
    "Maria", "Laura", "Sofia", "Valentina", "Camila",
]
LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones",
    "Garcia", "Miller", "Davis", "Wilson", "Taylor",
    "Rodriguez", "Martinez", "Lopez", "Gonzalez", "Hernandez",
    "Torres", "Ramirez", "Perez", "Sanchez", "Morales",
]
EMAIL_DOMAINS = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "icloud.com"]

# Datos de dirección por país (para formulario de facturación)
ADDRESS_DATA = {
    "Colombia": [
        {"address": "Cra. 7 # 71-21", "city": "Bogotá",    "state": "Cundinamarca", "zip": "110111"},
        {"address": "Cra. 8 #19-45 B", "city": "Girardot", "state": "Cundinamarca", "zip": "252431"},
        {"address": "Cll. 50 # 45-20",  "city": "Medellín", "state": "Antioquia",    "zip": "050001"},
    ],
    "Mexico": [
        {"address": "Av. Paseo de la Reforma 222", "city": "Ciudad de México", "state": "CDMX",        "zip": "06600"},
        {"address": "Av. Revolución 123",          "city": "Guadalajara",      "state": "Jalisco",     "zip": "44100"},
        {"address": "Av. Constitución 500",        "city": "Monterrey",        "state": "Nuevo León",  "zip": "64000"},
    ],
    "United States": [
        {"address": "350 5th Ave",        "city": "New York",    "state": "NY", "zip": "10001"},
        {"address": "123 Main St",        "city": "Los Angeles", "state": "CA", "zip": "90001"},
        {"address": "456 Michigan Ave",   "city": "Chicago",     "state": "IL", "zip": "60601"},
    ],
    "Spain": [
        {"address": "Calle de Alcalá 50", "city": "Madrid",    "state": "Madrid",    "zip": "28001"},
        {"address": "Las Ramblas 100",    "city": "Barcelona",  "state": "Cataluña",  "zip": "08001"},
    ],
    "Brazil": [
        {"address": "Av. Paulista 1000",  "city": "São Paulo",      "state": "SP", "zip": "01310-100"},
        {"address": "Rua das Flores 200", "city": "Rio de Janeiro",  "state": "RJ", "zip": "20040-020"},
    ],
    "Argentina": [
        {"address": "Av. Corrientes 1234", "city": "Buenos Aires", "state": "CABA", "zip": "C1043"},
    ],
    "Chile": [
        {"address": "Av. Libertador 100", "city": "Santiago", "state": "RM", "zip": "8320000"},
    ],
    "Venezuela": [
        {"address": "Av. Libertador 500", "city": "Caracas", "state": "Distrito Capital", "zip": "1050"},
    ],
    "Peru": [
        {"address": "Av. Arequipa 1200", "city": "Lima", "state": "Lima", "zip": "15001"},
    ],
    "Ecuador": [
        {"address": "Av. Amazonas N39-45", "city": "Quito", "state": "Pichincha", "zip": "170150"},
    ],
}

# Mapeo de nombres de país del BIN a clave en ADDRESS_DATA
COUNTRY_ALIASES = {
    "united states": "United States",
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
            if k.lower() in country_name.lower():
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
    return format_month(mes) + format_year(anio)[-2:]
