from obs_kit.costing import Budget, estimate_cost_usd


def test_budget_check():
    cost = estimate_cost_usd("mock", 500, 200)
    b = Budget(max_cost_usd=0.01, max_prompt_tokens=2000, max_completion_tokens=500)
    chk = b.check(cost, 500, 200)
    assert chk["cost_ok"]
    assert chk["prompt_ok"]
    assert chk["completion_ok"]
