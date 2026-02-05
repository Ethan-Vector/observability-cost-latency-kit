from obs_kit.latency import percentile


def test_percentile():
    assert percentile([1, 2, 3, 4, 5], 0.5) in (3,)
    assert percentile([10], 0.95) == 10
