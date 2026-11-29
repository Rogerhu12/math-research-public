#!/usr/bin/env python3
"""New true endpoints and local R95 inverse-average panel remainders.

Consume the genuine full M40 capture and the already paid binary GL12 rule.
Compute only the 25 true reference endpoints and 24 closed transition ranges;
do not recompute the separately paid 288 rule-point rows. All 40 physical
columns are retained. Exact interval derivatives are taken on the single
transition polynomial branch. W' is only C3 when globally extended: no global
sixth derivative measure of v*W' is assumed across a window junction.

The resulting new endpoint/derivative data are external reproducible scratch.
This entry does not read an original numeric core, integral table, or field.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import comb, factorial
import os
from pathlib import Path
import resource
import time


HERE = Path(__file__).resolve().parent
POINT_SOURCE = HERE/'actual_material_weighted_rational_points.py'
POINT_SOURCE_SHA = 'f7b584834f521196937117cd8bc1eb4c911cd07d21b45c3bc3ea125cea6beac8'
CAPTURE_SHA = 'fcb02c86cfdf385047b7276ddde2f2543e20e1e267a8e7d364d0fbc1799e5768'
RULE_BINDING_SHA = '047b79a934de7c638afc470f31f343fc8d2c8729215105a478917a8bae909a15'
EXECUTION_ROOT = Path('/workspace/library-files/held10-execution-7c4e33ee17de-20261129')
EXECUTION_OWNER_SHA = 'af689fae7fcdf6a6f7cf21f17610c767689c968445389cf6ba45dafd5e911fbe'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def module(name, path, expected):
    if sha(path) != expected:
        raise ValueError('A frozen exact primitive or genuine source changed: '+str(path))
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def encode(value):
    return [str(value[0]), str(value[1])]


def absmax(value):
    if value[0] > value[1]:
        raise ArithmeticError('An interval is empty')
    return max(abs(value[0]), abs(value[1]))


def ipow(K, value, exponent):
    if exponent == 0:
        return K.point(1)
    candidates = (value[0]**exponent, value[1]**exponent)
    lo = Q(0) if exponent % 2 == 0 and value[0] <= 0 <= value[1] else min(candidates)
    return K.outward(lo, max(candidates))


def signed_curvature_polynomials(order):
    """Exact D_u polynomials in v=1/rho and rho_phi,...,rho_phi^order.

    D_u = -rho_1*v^3*d/dv + v*sum rho_(j+1)*d/d(rho_j).
    This is the signed local identity; no old R102 bound is recalculated or
    assigned to this different actual M40 coefficient input.
    """
    polynomial = {(1,)+(0,)*order: 1}
    result = [polynomial]
    for _ in range(order):
        following = {}
        for powers, coefficient in polynomial.items():
            if powers[0]:
                target = list(powers); target[0] += 2; target[1] += 1
                key = tuple(target)
                following[key] = following.get(key, 0)-coefficient*powers[0]
            for j in range(1, order):
                if powers[j]:
                    target = list(powers); target[0] += 1; target[j] -= 1; target[j+1] += 1
                    key = tuple(target)
                    following[key] = following.get(key, 0)+coefficient*powers[j]
            if powers[order]:
                raise AssertionError('A normal derivative beyond the declared complete order was used')
        polynomial = {key: value for key, value in following.items() if value}
        result.append(polynomial)
    return result


def evaluate_polynomial(K, polynomial, variables):
    value = K.point(0)
    for powers, coefficient in polynomial.items():
        term = K.point(coefficient)
        for variable, power in zip(variables, powers):
            if power:
                term = K.mul(term, ipow(K, variable, power))
        value = K.add(value, term)
    return value


def derivative_coefficients(coefficients, order):
    result = list(coefficients)
    for _ in range(order):
        result = [j*result[j] for j in range(1, len(result))]
        if not result:
            return [Q(0)]
    return result


def bernstein_range(coefficients, left, right):
    """Exact power -> affine power -> Bernstein convex-hull range."""
    coefficients = list(map(Q, coefficients))
    degree = len(coefficients)-1
    width = right-left
    power = [sum((coefficients[j]*comb(j, r)*left**(j-r)*width**r
                  for j in range(r, degree+1)), Q(0)) for r in range(degree+1)]
    bernstein = [sum((power[r]*Q(comb(i, r), comb(degree, r))
                      for r in range(i+1)), Q(0)) for i in range(degree+1)]
    return min(bernstein), max(bernstein)


def shifted_trig(K, sine, cosine, quarter_turns):
    return (sine, cosine, K.neg(sine), K.neg(cosine))[quarter_turns % 4]


def base_range(oracle, normal_offsets, polynomials):
    K = oracle.K
    harmonics = oracle.sincos_harmonics(normal_offsets)
    actual = [(K.scale(si, parity), K.scale(co, parity))
              for parity, (si, co) in zip(oracle.parity, harmonics)]
    rho = []
    for r in range(7):
        value = K.point(1 if r == 0 else 0)
        for m, b, (sine, cosine) in zip(oracle.m, oracle.b, actual):
            # d^r cos(m phi) = m^r sin(m phi+(r+1)*pi/2).
            value = K.add(value, K.scale(shifted_trig(K, sine, cosine, r+1), b*m**r))
        rho.append(value)
    rho[0] = max(rho[0][0], oracle.rho_lower), min(rho[0][1], oracle.rho_upper)
    if rho[0][0] <= 0 or rho[0][0] > rho[0][1]:
        raise ArithmeticError('The true positive radius bound was lost')
    variables = [K.divide(K.point(1), rho[0]), *rho[1:]]
    curvature = [evaluate_polynomial(K, p, variables) for p in polynomials]
    return actual, rho, curvature


def bell_intervals(K, curvature, order):
    """Partial Bell polynomials of phi'=kappa, with complete signed intervals."""
    table = [[K.point(0) for _ in range(order+1)] for _ in range(order+1)]
    table[0][0] = K.point(1)
    for n in range(1, order+1):
        for k in range(1, n+1):
            total = K.point(0)
            for j in range(1, n-k+2):
                total = K.add(total, K.scale(K.mul(curvature[j-1], table[n-j][k-1]), comb(n-1, j-1)))
            table[n][k] = total
    return table


def full_phase_derivatives(oracle, normal_offsets, actual, curvature):
    """v, v_u,...,v_u^6 and all (v_a)_u^0,...,(v_a)_u^6."""
    K = oracle.K
    bell = bell_intervals(K, curvature, 6)
    all_columns = [[normal_offsets, *curvature[:6]]]
    for m, d, (sine, cosine) in zip(oracle.m, oracle.d, actual):
        E = [K.scale(sine, Q(d, m))]
        for r in range(1, 7):
            total = K.point(0)
            for j in range(1, r+1):
                term = K.mul(bell[r][j], shifted_trig(K, sine, cosine, j))
                total = K.add(total, K.scale(term, m**j))
            E.append(K.scale(total, Q(d, m)))
        # Fixed material u: v_a=-kappa*E. All columns including q=a1.
        derivatives = []
        for r in range(7):
            total = K.point(0)
            for j in range(r+1):
                total = K.add(total, K.scale(K.mul(curvature[j], E[r-j]), comb(r, j)))
            derivatives.append(K.neg(total))
        all_columns.append(derivatives)
    return all_columns


def endpoint_row(oracle, offset, index, polynomials):
    K = oracle.K
    normal, certificate = oracle.inverse_offset(offset)
    actual, rho, curvature = base_range(oracle, normal, polynomials)
    phases = full_phase_derivatives(oracle, normal, actual, curvature)
    row = dict(endpoint_index=index, material_offset_exact=str(offset),
        inverse_residual_certificate=certificate,
        normal_offset_interval_exact=encode(normal),
        all_geometry_then_physical_v_derivatives_0_through_6=list(
            map(lambda col: list(map(encode, col)), phases)),
        rho_normal_derivatives_0_through_6=list(map(encode, rho)),
        kappa_material_derivatives_0_through_6=list(map(encode, curvature)))
    return row, normal


def panel_row(oracle, left_normal, right_normal, index, S, width, step, polynomials,
              moments, kernel):
    K = oracle.K
    normal = left_normal[0], right_normal[1]
    if normal[0] >= normal[1]:
        raise ArithmeticError('The exact increasing inverse panel was not ordered')
    actual, rho, curvature = base_range(oracle, normal, polynomials)
    phases = full_phase_derivatives(oracle, normal, actual, curvature)
    left, right = Q(index, 24), Q(index+1, 24)
    # W' has only a C3 global extension. Every current panel stays inside this
    # one closed polynomial transition branch; all endpoint derivatives are
    # one-sided from inside the branch. No across-junction distribution claim.
    window = [K.scale(bernstein_range(derivative_coefficients(step, r+1), left, right),
                      1/width**(r+1)) for r in range(7)]
    products, errors = [], []
    h = width/24
    for phase in phases:
        row = []
        for r in range(7):
            total = K.point(0)
            for j in range(r+1):
                total = K.add(total, K.scale(K.mul(phase[j], window[r-j]), comb(r, j)))
            row.append(total)
        products.append(row)
        low = sum((abs(moments[r])*h**(r+1)*absmax(row[r])/factorial(r)
                   for r in range(6)), Q(0))
        high = kernel*h**7*absmax(row[6])
        errors.append(dict(binary_moment_defect_upper_exact=str(low),
                           classical_sixth_Peano_upper_exact=str(high),
                           complete_panel_error_upper_exact=str(low+high)))
    return dict(panel_index=index,
        exact_reference_interval=[str(S+width*left), str(S+width*right)],
        exact_transition_unit_interval=[str(left), str(right)],
        complete_normal_angle_offset_range=encode(normal),
        rho_normal_derivative_intervals=list(map(encode, rho)),
        kappa_material_derivative_intervals=list(map(encode, curvature)),
        Wprime_material_derivative_intervals_0_through_6=list(map(encode, window)),
        all_inverse_average_integrand_derivative_intervals_0_through_6=[
            list(map(encode, col)) for col in products],
        all_geometry_then_physical_rule_error_bounds=errors,
        single_transition_polynomial_branch=True,
        one_sided_endpoint_derivatives=True,
        global_D6_finite_measure_for_C3_extension_claimed=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--capture', type=Path, required=True)
    parser.add_argument('--binding-report', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    if sha(args.capture) != CAPTURE_SHA or sha(args.binding_report) != RULE_BINDING_SHA:
        raise ValueError('Use the exact named actual M40 capture and already paid rule binding')
    P = module('_paid_true_M40_point_source', POINT_SOURCE, POINT_SOURCE_SHA)
    H = P.load('_actual_M40_reference_inputs', HERE/'actual_binary_gauss12_rule.py', P.CAPTURE_HELPER_SHA)
    capture, nodes, weights, coefficients = H.read_capture(args.capture)
    binding = json.loads(args.binding_report.read_text())
    if (binding['actual_capture']['sha256'] != CAPTURE_SHA
            or binding['actual_twelve_nodes_and_weights_match'] is not True):
        raise ValueError('The literal actual complete binary rule is not bound')
    paid = binding['paid_rule_certificate']
    moments = [H.fraction(x) for x in paid['exact_signed_moment_defects']]
    kernel = H.fraction(paid['actual_binary_absolute_kernel_upper'])
    if len(moments) != 6 or kernel <= 0:
        raise ValueError('Use all six actual moment defects and the paid absolute kernel bound')
    settings = {key: H.decode_scalar(value) for key, value in capture['literal_setting_binary64'].items()}
    S, width, circle = (settings[key] for key in ('halfwidth', 'transition', 'k'))
    if (len(coefficients) != 40 or capture['transition_cells'] != 24
            or settings['curvature_blend'] != 1 or circle != Q(1, 2)):
        raise ValueError('This complete physical-column calculation covers the named original M40/r4 case')
    K = P.load('_rational_panel_primitives', P.RATIONAL_SOURCE, P.RATIONAL_SHA)
    oracle = P.CompleteSupportPointOracle(coefficients, K)
    if not 0 < S < S+width < oracle.halfperiod[0]:
        raise ValueError('The complete reference transition must fit in the true half-sector')
    out = args.outdir.resolve()
    owner = EXECUTION_ROOT/'execution-root-owner.json'
    if EXECUTION_ROOT not in out.parents or sha(owner) != EXECUTION_OWNER_SHA:
        raise ValueError('Write new reproducible data in this ordinary-ext4 execution root, not /tmp')
    out.mkdir(parents=True, exist_ok=False)
    polys = signed_curvature_polynomials(6)
    endpoint_path, panel_path = out/'new-true-endpoints.jsonl', out/'local-inverse-average-panels.jsonl'
    endpoints = []
    maximum_inverse_iterations = 0
    with endpoint_path.open('x') as stream:
        for i in range(25):
            row, normal = endpoint_row(oracle, S+width*Q(i, 24), i, polys)
            endpoints.append(normal)
            maximum_inverse_iterations = max(maximum_inverse_iterations,
                row['inverse_residual_certificate']['iterations'])
            stream.write(json.dumps(row, allow_nan=False)+'\n'); stream.flush(); os.fsync(stream.fileno())
    print(json.dumps(dict(event='new_complete_true_reference_endpoints_returned', endpoints=25,
                         maximum_inverse_iterations=maximum_inverse_iterations,
                         seconds=time.monotonic()-started)), flush=True)
    total = [Q(0)]*41
    maximum = [Q(0)]*41
    with panel_path.open('x') as stream:
        for i in range(24):
            row = panel_row(oracle, endpoints[i], endpoints[i+1], i, S, width, P.STEP,
                            polys, moments, kernel)
            for j, error in enumerate(row['all_geometry_then_physical_rule_error_bounds']):
                value = Q(error['complete_panel_error_upper_exact'])
                total[j] += value; maximum[j] = max(maximum[j], value)
            stream.write(json.dumps(row, allow_nan=False)+'\n'); stream.flush(); os.fsync(stream.fileno())
            if i % 4 == 3:
                print(json.dumps(dict(event='new_closed_polynomial_panel_remainders_returned',
                    panels=i+1, full_columns=41, seconds=time.monotonic()-started)), flush=True)
    report = dict(schema='actual_M40_new_endpoints_and_local_inverse_average_rule_remainders_v1',
        computed_utc=datetime.now(timezone.utc).isoformat(), source=ref(__file__),
        reused_exact_point_source=ref(POINT_SOURCE), actual_capture=ref(args.capture),
        actual_rule_binding=ref(args.binding_report), execution_root_owner=ref(owner),
        actual_complete_physical_coefficient_C_bytes_sha256=
            capture['complete_physical_coefficients']['literal_C_bytes_sha256'],
        reference_endpoints=25, reference_panels=24, full_physical_parameter_columns=40,
        geometry_and_physical_columns=41,
        new_endpoint_intervals=ref(endpoint_path), new_local_panel_intervals=ref(panel_path),
        maximum_inverse_iterations=maximum_inverse_iterations,
        all_column_total_rule_remainders_exact=list(map(str, total)),
        all_column_maximum_single_panel_rule_remainders_exact=list(map(str, maximum)),
        outward_scalar_summary=dict(geometry=P.upper_decimal(total[0]),
            first_physical_q=P.upper_decimal(total[1]), highest_physical_column=P.upper_decimal(total[-1]),
            maximum_physical_column=P.upper_decimal(max(total[1:])),
            all_column_Frobenius=P.upper_decimal(P.sqrt_upper(sum((v*v for v in total), Q(0))))),
        exact_inverse_average_identity='Omega(z)=k*(S+integral_S^z chi)-v(z)*chi(z)-integral_S^z v*Wprime; all physical columns differentiate at fixed material z',
        global_extension_of_inverse_average_integrand_only_C3=True,
        sixth_order_used_only_inside_each_closed_transition_polynomial_panel=True,
        crossed_window_junctions=0,
        old_288_rule_point_rows_recomputed=False,
        old_R102_or_ideal_or_binary_rule_certificate_recomputed=False,
        original_numeric_core_or_field_or_Jacobian_calls=0,
        quadrature_point_sum_or_actual_integral_tables_consumed=False,
        actual_finite_core_error_or_surrounding_BVP_acceptance_paid=False,
        seconds=time.monotonic()-started, maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    destination = out/'report.json'
    H.write_atomic(destination, report)
    print(json.dumps(dict(status='new_true_endpoints_and_local_reference_remainders_returned',
        report=ref(destination), scalar_summary=report['outward_scalar_summary'],
        seconds=report['seconds'], maximum_rss_KiB=report['maximum_rss_KiB']), allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
