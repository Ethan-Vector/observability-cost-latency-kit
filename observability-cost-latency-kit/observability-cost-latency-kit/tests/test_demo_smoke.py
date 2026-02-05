from obs_kit.demo_pipeline import run_demo


def test_demo_smoke(tmp_path):
    out = tmp_path / "traces.jsonl"
    res = run_demo(str(out))
    assert "trace_id" in res
    assert out.exists()
