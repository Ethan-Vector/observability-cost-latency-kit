from __future__ import annotations

import os
import time
from dataclasses import dataclass, field
from typing import Any, Dict, Optional

import orjson

from .timeutil import new_span_id, new_trace_id, now_iso


@dataclass
class Span:
    name: str
    trace_id: str = field(default_factory=new_trace_id)
    span_id: str = field(default_factory=new_span_id)
    parent_span_id: Optional[str] = None

    started_at: str = field(default_factory=now_iso)
    finished_at: Optional[str] = None
    duration_ms: Optional[int] = None

    attributes: Dict[str, Any] = field(default_factory=dict)
    status: str = "ok"  # ok|error
    error: Optional[Dict[str, Any]] = None

    def finish(self, status: str = "ok", error: Optional[Dict[str, Any]] = None) -> None:
        self.finished_at = now_iso()
        self.duration_ms = int((time.time() - self._t0) * 1000)
        self.status = status
        self.error = error

    def __post_init__(self) -> None:
        self._t0 = time.time()


class JsonlTraceExporter:
    """Append-only exporter: one JSON line per span."""

    def __init__(self, path: str) -> None:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        self.path = path

    def export(self, span: Span) -> None:
        with open(self.path, "ab") as f:
            f.write(orjson.dumps(span.__dict__, option=orjson.OPT_NON_STR_KEYS) + b"\n")
