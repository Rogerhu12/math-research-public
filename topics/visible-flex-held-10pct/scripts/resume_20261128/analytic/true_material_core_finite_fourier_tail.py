#!/usr/bin/env python3
"""Explicit finite Fourier-tail constants for a true material support core.

The input is one complete actually accepted original R53 support record.
Only its finite binary support coefficients and literal scalar settings are
used after the original source gate. All bounds are exact rational numbers.
No core quadrature, prefix/Jacobian/BVP/native solve, or Fourier sampling is
performed. r=4 is the actual unchanged source window; r=6,8 are separately
labelled true-core alternatives with the same support coefficients, not new
accepted fields or refinements of the source field.
"""
import os
for _name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_name] = "1"

import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import comb, factorial, isfinite
from pathlib import Path
import resource
import sys
import time


HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
PI_LOWER, PI_UPPER = Q(333, 106), Q(22, 7)
MATERIAL_SHA = "1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20"
BETA_WINDOW_SHA = "e6311287b0ef82a6266e4be0fc827fed992bd11b1ccf7dbc10b92cecac4f8d08"


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def fq(value):
    if type(value) not in (int, float) or not isfinite(value):
        raise ValueError("An actual finite binary numerical input is required")
    return Q.from_float(float(value))


def rational(value):
    return str(Q(value))


def curvature_polynomials(order):
    """Positive majorants in v=1/rho and b_j=|rho_(phi^j)|.

    Exponent tuple is (power of v, powers of b_1,...,b_order).
    The positive derivation is b1*v^3*d/dv + v*sum b_(j+1)*d/db_j.
    It majorizes the exact signed material derivative of every monomial.
    """
    zero = (0,)*order
    polynomial = {(1,)+zero: 1}
    result = [polynomial]
    for derivative in range(order):
        next_polynomial = {}
        for powers, coefficient in polynomial.items():
            vpower = powers[0]
            if vpower:
                target = list(powers)
                target[0] += 2
                target[1] += 1
                key = tuple(target)
                next_polynomial[key] = next_polynomial.get(key, 0) + coefficient*vpower
            for j in range(1, order):
                if powers[j]:
                    target = list(powers)
                    target[0] += 1
                    target[j] -= 1
                    target[j+1] += 1
                    key = tuple(target)
                    next_polynomial[key] = next_polynomial.get(key, 0) + coefficient*powers[j]
            if powers[order]:
                raise AssertionError("A derivative beyond the requested order was consumed")
        polynomial = next_polynomial
        result.append(polynomial)
    return result


def evaluate_positive(polynomial, v, derivative_bounds):
    values = [v, *derivative_bounds]
    result = Q(0)
    for powers, coefficient in polynomial.items():
        term = Q(coefficient)
        for value, power in zip(values, powers):
            term *= value**power
        result += term
    return result


def window_derivative_bounds(r, through, subdivisions, window):
    """Exact Bernstein convex-hull bounds on every dyadic transition piece."""
    coefficients, _ = window.window_coefficients(r)
    degree = len(coefficients)-1
    bernstein = window.bernstein_from_power(coefficients)
    result = [Q(1)]
    for order in range(1, through+1):
        if degree == 0:
            result.append(Q(0))
            continue
        bernstein = [degree*(b-a) for a, b in zip(bernstein, bernstein[1:])]
        degree -= 1
        pieces = [bernstein]
        for _ in range(subdivisions):
            pieces = [part for piece in pieces for part in window.split_bernstein(piece)]
        result.append(max(abs(value) for piece in pieces for value in piece))
    return result


def tangent_derivative_bound(curvature_bounds, order):
    """Complete positive Bell recurrence for T'=i*kappa*T, |T|=1."""
    bell = [Q(1)]
    for n in range(order):
        bell.append(sum((Q(comb(n, j))*curvature_bounds[j]*bell[n-j]
                         for j in range(n+1)), Q(0)))
    return bell[-1]


def residue_tail(power, cutoff, residues):
    """Sum of (positive integer)^(-power) in the chosen classes mod 3."""
    if power <= 1 or cutoff < 1:
        raise ValueError("A summable positive-frequency tail is required")
    total = Q(0)
    for residue in residues:
        first = cutoff+1
        first += (residue-first) % 3
        total += Q(1, first**power) + Q(1, 3*(power-1)*first**(power-1))
    return total


def bound_one(coefficients, lam, S, width, circle, r, cutoffs, window, subdivisions):
    through = r+2
    weights = [(9*(j+1)**2-1)*abs(a) for j, a in enumerate(coefficients)]
    A = sum(weights, Q(0))
    rho_min = 1-A
    if not 0 <= A <= Q(8, 9):
        raise ValueError("This scalar calculation requires the complete R91/R94 sufficient box")
    normal_bounds = [sum((weights[j]*(3*(j+1))**order
                          for j in range(len(weights))), Q(0))
                     for order in range(1, through+1)]
    polynomials = curvature_polynomials(through)
    base = [evaluate_positive(poly, 1/rho_min, normal_bounds) for poly in polynomials]
    # Independent symbolic low-order identities catch the physical-angle vs
    # material-arclength chain rule; no sampled curve or current J is used.
    b1, b2, b3 = normal_bounds[:3]
    v = 1/rho_min
    if base[:4] != [v, b1*v**3, b2*v**4+3*b1*b1*v**5,
                   b3*v**5+10*b1*b2*v**6+15*b1**3*v**7]:
        raise AssertionError("The complete material chain rule changed")
    J = 2*S+width
    t_lower = 2*PI_LOWER/3
    if S+width >= t_lower/2 or t_lower <= J or circle > 1/(1+A):
        raise ValueError("The actual protected window or positive beta premise is not proved")
    beta_upper = min((t_lower-circle*J)/(t_lower-J),
                     (base[0]-circle)*J/(t_lower-J))
    gap = base[0]-circle+beta_upper
    unit_window = window_derivative_bounds(r, through, subdivisions, window)
    W = [value/width**order for order, value in enumerate(unit_window)]
    protected = [(1-lam)*base[0]+lam*circle] + [(1-lam)*v for v in base[1:]]
    complement = [base[0]+lam*beta_upper] + base[1:]
    transition = [complement[0]]
    for order in range(1, through+1):
        transition.append(base[order] + lam*(
            sum((Q(comb(order, j))*W[j]*base[order-j]
                 for j in range(1, order)), Q(0)) + W[order]*gap))
    lengths = dict(protected=6*S, transition=6*width,
                   complement_upper=2*PI_UPPER-6*(S+width))
    normalizer = (2*r+1)*comb(2*r, r)
    jump_one_upper = lam*normalizer*factorial(r)*gap/width**(r+1)
    jump_sum = 12*jump_one_upper
    kappa_regular = (lengths["protected"]*protected[through]
                     + lengths["transition"]*transition[through]
                     + lengths["complement_upper"]*complement[through])
    tv_kappa = kappa_regular+jump_sum
    gamma_regular = (
        lengths["protected"]*tangent_derivative_bound(protected, r+3)
        + lengths["transition"]*tangent_derivative_bound(transition, r+3)
        + lengths["complement_upper"]*tangent_derivative_bound(complement, r+3))
    tv_gamma = gamma_regular+jump_sum
    tails = []
    for cutoff in cutoffs:
        derivatives = []
        for order in range(3):
            # kappa frequencies are 3Z, with two signs. Complex Gamma has
            # frequencies 1 mod 3: absolute frequencies 1 or 2 mod 3 once each.
            kapp = tv_kappa*residue_tail(r+2-order, cutoff, (0,))/PI_LOWER
            gamm = tv_gamma*residue_tail(r+4-order, cutoff, (1, 2))/(2*PI_LOWER)
            derivatives.append(dict(material_derivative=order,
                kappa_uniform_absolute_tail_upper_exact=rational(kapp),
                Gamma_uniform_Euclidean_tail_upper_exact=rational(gamm),
                kappa_uniform_absolute_tail_upper_display=float(kapp),
                Gamma_uniform_Euclidean_tail_upper_display=float(gamm)))
        tails.append(dict(absolute_material_u_frequency_cutoff=cutoff, derivatives=derivatives))
    return dict(r=r, source_window_unchanged=(r == 4), alternative_core_only=(r != 4),
        A_exact=rational(A), rho_lower_exact=rational(rho_min),
        true_beta_upper_exact=rational(beta_upper), beta_recomputed_numerically=False,
        normal_angle_rho_derivative_bounds_exact=list(map(rational, normal_bounds)),
        base_material_curvature_derivative_bounds_exact=list(map(rational, base)),
        unit_window_derivative_bounds_exact=list(map(rational, unit_window)),
        window_Bernstein_dyadic_subdivision_depth=subdivisions,
        piece_lengths_exact={key:rational(value) for key,value in lengths.items()},
        protected_curvature_derivative_bounds_exact=list(map(rational, protected)),
        transition_curvature_derivative_bounds_exact=list(map(rational, transition)),
        complement_curvature_derivative_bounds_exact=list(map(rational, complement)),
        number_of_transition_endpoints=12,
        complete_kappa_order_r_plus_1_jump_sum_upper_exact=rational(jump_sum),
        same_jump_sum_bounds_Gamma_order_r_plus_3=True,
        TV_kappa_order_r_plus_1_upper_exact=rational(tv_kappa),
        TV_Gamma_order_r_plus_3_upper_exact=rational(tv_gamma),
        kappa_Fourier_power=r+2, Gamma_Fourier_power=r+4,
        finite_material_frequency_tails=tails)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--actual-run", type=Path, required=True)
    parser.add_argument("--outdir", type=Path, required=True)
    parser.add_argument("--cutoffs", nargs="+", type=int, default=[73, 145, 289, 577])
    parser.add_argument("--smooth-orders", nargs="+", type=int, default=[4, 6, 8])
    parser.add_argument("--window-bound-subdivisions", type=int, default=4)
    args = parser.parse_args()
    if (not args.cutoffs or any(value < 1 for value in args.cutoffs)
            or not args.smooth_orders or any(value not in (4, 6, 8) for value in args.smooth_orders)
            or not 0 <= args.window_bound_subdivisions <= 8):
        raise ValueError("Use finite positive cutoffs, r in {4,6,8}, and at most 8 dyadic subdivision levels")
    out = args.outdir.resolve()
    if out == REPO or REPO in out.parents:
        raise ValueError("Generated exact scalar evidence remains outside the source repository")
    started = time.monotonic()
    source_run = args.actual_run.resolve()
    material_path = SCRIPTS/"resume_transfer/material_flattened_support_core.py"
    window_path = HERE/"symmetric_beta_window_exact_certificate.py"
    api_path = SCRIPTS/"resume_20261126/material_design_secant_predictor.py"
    if sha(material_path) != MATERIAL_SHA or sha(window_path) != BETA_WINDOW_SHA:
        raise ValueError("The original material or exact-window definition changed")
    window = module("_held10_finite_tail_exact_windows", window_path)
    window.verify_original()
    api = module("_held10_finite_tail_actual_source", api_path)
    record, raw = api.accepted_original(source_run, REPO)
    del raw
    settings = record["core_settings"]
    core = record["raw_return"]["core_summary"]
    coefficients = [fq(value) for value in core["physical_parameters"]]
    S, width, circle = (fq(settings[key]) for key in ("halfwidth", "transition", "target_curvature"))
    lam = fq(settings["homotopy"])
    if (len(coefficients) != record["modes"] or core["base_mode"] != 3
            or core["core_kind"] != "material-curvature-flattening"
            or settings["curvature_blend"] != 1 or core["curvature_blend"] != 1
            or core["homotopy"] != settings["homotopy"]
            or (S, width, circle) != (fq(.675), fq(.3), Q(1, 2))
            or coefficients[0] != fq(core["support_amplitude"])
            or coefficients[1:] != list(map(fq, record["raw_return"]["actual_core_corrections"]))
            or any(core[key] != settings[key] for key in
                   ("halfwidth", "transition", "target_curvature", "quadrature_order", "integration_cells", "transition_cells"))):
        raise ValueError("The complete actual R87 support-core parameter identity differs")
    report = dict(schema="true_material_core_explicit_finite_Fourier_tail_v1",
        source_run=str(source_run), source_run_sha256=sha(source_run),
        actual_original_acceptance_revalidated=True,
        raw_sha256=record["raw_return"]["sha256"], physical_sha256=record["physical_sha256"],
        complete_support_coefficients_exact=list(map(rational, coefficients)),
        source_modes=record["modes"], source_angular=record["angular"],
        source_lambda_exact=rational(lam), source_settings=settings,
        pi_strict_rational_bounds=[rational(PI_LOWER), rational(PI_UPPER)],
        source_hashes={str(path.resolve()):sha(path) for path in
                       (Path(__file__), material_path, window_path, api_path)},
        window_cases=[bound_one(coefficients,lam,S,width,circle,r,args.cutoffs,window,
                               args.window_bound_subdivisions) for r in args.smooth_orders],
        all_arithmetic_for_reported_upper_bounds="exact Fraction; display floats are not certificate endpoints",
        actual_curve_sampled=False, finite_GL_error_paid=False,
        computational_angular_chart_error_paid=False, prefix_or_tail_field_error_paid=False,
        actual_Galerkin_or_collocation_error_paid=False,
        current_window_or_BVP_input_changed=False, Jacobian_BVP_or_native_called=False,
        source_field_accepted_again=False, new_complete_surface_claimed=False,
        seconds=time.monotonic()-started,
        maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    out.mkdir(parents=True,exist_ok=False)
    path = out/"report.json"
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps(dict(report=str(path),report_sha256=sha(path),source_sha256=sha(__file__),
        source_run_sha256=sha(source_run),source_modes=report["source_modes"],
        source_lambda_exact=report["source_lambda_exact"],
        scalar_summary=[dict(r=row["r"],
            first_cutoff=row["finite_material_frequency_tails"][0]["absolute_material_u_frequency_cutoff"],
            Gamma_C2_tail_upper_display=row["finite_material_frequency_tails"][0]["derivatives"][2]["Gamma_uniform_Euclidean_tail_upper_display"],
            kappa_C2_tail_upper_display=row["finite_material_frequency_tails"][0]["derivatives"][2]["kappa_uniform_absolute_tail_upper_display"])
            for row in report["window_cases"]],
        seconds=report["seconds"],maximum_rss_KiB=report["maximum_rss_KiB"],
        current_window_or_BVP_input_changed=False,Jacobian_BVP_or_native_called=False)))


if __name__ == "__main__":
    main()
