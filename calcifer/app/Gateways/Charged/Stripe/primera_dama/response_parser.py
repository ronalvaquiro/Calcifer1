"""
Primera Dama — Response Parser
Analiza el contenido de la página tras el intento de donación
y determina el resultado: CHARGED / DECLINED / ERROR.
"""
import re
from .config import SUCCESS_SIGNALS, DECLINE_SIGNALS, DECLINE_PATTERNS


def parse_result(page_content: str, page_url: str) -> dict:
    content = page_content.lower()
    url     = page_url.lower()

    is_success  = any(s in content or s in url for s in SUCCESS_SIGNALS)
    is_declined = any(s in content            for s in DECLINE_SIGNALS)

    if is_success and not is_declined:
        return {"status": "CHARGED", "response": "Approved"}

    if is_declined:
        for pattern in DECLINE_PATTERNS:
            match = re.search(pattern, content)
            if match:
                msg = match.group(0).strip().rstrip(".,;")
                return {
                    "status"  : "DECLINED",
                    "response": msg[:80].capitalize(),
                }
        return {"status": "DECLINED", "response": "Declined"}

    return {"status": "DECLINED", "response": "Declined"}
