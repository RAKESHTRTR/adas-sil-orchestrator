import subprocess
from dataclasses import dataclass
from pathlib import Path

ESMINI_BIN = "./esmini-demo/esmini-demo/bin/esmini"

@dataclass
class SimResult:
    returncode: int
    timed_out: bool
    csv_path: str
    stderr: str

def run_scenario(xosc_path: str, out_csv: str, timeout_s: int = 30) -> SimResult:
    Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ESMINI_BIN,
        "--headless",
        "--fixed_timestep", "0.02",
        "--osc", xosc_path,
        "--csv_logger", out_csv,
    ]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s)
        return SimResult(res.returncode, False, out_csv, res.stderr)
    except subprocess.TimeoutExpired as exc:
        return SimResult(-1, True, out_csv, f"Timed out after {timeout_s}s: {exc}")
