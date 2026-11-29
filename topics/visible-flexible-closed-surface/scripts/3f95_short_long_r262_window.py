"""Evaluate the actual R262 raw pre-cut Fourier/Hermite source on a physical material window.

The output is a numerical starting field for a new W585 connection. It excludes
the old C+W correction and never identifies itself with the certified 5778 state.
The requested native window must end before the old common-cut correction.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
META = TOPIC / "notes/2026-11-09-db6f-root-flat17-common-cut-m12-critical-r01.json"
BRIDGE = TOPIC / "notes/2026-11-09-db6f-root-exact-bridge-m12.json"


def load_source():
    path = HERE / "6a65-m12-global-common-cut-position-recovered.py"
    spec = importlib.util.spec_from_file_location("w585_original_physical_source", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def evaluate(data, start, end, count, half_angles, output):
    original = load_source()
    meta = json.loads(META.read_text())
    bridge = json.loads(BRIDGE.read_text())

    class PreCut(original.CommonCutSource):
        def __init__(self):
            original.ad.base.Source.__init__(self, data, META)
            self.metric = original.ExactMetric(meta, bridge, self.end)

    source = PreCut()
    if not (0 <= start < end <= float(source.common_start / source.metric.lam)):
        raise ValueError("The entire physical window must precede the common-cut endpoint correction.")
    if count < 2 or half_angles < 12:
        raise ValueError("Use at least two meridians and twelve half-sector angular subdivisions.")
    if hashlib.sha256(BRIDGE.read_bytes()).hexdigest() != meta["bridge_parameter_certificate_sha256"]:
        raise ValueError("The old exact-root metric bridge has another identity.")

    heights = np.linspace(start, end, count)
    angles = np.arange(half_angles + 1, dtype=original.LD) * (
        np.arccos(original.LD(-1)) / (3 * half_angles))
    # X_s etc. are physical derivatives in s, not normalized-knot derivatives.
    # Phi rotation into the true material radial/tangent plane is applied only for export.
    co = np.asarray(np.cos(angles), dtype=float)
    si = np.asarray(np.sin(angles), dtype=float)

    rows = []
    for s in heights:
        x = original.LD(s) / source.metric.total
        jets = source.point(x, angles)
        for jet in jets:
            xx, yy = jet[:, 0].copy(), jet[:, 1].copy()
            jet[:, 0] = co * xx + si * yy
            jet[:, 1] = -si * xx + co * yy
        rows.append(jets)
    profile = np.stack(source.metric.profile(heights), axis=1)
    with open(output, "xb") as handle:
        np.savez_compressed(handle, s=heights, u=np.asarray(angles, float), jets=np.stack(rows),
                            warp=np.asarray(profile, float), source_sha=meta["data_sha256"])
    return {"path": str(output), "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
            "raw_source": meta["data_sha256"], "physical_window": [start, end],
            "angular_count": half_angles + 1, "radial_count": count,
            "order": ["position","s","u","ss","su","uu"],
            "basis": "Cartesian components expressed in the rotating material (e_r,e_u,e_z) basis",
            "native_common_cut_begin": float(source.common_start / source.metric.lam)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--start", type=float, default=.77)
    parser.add_argument("--end", type=float, default=1.24)
    parser.add_argument("--count", type=int, default=41)
    parser.add_argument("--half-angles", type=int, default=384)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(evaluate(args.data,args.start,args.end,args.count,args.half_angles,args.output), indent=2))
