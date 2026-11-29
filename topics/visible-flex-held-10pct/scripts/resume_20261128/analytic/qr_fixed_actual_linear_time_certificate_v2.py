#!/usr/bin/env python3
"""Bind four genuine same-field certificates to the R98/R99 time theorem.

This entry reads completed full time, spatial Hessian, metric and geometry
certificates. It never reconstructs a Cartesian field, finite mean, BVP,
native solve, old continuous leaf or numerical time sample. The conclusion
concerns ideal linear interpolation of the underlying true-integral field.
Actual numerical time refinement remains a separate required computation.

Independent v2 source binding. The mathematical report schema and all
scientific checks/formulas are inherited unchanged. The predecessor
source SHA256 is 96102b02f9b58efe4527f1a2d8384db33c1e0b7e85614d468143b1376e29410c.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib
import json
from pathlib import Path
import shutil
import sys

HERE = Path(__file__).resolve().parent
TAIL = HERE.parent/'tail'
REPO = HERE.parents[4]
SCHEMA = 'genuine-own-fixed-complete-ideal-linear-time-certificate-v1'
TIME_SCHEMA = 'genuine-own-fixed-complete-closed-map-rational-R98-time-bounds-v1'
HESSIAN_SCHEMA = 'genuine-own-fixed-complete-coordinate-spatial-Hessian-v1'
REQUIRED_COMPONENTS = (
    'upper_prefix_and_cut', 'lower_reflected_prefix_and_cut', 'central_cylinder',
    'upper_complete_finite_tail', 'lower_reflected_complete_finite_tail',
    'upper_deep_collar', 'lower_reflected_deep_collar',
    'upper_rotational_inner_annulus', 'lower_reflected_rotational_inner_annulus',
    'upper_cartesian_marker_disk', 'lower_cartesian_marker_disk')
PINS = {
    'qr_fixed_complete_time_bounds_v2.py':
        '7746ffb2ace96fd78e3cf7b0ae8a302503dbb391cbcde231a402a8843a67d560',
    'qr_fixed_complete_spatial_hessian_v2.py':
        'ec7c33269ed7fb42c5b2333c799a7436515e12d34360b1abf7c107e9f62f605b',
    'qr_fixed_geometry_entry.py':
        'f7d03306323bf11f5ab83e2e22926932c7aff0322621ec94d413383c286fdef0',
    'closed_map_complete_metric.py':
        '4a2a799b49f01d8eb70925b4cf406d7ef39192f1faf80448fbf73cf3216d6fad',
    'linear_time_geometry_transfer.py':
        'b8e2f64f0a09d2d0629b98e9d8350d160807474919f17350f8b54933949607b5',
    'rational_time_jet_bounds.py':
        '2fe82629e52bc916e2624403b111ca021290c8f57aa55791b9a2ff8511b3e3af',
}
METRIC_GATE, REACH_GATE = Q(1,1000000), Q(3,100)


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1<<20), b''):
            digest.update(block)
    return digest.hexdigest()


class Inputs:
    """Remember the actual consumed bytes for the final immutable check."""
    def __init__(self):
        self.hashes = {}

    def ref(self, path):
        path = Path(path).resolve()
        digest = sha(path)
        previous = self.hashes.setdefault(str(path),digest)
        if previous != digest:
            raise ValueError('An input changed during consumption: '+str(path))
        return dict(path=str(path),sha256=digest)

    def checked(self, reference):
        if not isinstance(reference,dict) or set(reference) != {'path','sha256'}:
            raise ValueError('Use a full original path/SHA256 reference')
        if self.ref(reference['path']) != reference:
            raise ValueError('An actual bound input changed: '+reference['path'])
        return Path(reference['path'])

    def read(self, path):
        path = Path(path).resolve()
        data = path.read_bytes()
        reference = dict(path=str(path),sha256=hashlib.sha256(data).hexdigest())
        self.checked(reference)
        return json.loads(data),reference

    def read_ref(self, reference):
        value,actual = self.read(self.checked(reference))
        if actual != reference:
            raise ValueError('A bound JSON changed while being read')
        return value

    def sources(self, mapping):
        if not isinstance(mapping,dict) or not mapping:
            raise ValueError('Completed mathematical source hashes are required')
        for path,digest in mapping.items():
            self.checked(dict(path=path,sha256=digest))

    def producer(self, value, filename):
        expected = dict(path=str((TAIL/filename).resolve()),sha256=PINS[filename])
        self.checked(expected)
        if value.get('source') != expected:
            raise ValueError('Require the unchanged actual producer: '+filename)

    def finish(self):
        for path,digest in self.hashes.items():
            if sha(path) != digest:
                raise ValueError('An input changed before certificate completion: '+path)


def all_true(value, keys):
    if any(value.get(key) is not True for key in keys):
        raise ValueError('An actual complete-scope condition is missing: '+', '.join(keys))


def fractions(value, keys):
    if any(not isinstance(value.get(key),str) for key in keys):
        raise ValueError('Use exact rational strings, not sampled floats')
    result = {key:Q(value[key]) for key in keys}
    if any(number < 0 for number in result.values()):
        raise ValueError('A derivative upper bound cannot be negative')
    return result


def atlas_from_definition(value):
    if value.get('status') == 'own_fixed_actual_complete_map_constructed':
        all_true(value, ('complete_field_constructed',))
        return value['definition'],value['verified_node_index']
    if value.get('status') == 'own_fixed_actual_complete_closed_map_defined':
        all_true(value, ('actual_new_finite_closed_map_constructed',
                         'source_tail_is_own_fixed_actual',
                         'full_source_height_identity_checked'))
        return value['complete_atlas_definition'],value['full_node_check']
    raise ValueError('A genuine own-fixed complete atlas definition is required')


def bind(args):
    inputs = Inputs()
    inputs.ref(__file__)
    for filename,digest in PINS.items():
        inputs.checked(dict(path=str((TAIL/filename).resolve()),sha256=digest))
    time,time_ref = inputs.read(args.complete_time)
    hessian,hessian_ref = inputs.read(args.spatial_hessian)
    metric,metric_ref = inputs.read(args.complete_metric)
    inputs.producer(time,'qr_fixed_complete_time_bounds_v2.py')
    inputs.producer(hessian,'qr_fixed_complete_spatial_hessian_v2.py')
    inputs.producer(metric,'closed_map_complete_metric.py')
    if (time.get('schema') != TIME_SCHEMA
            or time.get('status') != 'actual_complete_closed_map_R98_time_constants_certified'
            or hessian.get('schema') != HESSIAN_SCHEMA
            or hessian.get('status') != 'actual_complete_same_atlas_spatial_Hessian_certified'
            or metric.get('status') != 'actual_complete_marked_column_closed_metric_certified'):
        raise ValueError('Use actual completed whole-field certificates, not preparations')
    all_true(time, ('whole_surface_time_constants_certified',
        'all_declared_chart_domains_covered','all_field_data_checked_at_consumption',
        'all_main_proof_receipts_and_sources_rechecked_at_completion',
        'true_integral_field_is_definition'))
    all_true(hessian, ('actual_complete_spatial_Hessian_certified',
        'all_declared_chart_domains_covered','all_actual_saved_modes_and_entire_height_mean_retained',
        'actual_background_spatial_height_derivatives_retained',
        'same_physical_material_atlas_as_complete_time_receipt',
        'all_field_data_checked_at_consumption',
        'all_main_proof_receipts_and_sources_rechecked_at_completion'))
    all_true(metric, ('full_same_fixed_metric_gate_passed',
                      'all_angles_radii_and_phases_included'))
    for value in (time,hessian):
        if (value.get('complete_components') != list(REQUIRED_COMPONENTS)
                or value.get('pending_components') != []):
            raise ValueError('All eleven actual components must have returned')
        inputs.sources(value['source_hashes'])
    if (time.get('required_components') != list(REQUIRED_COMPONENTS)
            or time.get('finite_GL_position_derivatives_substituted') is not False
            or hessian.get('actual_complete_time_bounds') != time_ref):
        raise ValueError('The full Hessian and true time derivatives are not the same field')
    shared = ('source_run','actual_source','fixed_problem','geometry_bundle',
        'actual_complete_definition','actual_complete_atlas_definition',
        'canonical_marker_metadata','phase_end_exact','held_width_exact',
        'cut_width_exact','cylinder_half_length_exact','R98_constants')
    if any(hessian.get(key) != time.get(key) for key in shared):
        raise ValueError('A full Hessian/time atlas, target, phase or cap identity differs')
    for key in ('source_run','geometry_bundle','actual_complete_definition',
                'complete_original_tail_certificate','prefix_time_component',
                'actual_complete_time_span_records'):
        inputs.checked(time[key])
    source = time['actual_source']
    if source.get('role') != 'own_accepted_QR_fixed_metric_return':
        raise ValueError('No historical anchor may be relabelled as an own fixed return')
    for key in ('source_run','raw','physical','final_height_binding','final_packet',
                'runtime','baseline','port','native_manifest'):
        inputs.checked(source[key])
    provenance = source['accepted_gate_provenance']
    if (source['source_run'] != time['source_run']
            or provenance['fixed_problem'] != time['fixed_problem']
            or provenance['source_run'] != time['source_run']
            or provenance['raw_height_substituted_for_physical'] is not False):
        raise ValueError('The true final physical-H or frozen problem identity changed')
    geometry_ref = metric['closed_geometry']
    geometry = inputs.read_ref(geometry_ref)
    inputs.producer(geometry,'qr_fixed_geometry_entry.py')
    if geometry.get('status') != 'actual_complete_marked_column_closed_C2_geometry_certified':
        raise ValueError('The full own-fixed geometry has not actually returned')
    all_true(geometry, ('actual_fixed_source_verified','final_physical_height_is_definition',
        'all_phase_continuous_C2_immersion_sphere',
        'all_phase_embedding_and_reach_by_existing_positive_support_theorem',
        'whole_geometry_invariant_under_held_rigid_frame'))
    if geometry.get('actual_fixed_gate_provenance') != provenance:
        raise ValueError('The whole geometry belongs to a different accepted fixed field')
    for reference in geometry['source_dependencies']:
        inputs.checked(reference)
    for key in ('source_run','geometry_bundle'):
        if geometry.get(key) != time[key] or metric.get(key) != time[key]:
            raise ValueError('Whole geometry/metric uses another source or finite tail')
    for key in ('accepted_packet','entire_mean','physical_R_identity','cut_prefix'):
        if metric.get(key) != geometry.get(key):
            raise ValueError('The whole metric and geometry identities differ: '+key)
        inputs.checked(geometry[key])
    if (geometry['complete_original_tail_certificate'] != time['complete_original_tail_certificate']
            or metric['original_complete_tail_certificate'] != time['complete_original_tail_certificate']
            or Q(metric['exact_metric_gate']) != METRIC_GATE
            or geometry['canonical_marker'] != time['canonical_marker_metadata']
            or metric['canonical_marker'] != time['canonical_marker_metadata']):
        raise ValueError('The actual complete tail, metric gate or canonical cap changed')
    phase = Q(time['phase_end_exact'])
    half = Q(time['cylinder_half_length_exact'])
    width = Q(time['cut_width_exact'])
    if (phase <= 0 or width <= 0 or half < 0
            or [Q(x) for x in geometry['phase_interval_exact']] != [Q(0),phase]
            or Q(geometry['cut_width_exact']) != width
            or Q(metric['cut_width_exact']) != width
            or Q(geometry['cylinder_half_length_exact_binary']) != half
            or Q(geometry['cylinder_total_length_exact_binary']) != 2*half
            or Q(metric['cylinder_total_length_exact_binary']) != 2*half):
        raise ValueError('Use identical literal cylinder, cut and full time domain')
    atlas = time['actual_complete_atlas_definition']
    for reference in (time['actual_complete_definition'],geometry['actual_complete_map_definition']):
        value = inputs.read_ref(reference)
        actual,node = atlas_from_definition(value)
        if actual != atlas or value.get('geometry_bundle') != time['geometry_bundle']:
            raise ValueError('The two complete definition shells do not define the same atlas')
        inputs.checked(node)
    if atlas['actual_fixed_source'] != provenance:
        raise ValueError('The declared complete atlas uses another fixed source')
    constants = fractions(time['R98_constants'],('M2_exact','Mg2_exact','Vg1_exact'))
    spatial = fractions(hessian['R99_constants'],('H2_exact','gamma_exact','B2_exact'))
    if spatial['gamma_exact'] <= 0 or spatial['B2_exact'] > spatial['gamma_exact']*spatial['H2_exact']:
        raise ValueError('The full coordinate and normalized Hessian bounds are inconsistent')
    parameters = dict(radius=Q(geometry['whole_radius_upper']['upper_exact']),
        support=Q(geometry['whole_support_lower']['lower_exact']),
        curvature=Q(geometry['whole_principal_curvature_upper']['upper_exact']),
        eta=Q(metric['complete_closed_metric_operator_upper']['upper_exact']),
        coordinate_Hessian_upper=spatial['H2_exact'],
        inverse_metric_operator_upper=spatial['gamma_exact'],
        M2=constants['M2_exact'],Mg2=constants['Mg2_exact'],Vg1=constants['Vg1_exact'])
    if not 0 <= parameters['eta'] < METRIC_GATE:
        raise ValueError('The original strict whole-field metric gate did not pass')
    references = dict(complete_time=time_ref,spatial_hessian=hessian_ref,
                      complete_metric=metric_ref,complete_geometry=geometry_ref)
    return inputs,time,hessian,parameters,references


def encode(value):
    if isinstance(value,Q):
        return str(value)
    if isinstance(value,dict):
        return {key:encode(item) for key,item in value.items()}
    if isinstance(value,(list,tuple)):
        return [encode(item) for item in value]
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('complete-time','spatial-hessian','complete-metric','outdir'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--intervals',type=int,
        help='Check this positive integer; otherwise find the first sufficient integer')
    args = parser.parse_args()
    if args.intervals is not None and args.intervals < 1:
        raise ValueError('Use a positive number of time intervals')
    inputs,time,hessian,parameters,references = bind(args)
    out = args.outdir.resolve()
    provenance = time['actual_source']['accepted_gate_provenance']
    roots = {REPO.resolve(),Path(time['actual_source']['origin_repo']).resolve()}
    roots.update(Path(provenance[key]).resolve() for key in (
        'numerical_repository','reader_repository','original_anchor_repository'))
    if any(out == root or root in out.parents for root in roots):
        raise ValueError('Actual certificate outputs belong outside source repositories')
    sys.path.insert(0,str(TAIL))
    theorem = importlib.import_module('linear_time_geometry_transfer')
    if Path(theorem.__file__).resolve() != (TAIL/'linear_time_geometry_transfer.py').resolve():
        raise ValueError('A different time-transfer module is already loaded')
    report = dict(schema=SCHEMA,status='actual_same_field_time_margin_unresolved',
        source=inputs.ref(__file__),completed_inputs=references,
        source_run=time['source_run'],actual_source=time['actual_source'],
        fixed_problem=time['fixed_problem'],geometry_bundle=time['geometry_bundle'],
        actual_complete_atlas_definition=time['actual_complete_atlas_definition'],
        phase_end_exact=time['phase_end_exact'],held_width_exact=time['held_width_exact'],
        cut_width_exact=time['cut_width_exact'],
        cylinder_half_length_exact=time['cylinder_half_length_exact'],
        canonical_marker_metadata=time['canonical_marker_metadata'],
        true_field_parameters=parameters,
        companion_tighter_B2_available_exact=hessian['R99_constants']['B2_exact'],
        conservative_B2_used_exact=parameters['coordinate_Hessian_upper']*parameters['inverse_metric_operator_upper'],
        ideal_interpolant_defined_from_true_integral_field=True,
        complete_input_proofs_recomputed=False,finite_mean_or_BVP_or_native_called=False,
        finite_GL_query_jets_used_as_true_derivatives=False,
        numerical_time_refinement_executed=False,numerical_mesh_generated=False,
        original_time_endpoints_retained_by_linear_definition=True,
        any_already_exact_common_held_set_retained_by_linearity=True,
        required_held_set_or_E3_separation_newly_certified=False,
        full_straight_homotopy_embedding_and_reach_bound_certified=False,
        ideal_interpolant_passes_original_metric_and_reach_targets=False,
        R98_metric_target_claim_applies_to_ideal_interpolant=True,
        metric_target_claimed_for_every_intermediate_map_homotopy=False,
        spatial_Cauchy_or_exact_isometric_limit_proved=False,readme_completion_claimed=False)
    try:
        if args.intervals is None:
            bound = theorem.minimal_time_grid(metric_tolerance=METRIC_GATE,
                reach_ratio=REACH_GATE,**parameters)
        else:
            bound = theorem.at_time_grid(args.intervals,**parameters)
        passed = (bound['embedding_and_reach_proved_under_hypotheses']
            and bound['reach_over_diameter_lower'] >= REACH_GATE
            and bound['metric_operator_error_upper'] <= METRIC_GATE)
        report['R98_R99_bound'] = bound
        report['full_straight_homotopy_embedding_and_reach_bound_certified'] = bool(
            bound['embedding_and_reach_proved_under_hypotheses'])
        report['ideal_interpolant_passes_original_metric_and_reach_targets'] = bool(passed)
        if passed:
            report['status'] = 'actual_complete_same_field_ideal_linear_time_geometry_metric_certified'
    except (ValueError,ArithmeticError) as error:
        report['sufficient_bound_unresolved_reason'] = str(error)
        report['actual_geometry_failure_inferred'] = False
        passed = False
    inputs.finish()
    report['all_consumed_inputs_unchanged_at_completion'] = True
    report['source_and_input_hashes'] = inputs.hashes
    payload = (json.dumps(encode(report),indent=2,allow_nan=False)+'\n').encode()
    out.mkdir(parents=True,exist_ok=False)
    if shutil.disk_usage(out).free < len(payload)+16*1024**2:
        raise OSError('Insufficient disk for this complete scalar receipt plus 16 MiB')
    temporary = out/'summary.json.tmp'
    temporary.write_bytes(payload)
    temporary.replace(out/'summary.json')
    print(json.dumps(dict(status=report['status'],summary=inputs.ref(out/'summary.json'),
        time_intervals=report.get('R98_R99_bound',{}).get('time_intervals'))),flush=True)
    raise SystemExit(0 if passed else 2)


if __name__ == '__main__':
    main()
