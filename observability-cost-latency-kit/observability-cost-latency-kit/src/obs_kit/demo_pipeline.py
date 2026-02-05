from __future__ import annotations

import random
import time
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple

from .costing import Budget, estimate_cost_usd
from .latency import LatencyBudget
from .middleware import traced_step
from .redaction import redact
from .tracing import JsonlTraceExporter
from .timeutil import new_trace_id


@dataclass
class DemoConfig:
    model: str = "mock"
    budget: Budget = Budget(max_cost_usd=0.01, max_prompt_tokens=2000, max_completion_tokens=500)
    latency_budget: LatencyBudget = LatencyBudget(
        total_ms=1200, retrieve_ms=150, rerank_ms=120, generate_ms=800, tools_ms=200
    )


def _sleep_ms(ms: int) -> None:
    time.sleep(ms / 1000.0)


def run_demo(export_path: str) -> Dict[str, Any]:
    exporter = JsonlTraceExporter(export_path)
    trace_id = new_trace_id()

    # Pretend request data includes PII, which we redact before logging.
    user_query = "Email me at alice@example.com and tell me what a latency budget is."
    redacted_query, _ = redact(user_query)

    timings: Dict[str, int] = {}
    t0 = time.time()

    with traced_step(exporter, "retrieve", trace_id=trace_id, attributes={"query": redacted_query}) as sp_retrieve:
        _sleep_ms(random.randint(30, 120))
        docs = ["Latency budgets define max end-to-end time.", "p95/p99 track tail latency."]
        sp_retrieve.attributes["docs_count"] = len(docs)
    timings["retrieve_ms"] = sp_retrieve.duration_ms or 0

    with traced_step(exporter, "rerank", trace_id=trace_id, parent_span_id=sp_retrieve.span_id) as sp_rerank:
        _sleep_ms(random.randint(20, 90))
        sp_rerank.attributes["reranked_top"] = 2
    timings["rerank_ms"] = sp_rerank.duration_ms or 0

    with traced_step(exporter, "generate", trace_id=trace_id, parent_span_id=sp_rerank.span_id) as sp_gen:
        _sleep_ms(random.randint(250, 900))
        prompt_tokens = random.randint(250, 800)
        completion_tokens = random.randint(80, 220)
        cost = estimate_cost_usd("mock", prompt_tokens, completion_tokens)
        sp_gen.attributes.update({
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "cost_usd": round(cost, 6),
            "answer_len": 120,
        })
    timings["generate_ms"] = sp_gen.duration_ms or 0

    with traced_step(exporter, "tools", trace_id=trace_id, parent_span_id=sp_gen.span_id) as sp_tools:
        # sometimes no tools
        if random.random() < 0.5:
            _sleep_ms(random.randint(20, 120))
            sp_tools.attributes["tools_called"] = ["search.query"]
        else:
            sp_tools.attributes["tools_called"] = []
    timings["tools_ms"] = sp_tools.duration_ms or 0

    timings["total_ms"] = int((time.time() - t0) * 1000)

    # Budget checks
    cost = float(sp_gen.attributes.get("cost_usd", 0.0))
    prompt_tokens = int(sp_gen.attributes.get("prompt_tokens", 0))
    completion_tokens = int(sp_gen.attributes.get("completion_tokens", 0))

    cfg = DemoConfig()
    budget_check = cfg.budget.check(cost, prompt_tokens, completion_tokens)
    latency_check = cfg.latency_budget.check(timings)

    return {
        "trace_id": trace_id,
        "timings": timings,
        "budget_check": budget_check,
        "latency_check": latency_check,
    }
