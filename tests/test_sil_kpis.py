from runner.esmini_runner import run_scenario
from validators.sil_kpis import compute_sil_kpis

def test_cutin_kpis_computed(tmp_path):
    out_csv = tmp_path / "cutin.csv"
    res = run_scenario("scenarios/aeb_cutin_template.xosc", str(out_csv))
    assert res.returncode == 0
    kpis = compute_sil_kpis(str(out_csv))
    assert kpis["frames"] > 100
    assert kpis["min_dist_m"] is not None and kpis["min_dist_m"] > 0.0
