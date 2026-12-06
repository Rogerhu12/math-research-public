"""Test genuine Smyth antipodes through the first parabolic circle.

All outputs are numerical diagnostics. The analytic close-to-cylinder exclusion
does not use a numerical solve. Spatial lengths use R=(2h)^(-1) as unit.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np
from scipy.integrate import solve_ivp


def derivative(q, state):
    w, slope, _, strong, weak, *_ = state
    density = math.exp(.5 * w)
    return [slope, -math.sinh(w) - slope / q if q else -.5 * math.sinh(w),
            density, math.cosh(.5*w), math.sinh(.5*w),
            density * math.cos(strong), -density * math.sin(strong),
            density * math.cos(weak), -density * math.sin(weak)]


def zero(q, state):
    return state[0]


zero.terminal = True
zero.direction = 1


def solve(pole, tolerance, stations):
    initial = [pole, 0., 0., 0., 0., 0., 0., 0., 0.]
    path = solve_ivp(derivative, [0, 2.405], initial, method="DOP853",
                     dense_output=True, events=zero, rtol=tolerance,
                     atol=tolerance*.025, max_step=.04)
    if not path.success or len(path.t_events[0]) != 1:
        raise RuntimeError((pole, path.message, path.t_events))
    q = path.t_events[0][0] * np.linspace(0., 1., stations)
    return q, path.sol(q), path.nfev


def evaluate(pole, q, field, tolerance, step_radii):
    _, _, arclength, strong, weak, sx, sz, wx, wz = field
    angles = np.array([strong, weak])
    horizontal = np.array([sx, wx])
    # Interior orientation is common over this connected disk. For sigma in
    # {-1,+1} the two balls at each antipodal axis have diameter at least
    # 2 sigma_axis (x_i + sigma r sin(theta_i)) + 2r, for either sign_axis.
    # Taking the strongest of the linear lower bounds simultaneously is exact.
    lower = []
    for orientation in (-1, 1):
        bound = 0.
        for axis_sign in (-1, 1):
            ratio = axis_sign*horizontal / (4.-orientation*axis_sign*np.sin(angles))
            bound = max(bound, float(ratio.max()))
        lower.append(bound)
    radius = min(lower)
    focal = 2./(1.+math.exp(-pole))
    steps = radius * np.linspace(0., 1., step_radii)
    # The axis choice that minimizes tangent-extrapolated antipodal chord can
    # have either radial sign. Its two opposite axial marks are still the same
    # material labels before and after the quarter turn.
    short = np.abs(horizontal)
    first = np.abs(np.cos(angles))
    extended = np.abs(short[..., None] - first[..., None]*steps)
    chord = 2*extended + steps**2/radius
    reachable = chord < 2*radius
    allowance = np.sqrt((1+tolerance)/(1-tolerance))
    upper = (2*steps + 2*radius*np.arcsin(np.minimum(1.,chord/(2*radius))))*allowance
    opposite = 2*short[::-1, :, None]
    margin = np.where(reachable, opposite-upper, -np.inf)
    index = np.unravel_index(np.argmax(margin), margin.shape)
    source, row, step = map(int, index)
    return {"W": pole, "parabolic_q": float(q[-1]),
            "parabolic_arclength": float(arclength[-1]),
            "parabolic_I_radius": float(q[-1]), "sqrtKzero_metric_scale": 1.,
            "signed_axis_positions_at_cut": [float(sx[-1]), float(wx[-1])],
            "signed_axis_heights_at_cut": [float(sz[-1]), float(wz[-1])],
            "signed_axis_turns_at_cut": [float(strong[-1]), float(weak[-1])],
            "all_initial_interior_orientations_radius": lower, "radius_lower": radius,
            "pole_radius_upper": focal, "radius_incompatibility": radius-focal,
            "short_to_other_margin": float(margin[index]), "source_axis": source,
            "q": float(q[row]), "arc": float(arclength[row]),
            "each_extension": float(steps[step]), "b_star": float(chord[index]),
            "upper_intrinsic_with_tolerance": float(upper[index]),
            "other_chord": float(opposite[0 if source == 0 else 1,row,0]),
            "true_target_initial_tangent_projection": float(first[source,row])}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config",type=Path)
    parser.add_argument("out",type=Path)
    args = parser.parse_args()
    cfg = json.loads(args.config.read_text())
    args.out.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    rows = []
    for idx, pole in enumerate(cfg["poles"]):
        errors = []
        fields = {}
        for level in cfg["levels"]:
            q, values, evaluations = solve(pole, level["rtol"], level["stations"])
            fields["q_"+level["name"]] = q
            fields["physical_"+level["name"]] = values
            result = evaluate(pole, q, values, cfg["spectral_tolerance"], level["step_radii"])
            errors.append([evaluations,result])
        old, row = errors[0][1],errors[-1][1]
        row["coarse_to_fine_cut_change"] = abs(row["parabolic_q"]-old["parabolic_q"])
        row["coarse_to_fine_margin_change"] = abs(row["short_to_other_margin"]-old["short_to_other_margin"])
        row["nfev"] = [item[0] for item in errors]
        target = args.out / f"smyth-meridians-{idx:03d}.npz"
        np.savez_compressed(target, **fields)
        row["field"] = target.name
        row["sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
        rows.append(row)
        print("ACTUAL",json.dumps(row, allow_nan=False),flush=True)
    report = {"rows":rows, "elapsed_s":time.perf_counter()-started,
              "config":cfg,"positive_diagnostics":sum(
              (r["radius_incompatibility"]>0 or r["short_to_other_margin"]>0)
              for r in rows)}
    (args.out/"summary.json").write_text(json.dumps(report,indent=2,allow_nan=False))
    print("TOTAL",len(rows),report["positive_diagnostics"],report["elapsed_s"],flush=True)


if __name__ == "__main__":
    main()
