#!/usr/bin/env python3
"""Full E(3) distance bound from a genuine own-fixed complete activity report.

Use the unchanged full geometry and exact activity combiners to revalidate
already paid same-field witnesses. Their scalar reports must match byte-value
JSON data; no new moment leaf, nonlinear tail flow or continuous interval box
is evaluated. Source acceptance is still executed with its original checks.
The new rational step needs only Re(A3), the actual cap and full R/sigma/D.
It keeps the original time domain and compares t=1/2 or t=1 with t=0.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
SCHEMA = 'genuine-own-fixed-complete-third-activity-full-E3-bound-v1'
SOURCE_KIND = 'accepted_original_support_qr_anchor_fixed_metric_actual_dn_physical_height'
PINS = {
    'qr_fixed_activity_entry.py':
        'f815215818a527121b2428900b2c5f67cc76c8197e40ffd56015a1e28792ff43',
    'qr_fixed_geometry_entry.py':
        'f7d03306323bf11f5ab83e2e22926932c7aff0322621ec94d413383c286fdef0',
    'third_activity_two_time_bound.py': 'd45196961ffe353e66fdbc1ffded53143f774a7d231bf7d5740f15b3f54826d8',
}
COMPONENTS = (
    'upper_prefix_and_cut','lower_reflected_prefix_and_cut','central_cylinder',
    'upper_complete_finite_tail','lower_reflected_complete_finite_tail',
    'upper_deep_collar','lower_reflected_deep_collar',
    'upper_rotational_inner_annulus','lower_reflected_rotational_inner_annulus',
    'upper_cartesian_marker_disk','lower_cartesian_marker_disk')


def ref(path):
    path = Path(path).resolve()
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for part in iter(lambda:stream.read(1024*1024),b''):
            h.update(part)
    return dict(path=str(path),sha256=h.hexdigest())


def checked(item):
    if ref(item['path']) != item:
        raise ValueError('An actual complete witness changed: '+item['path'])
    return json.loads(Path(item['path']).read_text())


def pin_sources():
    result = {}
    for name,digest in PINS.items():
        value = ref(HERE/name)
        if value['sha256'] != digest:
            raise ValueError('A full E(3) source requires a new explicit version: '+name)
        result[name] = value
    return result


def theorem():
    path = HERE/'third_activity_two_time_bound.py'
    spec = importlib.util.spec_from_file_location('_own_fixed_two_time_E3',path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def describe():
    sources = pin_sources()
    math = theorem()
    return dict(schema=SCHEMA,source=ref(__file__),source_dependencies=sources,
        exact_algebra=math.source_contract(),source_kind=SOURCE_KIND,
        required_components=list(COMPONENTS),
        exact_time_witness_set=['1/2','1'],time_range_modified=False,
        accepts_only_true_complete_own_fixed_reports=True,
        accepted_actual_input_supplied=False,
        actual_field_or_geometry_or_metric_or_E3_bound_certified=False)


def validate_symmetry_and_cap(state,activity,whole,definition):
    """Structural C3/z proof uses complete frozen providers, never a sample."""
    geo = state['geometry']
    gate = state['gate']
    atlas = definition['complete_atlas_definition']
    if (atlas['source_kind'] != SOURCE_KIND
            or atlas['source_model_kind'] != geo.reader.model.KIND
            or atlas['actual_fixed_source'] != gate['provenance']
            or atlas['canonical_R67_marker'] is not True
            or atlas['full_tail_mean_retained'] is not True
            or atlas['complete_saved_spectrum_retained'] is not True
            or whole['all_phase_continuous_C2_immersion_sphere'] is not True
            or whole['all_phase_embedding_and_reach_by_existing_positive_support_theorem'] is not True
            or whole['all_finite_tail_common_two_jets_and_deep_collar_retained'] is not True
            or whole['regular_Cartesian_disks_and_cap_boundary_two_jets_retained'] is not True):
        raise ValueError('The entire C3/z-reflected closed-atlas contract is missing')
    bundle = checked(whole['geometry_bundle'])
    spectrum = bundle['spectrum']
    planar,height = spectrum['planar_modes'],spectrum['height_modes']
    if (not planar or not height
            or any(type(m) is not int or (m-1)%3 for m in planar)
            or any(type(m) is not int or m%3 for m in height)):
        raise ValueError('The complete saved spectrum is not the actual C3 representation')
    marker = whole['canonical_marker']
    if (marker != definition['canonical_marker_metadata']
            or marker['symmetry_order'] != 3
            or marker['all_harmonics_retained_by_rational_function'] is not True
            or marker['boundary_cartesian_two_jet_exactly_zero'] is not True
            or whole['marker_source'] != definition['canonical_marker_source']):
        raise ValueError('The actual fixed full-harmonic marker changed')
    r,eps = Q(marker['radius_exact_binary']),Q(marker['amplitude_exact_binary'])
    b = Q(marker['first_cap_moment_divided_by_pi_exact'])
    if (r <= 0 or eps <= 0 or b != eps*r**5/140
            or b != Q(activity['fixed_marker_third_moment_divided_by_pi_exact'])):
        raise ValueError('The complete pair-of-caps third moment differs from its exact definition')
    return dict(
        complete_atlas_source=definition['own_fixed_atlas_source'],
        complete_original_atlas_source=atlas['original_atlas_source'],
        actual_fixed_geometry_providers=gate['providers'],
        complete_saved_planar_height_C3_spectrum_checked=True,
        C3_core_lift_cut_mean_and_phase_preserved_by_reviewed_source=True,
        upper_lower_complete_height_reflection_preserved_by_reviewed_source=True,
        cap_definition=marker,
        all_eleven_components=list(COMPONENTS),
        original_complete_geometry_proofs_reused=True,
        full_centered_third_tensor_identity='I3(alpha)=|A3 exp(3i alpha)+B3|^2/4',
        centroid_zero_and_Steiner_point_zero_by_C3_and_z_reflection=True,
        y_reflection_required_or_numerically_inferred=False,
        imaginary_activity_set_to_zero=False),b


def certify(args):
    deps = pin_sources()
    math = theorem()
    sys.path[:0] = [str(HERE),str(HERE.parent/'analytic')]
    import qr_fixed_activity_entry as activity_api
    geo = activity_api.geometry
    if ref(activity_api.__file__) != deps['qr_fixed_activity_entry.py']:
        raise ValueError('A different activity provider is already cached')
    source = ref(args.source_run)
    original_ref = ref(args.activity_report)
    original = checked(original_ref)
    state = activity_api.setup(SimpleNamespace(source_run=args.source_run),'combine')
    activity_api.require_activity(state,original,'combine')
    if (original['source_run'] != source
            or original['actual_source_kind'] != SOURCE_KIND
            or original['actual_fixed_source_verified'] is not True
            or original['source'] != deps['qr_fixed_activity_entry.py']):
        raise ValueError('Require this genuine own-fixed complete activity return')
    whole_ref = original['closed_geometry_report']
    whole = checked(whole_ref)
    geo.require_own(state,whole,'geometry')
    definition = checked(whole['actual_complete_map_definition'])
    geo.require_own(state,definition,'definition')
    start,end = map(Q,whole['phase_interval_exact'])
    if start != 0 or original['phase_interval_exact'] != whole['phase_interval_exact']:
        raise ValueError('The activity and complete geometry have different declared time ranges')
    math.two_time_factor(end)
    out = geo.scratch_out(state,args.outdir)
    out.mkdir(parents=True,exist_ok=False)

    # These are exactly the frozen scalar validation/recombination paths.
    # Repeated continuous integrals, leaf certification or field evaluation
    # are neither needed nor invoked. The original reports stay immutable.
    reproduced_geometry,code = geo.geometry(SimpleNamespace(
        source_run=Path(source['path']),
        cut_prefix_report=Path(whole['cut_prefix']['path']),
        placement_report=Path(whole['absolute_tail_placement']['path']),
        complete_original_certificate=Path(whole['complete_original_tail_certificate']['path']),
        complete_map_definition=Path(whole['actual_complete_map_definition']['path']),
        phase_end=end,outdir=out/'same-geometry-recheck'))
    if code != 0 or reproduced_geometry != whole:
        raise ValueError('The full geometry scalar/source recheck differs from its saved report')
    repro_activity_path = out/'same-activity-recheck.json'
    reproduced_activity,code = activity_api.combine(SimpleNamespace(
        source_run=Path(source['path']),
        prefix_moment_report=Path(original['prefix_moment_report']['path']),
        tail_flux_report=Path(original['tail_flux_report']['path']),
        closed_geometry_report=Path(whole_ref['path']),out=repro_activity_path))
    if code != 0 or reproduced_activity != original:
        raise ValueError('The exact full activity/source recombination differs from its saved report')
    symmetry,b = validate_symmetry_and_cap(
        dict(geometry=geo,gate=state),original,whole,definition)
    numbers = math.conditional_bound(
        activity_real_interval=original['whole_activity_third_real_interval_exact'],
        cap_moment_over_pi=b,
        radius_upper=whole['whole_radius_upper']['upper_exact'],
        support_lower=whole['whole_support_lower']['lower_exact'],
        initial_diameter_upper=whole['whole_diameter_upper']['upper_exact'],
        phase_end=end)
    paid = numbers['real_activity_interval_excludes_zero']
    if paid is not original['whole_activity_nonzero_certified']:
        raise ValueError('The original and new exact real-activity sign gates disagree')
    report = dict(schema=SCHEMA,
        status=('same_actual_own_fixed_full_E3_distance_positive_lower_bound_certified'
                if paid else 'same_actual_own_fixed_activity_enclosed_without_E3_separation'),
        source=ref(__file__),source_dependencies=deps,
        original_activity_report=original_ref,closed_geometry_report=whole_ref,
        actual_complete_map_definition=whole['actual_complete_map_definition'],
        exact_scalar_geometry_recheck=ref(out/'same-geometry-recheck/summary.json'),
        exact_scalar_activity_recheck=ref(repro_activity_path),
        unchanged_original_reports_verified_equal=True,
        source_run=source,actual_source_kind=SOURCE_KIND,
        own_fixed_source_contract=original['own_fixed_source_contract'],
        actual_fixed_gate_provenance=original['actual_fixed_gate_provenance'],
        final_physical_height_binding=original['final_physical_height_binding'],
        accepted_packet=original['accepted_packet'],geometry_bundle=original['geometry_bundle'],
        entire_mean=original['entire_mean'],physical_file=original['physical_file'],
        whole_activity_third_real_interval_exact=original['whole_activity_third_real_interval_exact'],
        cut_width_exact=original['cut_width_exact'],
        cylinder_total_length_exact_binary=original['cylinder_total_length_exact_binary'],
        canonical_marker=whole['canonical_marker'],
        phase_interval_exact=whole['phase_interval_exact'],
        phase_time_definition=whole['phase_time_definition'],
        complete_structure_and_symmetry=symmetry,
        rational_bound=math.encode(numbers),
        delta_E_definition='max_{t in [0,1]} inf_{A in E(3)} d_H(A F_t(M), F_0(M))',
        diameter_definition='D=diam F_0(M)',
        diameter_bound_origin='same actual complete all-phase diameter bound, hence valid also at t=0',
        delta_E_positive_certified=paid,
        delta_E_lower_exact=str(numbers['full_pose_Hausdorff_lower']),
        delta_E_over_initial_D_lower_exact=str(numbers['full_pose_Hausdorff_over_initial_diameter_lower']),
        original_time_domain_and_held_parameter_range_unchanged=True,
        witness_times_exact=['1/2','1'],witness_compared_to_initial_surface=True,
        particular_individual_witness_not_selected=True,
        fixed_pose_or_pose_search_used=False,
        imaginary_activity_assumed_zero=False,
        held_change_at_same_time_or_held_completion_claimed=False,
        whole_metric_or_fixed_g_limit_or_README_completion_claimed=False,
        old_numeric_activity_or_geometry_constants_imported=False,
        new_BVP_native_J_moment_integral_or_continuous_geometry_box_computed=False)
    # The original sources and complete witness references must still be the
    # same after both exact scalar/source rechecks.
    for item in (source,original_ref,whole_ref,whole['actual_complete_map_definition'],
                 original['prefix_moment_report'],original['tail_flux_report'],
                 original['physical_file'],original['geometry_bundle'],
                 original['entire_mean'],original['accepted_packet']):
        if ref(item['path']) != item:
            raise ValueError('A same-field complete input changed during revalidation')
    for item in whole['source_dependencies']:
        if ref(item['path']) != item:
            raise ValueError('A bound whole-geometry proof provider changed')
    for path,digest in original['original_prefix_source_hashes'].items():
        if ref(path)['sha256'] != digest:
            raise ValueError('A bound complete prefix moment proof source changed')
    if pin_sources() != deps:
        raise ValueError('The full E(3) producer changed during revalidation')
    (out/'summary.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(status=report['status'],report=ref(out/'summary.json'),
        delta_E_lower_exact=report['delta_E_lower_exact'],
        delta_E_over_initial_D_lower_exact=report['delta_E_over_initial_D_lower_exact'])),flush=True)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action',required=True)
    commands.add_parser('describe')
    item = commands.add_parser('certify')
    for name in ('source-run','activity-report','outdir'):
        item.add_argument('--'+name,type=Path,required=True)
    args = parser.parse_args()
    if args.action == 'describe':
        print(json.dumps(describe(),indent=2,allow_nan=False),flush=True)
    else:
        certify(args)


if __name__ == '__main__':
    main()

