from pathlib import Path
from runner.esmini_runner import run_scenario

def test_run_custom_cutin_succeeds(tmp_path):
    out_csv = tmp_path / "cutin.csv"
    res = run_scenario("scenarios/aeb_cutin_template.xosc", str(out_csv), timeout_s=30)
    assert not res.timed_out
    assert res.returncode == 0
    assert Path(out_csv).exists() and Path(out_csv).stat().st_size > 0
