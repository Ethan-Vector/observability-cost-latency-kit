# Latency budgets

Budgets are only useful if:
- they are measured in production-like conditions
- you track tail latency (p95/p99), not just averages
- you allocate sub-budgets per stage (retrieve/rerank/generate/tools)

This kit provides:
- `LatencyBudget` checks (stage + total)
- simple percentile helpers for summaries
