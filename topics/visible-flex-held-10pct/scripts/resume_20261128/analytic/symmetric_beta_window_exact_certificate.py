#!/usr/bin/env python3
"""Exact scalar certificates for optional smoother material windows.

This proves polynomial identities and finite rational bounds only.  It does
not load a physical field, assemble a Jacobian, execute a BVP, or replace the
current degree-nine material window.  The actual original source is checked
to avoid confusing its r=4 window with a septic polynomial.
"""
import argparse
import ast
from fractions import Fraction as Q
import hashlib
import json
from math import comb, factorial
from pathlib import Path
import resource
import time


ORIGINAL_SHA = '1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20'
ORIGINAL = Path(__file__).resolve().parents[2] / 'resume_transfer/material_flattened_support_core.py'
S = Q.from_float(.675)
B = Q.from_float(.3)
K = Q(1, 2)
KAPPA_MIN, KAPPA_MAX = Q(9, 17), Q(9)
T_LOWER = Q(111, 53)  # The already used strict bound 2*pi/3 > 111/53.


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def qstr(x):
    return str(Q(x))


def window_coefficients(r):
    c = (2*r+1)*comb(2*r, r)
    coefficients = [Q(0)]*(2*r+2)
    for j in range(r+1):
        coefficients[r+j+1] = Q(c*(-1)**j*comb(r, j), r+j+1)
    return coefficients, c


def derivative_at(coefficients, order, x):
    return sum((coefficients[j]*Q(factorial(j), factorial(j-order))*x**(j-order)
                for j in range(order, len(coefficients))), Q(0))


def integral(coefficients, x=Q(1)):
    return sum((value*x**(j+1)/(j+1) for j, value in enumerate(coefficients)), Q(0))


def bernstein_from_power(coefficients):
    n = len(coefficients)-1
    return [sum((coefficients[j]*Q(comb(k, j), comb(n, j))
                 for j in range(k+1)), Q(0)) for k in range(n+1)]


def split_bernstein(coefficients):
    row = list(coefficients)
    left, right = [row[0]], [row[-1]]
    for _ in range(len(row)-1):
        row = [(a+b)/2 for a, b in zip(row[:-1], row[1:])]
        left.append(row[0])
        right.append(row[-1])
    return left, list(reversed(right))


def positive_certificate(coefficients, left=Q(0), right=Q(1, 2), depth=0):
    if min(coefficients) >= 0:
        return [dict(left=qstr(left), right=qstr(right), depth=depth,
                     minimum_bernstein_coefficient=qstr(min(coefficients)))]
    if depth >= 24:
        raise ArithmeticError('The stated rational polynomial bound was not certified')
    a, b = split_bernstein(coefficients)
    middle = (left+right)/2
    return (positive_certificate(a, left, middle, depth+1) +
            positive_certificate(b, middle, right, depth+1))


def verify_original():
    if sha(ORIGINAL) != ORIGINAL_SHA:
        raise ValueError('The actual original material-core source differs')
    tree = ast.parse(ORIGINAL.read_text())
    matches = [node.value for node in tree.body if isinstance(node, ast.Assign)
               and any(isinstance(target, ast.Name) and target.id == '_STEP'
                       for target in node.targets)]
    if len(matches) != 1 or not isinstance(matches[0], ast.Call):
        raise ValueError('The original polynomial assignment is not unique')
    values = [Q(value) for value in ast.literal_eval(matches[0].args[0])]
    expected, _ = window_coefficients(4)
    if values != expected:
        raise ValueError('The original window is not the actual degree-nine r=4 polynomial')
    return dict(path=str(ORIGINAL), sha256=ORIGINAL_SHA,
                actual_degree=9, actual_r=4,
                literal_coefficients=[qstr(value) for value in values])


def certify_one(r):
    coefficients, c = window_coefficients(r)
    degree = 2*r+1
    reflected_sum = list(coefficients)
    for j, value in enumerate(coefficients):
        for i in range(j+1):
            reflected_sum[i] += value*comb(j, i)*(-1)**i
    reflected_sum[0] -= 1
    if any(reflected_sum):
        raise ArithmeticError('The exact reflection identity failed')
    if derivative_at(coefficients, 0, Q(0)) != 0 or derivative_at(coefficients, 0, Q(1)) != 1:
        raise ArithmeticError('The exact endpoint values failed')
    if integral(coefficients) != Q(1, 2) or derivative_at(coefficients, 0, Q(1, 2)) != Q(1, 2):
        raise ArithmeticError('The exact half-area or halfpoint identity failed')
    for order in range(1, r+1):
        if derivative_at(coefficients, order, Q(0)) or derivative_at(coefficients, order, Q(1)):
            raise ArithmeticError('A required endpoint derivative is nonzero')
    density = [Q(j)*coefficients[j] for j in range(1, len(coefficients))]
    expected = [Q(0)]*(2*r+1)
    for j in range(r+1):
        expected[r+j] = Q(c*(-1)**j*comb(r, j))
    if density != expected:
        raise ArithmeticError('The beta density derivative identity failed')
    bernstein = bernstein_from_power(coefficients)
    if bernstein != [Q(int(j >= r+1)) for j in range(degree+1)]:
        raise ArithmeticError('The positive Bernstein representation failed')
    primitive = [Q(0)]+[value/(j+1) for j, value in enumerate(coefficients)]
    primitive_bernstein = bernstein_from_power(primitive)
    if primitive_bernstein != [Q(max(0, j-r-1), degree+1) for j in range(degree+2)]:
        raise ArithmeticError('The positive primitive representation failed')
    d1 = Q(c, 4**r)
    d2_squared = Q((c*r)**2, 16**(r-1))*Q(2*r-2, 2*r-1)**(2*r-2)/Q(2*r-1)
    d2_upper = {4: 10, 6: 14, 8: 18}[r]
    if not d2_squared < d2_upper**2:
        raise ArithmeticError('The stated strict second-derivative upper bound failed')
    first_jump = c*factorial(r)
    if derivative_at(coefficients, r+1, Q(0)) != first_jump:
        raise ArithmeticError('The first nonmatching endpoint derivative differs')
    return dict(r=r, degree=degree,
        coefficients=[qstr(value) for value in coefficients],
        density_normalizer=c, reflection_identity_exact=True,
        monotone_and_between_zero_and_one_by_positive_density=True,
        integral_exact='1/2', halfpoint_exact='1/2',
        zero_endpoint_derivatives_through_order=r,
        window_bernstein_coefficients=[qstr(value) for value in bernstein],
        primitive_bernstein_coefficients=[qstr(value) for value in primitive_bernstein],
        exact_maximum_first_derivative=qstr(d1),
        exact_maximum_second_derivative_squared=qstr(d2_squared),
        maximum_second_derivative_strictly_less_than=d2_upper,
        first_nonmatching_endpoint_derivative_coefficient=first_jump,
        primitive_at_half=qstr(integral(coefficients, Q(1, 2))))


def certify_difference(r):
    old, old_c = window_coefficients(4)
    new, new_c = window_coefficients(r)
    half_power = [(old[j] if j < len(old) else Q(0))-new[j]
                  for j in range(len(new))]
    half_power = [value/2**j for j, value in enumerate(half_power)]
    sign = positive_certificate(bernstein_from_power(half_power))
    upper = {6: Q(1, 23), 8: Q(3, 40)}[r]
    positive_upper = [-value for value in half_power]
    positive_upper[0] += upper
    upper_certificate = positive_certificate(bernstein_from_power(positive_upper))
    if min(Q(leaf['minimum_bernstein_coefficient']) for leaf in upper_certificate) <= 0:
        raise ArithmeticError('The strict window-difference margin was not proved')
    l1 = 2*(integral(old, Q(1, 2))-integral(new, Q(1, 2)))
    j = 2*S+B
    d_lower = T_LOWER-j
    if d_lower <= 0:
        raise ArithmeticError('The unchanged compensation denominator is nonpositive')
    beta_upper = (T_LOWER-K*j)/d_lower
    gap_upper = KAPPA_MAX-K+beta_upper
    beta_difference = B*(KAPPA_MAX-KAPPA_MIN)*l1/d_lower
    beta_threshold = {6: Q(21, 200), 8: Q(7, 40)}[r]
    phase_difference = gap_upper*B*l1
    phase_threshold = {6: Q(1, 16), 8: Q(21, 200)}[r]
    curvature_difference = gap_upper*upper+beta_difference
    curvature_threshold = {6: Q(3, 5), 8: Q(21, 20)}[r]
    if not (beta_difference < beta_threshold and phase_difference < phase_threshold
            and curvature_difference < curvature_threshold):
        raise ArithmeticError('A stated strict continuation coefficient bound failed')
    return dict(r=r, same_literal_S=qstr(S), same_literal_b=qstr(B),
        unchanged_J=qstr(j), strict_lower_bound_on_D=qstr(d_lower),
        inherited_true_beta_upper_bound=qstr(beta_upper),
        W4_minus_Wr_nonnegative_on_left_half_certificate=sign,
        right_half_sign_follows_exact_reflection=True,
        transition_L1_difference_exact=qstr(l1),
        absolute_window_difference_strictly_less_than=qstr(upper),
        absolute_window_difference_certificate=upper_certificate,
        true_beta_difference_bound=qstr(beta_difference),
        true_beta_difference_strictly_less_than=qstr(beta_threshold),
        true_phase_difference_per_lambda_abs_delta_eta_bound=qstr(phase_difference),
        true_phase_difference_per_lambda_abs_delta_eta_strictly_less_than=qstr(phase_threshold),
        true_curvature_difference_per_lambda_abs_delta_eta_bound=qstr(curvature_difference),
        true_curvature_difference_per_lambda_abs_delta_eta_strictly_less_than=qstr(curvature_threshold),
        first_jump_coefficient_ratio_to_r4=qstr(Q(new_c*factorial(r), old_c*factorial(4))),
        bounds_assume_same_original_support_curve_k_S_b_lambda=True,
        bounds_apply_to_exact_integrals_not_unpaid_finite_quadrature=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    begin = time.monotonic()
    original = verify_original()
    rows = [certify_one(r) for r in (4, 6, 8)]
    differences = [certify_difference(r) for r in (6, 8)]
    output = dict(kind='exact_scalar_symmetric_beta_window_candidate',
        source_sha256=sha(__file__), original_window=original,
        windows=rows, difference_certificates=differences,
        source_field_loaded=False, Jacobian_or_BVP_executed=False,
        original_window_or_current_input_modified=False,
        new_design_or_fixed_metric_refinement_accepted=False,
        scope='Exact scalar and true-integral conditional statements only; no finite-M tail improvement is claimed.',
        elapsed_seconds=time.monotonic()-begin,
        maximum_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    args.outdir.mkdir(parents=True, exist_ok=False)
    path = args.outdir/'report.json'
    path.write_text(json.dumps(output, indent=2, allow_nan=False)+'\n')
    print(json.dumps(dict(report=str(path.resolve()), report_sha256=sha(path),
        source_sha256=output['source_sha256'], all_exact_checks_passed=True,
        elapsed_seconds=output['elapsed_seconds'], maximum_rss_kib=output['maximum_rss_kib'],
        original_window_or_current_input_modified=False, Jacobian_or_BVP_executed=False)))


if __name__ == '__main__':
    main()
