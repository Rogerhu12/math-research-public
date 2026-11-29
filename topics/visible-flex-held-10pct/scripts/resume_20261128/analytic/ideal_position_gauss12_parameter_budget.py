#!/usr/bin/env python3
"""Pay the ideal nested position Gauss12 error for every physical column.

The only inputs are the two already executed R102 reports and the already
executed all-column weighted-integral report.  No core, original field,
quadrature-rule generator, R102 recurrence, kernel, Jacobian or BVP is run.
The source window remains r4.  The reference uses exact real period 2*pi/3,
64 equal outer panels with the original exact window joins inserted, ideal
Gauss12, exact integrand values, and exact sums.  The inner weighted values
use the already paid ideal 24-panel approximation.  Original binary rule,
coordinates, point evaluation, arithmetic and centre normalization are not
certified by this calculation.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import json
from math import comb
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ideal_weighted_gauss12_parameter_budget as paid

SCHEMA = 'R106_all_physical_columns_ideal_nested_position_Gauss12_budget_v1'
WEIGHTED_SOURCE_SHA = '5922ab1ecad6e250b4b84c5aae1ce90fe4f934aed1cf974e6f49f5a2dbbf19f5'
WEIGHTED_REPORT_SHA = '39d222d785a0aff82e0e4d1a2bef60ddd7766db6b22d2b0b1689096f90a6ee13'
PI_LOWER, PI_UPPER = Q(333, 106), Q(22, 7)
PEANO = Q(137736, 10**15)
PIECES = ('protected', 'transition', 'complement')


def checked_sources():
    paths = {
        Path(paid.__file__): WEIGHTED_SOURCE_SHA,
        HERE/'true_material_core_finite_fourier_tail.py': paid.R102_SOURCE_SHA,
        HERE.parents[1]/'resume_transfer/material_flattened_support_core.py': paid.MATERIAL_SHA,
    }
    for path, expected in paths.items():
        if paid.sha(path) != expected:
            raise ValueError('A bound original source changed: '+str(path))
    return [paid.ref(path) for path in paths]


def tangent_bounds(curvature):
    """The new order-six Bell/Leibniz calculation; no core is evaluated."""
    if len(curvature) < 6 or any(value < 0 for value in curvature):
        raise ValueError('Six nonnegative paid material curvature bounds are required')
    answer = [Q(1)]
    for order in range(6):
        answer.append(sum((Q(comb(order, ell))*curvature[ell]*answer[order-ell]
                           for ell in range(order+1)), Q(0)))
    return answer


def exact_list(value):
    return list(map(paid.exact, value))


def original_input(path, weighted):
    digest = paid.sha(path)
    if digest not in paid.REPORTS:
        raise ValueError('Use one of the two actual complete R102 inputs')
    source = paid.read(path)
    rows = [row for row in weighted['results']
            if row['source_R102_report']['sha256'] == digest]
    if len(rows) != 1:
        raise ValueError('The paid weighted result does not uniquely identify this complete input')
    result = rows[0]
    original = paid.REPORTS[digest]
    if (source['schema'] != original['schema']
            or source['source_modes'] != original['modes']
            or paid.exact(source['source_lambda_exact']) != original['homotopy']
            or result['source_modes'] != source['source_modes']
            or result['source_lambda_exact'] != source['source_lambda_exact']
            or result['source_run_sha256'] != source['source_run_sha256']
            or result['source_raw_sha256'] != source['raw_sha256']
            or result['source_physical_sha256'] != source['physical_sha256']
            or result['actual_source_settings'] != source['source_settings']
            or result['unchanged_complete_support_coefficients_exact']
                != source['complete_support_coefficients_exact']
            or result['ideal_kernel_absolute_upper_exact'] != str(PEANO)
            or result['exact_equal_reference_transition_panels'] != 24
            or result['source_window_changed'] is not False
            or result['physical_parameter_scaling_applied'] is not False):
        raise ValueError('The actual complete weighted/R102 source contracts differ')
    settings = source['source_settings']
    if (settings['curvature_blend'] != 1 or settings['quadrature_order'] != 12
            or settings['integration_cells'] != 64 or settings['transition_cells'] != 24
            or tuple(paid.literal(settings[key]) for key in
                     ('halfwidth', 'transition', 'target_curvature'))
                != (Q.from_float(.675), Q.from_float(.3), Q(1, 2))):
        raise ValueError('Keep the exact original r4 and panel/target definitions')
    matches = [row for row in source['window_cases'] if row['r'] == 4]
    if len(matches) != 1:
        raise ValueError('Exactly the actual r4 material row is required')
    r4 = matches[0]
    if (r4['source_window_unchanged'] is not True
            or r4['number_of_transition_endpoints'] != 12
            or exact_list(r4['base_material_curvature_derivative_bounds_exact'])
                != exact_list(result['unwindowed_A0_through_A7_exact'])[:7]
            or r4['unit_window_derivative_bounds_exact']
                != result['actual_r4_unit_window_bounds_exact']
            or result['true_global_window_join_count'] != 12):
        raise ValueError('The actual r4 piece/derivative source does not agree')
    columns = result['all_columns']
    if (len(columns) != source['source_modes']+1
            or [row['column_index'] for row in columns]
                != list(range(source['source_modes']+1))):
        raise ValueError('Every geometric and physical support column is required')
    return source, result, r4


def calculate(path, weighted):
    source, inner, r4 = original_input(path, weighted)
    M = source['source_modes']
    settings = source['source_settings']
    lam = paid.exact(source['source_lambda_exact'])
    S, width = (paid.literal(settings[key]) for key in ('halfwidth', 'transition'))
    Tlo, Thi = 2*PI_LOWER/3, 2*PI_UPPER/3
    Dlo = PI_LOWER/3-S-width/2
    if not (0 < S < S+width < Tlo/2 and 0 < lam <= 1 and Dlo > 0):
        raise ValueError('The original complete material sector is not covered')
    if paid.exact(inner['true_beta_denominator_lower_exact']) != Dlo:
        raise ValueError('The inner and outer beta denominator contracts differ')
    lengths = dict(protected=2*S, transition=2*width,
                   complement=Thi-2*(S+width))
    for name, key in (('protected', 'protected'), ('transition', 'transition'),
                      ('complement', 'complement_upper')):
        if 3*lengths[name] != paid.exact(r4['piece_lengths_exact'][key]):
            raise ValueError('All three original material sectors must have the same complete pieces')
    K = {name: exact_list(r4[name+'_curvature_derivative_bounds_exact'])
         for name in PIECES}
    if any(len(values) != 7 or any(value < 0 for value in values) for values in K.values()):
        raise ValueError('Retain all paid material curvature derivative entries')
    B = {name: tangent_bounds(K[name]) for name in PIECES}
    C = exact_list(inner['actual_r4_scaled_window_bounds_exact'])
    if len(C) != 7 or any(value < 0 for value in C):
        raise ValueError('The original complete r4 window derivative bounds are required')
    maximum_panel = Thi/64
    piece_prefactor = PEANO*maximum_panel**6
    nonprotected_length = lengths['transition']+lengths['complement']
    e_phase = [paid.exact(row['ideal_global_phase_error_upper_exact'])
               for row in inner['all_columns']]
    e_kappa = [lam*paid.exact(row['ideal_beta_error_upper_exact'])
               for row in inner['all_columns']]
    if any(value < 0 for value in e_phase+e_kappa):
        raise ValueError('The paid inner error entries must be nonnegative')
    kappa_max = max(values[0] for values in K.values())
    per_column = []
    pure_outer, propagated_inner, integral, position = [], [], [], []
    tangent, second = [], []
    density_by_piece = {name: [] for name in PIECES}

    for j, old in enumerate(inner['all_columns']):
        if j == 0:
            sixth = {name: B[name][6] for name in PIECES}
            node_error = e_phase[0]
            derivative_one = e_phase[0]
            derivative_two = e_kappa[0]+kappa_max*e_phase[0]
            physical = None
        else:
            P = exact_list(old['P_parameter_phase_derivative_bounds_through_seven_exact'])
            if (len(P) != 8 or any(value < 0 for value in P)
                    or old['material_normal_frequency'] != 3*j
                    or old['physical_parameter_name'] != ('q_equals_a1' if j == 1 else 'a%d'%j)):
                raise ValueError('A complete independent physical support column is missing')
            beta_p = P[0]/Dlo
            Qbound = {
                'protected': [(1-lam)*value for value in P[:7]],
                'transition': [(1+lam)*P[0]],
                'complement': [(1+lam)*P[0], P[1]+lam*beta_p, *P[2:7]],
            }
            for derivative in range(1, 7):
                order = derivative-1
                Qbound['transition'].append(P[derivative]+lam*(
                    sum((Q(comb(order, ell))*C[ell]*P[derivative-ell]
                         for ell in range(1, order+1)), Q(0))
                    + beta_p*C[order]))
            if any(len(row) != 7 or any(value < 0 for value in row)
                   for row in Qbound.values()):
                raise AssertionError('A full material-parameter derivative column was truncated')
            sixth = {name: sum((Q(comb(6, ell))*B[name][ell]*Qbound[name][6-ell]
                                for ell in range(7)), Q(0)) for name in PIECES}
            Qmax = max(values[0] for values in Qbound.values())
            kpmax = max(values[1] for values in Qbound.values())
            node_error = e_phase[j]+Qmax*e_phase[0]
            derivative_one = node_error
            derivative_two = (e_kappa[j]+e_kappa[0]*(Qmax+e_phase[j])
                              +kappa_max*e_phase[j]
                              +(kpmax+kappa_max*Qmax)*e_phase[0])
            physical = dict(physical_parameter_name=old['physical_parameter_name'],
                normal_angle_support_frequency=3*j,
                true_beta_parameter_absolute_upper_exact=str(beta_p),
                true_Q_material_derivative_bounds_through_six_by_piece_exact={
                    name:list(map(str, values)) for name,values in Qbound.items()},
                full_q_and_all_high_physical_columns_retained=True,
                gauge_log_or_solver_pscale_chain_rule_applied=False)
        weighted_sixth = sum((lengths[name]*sixth[name] for name in PIECES), Q(0))
        outer_error = piece_prefactor*weighted_sixth
        inner_error = nonprotected_length*node_error
        full_integral_error = outer_error+inner_error
        # sqrt(3)>5/3, and Re is a contraction.  This compares centres
        # normalized with the same exact period/exponential, not binary expm1.
        full_position_error = Q(8,5)*full_integral_error
        pure_outer.append(outer_error)
        propagated_inner.append(inner_error)
        integral.append(full_integral_error)
        position.append(full_position_error)
        tangent.append(derivative_one)
        second.append(derivative_two)
        for name in PIECES:
            density_by_piece[name].append(sixth[name])
        per_column.append(dict(column_index=j,
            role='geometric_position_column' if j == 0 else 'independent_physical_support_parameter',
            physical_column=physical,
            true_position_integrand_sixth_by_piece_upper_exact={
                name:str(sixth[name]) for name in PIECES},
            per_sector_integrated_sixth_density_upper_exact=str(weighted_sixth),
            ideal_outer_true_integrand_error_upper_exact=str(outer_error),
            ideal_inner_phase_node_error_upper_exact=str(node_error),
            ideal_inner_phase_error_after_outer_sum_upper_exact=str(inner_error),
            ideal_nested_integral_uniform_error_upper_exact=str(full_integral_error),
            ideal_exact_normalization_centre_error_upper_exact=str(Q(3,5)*full_integral_error),
            ideal_nested_position_uniform_error_upper_exact=str(full_position_error),
            ideal_supplied_material_first_jet_error_upper_exact=str(derivative_one),
            ideal_supplied_material_second_jet_error_upper_exact=str(derivative_two)))
    summaries = dict(
        outer_true_integrand=paid.norms(pure_outer),
        inner_phase_through_outer_sum=paid.norms(propagated_inner),
        nested_integral_before_centre=paid.norms(integral),
        nested_position_with_exact_centre_and_rotation=paid.norms(position),
        supplied_material_first_jet=paid.norms(tangent),
        supplied_material_second_jet=paid.norms(second))
    return dict(source_R102_report=paid.ref(path), source_role=inner['source_role'],
        source_run=source['source_run'], source_run_sha256=source['source_run_sha256'],
        source_raw_sha256=source['raw_sha256'], source_physical_sha256=source['physical_sha256'],
        source_modes=M, source_lambda_exact=str(lam), complete_column_count=M+1,
        physical_parameter_count=M, geometric_column_count=1,
        actual_source_settings=settings,
        unchanged_complete_support_coefficients_exact=source['complete_support_coefficients_exact'],
        true_period_interval_exact=[str(Tlo),str(Thi)],
        original_outer_equal_reference_panel_count=64,
        original_inner_equal_reference_transition_panel_count=24,
        original_four_window_joins_per_sector_and_sector_midpoint_inserted=True,
        all_material_period_window_join_count=12,
        position_integrand_fifth_derivative_continuous=True,
        position_sixth_measure_join_atoms_exact='0',
        ideal_outer_maximum_panel_length_upper_exact=str(maximum_panel),
        complete_per_sector_piece_lengths_upper_exact={name:str(value) for name,value in lengths.items()},
        all_nonprotected_lengths_upper_exact=str(nonprotected_length),
        exact_protected_inner_phase_error='0',
        supplied_r4_material_curvature_bounds_exact={name:list(map(str,values)) for name,values in K.items()},
        new_tangent_derivative_bounds_through_six_exact={name:list(map(str,values)) for name,values in B.items()},
        complete_integrand_sixth_column_norms_by_piece={name:paid.norms(values)
                                                     for name,values in density_by_piece.items()},
        all_columns=per_column, complete_norm_summaries=summaries,
        concise_outward_scalar_summaries={key:paid.concise_norms(value) for key,value in summaries.items()},
        phase_zero_order_mass_bound='(1-lambda)+lambda*q+2*lambda*(1-q)*W <= 1+lambda',
        ideal_exact_centre_operator_upper_exact='3/5',
        ideal_exact_position_plus_centre_upper_exact='8/5',
        actual_binary_rule_affine_inverse_point_exp_product_sums_or_period_paid=False,
        actual_binary_cumsum_centre_expm1_or_sector_rotation_paid=False,
        actual_finite_core_or_supplied_jet_error_paid=False,
        ideal_nested_quadrature_effect_only=True,
        scientific_field_arrays_evaluated=False,
        ideal_kernel_R102_or_inner_weighted_budgets_recomputed=False,
        current_source_window_or_equations_changed=False,
        source_M40_or_lambda1_field_inferred=False,
        new_field_or_original_BVP_acceptance_claimed=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--weighted-report',type=Path,required=True)
    parser.add_argument('--r102-report',type=Path,action='append',required=True)
    parser.add_argument('--outdir',type=Path,required=True)
    args=parser.parse_args()
    started=time.monotonic()
    files=checked_sources()
    if paid.sha(args.weighted_report) != WEIGHTED_REPORT_SHA:
        raise ValueError('Use the actual completed all-column weighted report')
    weighted=paid.read(args.weighted_report)
    if (weighted['schema'] != paid.SCHEMA
            or len(weighted['results']) != 2
            or weighted['actual_Gauss_rule_regenerated'] is not False
            or weighted['actual_core_or_field_evaluated'] is not False
            or weighted['Jacobian_BVP_or_native_called'] is not False):
        raise ValueError('The paid ideal inner calculation has another scope')
    ideal=weighted['paid_ideal_kernel']['actual_ideal_report']
    if paid.sha(ideal['path']) != ideal['sha256'] or ideal['sha256'] != paid.IDEAL_REPORT_SHA:
        raise ValueError('The already paid ideal kernel source report changed')
    paths=[path.resolve() for path in args.r102_report]
    if len(paths)!=2 or {paid.sha(path) for path in paths} != set(paid.REPORTS):
        raise ValueError('Use the complete two distinct paid actual inputs exactly once')
    out=args.outdir.resolve()
    out.mkdir(parents=True,exist_ok=False)
    result=dict(schema=SCHEMA, computed_utc=datetime.now(timezone.utc).isoformat(),
        source_files=[paid.ref(__file__),*files],
        paid_weighted_report=paid.ref(args.weighted_report),
        paid_ideal_kernel_report=dict(ideal),
        pi_strict_rational_bounds=[str(PI_LOWER),str(PI_UPPER)],
        ideal_kernel_absolute_upper_exact=str(PEANO),
        results=[calculate(path,weighted) for path in paths],
        all_bound_arithmetic='Exact Python Fraction; norm upper endpoints use outward integer square roots',
        no_core_rule_field_Jacobian_BVP_native_or_original_validator_called=True,
        no_R102_kernel_or_inner_weighted_recomputation=True,
        original_window_and_all_physical_columns_retained=True,
        actual_finite_core_error_paid=False)
    result['seconds']=time.monotonic()-started
    result['maximum_rss_KiB']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    destination=out/'report.json'
    with destination.open('x') as stream:
        json.dump(result,stream,indent=2,allow_nan=False)
        stream.write('\n')
    print(json.dumps(dict(status='ideal_nested_position_all_columns_computed',
        report=paid.ref(destination), seconds=result['seconds'],
        maximum_rss_KiB=result['maximum_rss_KiB'],
        complete_column_counts=[row['complete_column_count'] for row in result['results']],
        original_rule_R102_kernel_or_field_recomputed=False),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
