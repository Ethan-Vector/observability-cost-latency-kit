from __future__ import annotations

import time
import uuid


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def new_trace_id() -> str:
    return "tr_" + uuid.uuid4().hex


def new_span_id() -> str:
    return "sp_" + uuid.uuid4().hex[:16]
