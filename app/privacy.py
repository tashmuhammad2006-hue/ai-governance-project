import re
from typing import Tuple

EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_PATTERN = re.compile(r"(?<!\w)(?:\+?\d[\d\s().-]{6,}\d)(?!\w)")


def mask_pii(text: str) -> Tuple[str, dict]:
    if not text:
        return text, {"emails_masked": 0, "phones_masked": 0, "pii_detected": False}

    masked_text, email_count = EMAIL_PATTERN.subn("[EMAIL]", text)
    masked_text, phone_count = PHONE_PATTERN.subn("[PHONE]", masked_text)

    return masked_text, {
        "emails_masked": email_count,
        "phones_masked": phone_count,
        "pii_detected": (email_count + phone_count) > 0,
    }