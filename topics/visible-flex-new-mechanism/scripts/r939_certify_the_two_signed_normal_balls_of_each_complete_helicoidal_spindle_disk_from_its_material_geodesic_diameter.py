"""Certify the two signed radius bounds from the complete marked spherical disk."""
import json
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path

import numpy as np

import r939_carry_two_substantially_different_spindle_curvatures_across_the_whole_middle_and_refit_the_true_surface_at_fixed_metric as caps


Q = Fraction
SCALE = 1 << 55
PI_LOWER = Q(314159, 100000)
PAD = Q(1, 10**9)


def sqrt_upper(x):
    n = isqrt(x.numerator * SCALE**2 // x.denominator)
    return Q(n + int(Q(n*n, SCALE**2) < x), SCALE)


def encode(q):
    return [str(q.numerator), str(q.denominator)]


def certificate(disk, sphere_radius, cut, pitch):
    h_lower = Q.from_float(disk["h_lower"]) - PAD
    h_upper = Q.from_float(disk["h_upper"]) + PAD
    max_latitude = Q.from_float(disk["absolute_eta_upper"]) + PAD
    ell = abs(Q.from_float(pitch)) + PAD
    if not (0 < cut < max_latitude < 1 and 0 < h_lower <= h_upper):
        raise ValueError("outside the single-hemisphere material chart")
    sine_upper = max_latitude - max_latitude**3/6 + max_latitude**5/120
    d = 1 - sine_upper**2
    scaled = []
    for H in [h_lower**2, h_upper**2]:
        I = d - ell**2 - H*d*(1-d)
        if I <= 0:
            raise ValueError("the helical cap is outside its regular region")
        diff_squared = (H + 1/H + 4*ell**2 - 2)/I
        scaled.append((sqrt_upper(4+diff_squared) + sqrt_upper(diff_squared))/2)
    scaled_peak = max(scaled)
    B = scaled_peak / (sphere_radius - PAD)
    diameter = 2 * (sphere_radius + PAD) * (cut + PAD)
    if B*diameter >= PI_LOWER:
        raise ArithmeticError("the entire intrinsic disk must fit in the positive Green window")
    radius = 1/B
    return dict(B=encode(B), diameter=encode(diameter), two_signed_radius=encode(radius),
                curvature_upper=float(B), intrinsic_diameter_upper=float(diameter),
                curvature_times_diameter_upper=float(B*diameter), radius_lower=float(radius),
                passes_0716=bool(radius > Q(716, 1000)))


def run(cfg, out):
    donor = caps.offsets.Donors(cfg)
    donor.flat = donor.verified
    with np.load("before/offset-world-1/new-spindle-0.npz") as data:
        coef = data["coef"].copy()
    S = Q.from_float(float(donor.cap.S))
    cut = Q.from_float(float(donor.verified))
    result = dict(sphere_radius=encode(S), retained_cut=encode(cut), disks=[])
    for idx, (terminal, pitch, width) in enumerate(cfg["screw_plans"]):
        boxes = caps.cap_bound(donor, coef, terminal)
        pair = []
        for side in range(2):
            rec = certificate(boxes[side], S, cut, pitch[side])
            pair.append(rec)
            print("GEODESIC_DISK_BALLS", idx, side,
                  json.dumps({k:v for k,v in rec.items() if not isinstance(v,list)}), flush=True)
        result["disks"].append(pair)
        (out/"summary.json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    run(json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]))
