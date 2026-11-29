#!/usr/bin/env python3
"""Pay the complete-image held gates for one genuinely certified own field.

The mathematical field is the existing finite Cartesian representation with
its declared TRUE R53 integral core.  Its radial Hermite coefficients, full
finite mean, cut and tail remain the accepted field's literal data.  A finite
GL query is an evaluator of this definition, not its exact circle center.

This consumer rechecks the unchanged complete geometry report, its genuine
fixed-DN source and its true-core angular certificate.  It performs no new
BVP, native request, geometry box or quadrature integration.  The R3/R54
support-function bound concerns whole compact images, not labelled points.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
TOPIC = SCRIPTS.parent
ANALYTIC = HERE.parent/'analytic'
SCHEMA = 'genuine-own-fixed-complete-image-held-certificate-v1'
SOURCE_KIND = 'accepted_original_support_qr_anchor_fixed_metric_actual_dn_physical_height'
PINS = {
    'tail/held_complete_image_bounds.py':
        'bca2e2ce741dd340550b7396d1eca7a125faa3e14a53365e2c26959626640633',
    'tail/qr_fixed_geometry_entry.py':
        'f7d03306323bf11f5ab83e2e22926932c7aff0322621ec94d413383c286fdef0',
    'analytic/qr_fixed_actual_closed_map.py':
        'ea1bd53b8a5ff8c23f68d1c08e49f47f688345050556ccd04277d31afd2afbc5',
    'analytic/qr_fixed_actual_cartesian_prefix.py':
        '3e341d44b6c4a3976b266f7791e5a542447e39a3bfe6260bd7a6a92779224a0b',
    'analytic/qr_fixed_actual_prefix_continuous.py':
        'eb5ceef73221e761bf8de9d80e0e60454c2db19e794909a09f6859bcc157e323',
    'tail/actual_cartesian_prefix.py':
        '6290427a4bafb2d3e8a5d5c7da10bf43e446de45f5851e69bf3d4a00d758248b',
    'tail/actual_closed_map_v2.py':
        '3742d3041daad388cc26d63fb7e4300732459f076327938a39ef92b7f3603ee5',
    'tail/universal_threefold_marker.py':
        '06c97cc20934e08b217dfa04891145e61e1f926c35a8a1c88eee05cd1c8c1060',
}
COMPONENTS = (
    'upper_prefix_and_cut', 'lower_reflected_prefix_and_cut', 'central_cylinder',
    'upper_complete_finite_tail', 'lower_reflected_complete_finite_tail',
    'upper_deep_collar', 'lower_reflected_deep_collar',
    'upper_rotational_inner_annulus', 'lower_reflected_rotational_inner_annulus',
    'upper_cartesian_marker_disk', 'lower_cartesian_marker_disk')


def ref(path):
    path = Path(path).resolve()
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024), b''):
            digest.update(block)
    return dict(path=str(path), sha256=digest.hexdigest())


def checked(item):
    if ref(item['path']) != item:
        raise ValueError('A bound complete held input changed: '+item['path'])
    return json.loads(Path(item['path']).read_text())


def literal(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(name+' is not an actual finite numeric definition')
    if not math.isfinite(value):
        raise ValueError(name+' is not finite')
    return Q.from_float(value) if isinstance(value, float) else Q(value)


def pin_sources():
    result = {}
    for name, digest in PINS.items():
        value = ref(HERE.parent/name)
        if value['sha256'] != digest:
            raise ValueError('A held proof provider needs an explicit new version: '+name)
        result[name] = value
    return result


def algebra():
    path = HERE/'held_complete_image_bounds.py'
    spec = importlib.util.spec_from_file_location('_complete_image_held_exact', path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def describe():
    return dict(schema=SCHEMA, source=ref(__file__), source_dependencies=pin_sources(),
        source_kind=SOURCE_KIND, full_components=list(COMPONENTS),
        required_actual_inputs=['source_run', 'complete_own_geometry_report',
            'that_report_exact_map_definition_and_cut_true_angular_tables'],
        original_time_range_preserved=True, actual_phase_end_taken_from_geometry=True,
        grip_width_is_an_explicit_positive_rational=True,
        true_integral_field_and_finite_GL_evaluation_distinguished=True,
        full_image_support_function_witness=True,
        actual_field_or_held_ratio_certified_by_describe=False,
        finite_query_error_bounds_supplied=False)


def require_true_core(state, whole, definition, cut):
    """Bind the existing true-angular proof; do not infer it from lambda alone."""
    record, problem = state['record'], state['record']['fixed_problem']
    if record['core_settings'] != problem['core_settings']:
        raise ValueError('The final fixed return changed its actual core definition')
    settings = problem['core_settings']
    parameters = {name:literal(settings[key], key) for name, key in (
        ('homotopy', 'homotopy'), ('blend', 'curvature_blend'),
        ('halfwidth', 'halfwidth'), ('transition', 'transition'),
        ('curvature', 'target_curvature'))}
    if parameters['homotopy'] != 1 or parameters['blend'] != 1:
        raise ValueError('The real integral core must have the exact terminal circle window')
    table_ref = dict(path=str(Path(cut['table_report']).resolve()),
                     sha256=cut['table_report_sha256'])
    table = checked(table_ref)
    state['context'].require_report(table)
    if (table['status'] != 'complete_angular_three_jet_interval_tables'
            or table['source_run_sha256'] != ref(state['source_run'])['sha256']
            or Path(table['source_run']).resolve() != state['source_run']
            or table['physical_sha256'] != state['view']['physical']['sha256']
            or table['modes'] != record['modes'] or table['homotopy'] != 1
            or table['mean_nodes'] != record['mean_nodes']
            or table['source_mean_gauss_order'] != 6
            or table['right_sector_endpoint_gram_equals_left_exactly'] is not True
            or type(table['angular_boxes_per_sector']) is not int
            or table['angular_boxes_per_sector'] < 32
            or table['defining_jets'] != cut['defining_jets']):
        raise ValueError('Require the same completed true-angular Cartesian construction')
    oracle = table['oracle']
    if (oracle.get('queried_core_kind') != 'true-R53-material-support'
            or oracle.get('true_period') != '2*pi/3'
            or oracle.get('zero_phase_specialization') is not True
            or oracle.get('source_field_relabelled') is not False
            or not oracle.get('phase_controls_exact')
            or any(Q(value) != 0 for value in oracle['phase_controls_exact'])):
        raise ValueError('The actual true-period, true-normalized integral core was not proved')
    for key, name in (('homotopy_exact', 'homotopy'), ('S_exact', 'halfwidth'),
                      ('b_exact', 'transition'), ('k_exact', 'curvature')):
        if Q(oracle[key]) != parameters[name]:
            raise ValueError('The true circle oracle and actual literal settings differ: '+key)
    coefficients = [literal(value, 'returned complete support coefficient')
                    for value in record['returned_support_coefficients']]
    if (len(coefficients) != record['modes']
            or list(map(Q, oracle['anchor_support_exact'])) != coefficients):
        raise ValueError('All actual support coefficients must agree with the true-core certificate')
    A = sum((abs((1-9*(j+1)**2)*a) for j, a in enumerate(coefficients)), Q(0))
    if A >= 1 or Q(oracle['rho_lower_exact']) != 1-A:
        raise ValueError('The complete true support inverse has no proved positive lower bound')
    for row in (table, cut):
        for path, digest in row['source_hashes'].items():
            if ref(path)['sha256'] != digest:
                raise ValueError('A true Cartesian certificate provider changed: '+path)
    for item in (table['defining_jets'], table['angular_tables']):
        if ref(item['path']) != item:
            raise ValueError('The complete true angular/Cartesian data changed')
    # Only the small, complete mode lists are read. No defining coefficients,
    # angular enclosure, original field or quadrature is regenerated here.
    import numpy as np
    with np.load(table['defining_jets']['path'], allow_pickle=False) as data:
        pm, hm = data['planar_modes'], data['height_modes']
        if (pm.ndim != 1 or hm.ndim != 1 or not len(pm)
                or not np.issubdtype(pm.dtype, np.integer)
                or not np.issubdtype(hm.dtype, np.integer)
                or np.any((pm-1)%3) or np.any(hm%3)
                or not np.array_equal(hm, 3*np.arange(record['modes']+1))):
            raise ValueError('The complete prefix no longer has its C3/vertical-mean representation')
    atlas = definition['complete_atlas_definition']
    if (atlas['source_kind'] != SOURCE_KIND
            or atlas['source_model_kind'] != state['provenance']['model_kind']
            or atlas['actual_fixed_source'] != state['provenance']
            or atlas['full_tail_mean_retained'] is not True
            or atlas['complete_saved_spectrum_retained'] is not True
            or atlas['canonical_R67_marker'] is not True
            or definition['own_fixed_atlas_source'] != ref(ANALYTIC/'qr_fixed_actual_closed_map.py')
            or whole['canonical_marker'] != definition['canonical_marker_metadata']
            or whole['marker_source'] != definition['canonical_marker_source']):
        raise ValueError('The exact complete atlas, common mean or fixed marker changed')
    marker = whole['canonical_marker']
    if (marker['symmetry_order'] != 3
            or marker['all_harmonics_retained_by_rational_function'] is not True
            or marker['boundary_cartesian_two_jet_exactly_zero'] is not True):
        raise ValueError('The whole fixed caps must retain exact C3 covariance')
    bundle = checked(whole['geometry_bundle'])
    spectrum = bundle['spectrum']
    for name, remainder in (('planar_modes', 1), ('height_modes', 0)):
        modes = spectrum[name]
        if not modes or any(type(m) is not int or (m-remainder)%3 for m in modes):
            raise ValueError('The complete actual tail is not in the same C3 representation')
    for key in ('all_phase_continuous_C2_immersion_sphere',
                'all_phase_embedding_and_reach_by_existing_positive_support_theorem',
                'prefix_tail_real_arclength_two_jets_shared',
                'all_finite_tail_common_two_jets_and_deep_collar_retained',
                'regular_Cartesian_disks_and_cap_boundary_two_jets_retained'):
        if whole[key] is not True:
            raise ValueError('The actual complete closed-map proof is missing: '+key)
    return parameters, dict(true_angular_table_report=table_ref,
        true_angular_tables=table['angular_tables'], defining_jets=table['defining_jets'],
        true_core_oracle=oracle, complete_support_coefficients_count=len(coefficients),
        complete_support_rho_lower_exact=str(1-A),
        complete_support_identity_source=ref(state['source_run']),
        full_prefix_and_tail_C3_mode_lists_verified=True,
        vertical_mean_retained_without_horizontal_translation=True,
        true_period_and_normalization_used=True,
        finite_GL_center_or_beta_used_as_exact=False,
        true_integral_core_is_an_exact_circle_on_declared_window=True,
        same_literal_radial_coefficients_and_finite_mean_unchanged=True,
        complete_structure_source=atlas,
        all_eleven_complete_components=list(COMPONENTS))


def certify(args):
    deps = pin_sources()
    math_api = algebra()
    sys.path[:0] = [str(HERE), str(ANALYTIC)]
    import qr_fixed_geometry_entry as geo
    if ref(geo.__file__) != deps['tail/qr_fixed_geometry_entry.py']:
        raise ValueError('A different complete-geometry provider is already cached')
    source_ref = ref(args.source_run)
    state = geo.setup(args.source_run, 'geometry')
    if ref(state['source_run']) != source_ref:
        raise ValueError('The genuine source changed during its accepted-source gate')
    whole_ref = ref(args.geometry_report)
    whole = checked(whole_ref)
    geo.require_own(state, whole, 'geometry')
    if (whole['status'] != 'actual_complete_marked_column_closed_C2_geometry_certified'
            or whole['source_run'] != source_ref
            or whole['whole_geometry_invariant_under_held_rigid_frame'] is not True):
        raise ValueError('Require this same accepted own field and its complete continuous geometry')
    definition = checked(whole['actual_complete_map_definition'])
    geo.require_own(state, definition, 'definition')
    cut = checked(whole['cut_prefix'])
    state['context'].require_report(cut)
    parameters, structure = require_true_core(state, whole, definition, cut)
    start, omega = map(Q, whole['phase_interval_exact'])
    if start != 0:
        raise ValueError('The complete held witness must compare the original time zero')
    h = Q(whole['cylinder_half_length_exact_binary'])
    if (h != literal(definition['cylinder_half_length'], 'declared half cylinder')
            or h != Q(definition['complete_atlas_definition']['cylinder_half_length_exact'])
            or 2*h != Q(whole['cylinder_total_length_exact_binary'])):
        raise ValueError('The actual positive central cylinder is not the same complete field')
    numbers = math_api.full_image_bounds(curvature=parameters['curvature'],
        halfwidth=parameters['halfwidth'], transition=parameters['transition'],
        phase_end=omega, held_width=args.held_width, cylinder_half_length=h,
        diameter_upper=Q(whole['whole_diameter_upper']['upper_exact']))
    out = geo.scratch_out(state, args.outdir)
    out.mkdir(parents=True, exist_ok=False)
    reproduced, code = geo.geometry(SimpleNamespace(source_run=args.source_run,
        cut_prefix_report=Path(whole['cut_prefix']['path']),
        placement_report=Path(whole['absolute_tail_placement']['path']),
        complete_original_certificate=Path(whole['complete_original_tail_certificate']['path']),
        complete_map_definition=Path(whole['actual_complete_map_definition']['path']),
        phase_end=omega, outdir=out/'same-geometry-recheck'))
    if code != 0 or reproduced != whole:
        raise ValueError('The actual whole-geometry scalar/source recombination differs')
    passed = (numbers['grip_diameter_gate_passed']
              and numbers['whole_image_ten_percent_gate_passed'])
    result = dict(schema=SCHEMA,
        status=('actual_own_fixed_complete_image_held_gates_certified' if passed else
                'actual_own_fixed_complete_image_bounds_do_not_pay_held_gates'),
        source=ref(__file__), source_dependencies=deps,
        source_run=source_ref, actual_source_kind=SOURCE_KIND,
        own_fixed_source_contract=whole['own_fixed_source_contract'],
        actual_fixed_gate_provenance=whole['actual_fixed_gate_provenance'],
        final_physical_height_binding=whole['final_physical_height_binding'],
        accepted_packet=whole['accepted_packet'], entire_mean=whole['entire_mean'],
        physical_file=state['view']['physical'], geometry_bundle=whole['geometry_bundle'],
        closed_geometry_report=whole_ref,
        actual_complete_map_definition=whole['actual_complete_map_definition'],
        unchanged_geometry_scalar_recheck=ref(out/'same-geometry-recheck/summary.json'),
        complete_true_core_and_C3_structure=structure,
        phase_interval_exact=whole['phase_interval_exact'],
        phase_time_definition=whole['phase_time_definition'],
        held_width_exact=str(args.held_width),
        cut_width_exact=whole['cut_width_exact'],
        cylinder_half_length_exact_binary=str(h),
        canonical_marker=whole['canonical_marker'],
        held_rigid_expression='R_(-(1-k)*alpha)G_alpha+O-R_(k*alpha)O',
        true_center_definition='O=Gamma(pi/3)-(1/k)*e(pi/3)',
        H_definition='(pi/3+(Omega-width)/2, pi/3+(Omega+width)/2) x (-h,h)',
        exact_scalar_bounds=math_api.encode(numbers),
        D_definition='D=diam F_0(M)',
        delta_hold_definition='max_{t in [0,1]} d_H(F_t(M), F_0(M)); no rigid alignment',
        H_has_nonempty_two_dimensional_interior=True,
        H_fixed_pointwise_for_all_times_of_declared_real_field=True,
        whole_image_ten_percent_certified=numbers['whole_image_ten_percent_gate_passed'],
        H_diameter_twenty_percent_certified=numbers['grip_diameter_gate_passed'],
        complete_time_domain_preserved=True, exact_witness_time='1',
        ideal_endpoint_preserving_linear_time_interpolation_keeps_this_witness=True,
        ideal_linear_interpolation_keeps_the_same_exact_H_by_linearity=True,
        finite_GL_evaluator_is_exact_field_definition=False,
        finite_mesh_or_floating_query_H_exactly_fixed_claimed=False,
        finite_query_uniform_error_certificate_supplied=False,
        required_finite_query_debts=[
            'complete same-field unheld C0 error at t=0 and t=1',
            'same true integral circle-center error, including true-pi argument and normalization',
            'phase, rotation and rigid arithmetic evaluation errors'],
        finite_query_transfer_API='held_complete_image_bounds.query_transfer',
        true_center_evaluation_transfer_API='held_complete_image_bounds.center_query_error',
        exact_isometry_or_existence_of_an_isometric_limit_claimed=False,
        whole_metric_or_E3_or_refinement_or_README_completion_claimed=False,
        numerical_source_acceptance_rechecked_without_relabel=True,
        new_BVP_native_J_quadrature_or_continuous_box_computed=False,
        mathematical_results=[ref(TOPIC/'results'/name) for name in (
            'R3-rigid-arc-regripping-and-Hausdorff-amplification.md',
            'R54-transverse-held-arc-and-short-cylinder-window.md',
            'R52-material-curvature-core-and-short-arc-window.md',
            'R87-single-gentle-ramp-half-curvature-held-window.md')])
    for item in (whole_ref, source_ref, whole['actual_complete_map_definition'],
                 whole['cut_prefix'], structure['true_angular_table_report'],
                 structure['true_angular_tables'], structure['defining_jets'],
                 whole['geometry_bundle'], whole['entire_mean'],
                 whole['accepted_packet'], state['view']['physical']):
        if ref(item['path']) != item:
            raise ValueError('A complete source changed during held validation')
    if pin_sources() != deps:
        raise ValueError('A complete held provider changed during execution')
    geo.write(out/'summary.json', result)
    print(json.dumps(dict(status=result['status'], report=ref(out/'summary.json'),
        held_over_initial_D_strict_lower=str(numbers['held_over_initial_D_strict_lower']),
        H_diameter_over_initial_D_strict_lower=str(numbers['grip_diameter_over_initial_D_strict_lower']))),
        flush=True)
    return result, 0 if passed else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    commands.add_parser('describe')
    proof = commands.add_parser('certify')
    for name in ('source-run', 'geometry-report', 'outdir'):
        proof.add_argument('--'+name, type=Path, required=True)
    proof.add_argument('--held-width', type=Q, default=Q(27, 50))
    args = parser.parse_args()
    if args.action == 'describe':
        print(json.dumps(describe(), indent=2, allow_nan=False), flush=True)
        return 0
    return certify(args)[1]


if __name__ == '__main__':
    raise SystemExit(main())
