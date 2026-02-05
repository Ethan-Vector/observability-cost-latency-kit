from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


def percentile(values: List[int], p: float) -> int:
    if not values:
        return 0
    vs = sorted(values)
    k = int(round((len(vs) - 1) * p))
    return int(vs[max(0, min(k, len(vs) - 1))])


@dataclass
class LatencyBudget:
    """Latency budgets in milliseconds, typically evaluated at p95/p99."""
    total_ms: int
    retrieve_ms: int
    rerank_ms: int
    generate_ms: int
    tools_ms: int

    def check(self, observed: Dict[str, int]) -> Dict[str, bool]:
        return {
            "total_ok": observed.get("total_ms", 0) <= self.total_ms,
            "retrieve_ok": observed.get("retrieve_ms", 0) <= self.retrieve_ms,
            "rerank_ok": observed.get("rerank_ms", 0) <= self.rerank_ms,
            "generate_ok": observed.get("generate_ms", 0) <= self.generate_ms,
            "tools_ok": observed.get("tools_ms", 0) <= self.tools_ms,
        }
