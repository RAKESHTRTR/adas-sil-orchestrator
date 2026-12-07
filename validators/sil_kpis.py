import math
from typing import Optional
from validators.export_plot_data import load_entity_tracks

def compute_sil_kpis(csv_path: str) -> dict:
    tracks = load_entity_tracks(csv_path)
    ego = tracks.get("Ego", [])
    tgt = tracks.get("Target", [])
    n = min(len(ego), len(tgt))
    if n < 2:
        return {"frames": n, "min_dist_m": None, "min_ttc_s": None}

    min_dist: Optional[float] = None
    min_ttc: Optional[float] = None

    prev_dist = math.hypot(tgt[0]["x"] - ego[0]["x"], tgt[0]["y"] - ego[0]["y"])
    for i in range(1, n):
        dt = tgt[i]["t"] - tgt[i - 1]["t"]
        dist = math.hypot(tgt[i]["x"] - ego[i]["x"], tgt[i]["y"] - ego[i]["y"])
        min_dist = dist if min_dist is None else min(min_dist, dist)

        if dt > 0.0:
            closing_spd = (prev_dist - dist) / dt
            if closing_spd > 0.1:
                ttc = dist / closing_spd
                min_ttc = ttc if min_ttc is None else min(min_ttc, ttc)
        prev_dist = dist

    return {
        "frames": n,
        "min_dist_m": round(min_dist, 3) if min_dist is not None else None,
        "min_ttc_s": round(min_ttc, 3) if min_ttc is not None else None,
    }
