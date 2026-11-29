#!/usr/bin/env python3
"""Build one low-G original 24-mode physical candidate with its declared inlet taper."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from geometry_f9f458c8_low_g_resonant_seed import resonant_seed
from geometry_f9f458c8_quadratic_resonant_seed import quadratic_seed


def make_resonant_candidate(model, order=2, taper="c2", physical_delta=.07491260457701587, nodes=401):
    if order not in (1, 2) or taper not in ("native", "c2"):
        raise ValueError("Choose order 1 or 2 and a native or c2 inlet taper")
    source = resonant_seed if order == 1 else quadratic_seed
    x, y, p, pscale, original = source(model, physical_delta, nodes)
    flow = model.flow(p[0])
    inlet = np.asarray(model.initial(p)).copy()
    gauge = float(model._core.summary()["gauge_current"])
    if model.M != 24 or model.q != .012 or gauge != .012:
        raise ValueError("This diagnostic is for the original R120 M24 G=.012 input")
    s = np.asarray(model.chart(x, p[0])[0], dtype=float)
    angular = max(2048, 128 * model.M)
    theta = flow.geo(np.array([0.]), angular)["theta"]
    basis = flow.basis(angular)[0]
    er = np.stack((np.cos(theta), np.sin(theta), np.zeros_like(theta)), axis=-1)
    et = np.stack((-np.sin(theta), np.cos(theta), np.zeros_like(theta)), axis=-1)
    ray = flow.backward_line()
    g0 = float(ray.core[1] / ray.core[0])
    physical = gauge * (np.cos(3 * theta)[..., None] * er
                        - np.sin(3 * theta)[..., None] * et / 3)
    physical[:, :, 2] += gauge * g0 * np.cos(3 * theta)
    if order == 2:
        alpha = float(original["alpha"])
        K = 8 / 3
        mean = (K * K + 9 * g0 * g0) / 4
        second_radial = K * K / 4 + alpha
        second_tangent = (mean - second_radial) / 6
        physical += gauge**2 * ((-mean + second_radial * np.cos(6 * theta))[..., None] * er
                                + (second_tangent * np.sin(6 * theta))[..., None] * et)
    projected = flow.project(physical, basis)[:, 0] / model.q
    correction = inlet - projected
    cutoff = (flow.Tu if flow.direction == "outward" else flow.Td) / 2
    t = np.clip(s / cutoff, 0., 1.)
    if taper == "c2":
        old_weight = (1 - t)**3
        new_weight = 1 - t**3 * (10 + t * (-15 + 6 * t))
        # Both weights use the same discrepancy to the exact current inlet.
        # This also replaces both old first/second corrections after composition.
        y += correction[:, None] * (new_weight - old_weight)[None, :]
        y[:, 0] = inlet
    bc = model.bc(y[:, 0], y[:, -1], p)
    report = dict(label=("one" if order == 1 else "two") + "_" + taper,
                  physical_delta=physical_delta, source=original, cutoff=float(cutoff),
                  physical_coefficients=model._core.summary()["coefficients"],
                  original_projection=angular, rows=len(inlet), original_cells=len(x)-1,
                  physical_inlet_projection_repair=float(model.q*np.max(np.abs(correction))),
                  original_boundary_97=bc.tolist(),
                  physical_outlet=(bc[model.n:] * model.bcweights).tolist(),
                  accepted_original_bvp=False)
    return x, y, p, pscale, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("options", type=Path)
    parser.add_argument("outdir", type=Path)
    parser.add_argument("--order", type=int, choices=(1, 2), default=2)
    parser.add_argument("--taper", choices=("native", "c2"), default="c2")
    args = parser.parse_args()
    from resume_f9f458c8_newton import make_model
    model = make_model(json.loads(args.options.read_text())["options"])
    x, y, p, pscale, result = make_resonant_candidate(model, args.order, args.taper)
    args.outdir.mkdir(parents=True, exist_ok=False)
    field = args.outdir / ("unaccepted-" + result["label"] + ".npz")
    np.savez_compressed(field, x=x, y=y, p=p, pscale=pscale)
    result["seed_sha256"] = hashlib.sha256(field.read_bytes()).hexdigest()
    text = json.dumps(result, indent=2, allow_nan=False) + "\n"
    (args.outdir / "seed.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
