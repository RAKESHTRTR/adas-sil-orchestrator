import shutil
from pathlib import Path
import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        safe_name = item.name.replace("/", "_").replace(" ", "_")
        dest = Path("artifacts/failed") / safe_name
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "failure_traceback.txt").write_text(str(rep.longrepr))

        # If the test used tmp_path, copy any .csv or .xosc files for repro
        tmp_dir = item.funcargs.get("tmp_path")
        if tmp_dir and Path(tmp_dir).exists():
            for ext in ("*.csv", "*.xosc"):
                for f in Path(tmp_dir).rglob(ext):
                    shutil.copy2(f, dest / f.name)
