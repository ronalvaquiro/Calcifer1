"""
Iris — Checker
Lógica principal de Playwright: abre el checkout de Stripe,
llena el formulario y retorna el resultado del intento de cobro.
"""
import time
from playwright.async_api import async_playwright, TimeoutError as PWTimeout

from .config import (
    STRIPE_CHECKOUT_URL,
    TIMEOUT_PAGE_LOAD, TIMEOUT_FIELD, TIMEOUT_PAY_BTN,
    WAIT_AFTER_LOAD, WAIT_AFTER_FILL, WAIT_AFTER_CLICK,
    BROWSER_HEADLESS, BROWSER_USER_AGENT, BROWSER_LOCALE, BROWSER_VIEWPORT,
    SEL_EMAIL, SEL_CARD_NUMBER, SEL_EXPIRY, SEL_CVC, SEL_NAME, SEL_PAY_BTN,
)
from .helpers import random_email, random_name, format_month, format_year, expiry_for_form
from .response_parser import parse_result


async def _try_fill(frame_or_page, selectors: list, value: str, use_type=False, delay=50):
    """
    Intenta llenar el primer selector que encuentre en frame_or_page.
    use_type=True usa .type() (tecla a tecla) en lugar de .fill().
    Retorna True si llenó alguno.
    """
    for sel in selectors:
        try:
            el = await frame_or_page.query_selector(sel)
            if el:
                await el.click()
                if use_type:
                    await el.type(value, delay=delay)
                else:
                    await el.fill(value)
                return True
        except Exception:
            continue
    return False


async def _fill_card_in_iframes(page, ccn: str, expiry: str, cvv: str) -> bool:
    """
    Busca los iframes de Stripe y llena los campos de tarjeta dentro de ellos.
    Retorna True si logró llenar al menos el número de tarjeta.
    """
    for frame in page.frames:
        url = frame.url or ""
        if "stripe" not in url and "js.stripe.com" not in url:
            continue
        try:
            card_el = await frame.wait_for_selector(
                ", ".join(SEL_CARD_NUMBER), timeout=4_000
            )
            if not card_el:
                continue
            await card_el.click()
            await card_el.type(ccn, delay=50)

            await _try_fill(frame, SEL_EXPIRY, expiry, use_type=True)
            await _try_fill(frame, SEL_CVC,    cvv,    use_type=True)
            return True
        except Exception:
            continue
    return False


async def iris_check(ccn: str, mes: str, anio: str, cvv: str) -> dict:
    """
    Punto de entrada principal del checker.

    Parámetros:
        ccn  : número de tarjeta (solo dígitos)
        mes  : mes de expiración  ("03" o "3")
        anio : año de expiración  ("2030" o "30")
        cvv  : código de seguridad

    Retorna:
        {
            "status"  : "CHARGED" | "DECLINED" | "ERROR",
            "response": str,
            "took"    : int   # segundos
        }
    """
    inicio = time.time()
    result = {"status": "DECLINED", "response": "Unknown error", "took": 0}

    email  = random_email()
    nombre = random_name()
    mes    = format_month(mes)
    anio   = format_year(anio)
    expiry = expiry_for_form(mes, anio)   # MMYY para el campo del formulario

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=BROWSER_HEADLESS)
        ctx = await browser.new_context(
            user_agent=BROWSER_USER_AGENT,
            locale=BROWSER_LOCALE,
            viewport=BROWSER_VIEWPORT,
        )
        page = await ctx.new_page()

        try:
            # ── 1. Cargar página ───────────────────────────────────────────
            await page.goto(STRIPE_CHECKOUT_URL, wait_until="domcontentloaded", timeout=TIMEOUT_PAGE_LOAD)
            await page.wait_for_timeout(WAIT_AFTER_LOAD)

            # ── 2. Email ───────────────────────────────────────────────────
            try:
                await page.wait_for_selector(SEL_EMAIL[0], timeout=TIMEOUT_FIELD)
            except PWTimeout:
                pass
            await _try_fill(page, SEL_EMAIL, email)
            await page.wait_for_timeout(300)

            # ── 3. Campos de tarjeta (iframe primero, luego directo) ───────
            filled = await _fill_card_in_iframes(page, ccn, expiry, cvv)

            if not filled:
                # Fallback: campos directos en la página sin iframe
                await _try_fill(page, SEL_CARD_NUMBER, ccn,    use_type=True)
                await _try_fill(page, SEL_EXPIRY,      expiry, use_type=True)
                await _try_fill(page, SEL_CVC,         cvv,    use_type=True)

            # ── 4. Nombre del titular ──────────────────────────────────────
            await _try_fill(page, SEL_NAME, nombre)
            await page.wait_for_timeout(WAIT_AFTER_FILL)

            # ── 5. Clic en botón de pago ───────────────────────────────────
            try:
                pay_btn = await page.wait_for_selector(SEL_PAY_BTN, timeout=TIMEOUT_PAY_BTN)
                await pay_btn.click()
            except PWTimeout:
                result["response"] = "Pay button not found"
                return result

            # ── 6. Esperar respuesta ───────────────────────────────────────
            await page.wait_for_timeout(WAIT_AFTER_CLICK)

            # ── 7. Parsear resultado ───────────────────────────────────────
            content   = await page.content()
            final_url = page.url
            result.update(parse_result(content, final_url))

        except Exception as e:
            result["status"]   = "ERROR"
            # Limpiar el mensaje: quitar call log y limitar longitud
            err_msg = str(e)
            if "Call log:" in err_msg:
                err_msg = err_msg.split("Call log:")[0].strip()
            if "===========" in err_msg:
                err_msg = err_msg.split("===========")[0].strip()
            result["response"] = err_msg[:120]
        finally:
            await browser.close()

    result["took"] = round(time.time() - inicio)
    return result
