#!/usr/bin/env python3
"""New 48-panel true reference and posterior comparison of actual M40 tables.

Use every literal GL12 node/weight, the actual forty physical coefficients,
the paid 25 true endpoint boxes and 24 continuous local derivative ranges.
Compute 576 genuinely new inverse-average points. No old 288-point file is
read or regenerated. The actual constructor tables are only read as bytes.
The comparison concerns these captured outputs, not arbitrary finite queries,
not derivatives of a finite position interpolant, and not BVP acceptance.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import gzip
import hashlib
import json
from math import factorial
import os
from pathlib import Path
import resource
import time


HERE = Path(__file__).resolve().parent
POINT_SOURCE = HERE/'actual_material_weighted_rational_points.py'
POINT_SHA = 'f7b584834f521196937117cd8bc1eb4c911cd07d21b45c3bc3ea125cea6beac8'
PANEL_SOURCE = HERE/'actual_material_inverse_average_panels.py'
PANEL_SOURCE_SHA = '534b75dc948834e3abc20ea8fa8a2af74e7aef4673785128c98ec6107fadad54'
PANEL_REPORT_SHA = '72055a3bedac71719b8048203fd7f0f13c6f0cec9f67e87e618b92d233e3d4e3'
TABLE_CAPTURE_SHA = '31e215282d52f5b2d2c7ede866c50ff5f738af0bb238f83714d6625d52b97aeb'
TABLE_HELPER_SHA = 'fa8b5b199549596bf1278c886e455bdbc6e8e8e3134fa9242a0f7e4a7fc9a949'
EXECUTION_ROOT = Path('/workspace/library-files/held10-execution-7c4e33ee17de-20261129')
EXECUTION_OWNER_SHA = 'af689fae7fcdf6a6f7cf21f17610c767689c968445389cf6ba45dafd5e911fbe'


def sha(path):
    result = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''):
            result.update(block)
    return result.hexdigest()


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def checked_ref(value):
    path = Path(value['path']).resolve(strict=True)
    if sha(path) != value['sha256'] or ('bytes' in value and path.stat().st_size != value['bytes']):
        raise ValueError('A complete actual source or interval record changed: '+str(path))
    return path


def box(value):
    answer = tuple(map(Q, value))
    if len(answer) != 2 or answer[0] > answer[1]:
        raise ValueError('Use a nonempty exact interval')
    return answer


def enc(value):
    return list(map(str, value))


def mag(value):
    return max(map(abs, value))


def expand(K, value, radius):
    if radius < 0:
        raise ValueError('A remainder radius must be nonnegative')
    return K.outward(value[0]-radius, value[1]+radius)


class DurableGzipRows:
    def __init__(self, path):
        self.path = Path(path)
        self.raw = self.path.open('xb')
        self.stream = gzip.GzipFile(filename='', fileobj=self.raw, mode='wb', mtime=0)
        self.digest = hashlib.sha256()
        self.rows = self.size = 0

    def write(self, row):
        data = (json.dumps(row, allow_nan=False, separators=(',', ':'))+'\n').encode()
        self.digest.update(data)
        self.size += len(data)
        self.rows += 1
        self.stream.write(data)

    def sync(self):
        self.stream.flush()
        self.raw.flush()
        os.fsync(self.raw.fileno())

    def close(self):
        if self.raw.closed:
            return
        self.stream.close()
        self.raw.flush()
        os.fsync(self.raw.fileno())
        self.raw.close()

    def record(self):
        if not self.raw.closed:
            raise ValueError('Close a complete archive before recording it')
        result = ref(self.path)
        result.update(uncompressed_sha256=self.digest.hexdigest(),
                      uncompressed_bytes=self.size, complete_rows=self.rows)
        # Storage verification only: no mathematical point is reevaluated.
        digest, size = hashlib.sha256(), 0
        with gzip.open(self.path, 'rb') as stream:
            for data in iter(lambda: stream.read(1024*1024), b''):
                digest.update(data); size += len(data)
        if digest.hexdigest() != result['uncompressed_sha256'] or size != self.size:
            raise ValueError('The durable complete compressed rows failed byte restoration')
        result['decompression_full_byte_hash_verified'] = True
        return result


def read_actual_tables(path, H, original_capture, original_nodes, original_weights, original_coefficients):
    import numpy as np
    if sha(path) != TABLE_CAPTURE_SHA:
        raise ValueError('Use the named natural original-table capture, not a reconstruction')
    record = json.loads(Path(path).read_text())
    if (record['schema'] != 'actual_original_material_complete_integral_tables_capture_v1'
            or record['source']['sha256'] != TABLE_HELPER_SHA
            or record['physical_parameter_count'] != 40
            or record['transition_cells'] != 24 or record['integration_cells'] != 64
            or record['additional_core_factory_inverse_integral_Jacobian_or_BVP_calls'] != 0
            or record['original_constructor_tables_recomputed'] is not False
            or record['all_physical_columns_and_complex_components_retained'] is not True):
        raise ValueError('The complete actual constructor-table capture contract differs')
    for key in ('source', 'binary_capture_helper', 'material_source', 'original_support_source'):
        checked_ref(record[key])
    for value in record['context_refs'].values():
        checked_ref(value)
    new_capture, nodes, weights, coefficients = H.read_capture(
        checked_ref(record['context_refs']['actual_binary_rule']))
    if (nodes != original_nodes or weights != original_weights or coefficients != original_coefficients
            or new_capture['complete_physical_coefficients']['literal_C_bytes_sha256']
               != original_capture['complete_physical_coefficients']['literal_C_bytes_sha256']):
        raise ValueError('This natural table and the paid rule/range input differ')
    for key, value in original_capture['literal_setting_binary64'].items():
        if record['literal_setting_binary64'][key] != value or new_capture['literal_setting_binary64'][key] != value:
            raise ValueError('A physical definition changed between the two actual captures: '+key)
    data_path = checked_ref(record['complete_arrays'])
    arrays = {}
    with np.load(data_path, allow_pickle=False) as archive:
        if set(archive.files) != set(record['complete_array_metadata']):
            raise ValueError('All original constructor arrays must be present')
        for name, meta in record['complete_array_metadata'].items():
            value = archive[name]
            if (value.dtype.str != meta['dtype'] or list(value.shape) != meta['shape']
                    or value.dtype.hasobject or not np.isfinite(value).all()
                    or value.nbytes != meta['bytes']
                    or hashlib.sha256(value.tobytes(order='C')).hexdigest() != meta['literal_C_bytes_sha256']):
                raise ValueError('A complete literal captured array changed: '+name)
            arrays[name] = value
    if ([Q.from_float(float(x)) for x in arrays['coefficients']] != coefficients
            or [Q.from_float(float(x)) for x in arrays['_gx']] != [2*x-1 for x in nodes]
            or [Q.from_float(float(x)) for x in arrays['_gw']] != [2*x for x in weights]
            or np.any(arrays['_kp'] != 0)
            or arrays['_omega_end'].tobytes() != arrays['_omega_grid'][-1].tobytes()
            or arrays['_omega_grid'].shape != (25, 41) or arrays['_beta_all'].shape != (41,)
            or arrays['_transition_grid'].shape != (25,)
            or not np.all(np.diff(arrays['_transition_grid']) > 0)):
        raise ValueError('The literal full physical columns, zero k_p, or table geometry differs')
    if record['complete_array_metadata']['coefficients']['literal_C_bytes_sha256'] != original_capture['complete_physical_coefficients']['literal_C_bytes_sha256']:
        raise ValueError('The current coefficient bytes must equal the paid full input')
    return record, arrays


def read_paid_ranges(path, capture, S, b):
    if sha(path) != PANEL_REPORT_SHA:
        raise ValueError('Use the actually returned 25/24 local range report')
    report = json.loads(Path(path).read_text())
    if (report['source']['sha256'] != PANEL_SOURCE_SHA
            or report['reference_endpoints'] != 25 or report['reference_panels'] != 24
            or report['geometry_and_physical_columns'] != 41
            or report['actual_complete_physical_coefficient_C_bytes_sha256']
               != capture['complete_physical_coefficients']['literal_C_bytes_sha256']):
        raise ValueError('The paid local ranges do not cover this complete input')
    checked_ref(report['source'])
    endpoints = []
    with checked_ref(report['new_endpoint_intervals']).open() as stream:
        for i, line in enumerate(stream):
            row = json.loads(line)
            if row['endpoint_index'] != i or Q(row['material_offset_exact']) != S+b*Q(i, 24):
                raise ValueError('The complete exact endpoint grid changed')
            columns = row['all_geometry_then_physical_v_derivatives_0_through_6']
            if len(columns) != 41 or any(len(col) != 7 for col in columns):
                raise ValueError('A geometry or physical endpoint column is absent')
            endpoints.append([box(col[0]) for col in columns])
    bounds = []
    with checked_ref(report['new_local_panel_intervals']).open() as stream:
        for i, line in enumerate(stream):
            row = json.loads(line)
            if (row['panel_index'] != i
                    or list(map(Q, row['exact_reference_interval'])) != [S+b*Q(i, 24), S+b*Q(i+1, 24)]
                    or row['single_transition_polynomial_branch'] is not True
                    or row['one_sided_endpoint_derivatives'] is not True
                    or row['global_D6_finite_measure_for_C3_extension_claimed'] is not False):
                raise ValueError('The closed transition branch coverage changed')
            columns = row['all_inverse_average_integrand_derivative_intervals_0_through_6']
            if len(columns) != 41 or any(len(col) != 7 for col in columns):
                raise ValueError('A complete inverse-average derivative column is absent')
            bounds.append([[mag(box(value)) for value in col] for col in columns])
    if len(endpoints) != 25 or len(bounds) != 24:
        raise ValueError('The original complete endpoint/panel coverage is missing')
    return report, endpoints, bounds


def new_point(oracle, offset, unit, derivative_step, P):
    """Only the new point's v and all forty fixed-material v_a are computed."""
    K = oracle.K
    normal, certificate = oracle.inverse_offset(offset)
    harmonics = oracle.sincos_harmonics(normal)
    rho = K.point(1)
    actual = []
    for parity, b, (sine, cosine) in zip(oracle.parity, oracle.b, harmonics):
        sine, cosine = K.scale(sine, parity), K.scale(cosine, parity)
        rho = K.add(rho, K.scale(cosine, b))
        actual.append((sine, cosine))
    rho = max(rho[0], oracle.rho_lower), min(rho[1], oracle.rho_upper)
    if rho[0] <= 0 or rho[0] > rho[1]:
        raise ArithmeticError('The full actual radius enclosure is not positive')
    phases = [normal]
    for m, d, (sine, _) in zip(oracle.m, oracle.d, actual):
        phases.append(K.scale(K.divide(sine, rho), -Q(d, m)))
    wprime_unit = P.exact_poly(derivative_step, unit)
    if wprime_unit <= 0:
        raise ArithmeticError('Every new reference point must be strictly in the transition')
    return phases, certificate, wprime_unit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--capture', type=Path, required=True)
    parser.add_argument('--binding-report', type=Path, required=True)
    parser.add_argument('--local-panel-report', type=Path, required=True)
    parser.add_argument('--actual-tables', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    import importlib.util
    if sha(POINT_SOURCE) != POINT_SHA:
        raise ValueError('The frozen exact point primitive changed')
    spec = importlib.util.spec_from_file_location('_new48_paid_points', POINT_SOURCE)
    P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
    H = P.load('_new48_capture_reader', HERE/'actual_binary_gauss12_rule.py', P.CAPTURE_HELPER_SHA)
    if sha(args.capture) != P.ACTUAL_CAPTURE_SHA or sha(args.binding_report) != P.BINDING_REPORT_SHA:
        raise ValueError('Use the named actual M40 and its paid literal binary rule')
    capture, nodes, weights, coefficients = H.read_capture(args.capture)
    binding = json.loads(args.binding_report.read_text())
    if binding['actual_capture']['sha256'] != P.ACTUAL_CAPTURE_SHA or binding['actual_twelve_nodes_and_weights_match'] is not True:
        raise ValueError('The paid binary rule is not bound to this actual core')
    paid = binding['paid_rule_certificate']
    moments = [H.fraction(v) for v in paid['exact_signed_moment_defects']]
    kernel = H.fraction(paid['actual_binary_absolute_kernel_upper'])
    if len(moments) != 6 or kernel <= 0:
        raise ValueError('Keep all six finite-rule defects and the absolute Peano bound')
    settings = {key: H.decode_scalar(value) for key, value in capture['literal_setting_binary64'].items()}
    S, b, k = (settings[key] for key in ('halfwidth', 'transition', 'k'))
    if len(coefficients) != 40 or settings['curvature_blend'] != 1 or k != Q(1, 2):
        raise ValueError('Use the actual complete forty-parameter blend-one input')
    actual, arrays = read_actual_tables(args.actual_tables, H, capture, nodes, weights, coefficients)
    local, endpoints, bounds = read_paid_ranges(args.local_panel_report, capture, S, b)
    K = P.load('_new48_rational_primitives', P.RATIONAL_SOURCE, P.RATIONAL_SHA)
    oracle = P.CompleteSupportPointOracle(coefficients, K)
    if not 0 < S < S+b < oracle.halfperiod[0] or k > 1/oracle.rho_upper:
        raise ValueError('The exact transition and global first-derivative collar contract fail')
    owner = EXECUTION_ROOT/'execution-root-owner.json'
    out = args.outdir.resolve()
    if EXECUTION_ROOT not in out.parents or sha(owner) != EXECUTION_OWNER_SHA:
        raise ValueError('Keep all new originals in the owned ordinary-ext4 execution root')
    out.mkdir(parents=True, exist_ok=False)
    H.write_atomic(out/'input-binding.json', dict(source=ref(__file__), actual_capture=ref(args.capture),
        actual_rule_binding=ref(args.binding_report), local_panel_report=ref(args.local_panel_report),
        actual_tables=ref(args.actual_tables), actual_table_arrays=actual['complete_arrays'],
        actual_context_refs=actual['context_refs'], execution_root_owner=ref(owner),
        complete_physical_coefficient_C_bytes_sha256=capture['complete_physical_coefficients']['literal_C_bytes_sha256'],
        old_288_rows_read_or_recomputed=False, new_reference_panels=48, new_reference_points=576))
    step_derivative = [j*P.STEP[j] for j in range(1, len(P.STEP))]
    step_integral = [Q(0), *[c/Q(j+1) for j, c in enumerate(P.STEP)]]
    h = b/48
    sums = [K.point(0) for _ in range(41)]
    low_total = [Q(0)]*41
    high_total = [Q(0)]*41
    cumulative = [(list(sums), [Q(0)]*41)]
    max_iterations = count = 0
    max_point_widths = [Q(0)]*41
    point_writer = DurableGzipRows(out/'new-576-inverse-average-points.jsonl.gz')
    sum_writer = DurableGzipRows(out/'complete-48-panel-sums-and-remainders.jsonl.gz')
    try:
        for panel in range(48):
            terms = [K.point(0) for _ in range(41)]
            left, right = S+b*Q(panel, 48), S+b*Q(panel+1, 48)
            for i, (node, weight) in enumerate(zip(nodes, weights)):
                unit = (Q(panel)+node)/48
                offset = S+b*unit
                phases, certificate, wprime_unit = new_point(oracle, offset, unit, step_derivative, P)
                integrands = [K.scale(value, wprime_unit/b) for value in phases]
                for j, value in enumerate(integrands):
                    terms[j] = K.add(terms[j], K.scale(value, h*weight))
                    max_point_widths[j] = max(max_point_widths[j], value[1]-value[0])
                max_iterations = max(max_iterations, certificate['iterations'])
                count += 1
                point_writer.write(dict(panel_index=panel, actual_rule_index=i,
                    exact_reference_interval=[str(left), str(right)],
                    normalized_binary_rule_node_exact=str(node), normalized_binary_rule_weight_exact=str(weight),
                    target_material_offset_exact=str(offset), transition_unit_exact=str(unit),
                    inverse_residual_certificate=certificate,
                    geometry_then_all_40_physical_phase_intervals=list(map(enc, phases)),
                    Wprime_over_b_exact=str(wprime_unit/b),
                    full_inverse_average_integrand_intervals=list(map(enc, integrands))))
            rows = bounds[panel//2]
            lows = [sum((abs(moments[r])*h**(r+1)*row[r]/factorial(r) for r in range(6)), Q(0)) for row in rows]
            highs = [kernel*h**7*row[6] for row in rows]
            for j in range(41):
                sums[j] = K.add(sums[j], terms[j])
                low_total[j] += lows[j]; high_total[j] += highs[j]
            errors = [a+b0 for a, b0 in zip(low_total, high_total)]
            sum_writer.write(dict(panel_index=panel, inherited_complete_range_panel=panel//2,
                exact_reference_interval=[str(left), str(right)], full_quadrature_intervals=list(map(enc, terms)),
                all_column_low_moment_remainders_exact=list(map(str, lows)),
                all_column_sixth_Peano_remainders_exact=list(map(str, highs)),
                cumulative_quadrature_intervals=list(map(enc, sums)),
                cumulative_complete_remainders_exact=list(map(str, errors))))
            point_writer.sync(); sum_writer.sync()
            if panel % 2 == 1:
                cumulative.append((list(sums), list(errors)))
            if panel % 4 == 3:
                print(json.dumps(dict(event='new_complete_inverse_average_reference_panels_returned',
                    panels=panel+1, points=count, full_columns=41, seconds=time.monotonic()-started)), flush=True)
    finally:
        point_writer.close(); sum_writer.close()
    if count != 576 or len(cumulative) != 25:
        raise AssertionError('The entire new reference rule was not completed')
    B1 = sum((m*abs(c) for m, c in zip(oracle.m, oracle.b)), Q(0))
    collar = [1/oracle.rho_lower-k]
    collar += [abs(d)/oracle.rho_lower**2+B1*abs(d)/(m*oracle.rho_lower**3)
               for m, d in zip(oracle.m, oracle.d)]
    endpoint_writer = DurableGzipRows(out/'actual-25-omega-table-posterior.jsonl.gz')
    maxima = [Q(0)]*41
    final_true_omega = None
    max_grid_distance = Q(0)
    try:
        for i, ((point_sum, errors), phase) in enumerate(zip(cumulative, endpoints)):
            unit = Q(i, 24)
            chi = 1-P.exact_poly(P.STEP, unit)
            base = k*(S+b*(unit-P.exact_poly(step_integral, unit)))
            integrals = [expand(K, value, error) for value, error in zip(point_sum, errors)]
            true_reference = [K.sub(K.sub(K.point(base if j == 0 else 0), K.scale(phase[j], chi)), integrals[j])
                              for j in range(41)]
            literal_grid = Q.from_float(float(arrays['_transition_grid'][i]))
            reference_grid = S+b*unit
            delta = abs(literal_grid-reference_grid)
            if not 0 < literal_grid < oracle.halfperiod[0]:
                raise ValueError('An actual grid point leaves the valid full offset branch')
            max_grid_distance = max(max_grid_distance, delta)
            true_actual_offsets = [expand(K, value, delta*bound) for value, bound in zip(true_reference, collar)]
            stored = [Q.from_float(float(x)) for x in arrays['_omega_grid'][i]]
            differences = [K.sub(K.point(value), target) for value, target in zip(stored, true_actual_offsets)]
            for j, value in enumerate(differences):
                maxima[j] = max(maxima[j], mag(value))
            endpoint_writer.write(dict(endpoint_index=i, exact_reference_offset=str(reference_grid),
                literal_original_grid_offset_exact=str(literal_grid), grid_distance_exact=str(delta),
                full_true_reference_omega_intervals=list(map(enc, true_reference)),
                full_true_omega_at_actual_offset_intervals=list(map(enc, true_actual_offsets)),
                complete_literal_original_omega_exact=list(map(str, stored)),
                complete_stored_minus_true_omega_intervals=list(map(enc, differences)),
                all_column_collar_allowances_exact=list(map(str, (delta*v for v in collar)))))
            endpoint_writer.sync()
            if i == 24:
                final_true_omega = true_reference
    finally:
        endpoint_writer.close()
    denominator = K.sub(oracle.halfperiod, K.point(S+b/2))
    if denominator[0] <= 0:
        raise ArithmeticError('The true normalization denominator is not positive')
    true_beta = [K.neg(K.divide(value, denominator)) for value in final_true_omega]
    beta_literal = [Q.from_float(float(v)) for v in arrays['_beta_all']]
    beta_difference = [K.sub(K.point(value), target) for value, target in zip(beta_literal, true_beta)]
    beta_bounds = list(map(mag, beta_difference))
    totals = [a+b0 for a, b0 in zip(low_total, high_total)]
    def scalars(values):
        return dict(geometry=P.upper_decimal(values[0]), first_physical_q=P.upper_decimal(values[1]),
                    highest_physical_column=P.upper_decimal(values[-1]),
                    maximum_physical_column=P.upper_decimal(max(values[1:])),
                    all_41_column_Frobenius=P.upper_decimal(P.sqrt_upper(sum((v*v for v in values), Q(0)))))
    report = dict(schema='actual_M40_new48_reference_and_original_omega_beta_posterior_v1',
        computed_utc=datetime.now(timezone.utc).isoformat(), source=ref(__file__),
        original_point_primitive=ref(POINT_SOURCE), inherited_local_range_source=ref(PANEL_SOURCE),
        actual_capture=ref(args.capture), actual_rule_binding=ref(args.binding_report),
        paid_local_panel_report=ref(args.local_panel_report), actual_tables=ref(args.actual_tables),
        actual_table_arrays=actual['complete_arrays'], actual_table_context_refs=actual['context_refs'],
        original_material_source=actual['material_source'], original_support_source=actual['original_support_source'],
        execution_root_owner=ref(owner), complete_physical_coefficient_C_bytes_sha256=
            capture['complete_physical_coefficients']['literal_C_bytes_sha256'],
        new_panels=48, new_rule_points=576, all_physical_columns=40, geometry_and_physical_columns=41,
        unchanged_original_constructor_transition_cells=24, maximum_inverse_iterations=max_iterations,
        reference_point_formula='z=S+b*(panel+actual_normalized_binary_u_i)/48; exact rational affine, true half-period pi/3',
        original_binary_affine_nodes_asserted_equal=False,
        full_true_reference_point_archive=point_writer.record(),
        full_reference_sum_and_remainder_archive=sum_writer.record(),
        full_actual_omega_posterior_archive=endpoint_writer.record(),
        exact_complete_total_low_moment_remainders=list(map(str, low_total)),
        exact_complete_total_sixth_Peano_remainders=list(map(str, high_total)),
        exact_complete_reference_rule_remainders=list(map(str, totals)),
        exact_all_column_maximum_point_interval_widths=list(map(str, max_point_widths)),
        exact_global_rho_lower=str(oracle.rho_lower), exact_global_rho_upper=str(oracle.rho_upper),
        exact_all_column_offset_Lipschitz_bounds=list(map(str, collar)),
        exact_maximum_literal_grid_distance=str(max_grid_distance),
        exact_all_column_maximum_stored_omega_posterior_bounds=list(map(str, maxima)),
        exact_true_normalization_denominator_interval=enc(denominator),
        complete_true_beta_intervals=list(map(enc, true_beta)),
        complete_literal_stored_beta_exact=list(map(str, beta_literal)),
        complete_stored_minus_true_beta_intervals=list(map(enc, beta_difference)),
        exact_all_column_stored_beta_posterior_bounds=list(map(str, beta_bounds)),
        outward_scalar_summary=dict(reference_rule_remainders=scalars(totals),
            original_omega_all25_grid_posterior=scalars(maxima), original_beta_posterior=scalars(beta_bounds)),
        all_six_moment_terms_recomputed_at_half_width=True,
        only_sixth_order_sum_gets_a_factor_1_over_64=True,
        all_panels_inside_one_closed_transition_polynomial_branch=True,
        crossed_window_junctions=0, global_D6_for_C3_extension_assumed=False,
        original_288_points_read_or_recomputed=False, old_R102_or_rule_or_ideal_kernel_recomputed=False,
        original_core_factory_field_RHS_Jacobian_or_BVP_calls=0,
        libm_accuracy_or_unobserved_floating_error_assumptions=False,
        captured_omega_and_beta_output_errors_enclosed=True,
        arbitrary_new_queries_or_position_or_center_errors_paid=False,
        finite_position_and_supplied_jets_claimed_derivative_consistent=False,
        surrounding_BVP_or_metric_acceptance_inferred=False,
        seconds=time.monotonic()-started, maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    H.write_atomic(out/'report.json', report)
    print(json.dumps(dict(status='complete_new48_reference_and_captured_omega_beta_posterior_returned',
        report=ref(out/'report.json'), scalar_summary=report['outward_scalar_summary'],
        seconds=report['seconds'], maximum_rss_KiB=report['maximum_rss_KiB']), allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
