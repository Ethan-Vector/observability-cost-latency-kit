from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional


@dataclass(frozen=True)
class ModelPricing:
    """Pricing per 1K tokens (USD)."""
    prompt_per_1k: float
    completion_per_1k: float


DEFAULT_PRICING: Dict[str, ModelPricing] = {
    "mock": ModelPricing(prompt_per_1k=0.0005, completion_per_1k=0.0015),
    "gpt_like": ModelPricing(prompt_per_1k=0.005, completion_per_1k=0.015),
}


def estimate_cost_usd(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    p = DEFAULT_PRICING.get(model, DEFAULT_PRICING["mock"])
    return (prompt_tokens / 1000.0) * p.prompt_per_1k + (completion_tokens / 1000.0) * p.completion_per_1k


@dataclass
class Budget:
    max_cost_usd: float
    max_prompt_tokens: int
    max_completion_tokens: int

    def check(self, cost_usd: float, prompt_tokens: int, completion_tokens: int) -> Dict[str, bool]:
        return {
            "cost_ok": cost_usd <= self.max_cost_usd,
            "prompt_ok": prompt_tokens <= self.max_prompt_tokens,
            "completion_ok": completion_tokens <= self.max_completion_tokens,
        }
