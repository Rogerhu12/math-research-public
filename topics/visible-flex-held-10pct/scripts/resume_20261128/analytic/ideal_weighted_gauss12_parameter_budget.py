#!/usr/bin/env python3
"""Exact all-column R106 weighted-integral budgets from the paid R102 reports.

This consumes existing exact derivative bounds, not a field or a numerical
core. It retains the actual r4 window and all independent physical support
parameters, including a1=q. Only the unwindowed A7 is read from the same
support's existing r6 report row. No r6 material curvature/beta is adopted.

The reference calculation uses ideal Gauss12 on 24 exactly equal transition
panels, exact point values, exact affine nodes, and exact sums. It gives the
weighted increments and their Omega/beta/phase error propagation under those
conditions. It is not an actual binary-rule or finite-core certificate.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import json
from math import comb, isqrt
from pathlib import Path
import resource
import sys
import time


HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
SCHEMA = 'R106_all_physical_columns_ideal_weighted_Gauss12_budget_v1'
MATERIAL_SHA = '1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20'
R102_SOURCE_SHA = 'cfcff38a76df3bd6dc01c3ed0d2c39d195a06cfc7f608c647d3937644619ac2d'
IDEAL_REPORT_SHA = '864e5d833cf0fd6b22bd45993376e2cac5f8062494696ec8dfe76362cf296c85'
IDEAL_CORE_SHA = '375d1245ca02b7de3b2ba4fab021bb9561a664d0d40202e7e019d34399401a25'
PI_LOWER, PI_UPPER = Q(333, 106), Q(22, 7)
PEANO_UPPER = Q(137736, 10**15)
REPORTS = {
    '7db6e114eadcb833bbb892d1c4b00756033dbd189118ba8ca1d40ead7ddd99fb':
        dict(modes=24, homotopy=Q.from_float(.128),
             schema='true_material_core_explicit_finite_Fourier_tail_v1',
             role='historically_original_accepted_lambda0128_M24'),
    'fe12e619648ca5abdbdb1450bada7fe690707dd4e0ece981666f6f00ccd624cb':
        dict(modes=32, homotopy=Q.from_float(.256),
             schema='returned_metric_failing_complete_true_core_finite_Fourier_tail_v1',
             role='original_complete_lambda0256_M32_return_metric_failed_not_accepted'),
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def read(path):
    return json.loads(Path(path).read_text())


def exact(value):
    if isinstance(value, list) and len(value) == 2:
        return Q(int(value[0]), int(value[1]))
    return Q(value)


def literal(value):
    if type(value) not in (int, float):
        raise ValueError('The recorded literal scalar is not an actual numeric input')
    return Q.from_float(float(value))


def sqrt_up(value, bits=128):
    """A rational upper endpoint; no floating square root supplies a proof."""
    value = Q(value)
    if value < 0:
        raise ValueError('A nonnegative squared norm is required')
    numerator = value.numerator << (2*bits)
    floor = isqrt(numerator//value.denominator)
    if floor*floor*value.denominator < numerator:
        floor += 1
    answer = Q(floor, 1 << bits)
    if answer*answer < value:
        raise AssertionError('The outward rational square-root endpoint is invalid')
    return answer


def concise_upper(value, significant_digits=10):
    """Round a nonnegative rational upward to short decimal rational form."""
    value = Q(value)
    if value == 0:
        return dict(upper_exact='0', display=0.)
    if value < 0:
        raise ValueError('Upper summaries use nonnegative bounds')
    exponent = len(str(value.numerator))-len(str(value.denominator))
    if value < Q(10)**exponent:
        exponent -= 1
    while value >= Q(10)**(exponent+1):
        exponent += 1
    unit = Q(10)**(exponent-significant_digits+1)
    quotient = value/unit
    ceiling = -(-quotient.numerator//quotient.denominator)
    answer = ceiling*unit
    if answer < value:
        raise AssertionError('The concise upper endpoint rounded inward')
    return dict(upper_exact=str(answer), display=float(answer))


def norms(column_bounds, *, row_square_weight=Q(1), maximum_row_weight=Q(1)):
    """Bounds for a complete matrix whose row r is bounded by w_r*columns."""
    values = list(map(Q, column_bounds))
    squared = sum((v*v for v in values), Q(0))
    physical_squared = sum((v*v for v in values[1:]), Q(0))
    maximum = max(values)
    physical_maximum = max(values[1:])
    return dict(
        geometric_column_maximum_entry_upper_exact=str(maximum_row_weight*values[0]),
        first_q_physical_column_maximum_entry_upper_exact=str(maximum_row_weight*values[1]),
        highest_physical_column_maximum_entry_upper_exact=str(maximum_row_weight*values[-1]),
        all_columns_maximum_entry_upper_exact=str(maximum_row_weight*maximum),
        physical_columns_maximum_entry_upper_exact=str(maximum_row_weight*physical_maximum),
        attaining_column_indices=[j for j,v in enumerate(values) if v == maximum],
        attaining_physical_parameter_indices=[j for j,v in enumerate(values[1:], 1)
                                               if v == physical_maximum],
        full_matrix_Frobenius_squared_upper_exact=str(row_square_weight*squared),
        full_matrix_Frobenius_upper_exact=str(sqrt_up(row_square_weight*squared)),
        physical_parameter_matrix_Frobenius_squared_upper_exact=str(row_square_weight*physical_squared),
        physical_parameter_matrix_Frobenius_upper_exact=str(sqrt_up(row_square_weight*physical_squared)),
        maximum_column_Euclidean_upper_exact=str(sqrt_up(row_square_weight*maximum*maximum)),
        row_square_weight_exact=str(row_square_weight),
        maximum_row_weight_exact=str(maximum_row_weight))


def concise_norms(value):
    names = ('geometric_column_maximum_entry_upper_exact',
             'first_q_physical_column_maximum_entry_upper_exact',
             'highest_physical_column_maximum_entry_upper_exact',
             'all_columns_maximum_entry_upper_exact',
             'physical_columns_maximum_entry_upper_exact',
             'full_matrix_Frobenius_upper_exact',
             'physical_parameter_matrix_Frobenius_upper_exact',
             'maximum_column_Euclidean_upper_exact')
    result = {name.removesuffix('_exact'): concise_upper(value[name]) for name in names}
    result['attaining_column_indices'] = value['attaining_column_indices']
    result['attaining_physical_parameter_indices'] = value['attaining_physical_parameter_indices']
    return result


def existing_ideal_constant(path):
    if sha(path) != IDEAL_REPORT_SHA:
        raise ValueError('Use the already executed complete ideal Peano report')
    data = read(path)
    if (data['algorithm_core_sha256'] != IDEAL_CORE_SHA
            or hashlib.sha256(data['algorithm_core'].encode()).hexdigest() != IDEAL_CORE_SHA
            or exact(data['result']['exact_rational_upper']) >= PEANO_UPPER):
        raise ValueError('The paid ideal kernel does not imply this outward simple rational bound')
    return dict(actual_ideal_report=ref(path), paid_algorithm_core_sha256=IDEAL_CORE_SHA,
                chosen_absolute_kernel_upper_exact=str(PEANO_UPPER),
                original_ideal_kernel_or_roots_recomputed=False)


def input_report(path):
    actual_sha = sha(path)
    if actual_sha not in REPORTS:
        raise ValueError('This calculation consumes one of the two paid complete R102 inputs')
    allowed, data = REPORTS[actual_sha], read(path)
    if (data['schema'] != allowed['schema'] or data['source_modes'] != allowed['modes']
            or exact(data['source_lambda_exact']) != allowed['homotopy']
            or len(data['complete_support_coefficients_exact']) != allowed['modes']):
        raise ValueError('The actual R102 complete source identity differs')
    settings = data['source_settings']
    if (settings['curvature_blend'] != 1 or settings['quadrature_order'] != 12
            or settings['transition_cells'] != 24 or settings['integration_cells'] != 64
            or literal(settings['homotopy']) != allowed['homotopy']
            or tuple(literal(settings[key]) for key in ('halfwidth', 'transition', 'target_curvature'))
               != (Q.from_float(.675), Q.from_float(.3), Q(1,2))):
        raise ValueError('Retain the actual r4 source, scalar parameters and original panel count')
    r4 = [row for row in data['window_cases'] if row['r'] == 4]
    r6 = [row for row in data['window_cases'] if row['r'] == 6]
    if len(r4) != 1 or len(r6) != 1:
        raise ValueError('Require the actual r4 bounds and same-support base A7 in the paid r6 row')
    r4, r6 = r4[0], r6[0]
    first = list(map(exact, r4['base_material_curvature_derivative_bounds_exact']))
    base = list(map(exact, r6['base_material_curvature_derivative_bounds_exact']))[:8]
    window = list(map(exact, r4['unit_window_derivative_bounds_exact']))
    if (len(first) != 7 or len(base) != 8 or base[:7] != first or len(window) != 7
            or window[0] != 1 or window[5:] != [Q(15120), Q(302400)]
            or r4['source_window_unchanged'] is not True
            or r6['alternative_core_only'] is not True
            or r4['rho_lower_exact'] != r6['rho_lower_exact']
            or r4['A_exact'] != r6['A_exact']
            or r4['number_of_transition_endpoints'] != 12
            or any(v < 0 for v in [*base, *window])):
        raise ValueError('The unwindowed derivative extension or actual r4 window bounds differ')
    # This checks a premise of the geometry-column |k-kappa0| bound using
    # already paid scalar endpoints. It does not regenerate a rho/TV bound.
    circle = literal(settings['target_curvature'])
    if circle > 1/(1+exact(r4['A_exact'])) or base[0] < circle:
        raise ValueError('The recorded original core no longer proves k <= kappa0')
    return data, allowed, r4, base, window


def all_columns(path):
    data, allowed, r4, base, unit_window = input_report(path)
    settings = data['source_settings']
    M, panels = int(data['source_modes']), int(settings['transition_cells'])
    S, width, circle = (literal(settings[key]) for key in
                         ('halfwidth', 'transition', 'target_curvature'))
    lam = exact(data['source_lambda_exact'])
    Dlo, Dhi = PI_LOWER/3-S-width/2, PI_UPPER/3-S-width/2
    if not 0 < S < S+width < PI_LOWER/3 or Dlo <= 0:
        raise ValueError('The original true half-sector and beta denominator are not covered')
    C = [value/width**order for order,value in enumerate(unit_window)]
    h = width/panels
    per_column = []
    geometry_H = [base[0]-circle, *base[1:7]]

    def column(index, H, E=None, P=None):
        L = [sum((Q(comb(n,r))*C[r]*H[n-r] for r in range(n+1)), Q(0))
             for n in range(7)]
        bound = PEANO_UPPER*h**7*L[6]
        result = dict(column_index=index,
            role='geometric_k_minus_kappa0' if index == 0 else 'independent_physical_support_parameter',
            physical_parameter_name=None if index == 0 else ('q_equals_a1' if index == 1 else 'a%d'%index),
            material_normal_frequency=None if index == 0 else 3*index,
            H_derivative_bounds_through_six_exact=list(map(str,H)),
            weighted_derivative_bounds_through_six_exact=list(map(str,L)),
            ideal_one_reference_panel_error_upper_exact=str(bound),
            ideal_terminal_Omega_error_upper_exact=str(panels*bound),
            ideal_beta_error_upper_exact=str(panels*bound/Dlo),
            ideal_global_phase_error_upper_exact=str(2*lam*panels*bound))
        if E is not None:
            result['E_derivative_bounds_through_eight_exact'] = list(map(str,E))
            result['P_parameter_phase_derivative_bounds_through_seven_exact'] = list(map(str,P))
        return result, bound, L[6]

    row, error, derivative = column(0, geometry_H)
    per_column.append(row)
    errors, sixths = [error], [derivative]
    for j in range(1, M+1):
        m = 3*j
        E = [Q(1)]
        for n in range(8):
            E.append(m*sum((Q(comb(n,ell))*base[ell]*E[n-ell]
                            for ell in range(n+1)), Q(0)))
        P = [Q(m*m-1, m)*sum((Q(comb(n,ell))*base[ell]*E[n-ell]
                              for ell in range(n+1)), Q(0)) for n in range(8)]
        if any(P[n] != Q(m*m-1, m*m)*E[n+1] for n in range(8)):
            raise AssertionError('The full physical-column recurrence disagrees')
        row, error, derivative = column(j, P[1:8], E, P)
        per_column.append(row)
        errors.append(error)
        sixths.append(derivative)
    if len(per_column) != M+1 or [r['column_index'] for r in per_column] != list(range(M+1)):
        raise AssertionError('A geometric or physical column was omitted')
    omega = [panels*e for e in errors]
    beta = [e/Dlo for e in omega]
    phase = [2*lam*e for e in omega]
    curvature = [lam*e for e in beta]
    row_squares = sum(r*r for r in range(panels+1))
    if row_squares != 4900:
        raise AssertionError('The full original 25-row cumulative grid count changed')
    summaries = dict(
        weighted_sixth_derivative_all_columns=norms(sixths),
        single_reference_panel=norms(errors),
        complete_24_panel_increment_matrix=norms(errors, row_square_weight=Q(panels)),
        complete_25_row_Omega_grid=norms(errors, row_square_weight=Q(row_squares),
                                       maximum_row_weight=Q(panels)),
        terminal_and_uniform_query_Omega=norms(omega),
        beta_all_columns=norms(beta),
        global_phase_all_columns=norms(phase),
        curvature_from_beta_error_only=norms(curvature))
    return dict(source_R102_report=ref(path), source_role=allowed['role'],
        source_run=data['source_run'], source_run_sha256=data['source_run_sha256'],
        source_raw_sha256=data['raw_sha256'], source_physical_sha256=data['physical_sha256'],
        source_modes=M, complete_column_count=M+1,
        physical_parameter_count=M, geometric_column_count=1,
        source_lambda_exact=str(lam), actual_source_settings=settings,
        unchanged_complete_support_coefficients_exact=data['complete_support_coefficients_exact'],
        r4_base_bounds_source_indices=list(range(7)), same_support_r6_base_extra_index=7,
        unwindowed_A0_through_A7_exact=list(map(str,base)),
        actual_r4_unit_window_bounds_exact=list(map(str,unit_window)),
        actual_r4_scaled_window_bounds_exact=list(map(str,C)),
        r6_material_window_beta_TV_or_Fourier_bounds_consumed=False,
        source_window_changed=False, physical_parameter_scaling_applied=False,
        current_curvature_blend_one_implies_all_k_parameter_derivatives_zero=True,
        exact_equal_reference_transition_panels=panels,
        reference_z_endpoints_exact=[str(S+j*h) for j in range(panels+1)],
        reference_panel_length_exact=str(h), ideal_kernel_absolute_upper_exact=str(PEANO_UPPER),
        true_beta_denominator_lower_exact=str(Dlo), true_beta_denominator_upper_exact=str(Dhi),
        true_global_window_join_count=12,
        reference_panel_internal_window_join_count=0,
        all_reference_panel_endpoint_jumps_excluded_from_internal_measure_by_R106=True,
        inner_protected_region_ideal_weighted_quadrature_error_exact='0',
        protected_region_ideal_phase_quadrature_error_exact='0',
        all_columns=per_column, complete_matrix_and_propagation_bounds=summaries,
        concise_outward_scalar_summaries={key:concise_norms(value) for key,value in summaries.items()},
        exact_reference_arithmetic_assumptions=[
            'true material u and support-angle inverse, not computational psi',
            'actual literal S/b/k/lambda interpreted as exact real parameters',
            'ideal Gauss12 roots/weights and exact affine nodes on the stated equal grid',
            'all true support/parameter/window integrand values exact',
            'Omega(S) exact original inner closed form',
            'exact weighted sums, Omega cumulative sums and beta division using exact D',
            'phase built using exact original window primitive and exact original phase formula'],
        original_binary_panel_endpoints_or_rule_or_point_arithmetic_paid=False,
        actual_finite_core_or_supplied_jet_error_paid=False,
        outer_position_quadrature_error_paid=False,
        original_rule_or_R102_or_model_recomputed=False,
        current_field_or_BVP_acceptance_changed=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--r102-report', type=Path, action='append', required=True)
    parser.add_argument('--ideal-report', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    out = args.outdir.resolve()
    if out == REPO or REPO in out.parents or out.exists():
        raise ValueError('Use a fresh scratch output, never the source repository')
    material = SCRIPTS/'resume_transfer/material_flattened_support_core.py'
    r102_source = HERE/'true_material_core_finite_fourier_tail.py'
    if sha(material) != MATERIAL_SHA or sha(r102_source) != R102_SOURCE_SHA:
        raise ValueError('The exact original mathematics sources changed')
    if len(args.r102_report) != len(set(p.resolve() for p in args.r102_report)):
        raise ValueError('Each paid actual support input appears only once')
    start = time.monotonic()
    ideal = existing_ideal_constant(args.ideal_report)
    rows = [all_columns(p.resolve()) for p in args.r102_report]
    report = dict(schema=SCHEMA,
        computed_utc=datetime.now(timezone.utc).isoformat(),
        source_files=[ref(__file__),ref(material),ref(r102_source)],
        paid_ideal_kernel=ideal,
        pi_strict_rational_bounds=[str(PI_LOWER),str(PI_UPPER)],
        results=rows, all_bound_arithmetic='exact Fraction; square roots rounded upward by integer isqrt',
        scientific_vectors_and_parameter_coefficients_kept_in_scratch=True,
        original_accepted_validator_reexecuted=False,
        actual_Gauss_rule_regenerated=False, actual_core_or_field_evaluated=False,
        Jacobian_BVP_or_native_called=False, original_window_or_equations_changed=False,
        actual_finite_core_error_paid=False,
        seconds=time.monotonic()-start,
        maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    out.mkdir(parents=True,exist_ok=False)
    path=out/'report.json'
    with path.open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False)
        stream.write('\n')
    print(json.dumps(dict(report=ref(path), source=ref(__file__),
        seconds=report['seconds'], maximum_rss_KiB=report['maximum_rss_KiB'],
        results=[dict(source_modes=row['source_modes'],source_role=row['source_role'],
            summaries=row['concise_outward_scalar_summaries']) for row in rows],
        actual_finite_core_error_paid=False,Jacobian_BVP_or_native_called=False),
        allow_nan=False),flush=True)


if __name__ == '__main__':
    main()
