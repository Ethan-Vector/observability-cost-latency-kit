from __future__ import annotations

import re
from typing import Tuple


EMAIL_RE = re.compile(r"(?i)[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}")
PHONE_RE = re.compile(r"(?i)\b(?:\+?\d{1,3}[\s-]?)?(?:\(?\d{2,4}\)?[\s-]?)?\d{3}[\s-]?\d{4}\b")
CARD_RE = re.compile(r"\b(?:\d[ -]*?){13,16}\b")


def redact(text: str) -> Tuple[str, int]:
    n = 0
    def _sub(rx, repl, s):
        nonlocal n
        s2, k = rx.subn(repl, s)
        n += k
        return s2

    text = _sub(EMAIL_RE, "[REDACTED_EMAIL]", text)
    text = _sub(PHONE_RE, "[REDACTED_PHONE]", text)
    text = _sub(CARD_RE, "[REDACTED_CARD]", text)
    return text, n
