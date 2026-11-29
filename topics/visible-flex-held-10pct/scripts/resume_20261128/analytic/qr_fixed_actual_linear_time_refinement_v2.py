#!/usr/bin/env python3
"""Linear time refinement of one genuine, complete own-fixed field.

The exact R98 bounds apply to ideal linear interpolation of the underlying
true-integral field, in the common atlas declared by the complete time-bound
producer. Numerical queries are a separate finite diagnostic. In particular,
the core evaluator's returned jets are not asserted to be the derivatives of
its finite-Gauss position function. No finite sample maximum is promoted to a
continuous metric or C2 bound, and no new BVP or native solve is performed.

All time levels keep the same complete field, physical height, target metric,
spatial stations, phase interval, cylinder and canonical marker. The original
CubicSpline preparation remains an independent historical entry.

Independent v2 source binding. The mathematical report schema and all
scientific checks/formulas are inherited unchanged. The predecessor
source SHA256 is 03322e427db3873a17311e4daadcea9a97c8a3746b0b0cebf304be5a5092c284.
"""
import os
for _key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qr_fixed_actual_cartesian_prefix as reader
import qr_fixed_actual_time_refinement as query
from qr_fixed_actual_closed_map import load_closed_map
from qr_fixed_actual_prefix_continuous import write


TIME_PRODUCER = HERE.parent/'tail/qr_fixed_complete_time_bounds_v2.py'
TIME_SCHEMA = 'genuine-own-fixed-complete-closed-map-rational-R98-time-bounds-v1'
TIME_STATUS = 'actual_complete_closed_map_R98_time_constants_certified'


def load_complete_time_bounds(path, args):
    """Consume the actual complete result, never a partial maximum or sample."""
    path = Path(path).resolve()
    value = reader.load(path)
    if (value.get('schema') != TIME_SCHEMA or value.get('status') != TIME_STATUS
            or value.get('whole_surface_time_constants_certified') is not True
            or value.get('all_declared_chart_domains_covered') is not True
            or value.get('pending_components') != []):
        raise ValueError('The true complete-field R98 constants have not returned')
    if value.get('source') != reader.ref(TIME_PRODUCER):
        raise ValueError('Use the actual complete R98 producer and its unchanged bytes')
    if (value.get('source_run') != reader.ref(args.source_run)
            or value.get('geometry_bundle') != reader.ref(args.geometry_bundle)):
        raise ValueError('The time constants belong to another complete own-fixed field')
    exact = dict(phase_end_exact=args.phase_end, held_width_exact=args.held_width,
        cut_width_exact=Q.from_float(args.cut_width),
        cylinder_half_length_exact=Q.from_float(args.cylinder_half_length))
    for key, expected in exact.items():
        if Q(value[key]) != expected:
            raise ValueError('The actual time-bound parameter changed: '+key)
    if not isinstance(value.get('canonical_marker_metadata'), dict):
        raise ValueError('The actual canonical marker identity is required')
    hashes = value.get('source_hashes')
    if not isinstance(hashes, dict) or not hashes:
        raise ValueError('The complete time-bound mathematical sources are missing')
    for filename, digest in hashes.items():
        if reader.sha(filename) != digest:
            raise ValueError('A true time-bound source changed: '+filename)
    definition_path = reader.checked(value['actual_complete_definition'])
    definition = reader.load(definition_path)
    status = definition.get('status')
    if status == 'own_fixed_actual_complete_map_constructed':
        if definition.get('complete_field_constructed') is not True:
            raise ValueError('The direct complete atlas was not actually constructed')
        atlas = definition['definition']
        node = definition['verified_node_index']
    elif status == 'own_fixed_actual_complete_closed_map_defined':
        if (definition.get('actual_new_finite_closed_map_constructed') is not True
                or definition.get('source_tail_is_own_fixed_actual') is not True
                or definition.get('full_source_height_identity_checked') is not True):
            raise ValueError('The own-geometry complete atlas identity is unfinished')
        atlas = definition['complete_atlas_definition']
        node = definition['full_node_check']
    else:
        raise ValueError('Use an actual direct or own-geometry complete definition')
    if definition.get('geometry_bundle') != reader.ref(args.geometry_bundle):
        raise ValueError('The complete definition uses another finite tail')
    reader.checked(node)
    constants = {name:Q(value['R98_constants'][name])
                 for name in ('M2_exact', 'Mg2_exact', 'Vg1_exact')}
    if any(number < 0 for number in constants.values()):
        raise ValueError('True derivative upper bounds cannot be negative')
    return value, atlas, node, constants


def linear_values(values, intervals, denominator):
    """Same scalar piecewise-linear operator on all returned jet components."""
    if denominator % intervals or values.shape[0] != denominator+1:
        raise ValueError('The complete common grid must contain every level knot')
    j = np.arange(denominator+1, dtype=np.int64)
    left = np.minimum((j*intervals)//denominator, intervals-1)
    numerator = j*intervals-left*denominator
    weight = numerator.astype(float)/denominator
    stride = denominator//intervals
    lo, hi = left*stride, (left+1)*stride
    return ((1.-weight)[:, None, None]*values[lo]
            +weight[:, None, None]*values[hi])


def ideal_bounds(constants, intervals):
    square = Q(intervals*intervals)
    return dict(
        true_field_ideal_linear_C2_error_upper_exact=str(constants['M2_exact']/(8*square)),
        true_field_ideal_normalized_jacobian_error_upper_exact=str(constants['Mg2_exact']/(8*square)),
        endpoint_Gram_interpolation_loss_upper_exact=str(constants['Vg1_exact']**2/(4*square)),
        Gram_loss_needs_same_field_endpoint_operator_bound=True,
        numerical_query_rounding_or_finite_Gauss_error_included=False)


def sampled_difference(values, other, order):
    difference = values-other
    if order == 0:
        return np.linalg.norm(difference[:, 0], axis=-1)
    if order == 1:
        return np.sqrt(np.sum(difference[:, [1, 3]]**2, axis=(1, 2)))
    if order == 2:
        return np.sqrt(np.sum(difference[:, 2]**2+difference[:, 4]**2
                              +2*difference[:, 5]**2, axis=1))
    raise ValueError('Only the full original spatial two-jet is evaluated')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('source-run', 'geometry-bundle', 'time-bounds', 'outdir'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--phase-end', type=Q, required=True)
    parser.add_argument('--held-width', type=Q, default=Q(27, 50))
    parser.add_argument('--cylinder-half-length', type=float, choices=(.0025, .005), default=.0025)
    parser.add_argument('--cut-width', type=float, default=.04)
    parser.add_argument('--intervals', type=int, nargs='+', default=[4, 8, 16, 32])
    parser.add_argument('--angular-stations', type=int, default=7)
    parser.add_argument('--common-time-sampling-factor', type=int, default=4)
    args = parser.parse_args()
    levels = args.intervals
    if (len(levels) < 2 or levels[0] < 1 or levels != sorted(set(levels))
            or any(b % a for a, b in zip(levels[:-1], levels[1:]))
            or args.angular_stations < 3 or args.common_time_sampling_factor < 2
            or args.phase_end <= 0 or args.held_width <= 0
            or not np.isfinite(args.cut_width) or args.cut_width <= 0):
        raise ValueError('Use fixed valid parameters and nested positive time grids')
    count = args.common_time_sampling_factor*levels[-1]
    if count*levels[-1] > np.iinfo(np.int64).max:
        raise ValueError('The integer common-time interpolation indices would overflow')
    out = args.outdir.resolve()
    if out == reader.REPO or reader.REPO in out.parents:
        raise ValueError('Complete-field diagnostic outputs belong outside the repository')
    proof, atlas, node, constants = load_complete_time_bounds(args.time_bounds, args)
    proof_ref = reader.ref(args.time_bounds)
    actual_source = atlas['actual_fixed_source']
    for key in ('numerical_repository', 'reader_repository', 'original_anchor_repository'):
        root = Path(actual_source[key]).resolve()
        if out == root or root in out.parents:
            raise ValueError('Numerical diagnostics cannot be written into a bound source repository')
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    model = load_closed_map(args.source_run, args.geometry_bundle,
        out/'verified-node-index.json', cylinder_half_length=args.cylinder_half_length,
        cut_width=args.cut_width, canonical_r67_marker=True)
    try:
        if model.definition_provenance != atlas:
            raise ValueError('The numerical query and true time-bound atlases differ')
        if model.r67_marker.metadata() != proof['canonical_marker_metadata']:
            raise ValueError('The canonical marker metadata differs from the true bound')
        # This repeats only the canonical-node byte identity already required
        # by the genuine complete map, not any source PDE or mean solve.
        if reader.ref(out/'verified-node-index.json')['sha256'] != node['sha256']:
            raise ValueError('The complete source node inventory changed')
        record, view = model.record, model.fixed_height_view
        provenance = model.actual_fixed_provenance
        sources = {**reader.reader_sources(), **provenance['actual_geometry_provider_sources'],
            **{str(path.resolve()):reader.sha(path) for path in
                (Path(__file__), Path(query.__file__), Path(query.phase_api.__file__),
                 TIME_PRODUCER, HERE/'qr_fixed_actual_closed_map.py',
                 HERE/'qr_fixed_actual_prefix_continuous.py')}}
        report = dict(schema='genuine-own-fixed-linear-time-refinement-diagnostic-v1',
            status='actual_complete_fixed_field_linear_time_diagnostic_running',
            source=reader.ref(__file__), source_run=reader.ref(args.source_run),
            geometry_bundle=reader.ref(args.geometry_bundle), true_time_bounds=proof_ref,
            complete_map_definition=model.definition_provenance,
            actual_fixed_provenance=provenance, fixed_problem=record['fixed_problem'],
            source_mean_nodes=record['mean_nodes'], source_mean_gauss_order=6,
            final_physical_height=view['height_reference'], final_height_packet=view['packet'],
            interpolation='Piecewise linear in the same material point on [0,1]',
            returned_jet_order=['X', 'X1', 'X11', 'X2', 'X22', 'X12'],
            same_linear_operator_applied_to_all_returned_components=True,
            returned_jets_proved_derivatives_of_finite_Gauss_position_function=False,
            ideal_true_field_interpolation_commutes_with_spatial_derivatives=True,
            true_bound_scope='Ideal interpolation of the true-integral field in the producer common atlas',
            numerical_query_scope='Finite evaluator values and returned jets at fixed chart stations',
            numerical_sample_charts=['prefix physical (s,theta)', 'tail (R,theta)', 'disk Cartesian (x,y)'],
            raw_sample_jet_maximum_is_not_a_test_of_the_common_atlas_bound=True,
            numerical_query_error_or_rounding_paid=False,
            original_all_saved_modes_evaluated=True,
            finite_field_or_target_changed_between_levels=False,
            complete_R98_constants_exact={key:str(value) for key,value in constants.items()},
            ideal_true_field_C2_time_error_bound_certified=True,
            complete_endpoint_metric_operator_bound_consumed=False,
            global_interpolated_metric_certified=False,
            sample_maximum_is_not_continuous_bound=True,
            reach_certified=False, embedding_certified=False, spatial_C2_limit_proved=False,
            readme_completion_claimed=False, BVP_or_native_solve_invoked=False,
            source_hashes=sources,
            levels=[dict(time_intervals=n, ideal_true_field_bounds=ideal_bounds(constants,n)) for n in levels],
            direct_evaluator_sampled_floor={}, stations_completed=0)
        report['phase_contract'] = query.phase_api.describe(model, args.phase_end, args.held_width)
        frame = query.phase_api.held_frame(model, args.phase_end, args.held_width, query.circle)
        report['finite_held_frame_evaluation'] = dict(center=frame[0].tolist(),
            exact_binary_k=str(Q.from_float(frame[1])), numerical_center_is_exact_constant=False)
        phases = float(args.phase_end)*np.arange(count+1, dtype=float)/count
        material_stations = list(query.stations(model, args.angular_stations, args.cut_width))
        report.update(common_time_denominator=count,
            material_station_count=len(material_stations), material_stations=material_stations,
            time_grid_definition='t_j=j/common_time_denominator, j=0,...,denominator')
        write(out/'summary.json', report)
        for index, station in enumerate(material_stations):
            metric = query.target_metric(model, station)
            actual = np.stack([query.jets(model, station, float(phase), frame) for phase in phases])
            floor = query.metric_errors(actual, metric)
            peak = int(np.argmax(floor))
            query.update_maximum(report['direct_evaluator_sampled_floor'], 'relative_metric_error',
                floor[peak], station, peak, count)
            previous = None
            for row in report['levels']:
                approximant = linear_values(actual, row['time_intervals'], count)
                defects = query.metric_errors(approximant, metric)
                peak = int(np.argmax(defects))
                query.update_maximum(row, 'sampled_returned_jet_relative_metric_error',
                    defects[peak], station, peak, count)
                for order in range(3):
                    difference = sampled_difference(approximant, actual, order)
                    peak = int(np.argmax(difference))
                    query.update_maximum(row, 'sampled_returned_jet_order_'+str(order)+'_difference',
                        difference[peak], station, peak, count)
                if previous is not None:
                    difference = np.maximum.reduce([sampled_difference(approximant, previous, order)
                                                    for order in range(3)])
                    peak = int(np.argmax(difference))
                    query.update_maximum(row, 'sampled_returned_two_jet_difference_from_previous_level',
                        difference[peak], station, peak, count)
                previous = approximant
            report.update(stations_completed=index+1, seconds=time.monotonic()-started)
            write(out/'summary.json', report)
            if (index+1) % 8 == 0:
                print(json.dumps(dict(stations=index+1, total=len(material_stations),
                    seconds=report['seconds'])), flush=True)
        if reader.ref(args.time_bounds) != proof_ref:
            raise ValueError('The true complete time-bound report changed during consumption')
        for filename, digest in {**proof['source_hashes'], **sources}.items():
            if reader.sha(filename) != digest:
                raise ValueError('A complete mathematical or numerical source changed: '+filename)
        reader.checked(proof['actual_complete_definition'])
        errors = [row['sampled_returned_jet_relative_metric_error'] for row in report['levels']]
        report.update(status='actual_complete_fixed_field_linear_time_diagnostic_returned',
            sampled_metric_errors_monotone_nonincreasing=all(b <= a for a,b in zip(errors[:-1],errors[1:])),
            node_check=reader.ref(out/'verified-node-index.json'), seconds=time.monotonic()-started,
            maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        write(out/'summary.json', report)
        print(json.dumps(dict(status=report['status'], summary=reader.ref(out/'summary.json'),
            sampled_metric_errors=errors)), flush=True)
    finally:
        model.close()


if __name__ == '__main__':
    main()
