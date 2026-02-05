# observability-cost-latency-kit

A practical **operability kit** for LLM systems:
- Structured tracing across steps (retrieve → rerank → generate → tool calls)
- Token/cost accounting + budget enforcement
- Latency budgets (p95/p99 mindset) and SLO starter patterns
- Log redaction for PII

Vendor-agnostic. Designed to be embedded in your app/service.

## What you get

- `src/obs_kit/tracing.py` — spans, trace IDs, JSONL exporter
- `src/obs_kit/costing.py` — token/cost model + budgets
- `src/obs_kit/latency.py` — latency budget checks + percentiles utility
- `src/obs_kit/redaction.py` — PII redaction helpers
- `src/obs_kit/middleware.py` — wrapper for “pipeline steps”
- `examples/` — end-to-end demo pipeline with traces
- `tests/` — unit tests

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip
pip install -e ".[dev]"
```

Run the demo pipeline and generate a trace log:

```bash
obs-kit demo --out out/traces.jsonl
```

Summarize the trace log (latency + cost):

```bash
obs-kit summarize out/traces.jsonl
```

## License

MIT — see [LICENSE](LICENSE).
