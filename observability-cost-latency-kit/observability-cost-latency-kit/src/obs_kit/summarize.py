from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

import orjson

from .latency import percentile


@dataclass
class TraceSummary:
    traces: int
    spans: int
    p50_total_ms: int
    p95_total_ms: int
    p99_total_ms: int


def summarize_traces(path: str) -> Dict[str, object]:
    # Aggregate by trace_id using the max finished span time (approx) via total step durations sum.
    by_trace: Dict[str, Dict[str, int]] = {}
    spans = 0

    with open(path, "rb") as f:
        for line in f:
            if not line.strip():
                continue
            spans += 1
            row = orjson.loads(line)
            tid = row.get("trace_id")
            name = row.get("name")
            dur = int(row.get("duration_ms") or 0)
            if not tid:
                continue
            by_trace.setdefault(tid, {}).setdefault("total_ms", 0)
            # naive sum of step durations
            by_trace[tid]["total_ms"] += dur

    totals = [v["total_ms"] for v in by_trace.values()]
    return {
        "traces": len(by_trace),
        "spans": spans,
        "p50_total_ms": percentile(totals, 0.50),
        "p95_total_ms": percentile(totals, 0.95),
        "p99_total_ms": percentile(totals, 0.99),
    }
