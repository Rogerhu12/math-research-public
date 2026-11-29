#!/usr/bin/env python3
"""Propagate paid ideal inner quadrature errors to every Gamma3--5 column.

Only existing exact bounds and completed report identities are consumed. The
original r4 material field, support coefficients, ideal kernel, R102 bounds,
inner weighted calculation and position calculation are not recomputed.

These are supplied-jet polynomial conventions. The original finite core returns
F/Ft/Ftt and curvature through order two; geometric Gamma3/4 are algebraic from
those fields. Gamma5 and higher physical columns require the explicitly stated
curvature/phase-column derivative extension. No existing evaluator is claimed
to have returned that extension, and no derivative of the finite GL position
function is inferred. Actual binary rule, points and arithmetic remain unpaid.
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
import ideal_position_gauss12_parameter_budget as position

paid = position.paid
PIECES = ('protected', 'transition', 'complement')
SCHEMA = 'all_columns_ideal_supplied_material_Gamma3_to_5_error_budget_v1'
POSITION_SOURCE_SHA = '5003dcd9bc557728e65bad6dcd408c2b91a6a3f972f81df0895c4d3c28f00f3a'
POSITION_REPORT_SHA = 'b935e73677369418c0a4e667832f9255155a5d9844bff863c6cd1034911cc254'


def fractions(values):
    return list(map(paid.exact, values))


def nonnegative(values, count, label):
    values = list(map(Q, values))
    if len(values) < count or any(value < 0 for value in values):
        raise ValueError('Complete nonnegative exact inputs are required: '+label)
    return values[:count]


def propagate_supplied_core_jets(*, curvature_bounds, true_tangent_bounds,
        physical_phase_derivative_bounds, scaled_window_bounds,
        homotopy, phase_error_bounds, beta_error_bounds, maximum_position_order=5):
    """Exact majorants for formal jets of i*nu and -nu*Q_j, nu=exp(i*phi).

    Preconditions: K_l bound the true piecewise material curvature derivatives;
    B_r bound the true tangent jets; Q[j][r] bound every true physical phase
    column derivative. The ideal phase/beta errors are the actual already paid
    uniform inner bounds. Window dependence on physical parameters is absent,
    k and lambda are fixed, and curvature_blend is one. The protected phase and
    beta-induced curvature errors are exactly zero. The complement has W=1.
    No scalar bound in this function is a sample or a floating-point estimate.
    """
    if type(maximum_position_order) is not int or maximum_position_order < 1:
        raise ValueError('A positive complete maximum position-jet order is required')
    rmax = maximum_position_order-1
    lam = Q(homotopy)
    if not 0 <= lam <= 1:
        raise ValueError('Keep the declared fixed material homotopy')
    phase_error = list(map(Q, phase_error_bounds))
    beta_error = list(map(Q, beta_error_bounds))
    count = len(phase_error)
    if count < 2 or len(beta_error) != count or any(v < 0 for v in phase_error+beta_error):
        raise ValueError('Include the geometric column and every physical column error')
    if len(physical_phase_derivative_bounds) != count-1:
        raise ValueError('Every original independent physical phase column is required')
    window = nonnegative(scaled_window_bounds, max(1, rmax), 'window')
    if window[0] != 1 or set(curvature_bounds) != set(PIECES) or set(true_tangent_bounds) != set(PIECES):
        raise ValueError('Use the complete original three-piece window partition')
    result = {}
    for piece in PIECES:
        K = nonnegative(curvature_bounds[piece], rmax, 'true curvature '+piece)
        B = nonnegative(true_tangent_bounds[piece], rmax+1, 'true tangent '+piece)
        if B[0] != 1:
            raise ValueError('The true complex unit tangent must have unit zeroth envelope')
        if piece == 'protected':
            window_here = [Q(0)]*rmax
            phase_here = [Q(0)]*count
        elif piece == 'complement':
            window_here = ([Q(1)]+[Q(0)]*(rmax-1)) if rmax else []
            phase_here = phase_error
        else:
            window_here = window[:rmax]
            phase_here = phase_error
        dk = [lam*beta_error[0]*value for value in window_here]
        perturbed_K = [a+b for a,b in zip(K,dk)]
        Bt = [Q(1)]
        D = [min(Q(2), phase_here[0])]
        for r in range(rmax):
            Bt.append(sum((Q(comb(r,ell))*perturbed_K[ell]*Bt[r-ell]
                           for ell in range(r+1)), Q(0)))
            transported = sum((Q(comb(r,ell))*(
                K[ell]*D[r-ell]+dk[ell]*Bt[r-ell])
                for ell in range(r+1)), Q(0))
            # Both independent majorants are valid; retaining their minimum
            # does not infer a common phase sign or cancellation.
            D.append(min(transported, B[r+1]+Bt[r+1]))
        columns = [D]
        physical_records = []
        for j, supplied in enumerate(physical_phase_derivative_bounds, 1):
            if set(supplied) != set(PIECES):
                raise ValueError('Every physical column must cover all original pieces')
            Qtrue = nonnegative(supplied[piece], rmax+1,
                                'physical phase %d %s'%(j,piece))
            dq = [phase_here[j]]
            dq.extend(lam*beta_error[j]*window_here[r-1] for r in range(1,rmax+1))
            errors = [sum((Q(comb(r,ell))*(
                D[ell]*Qtrue[r-ell]+Bt[ell]*dq[r-ell])
                for ell in range(r+1)), Q(0)) for r in range(rmax+1)]
            columns.append(errors)
            physical_records.append(dict(column_index=j,
                physical_parameter_name='q_equals_a1' if j == 1 else 'a%d'%j,
                normal_angle_support_frequency=3*j,
                true_phase_derivative_bounds_used_exact=list(map(str,Qtrue)),
                supplied_ideal_phase_derivative_error_bounds_exact=list(map(str,dq)),
                supplied_position_jet_error_bounds_orders_1_through_maximum_exact=list(map(str,errors))))
        result[piece] = dict(
            true_curvature_derivative_bounds_used_exact=list(map(str,K)),
            true_tangent_jet_bounds_used_exact=list(map(str,B)),
            beta_induced_curvature_jet_error_bounds_exact=list(map(str,dk)),
            ideal_perturbed_tangent_jet_envelopes_exact=list(map(str,Bt)),
            geometric_tangent_jet_error_bounds_exact=list(map(str,D)),
            all_complete_columns_position_jet_errors_exact=[list(map(str,row)) for row in columns],
            physical_columns=physical_records)
    uniform = []
    for order in range(1, maximum_position_order+1):
        values = [max(paid.exact(result[piece]['all_complete_columns_position_jet_errors_exact'][j][order-1])
                      for piece in PIECES) for j in range(count)]
        uniform.append(dict(position_derivative_order=order,
            complete_column_error_bounds_exact=list(map(str,values)),
            complete_norms=paid.norms(values),
            outward_scalar_summary=paid.concise_norms(paid.norms(values))))
    return dict(maximum_position_order=maximum_position_order,
        complete_columns=count, original_piece_coverage=list(PIECES),
        piecewise_complete_recurrences=result,
        uniform_complete_columns_by_position_order=uniform,
        protected_piece_all_ideal_inner_errors_exactly_zero=all(
            paid.exact(value)==0
            for row in result['protected']['all_complete_columns_position_jet_errors_exact']
            for value in row),
        real_Cartesian_Frobenius_is_square_sum_of_complex_column_moduli=True,
        fixed_physical_coefficient_q_and_every_high_column_present=True,
        solver_pscale_logq_or_other_parameter_change_applied=False,
        derivatives_of_finite_GL_position_or_approximate_phase_assumed=False)


def checked_inputs(position_path, weighted_path):
    if (paid.sha(position.__file__) != POSITION_SOURCE_SHA
            or paid.sha(position_path) != POSITION_REPORT_SHA
            or paid.sha(weighted_path) != position.WEIGHTED_REPORT_SHA):
        raise ValueError('Use the exact already paid position/weighted sources and reports')
    files = position.checked_sources()
    outer, inner = paid.read(position_path), paid.read(weighted_path)
    if (outer.get('schema') != position.SCHEMA
            or inner.get('schema') != paid.SCHEMA
            or outer['paid_weighted_report']['sha256'] != position.WEIGHTED_REPORT_SHA
            or outer['no_core_rule_field_Jacobian_BVP_native_or_original_validator_called'] is not True
            or outer['no_R102_kernel_or_inner_weighted_recomputation'] is not True
            or outer['actual_finite_core_error_paid'] is not False
            or len(outer['results']) != 2 or len(inner['results']) != 2):
        raise ValueError('The completed prior report scope differs')
    return outer, inner, files


def calculate(actual, weighted):
    r102_ref = actual['source_R102_report']
    if paid.sha(r102_ref['path']) != r102_ref['sha256']:
        raise ValueError('The bound actual R102 source report changed')
    source, inner, r4 = position.original_input(Path(r102_ref['path']), weighted)
    M = source['source_modes']
    if (actual['source_modes'] != M or actual['complete_column_count'] != M+1
            or actual['source_lambda_exact'] != source['source_lambda_exact']
            or actual['source_run_sha256'] != source['source_run_sha256']
            or actual['source_raw_sha256'] != source['raw_sha256']
            or actual['source_physical_sha256'] != source['physical_sha256']
            or actual['actual_source_settings'] != source['source_settings']
            or actual['unchanged_complete_support_coefficients_exact']
               != source['complete_support_coefficients_exact']
            or actual['exact_protected_inner_phase_error'] != '0'
            or len(actual['all_columns']) != M+1):
        raise ValueError('The actual complete position/weighted input identities differ')
    K = {piece: fractions(actual['supplied_r4_material_curvature_bounds_exact'][piece])
         for piece in PIECES}
    B = {piece: fractions(actual['new_tangent_derivative_bounds_through_six_exact'][piece])
         for piece in PIECES}
    for piece in PIECES:
        if K[piece] != fractions(r4[piece+'_curvature_derivative_bounds_exact']):
            raise ValueError('The paid true material derivative bounds differ: '+piece)
    Qcolumns = []
    for j, row in enumerate(actual['all_columns']):
        if row['column_index'] != j:
            raise ValueError('The complete original physical column order differs')
        if j:
            values = row['physical_column']
            if (values['normal_angle_support_frequency'] != 3*j
                    or values['physical_parameter_name'] != ('q_equals_a1' if j==1 else 'a%d'%j)
                    or values['gauge_log_or_solver_pscale_chain_rule_applied'] is not False):
                raise ValueError('The complete original independent physical column differs')
            Qcolumns.append({piece:fractions(values[
                'true_Q_material_derivative_bounds_through_six_by_piece_exact'][piece])
                for piece in PIECES})
    ephase = [paid.exact(row['ideal_global_phase_error_upper_exact']) for row in inner['all_columns']]
    ebeta = [paid.exact(row['ideal_beta_error_upper_exact']) for row in inner['all_columns']]
    result = propagate_supplied_core_jets(curvature_bounds=K, true_tangent_bounds=B,
        physical_phase_derivative_bounds=Qcolumns,
        scaled_window_bounds=fractions(inner['actual_r4_scaled_window_bounds_exact']),
        homotopy=paid.exact(source['source_lambda_exact']), phase_error_bounds=ephase,
        beta_error_bounds=ebeta, maximum_position_order=5)
    if result['protected_piece_all_ideal_inner_errors_exactly_zero'] is not True:
        raise ArithmeticError('The exact protected-piece zero error was not preserved')
    result.update(source_role=inner['source_role'], source_modes=M,
        source_lambda_exact=source['source_lambda_exact'], source_R102_report=r102_ref,
        source_run=source['source_run'], source_run_sha256=source['source_run_sha256'],
        source_raw_sha256=source['raw_sha256'], source_physical_sha256=source['physical_sha256'],
        actual_source_settings=source['source_settings'],
        unchanged_complete_support_coefficients_exact=source['complete_support_coefficients_exact'],
        consumed_paid_global_phase_error_bounds_exact=list(map(str,ephase)),
        consumed_paid_beta_error_bounds_exact=list(map(str,ebeta)),
        reported_new_position_orders=[3,4,5],
        original_finite_core_returned_position_orders=[0,1,2],
        original_finite_core_returned_geometric_curvature_derivative_orders=[0,1,2],
        geometric_orders_3_and_4_are_algebraic_from_existing_supplied_fields=True,
        order_5_requires_explicit_curvature_third_derivative_extension=True,
        high_physical_columns_require_stated_phase_column_derivative_extension=True,
        actual_finite_evaluator_returned_Gamma5_claimed=False,
        supplied_jet_convention_is_separate_from_derivatives_of_finite_position=True,
        actual_binary_GL_point_arithmetic_or_centre_error_paid=False,
        current_original_field_or_source_window_changed=False,
        actual_new_field_or_J_or_BVP_called=False)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--position-report',type=Path,required=True)
    parser.add_argument('--weighted-report',type=Path,required=True)
    parser.add_argument('--outdir',type=Path,required=True)
    args=parser.parse_args()
    start=time.monotonic()
    outer, inner, files=checked_inputs(args.position_report,args.weighted_report)
    output=args.outdir.resolve()
    output.mkdir(parents=True,exist_ok=False)
    report=dict(schema=SCHEMA,computed_utc=datetime.now(timezone.utc).isoformat(),
        source_files=[paid.ref(__file__),paid.ref(position.__file__),*files],
        paid_position_report=paid.ref(args.position_report),
        paid_weighted_report=paid.ref(args.weighted_report),
        results=[calculate(row,inner) for row in outer['results']],
        arithmetic='Exact Fraction recurrences; outward integer-root norm endpoints',
        original_position_R102_kernel_weighted_or_core_field_recomputed=False,
        actual_original_field_Jacobian_or_BVP_called=False,
        finite_GL_function_derivative_or_actual_Gamma5_evaluation_inferred=False,
        full_physical_columns_and_original_r4_window_retained=True)
    report['seconds']=time.monotonic()-start
    report['maximum_rss_KiB']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    path=output/'report.json'
    with path.open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False)
        stream.write('\n')
    print(json.dumps(dict(status='ideal_supplied_Gamma3_to_5_all_columns_computed',
        report=paid.ref(path),seconds=report['seconds'],maximum_rss_KiB=report['maximum_rss_KiB'],
        complete_column_counts=[row['complete_columns'] for row in report['results']],
        original_position_R102_kernel_weighted_or_field_recomputed=False),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
