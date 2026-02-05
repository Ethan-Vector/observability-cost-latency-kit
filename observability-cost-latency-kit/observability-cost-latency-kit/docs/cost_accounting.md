# Cost accounting

Token cost is a first-class reliability constraint.

This kit includes:
- A tiny pricing model (`ModelPricing`)
- `estimate_cost_usd()`
- `Budget` checks for cost and tokens

In production:
- replace pricing with your actual provider pricing
- log token usage per request
- enforce per-feature budgets
