"""Exact first-time-slab geometry/metric bounds for Cartesian linear interpolation."""
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import argparse
import json


TOPIC = Path(__file__).resolve().parents[1]
SEED = TOPIC / "scripts/geometry_f9f458c8_short_endpoint_seed.json"
CORE = TOPIC / "notes/2026-11-29-f9f458c8-math-actual-circle-chord-2048.json"
OLD_GEOMETRY = TOPIC / "notes/2026-11-28-tail-actual-marked-column-closed-geometry.json"
OLD_METRIC = TOPIC / "notes/2026-11-28-complete-closed-all-phase-metric.json"


def read(path):
    return json.loads(path.read_bytes())


def sqrt_enclosure(q):
    """Directed using integer arithmetic on a 90-bit denominator."""
    if q < 0:
        raise ValueError("Nonnegative square root required")
    den = 1 << 90
    k = isqrt((q.numerator * den**2) // q.denominator)
    left = Q(k, den)
    return left, left if left**2 == q else Q(k+1, den)


def transport(radius, support, curvature, eta, d, s):
    """d and s bound the normalized Jacobian and induced-connection differences."""
    radius, support, curvature, eta, d, s = map(Q, (radius, support, curvature, eta, d, s))
    if min(radius, curvature, eta, d, s) < 0 or support <= 0 or d*d >= 1-eta:
        raise ValueError("First-jet and oriented-normal margin required")
    defect = eta + d*d/4
    sigma = support-radius*d*sqrt_enclosure(1/(2*(1-eta)))[1]
    K = curvature+(curvature*d*d+d*s)/(4*(1-defect))
    return defect, sigma, K


def gauge_rigid_piece(support, curvature, d):
    """Chord of horizontal rigid rotations at identical material coordinates."""
    lower, _ = sqrt_enclosure(1-d*d/4)
    return d*d/4, support*lower, curvature/(1-d*d/4)


def safe_decimal(q, up, digits=12):
    scale = 10**digits
    rounded = -((-q*scale).__floor__()) if up else (q*scale).__floor__()
    sign = "-" if rounded < 0 else ""
    whole, frac = divmod(abs(rounded), scale)
    return f"{sign}{whole}.{frac:0{digits}d}"


def row(values):
    eta, sigma, K = values
    return dict(metric_upper=safe_decimal(eta, True),
                support_lower=safe_decimal(sigma, False),
                principal_curvature_upper=safe_decimal(K, True),
                metric_1e_minus_6=eta <= Q(1,10**6))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--whole', nargs=7, metavar=('R','SIGMA','K','ETA','D_JET','S_CONN','DIAM'),
                        help='Propagate seven certified exact decimal/rational bounds on the same closed map')
    args = parser.parse_args()
    if args.whole:
        radius, support, curvature, eta, d, s, diameter = map(Q, args.whole)
        if diameter <= 0:
            raise ValueError('Diameter bound must be positive')
        out = transport(radius, support, curvature, eta, d, s)
        reach = min(out[1], 1/out[2]) if out[2] else out[1]
        print(json.dumps(dict(**row(out), reach_lower=safe_decimal(reach,False),
            reach_over_D_lower=safe_decimal(reach/diameter,False),
            support_positive=out[1]>0, reach_at_least_3pct=reach>=Q(3,100)*diameter,
            input_bounds_are_user_supplied=True), indent=2))
        return
    seed, core = read(SEED), read(CORE)
    geometry, metric = read(OLD_GEOMETRY), read(OLD_METRIC)
    if sha256(SEED.read_bytes()).hexdigest() != "bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7":
        raise ValueError("Expected complete M48 seed")
    for path, digest in ((CORE, 'd0b940a62ea520902f23d62b064b1e66866cfd5e1568a0b56af4b0244b1f9327'),
            (OLD_GEOMETRY, 'd966ce31e136a7c74dddad64e549d02cee5392016f8350d9b75960cc786d635e'),
            (OLD_METRIC, '6fc488e9a79c7f8c218929d5aab0f87e2a00873afcd830044e0e469df2a5c7b9')):
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Unexpected dated evidence at {path}')
    if (core["run_sha256"] != seed["source_run_sha256"] or core["normal_intervals"] != 2048
            or geometry["status"] != "actual_complete_marked_column_closed_C2_geometry_certified"
            or metric["status"] != "R90_actual_complete_closed_all_phase_metric_and_R89_fixed_disk_target_certified"):
        raise ValueError("Unexpected dated evidence")
    coeff = list(map(Q.from_float, seed["seed_normal_support_coefficients"]))
    A = sum((9*j*j-1)*abs(a) for j,a in enumerate(coeff,1))
    if A >= 1:
        raise ValueError("Source curvature radius positivity not proved")
    phase = Q(seed["phase_end"])
    k = Q.from_float(seed["design_core_config"]["target_curvature"])
    beta = Q(core["short"]["actual_seed_beta"][1])
    # Sup kappa <= max(k, 1/(1-A)+beta). Min kappa >= k because
    # 1/(1+A)>k and the certified beta has positive lower endpoint.
    if 1/(1+A) < k or Q(core["short"]["actual_seed_beta"][0]) <= 0:
        raise ValueError("Lower curvature estimate unsupported")
    K = max(k, 1/(1-A)+beta)
    target_D = Q(67251,25000)
    r = Q(3,100)*target_D
    upper_cylinder_radius = Q(243,200)  # K3<1.21 and half-length <= .005
    regions = []
    for N in (256,512,1024,2048,4096):
        angle = phase/N
        d = (K-k)*angle
        c = transport(upper_cylinder_radius,Q(3,5),K,Q(0),d,Q(0))
        fixed = (1-k)*angle
        cap = gauge_rigid_piece(Q(997,10000), Q(252,10000), fixed)
        inner = gauge_rigid_piece(Q(87,1000),Q(8),fixed)
        for name, values in (("R107_seed_cylinder",c),("R67_canonical_cap_under_R67_height",cap),
                             ("R58_unperturbed_inner_if_same_placement",inner)):
            if N>=1024 and not (values[0]<=Q(1,10**6) and values[1]>=r
                                 and values[2]*r<=1):
                raise ArithmeticError("Regional contract failed")
            regions.append({"N":N,"piece":name,**row(values)})
    # R82 and R90 describe the same original canonical complete field.
    # These d,s are sufficient thresholds, not measured at a finite N.
    if not (Q.from_float(geometry["whole_radius_upper"])<Q(1193,1000)
            and Q.from_float(geometry["whole_support_lower"])>Q(64,100)
            and Q.from_float(geometry["whole_diameter_upper"])<Q(2386,1000)):
        raise ValueError("Historical closed-map envelope mismatch")
    old_eta=Q(metric["complete_closed_metric_operator_upper"]["upper_exact"])
    hist=transport(Q(1193,1000),Q(64,100),Q(123,10),old_eta,Q(1,10000),Q(1))
    if not (hist[0] < Q(1,10**6) and min(hist[1],1/hist[2]) > Q(3,100)*Q(2386,1000)):
        raise ArithmeticError("Historical scalar margins not established")
    print(json.dumps(dict(fixed_phase=str(phase), source_run_sha256=seed["source_run_sha256"],
        actual_R107_seed_core_curvature_upper=safe_decimal(K,True),
        short_regional_chord_bounds=regions,
        design_diameter_upper=str(target_D),required_reach=str(r),
        maximum_focal_curvature_at_design_D=safe_decimal(1/r,False),
        historical_R82_R90_sufficient_d="1/10000",historical_R82_R90_sufficient_s="1",
        historical_large_N_geometry=row(hist),
        historical_large_N_reach_over_D_lower=safe_decimal(min(hist[1],1/hist[2])/Q(2386,1000),False),
        short_prefix_or_perturbed_tail_certified=False,concrete_whole_time_N_certified=False),
        indent=2))


if __name__ == "__main__":
    main()
