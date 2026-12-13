"""
Iris — Helpers
Generación de datos random para el formulario de Stripe.
"""
import random
import string


FIRST_NAMES = [
    "James", "Michael", "Robert", "John", "David",
    "William", "Richard", "Thomas", "Charles", "Daniel",
    "Matthew", "Anthony", "Mark", "Donald", "Steven",
]
LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones",
    "Garcia", "Miller", "Davis", "Wilson", "Taylor",
    "Anderson", "Thomas", "Jackson", "White", "Harris",
]
EMAIL_DOMAINS = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "icloud.com"]


def random_email() -> str:
    """Genera un correo electrónico aleatorio realista."""
    user = "".join(random.choices(string.ascii_lowercase, k=random.randint(6, 9)))
    num  = random.randint(10, 999)
    domain = random.choice(EMAIL_DOMAINS)
    return f"{user}{num}@{domain}"


def random_name() -> str:
    """Genera un nombre completo aleatorio."""
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


def format_month(mes: str) -> str:
    """Asegura que el mes tenga 2 dígitos: '3' → '03'."""
    return mes.strip().zfill(2)


def format_year(anio: str) -> str:
    """
    Normaliza el año:
      '28'   → '2028'  (4 dígitos completos para almacenamiento)
      '2028' → '2028'
    Para el campo del formulario Stripe se usan los últimos 2 dígitos.
    """
    anio = anio.strip()
    if len(anio) == 2:
        return "20" + anio
    return anio


def expiry_for_form(mes: str, anio: str) -> str:
    """
    Devuelve la cadena de expiración tal como se teclea en el campo de Stripe:
    MM + YY  →  ej: '0328'
    """
    return format_month(mes) + format_year(anio)[-2:]
