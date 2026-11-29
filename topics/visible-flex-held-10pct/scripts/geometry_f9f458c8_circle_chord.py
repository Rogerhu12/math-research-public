"""Bound the true circle centre for two R53 endpoint kernels with M48 seed data.

Every interval below is outward rounded. The input is the accepted lambda=.256
run, not a lambda=1 BVP. The two evaluated objects are explicit lambda=1 cores.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

from mpmath import iv
from mpmath.libmp import to_rational


RUN_SHA256 = "ab28328112d247e8832ef16cf457609492e6898f6212b25d522bd44342bd56c4"
SOURCE_CONFIG = Path(__file__).parent / "resume_20261128/design/material_single_gentle_k050_lambda002.json"
iv.dps = 50


def box(q):
    q = F(q)
    return iv.mpf(q.numerator) / q.denominator


def bounds(x):
    return [F(*to_rational(endpoint)) for endpoint in x._mpi_]


def outward(x, digits=9):
    lo, hi = bounds(x)
    scale = 10 ** digits
    left = (lo * scale).__floor__()
    right = (hi * scale).__ceil__()
    return [f"{v // scale}.{v % scale:0{digits}d}" for v in (left, right)]


def join(left, right):
    return iv.mpf([left.a, right.b])


def step_primitive(u, S, b):
    """Monotone W and C=int_0^u (1-W); evaluate scalar endpoints separately."""
    def point(s):
        if s <= S:
            return box(0), s
        if s >= S + b:
            return box(1), S + b / 2
        t = (s - S) / b
        # These polynomial identities hold on the entire transition, so an
        # interval crossing 1/2 needs no interface or branch.
        w = t**5 * (126 + t * (-420 + t * (540 + t * (-315 + 70*t))))
        integral = t**6 * (21 + t * (-60 + t * (box(F(135, 2)) + t * (-35 + 7*t))))
        return w, S + b * (t - integral)

    low, high = point(u.a), point(u.b)
    return join(low[0], high[0]), join(low[1], high[1])


def get_coefficients(run_path):
    raw = run_path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != RUN_SHA256:
        raise ValueError("Unexpected M48 input bytes")
    run = json.loads(raw)
    summary = run["raw_return"]["core_summary"]
    coeff = summary["physical_parameters"]
    if not (summary["homotopy"] == .256 and len(coeff) == 48
            and coeff == run["prefix_audit"]["core"]["physical_parameters"]
            and run["solver_success"] and summary["base_mode"] == 3):
        raise ValueError("Unexpected accepted seed definition")
    return list(map(F.from_float, coeff)), F.from_float(run["frozen_profile"]["delta"])


def normal_grid(coeff, n):
    L = iv.pi/3
    step = L/n
    # sin(3 j x_i) = sin(pi j i/n). Treat known endpoint zeros exactly.
    sine = [iv.sin(iv.pi*i/n) for i in range(n)]
    sine[0] = box(0)
    sine += [-v for v in sine]
    weights = [box((1-9*j*j) * (-1)**j * a/(3*j))
               for j, a in enumerate(coeff, 1)]
    material = [step*i + sum((w * sine[(i*j) % (2*n)]
                               for j, w in enumerate(weights, 1)), box(0))
                for i in range(n+1)]
    material[0], material[-1] = box(0), L
    if not all(left.b < right.a for left, right in zip(material, material[1:])):
        raise ArithmeticError("Normal grid order failed")
    return material


def evaluate(material, S_value, b_value, phase):
    n = len(material)-1
    L, k, S, b, omega = iv.pi/3, box(F(1, 2)), box(S_value), box(b_value), box(phase)
    dx = L/n
    width = box(F(27,50))
    D = box(F(67251,25000))
    sweep_margin = S - (width+omega)/2
    chord_c = (iv.sin(L-k*S)/k - (L-S))/iv.sin(L)
    chord_held = iv.sqrt(3)*chord_c*iv.sin(k*omega/2)
    h_diameter = 2*iv.sin(k*width/2)/k
    total = S+b/2
    beta_uniform = (L - k*total)/(L-total)
    W, C = zip(*(step_primitive(u, S, b) for u in material))
    # Prefix left/right Darboux sums of the monotone W(u(x)).
    left, right = box(0), box(0)
    prefix = [box(0)]
    for w0, w1 in zip(W, W[1:]):
        left += dx*w0
        right += dx*w1
        prefix.append(join(left, right))
    beta = (L - prefix[-1] - k*total) / (L-total)
    if not (beta.a > 0 and sweep_margin.a > 0 and S+b < L):
        raise ArithmeticError("Positivity, sweep or sector check failed")
    angle = [p + k*c + beta*(u-c) for p, c, u in zip(prefix, C, material)]
    angle[0], angle[-1] = box(0), L
    support_kernel = [iv.cos(L-phi) for phi in angle]
    # True phi is increasing from 0 to L. Hence cos(L-phi) is increasing.
    low, high = box(0), box(0)
    for u0, u1, f0, f1 in zip(material, material[1:], support_kernel, support_kernel[1:]):
        low += (u1-u0)*f0
        high += (u1-u0)*f1
    support = join(low, high)/iv.sin(L)
    centre = 1/k-support
    seed_held_bound = iv.sqrt(3)*centre*iv.sin(k*omega/2)
    if not (chord_held.a > D/10 and h_diameter.a > D/5
            and centre.a > chord_c.b and seed_held_bound.a > chord_held.b):
        raise ArithmeticError("Geometric gates failed")
    return {name:outward(value) for name,value in {
        "sector_sweep_margin_each_side":sweep_margin,
        "window_ratio":total/(L-total), "uniform_compensation_upper":beta_uniform,
        "uniform_signed_center_lower":chord_c, "uniform_held_lower":chord_held,
        "uniform_held_ratio_lower_at_D_bound":chord_held/D,
        "H_diameter_lower":h_diameter, "H_diameter_ratio_lower_at_D_bound":h_diameter/D,
        "actual_seed_beta":beta, "actual_seed_center_distance":centre,
        "actual_seed_held_lower_at_phase":seed_held_bound,
        "actual_seed_held_ratio_lower_at_D_bound":seed_held_bound/D}.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", required=True, type=Path)
    parser.add_argument("--nodes", default=2048, type=int)
    args = parser.parse_args()
    if args.nodes < 32:
        parser.error("--nodes must be at least 32")
    coeff, delta = get_coefficients(args.run)
    cfg = json.loads(SOURCE_CONFIG.read_text())
    b = F.from_float(cfg["transition"])
    S = F.from_float(cfg["halfwidth"])
    if not (S == F.from_float(.675) and b == F.from_float(.3)
            and cfg["target_curvature"] == .5):
        raise ValueError("Unexpected circle configuration")
    A = sum((9*j*j-1)*abs(a) for j,a in enumerate(coeff,1))
    if not (A < F(8,9) and F(21,20) < delta/F(3,50) < F(23,20)):
        raise ValueError("Seed outside R91 support or extended R87 profile box")
    u = normal_grid(coeff, args.nodes)
    wide = evaluate(u, S, b, F(4,5))
    short = evaluate(u, F.from_float(.58), b, F(61,100))
    print(json.dumps({"run_sha256":RUN_SHA256,"normal_intervals":args.nodes,
                      "support_weighted_l1":outward(box(A)),"profile_ratio":outward(box(delta/F(3,50))),
                      "R87":wide, "short":short},indent=2))


if __name__ == "__main__":
    main()
