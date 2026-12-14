#!/usr/bin/env python3
"""Pure complete R715 reference-centred R711 normal-chain attribution.

All original normal snapshots, Phase I, full geometry/metric/history and
source/model guards remain. Raw quadrature closure and the centred root
equation have separate own-point records. A complete physical sixjet lift is
mandatory; working radial identity is never asserted. No F/J, root, integral
or scientific array is recomputed by this pure reader.
"""
from pathlib import Path as _routine_path_v4
import importlib.util as _routine_loader_v4
_routine_spec_v4 = _routine_loader_v4.spec_from_file_location("_resume_20261126_material_formulas", _routine_path_v4(__file__).with_name("shared_actions_routines.py"))
_routine_formulas_v4 = _routine_loader_v4.module_from_spec(_routine_spec_v4)
_routine_spec_v4.loader.exec_module(_routine_formulas_v4)
import argparse
import ast
import hashlib
from fractions import Fraction
import importlib.util
import sys
import textwrap
import json
import math
from pathlib import Path


DRIVER_SHA = "549ca0f7cd038abc278a5ec20580f79609bae8328ba090e15a41e19133d8b3ee"
REPORT_SCHEMA = "complete-fixed-fejer-r728-demanded-SO3-QP-v1"


OPERATOR_SCHEMA = "complete-fixed-fejer-r728-detached-meridian-normal-layer-v1"
ROOT_SNAPSHOT_SCHEMA = "actual-fixed-fejer-immutable-point-current-point-snapshot-v1"
ROOT_SNAPSHOT_KEYS = ('current_full_point_sha256', 'endpoint_root_policy', 'normal_stage_count', 'exact_normal_step_nodes', 'actual_normal_step_carriers_binary64_hex', 'common_partition_for_all_angles_and_free_points', 'per_angle_adaptive_normal_partition', 'current_cached_angle_roots', 'current_all_grid_angle_roots_available', 'current_all_grid_second_angular_jets_available', 'current_maximum_endpoint_residual', 'current_maximum_dimensionless_control_norm', 'current_maximum_physical_z_norm', 'current_maximum_gamma_axis_norm', 'current_maximum_first_angular_endpoint_residual', 'current_maximum_second_angular_endpoint_residual', 'endpoint_counts', 'actual_normal_counts', 'last_root_failure', 'normal_lift_last_summary', 'numerical_Newton_iterations_differentiated', 'complete_uniform_IFT_conditions_verified', 'complete_continuous_root_branch_certified', 'endpoint_root_error_enclosed', 'stationary_KKT_selection_used', 'continuous_horizontal_ODE_solution_claimed', 'final_implicit_J_uses_all_normal_stage_equations', 'previous_normal_frame_full_parameter_chain_retained', 'original_zero_control_target_full_parameter_chain_retained', 'implicit_control_dimension', 'normal_increment_dimension', 'implicit_dimension_per_stage', 'complete_first_angular_implicit_dimension', 'complete_second_angular_implicit_dimension', 'current_reference_calibration', 'analytic_stage_jacobian', 'analytic_normal_frame', 'detached_closure_value_reuse')

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def canonical(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
        allow_nan=False).encode()).hexdigest()


def load_pins(path):
    values = [ast.literal_eval(node.value) for node in ast.parse(path.read_text()).body
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'SOURCE_PINS'
            for t in node.targets)]
    if len(values) != 1:
        raise ValueError('One complete literal source registry is required')
    return values[0]




def read_frame_reuse_policy(path):
    """Evaluate the complete explicitly source-bound pure C1 policy and AST overrides."""
    tree = ast.parse(Path(path).read_text())
    names = {'SCHEMA','ORIGINAL_CENTERED_SOURCE','METHOD_AST','ANALYTIC_STAGE_SOURCE_SHA256',
        'METHOD_SOURCE_OVERRIDES','CLOSURE_VALUE_SOURCE_SHA256','ANALYTIC_FRAME_SOURCE_SHA256'}
    functions = {'sha','definition','_new_counts','canonical','_ast_value','complete_method_ast'}
    body = []
    seen_names,seen_functions = set(),set()
    for node in tree.body:
        if isinstance(node,ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0],ast.Name):
            name = node.targets[0].id
            if name in names:
                ast.literal_eval(node.value)
                body.append(node)
                seen_names.add(name)
        if isinstance(node,ast.FunctionDef) and node.name in functions:
            body.append(node)
            seen_functions.add(node.name)
    if seen_names != names or seen_functions != functions:
        raise ValueError('The complete source-bound C1 policy is not independently readable')
    namespace = dict(Path=Path,hashlib=hashlib,json=json,math=math,ast=ast,textwrap=textwrap,__file__=str(path))
    exec(compile(ast.Module(body=body,type_ignores=[]),'<bound pure C1 policy>','exec'),namespace)
    return namespace['definition'](),set(namespace['_new_counts']())


def frame_reuse_binding(report,model,roles,helper_path):
    return _routine_formulas_v4.reader_frame_reuse_binding(canonical, read_frame_reuse_policy, sha, report, model, roles, helper_path)


def frame_reuse_metadata(value,model,roles,binding):
    return _routine_formulas_v4.reader_frame_reuse_metadata(canonical, math, value, model, roles, binding)



def read_detached_matrix_policy(path):
    """Read the whole pinned helper's explicitly selected pure stdlib interface."""
    tree = ast.parse(Path(path).read_text())
    names = {'SCHEMA','FRAME_C1_SOURCE_SHA256','ORIGINAL_C1_OPERATOR_SOURCE_SHA256',
        'BASE_SOURCE_SHA256','PHASES','NORMAL_COUNTER_KEYS','ANALYTIC_STAGE_SOURCE_SHA256'}
    wanted = {'sha','canonical','definition','_new_counts','_plain_copy','_valid_digest',
        '_finite_nonnegative','_validated_counts','validate_metadata'}
    body,seen_names,seen_functions = [],set(),set()
    for node in tree.body:
        if isinstance(node,ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0],ast.Name):
            name = node.targets[0].id
            if name in names:
                ast.literal_eval(node.value)
                body.append(node)
                seen_names.add(name)
        if isinstance(node,ast.FunctionDef) and node.name in wanted:
            body.append(node)
            seen_functions.add(node.name)
    if seen_names != names or seen_functions != wanted:
        raise ValueError('Keep the complete source-bound detached-matrix pure policy and validator')
    namespace = dict(Path=Path,hashlib=hashlib,json=json,math=math,__file__=str(path))
    exec(compile(ast.Module(body=body,type_ignores=[]),'<bound pure detached-matrix metadata>','exec'),namespace)
    return namespace['definition'](),namespace['validate_metadata']


def detached_matrix_binding(report,model,roles,path):
    return _routine_formulas_v4.reader_detached_matrix_binding(canonical, read_detached_matrix_policy, sha, report, model, roles, path)


def read_adjacent_frame_policy(path):
    """Read only the complete pinned helper's pure standard-library interface."""
    tree=ast.parse(Path(path).read_text())
    names={'SCHEMA','FRAME_C1_SOURCE_SHA256','STAGE_MATRIX_SOURCE_SHA256',
        'PARENT_OPERATOR_SOURCE_SHA256','BASE_SOURCE_SHA256','COUNTER_KEYS','ANALYTIC_STAGE_SOURCE_SHA256'}
    wanted={'sha','canonical','definition','_copy','_digest','validate_metadata'}
    body=[];seen_names=set();seen_functions=set()
    for node in tree.body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
            name=node.targets[0].id
            if name in names:
                ast.literal_eval(node.value);body.append(node);seen_names.add(name)
        if isinstance(node,ast.FunctionDef) and node.name in wanted:
            body.append(node);seen_functions.add(node.name)
    if seen_names!=names or seen_functions!=wanted:
        raise ValueError('Retain the entire source-bound adjacent-frame pure contract')
    namespace=dict(Path=Path,hashlib=hashlib,json=json,math=math,__file__=str(path))
    exec(compile(ast.Module(body=body,type_ignores=[]),'<bound adjacent-frame metadata>','exec'),namespace)
    return namespace['definition'](),namespace['validate_metadata']


def adjacent_frame_binding(report,model,roles,path):
    return _routine_formulas_v4.reader_adjacent_frame_binding(canonical, read_adjacent_frame_policy, sha, report, model, roles, path)


def transferred_envelope_binding(topic,report,model,roles,driver):
    return _routine_formulas_v4.reader_transferred_envelope_binding(DRIVER_SHA, importlib, load_pins, sha, sys, topic, report, model, roles, driver)


def material_envelope_binding(topic, report, roles, driver):
    """Bind the new finite responsibility and working-row policy without scientific recomputation."""
    return _routine_formulas_v4.reader_material_envelope_binding(canonical, importlib, load_pins, sha, sys, topic, report, roles, driver)

def calibration_snapshot(value, point=None, definition=None):
    """Only own-point recorded raw/centred maxima; missing values stay missing."""
    return _routine_formulas_v4.reader_calibration_snapshot(math, value, point, definition)


def centering_binding(report, model, roles):
    """Pure source/model/original-point binding; no reference integral is recomputed."""
    return _routine_formulas_v4.reader_centering_binding(canonical, report, model, roles)


def calibration_metadata(value, model, roles):
    """Bind actual frozen batches and own-point lift statistics without raw recomputation."""
    return _routine_formulas_v4.reader_calibration_metadata(calibration_snapshot, canonical, math, value, model, roles)


def normal_dimensions(value, model=None):
    """Pure exact-node and dimensional contract; no normal root is evaluated."""
    return _routine_formulas_v4.reader_normal_dimensions(Fraction, value, model)


def endpoint_roots(value):
    """This actual point only; no old KKT snapshot or other point is substituted."""
    return _routine_formulas_v4.reader_endpoint_roots(OPERATOR_SCHEMA, ROOT_SNAPSHOT_KEYS, ROOT_SNAPSHOT_SCHEMA, calibration_snapshot, normal_dimensions, value)

def bind_snapshots(value, model, roles):
    """Bind every stored short readout to this exact operator/model, without filling gaps."""
    return _routine_formulas_v4.reader_bind_snapshots(OPERATOR_SCHEMA, ROOT_SNAPSHOT_SCHEMA, bind_snapshots, calibration_snapshot, canonical, endpoint_roots, normal_dimensions, value, model, roles)


def bind_literal_input(topic, report, model, roles, profile):
    """Pure binding of this supported reference, its WHOLE seed and 18 literal words."""
    return _routine_formulas_v4.reader_bind_literal_input_20(importlib, sha, sys, topic, report, model, roles, profile)


def supported_seed_binding(report, model, roles, frozen_input, profile):
    """Check one complete seed identity through report, normal layer, base and input."""
    return _routine_formulas_v4.read_fixed_fejer_r728_demanded_report_supported_seed_binding(canonical, report, model, roles, frozen_input, profile)


def supported_seed_metadata(value, model, roles, supported):
    """The complete pure reader with R728 polarity, actual R726 mean and retained R725 radial plan."""
    return _routine_formulas_v4.reader_supported_seed_metadata(Path, __file__, importlib, sha, sys, value, model, roles, supported)

def endpoint_metadata(value, model, source_by_role, working_evaluation, supported, frame_binding):
    """Actual current/all-attempted scopes and the FULL selected finite-chain model."""
    return _routine_formulas_v4.reader_endpoint_metadata(calibration_metadata, canonical, endpoint_roots, frame_reuse_metadata, normal_dimensions, supported_seed_metadata, value, model, source_by_role, working_evaluation, supported, frame_binding)

def statistic(value, profile):
    return _routine_formulas_v4.reader_statistic(endpoint_roots, value, profile)


def geometric(value, *, envelope_check):
    return _routine_formulas_v4.reader_geometric(math, value, envelope_check=envelope_check)


def direction(value, profile, *, envelope_check, envelope_row_check):
    phase = value['phase']
    if phase not in ('metric', 'restoration'):
        raise ValueError('The complete report used an undeclared scientific phase')
    rows = value['complete_selected_inequalities']
    checked_rows = envelope_row_check(rows,value.get('starting_geometry'))
    if (rows.get('no_original_row_removed') is not True
            or rows['original_prefix_rows']+rows['appended_amplitude_rows']+rows['appended_envelope_rows'] != rows['selected_rows']
            or rows.get('known_geometry_and_amplitude_prefix_rows') != rows['original_prefix_rows']+rows['appended_amplitude_rows']
            or rows.get('envelope_rows_start_index') != rows['known_geometry_and_amplitude_prefix_rows']
            or rows.get('known_prefix_rewritten') is not False
            or len(rows['rows']) != rows['selected_rows']):
        raise ValueError('A full selected geometry/amplitude prefix was dropped or miscounted')
    if phase == 'restoration':
        quadratic = value['quadratic_model']
        if (quadratic.get('all_original_rows_retained') is not True
                or quadratic.get('physical_feasibility_inferred_from_slack') is not False
                or quadratic['original_rows'] != rows['selected_rows']):
            raise ValueError('Do not drop any typed row or interpret slack as physical feasibility')
    qp = value['qp']
    result = dict(index=value['index'], serial=value['serial'], phase=phase,
        accepted=value['accepted'], accepted_alpha=value.get('accepted_alpha'),
        damping=value['actual_damping'], damping_after=value.get('damping_after_direction'),
        qp_status=qp['status'], actual_advances=qp['advances'],
        final_face_projected_gradient_norm=qp.get('final_face_projected_gradient_norm'),
        qp_tolerance=qp.get('gradient_tolerance'),
        active_face_rows=qp.get('active_face', {}).get('active_rows'),
        active_face_indices=qp.get('active_face', {}).get('active_indices'),
        actual_operator_products=qp.get('operator_products'),
        maximum_linear_violation=qp.get('maximum_linear_violation'),
        material_envelope_rows=checked_rows,
        original_geometry_rows=rows['original_prefix_rows'],
        amplitude_rows=rows['appended_amplitude_rows'], envelope_rows=rows['appended_envelope_rows'],
        known_geometry_and_amplitude_prefix_rows=rows['known_geometry_and_amplitude_prefix_rows'],
        known_prefix_bytes=rows['known_prefix_bytes'],known_prefix_rewritten=False,
        total_rows=rows['selected_rows'],
        row_cache_bytes=rows['row_cache_bytes'],
        duplicate_prefix_cache_bytes=rows.get('duplicate_prefix_cache_bytes'),
        actual_QP_seconds=value.get('actual_QP_seconds'),
        actual_complete_direction_seconds=value['seconds'],
        actual_QP_operator_counts=value.get('actual_QP_operator_counts'),
        actual_complete_direction_operator_counts=value.get('actual_complete_direction_operator_counts'),
        starting_statistics=statistic(value['starting_statistics'],profile),
        starting_geometry=geometric(value['starting_geometry'], envelope_check=envelope_check),
        accepted_statistics=statistic(value.get('accepted_statistics'),profile),
        accepted_geometry=geometric(value.get('accepted_geometry'), envelope_check=envelope_check),
        maximum_selected_linear_physical_g=value.get('maximum_selected_linear_physical_g'),
        old_actual_positive_physical_g=value['old_actual_maximum_positive_physical_g'],
        computed_common_slack=value.get('computed_common_slack'),
        common_slack_is_true_feasibility=False,
        trial_count=len(value['trials']))
    if value.get('accepted_bundle') is not None:
        result['accepted_bundle_sha256'] = value['accepted_bundle']['sha256']
    trials = []
    for trial in value['trials']:
        if trial.get('accepted') and trial.get('full_true_geometry_read') is not True:
            raise ValueError('No numerical trial may be accepted without its complete true-field geometry')
        if phase == 'metric' and trial.get('accepted') and (
                trial.get('actual_Phi_descent') is not True
                or not geometric(trial.get('full_geometry'), envelope_check=envelope_check)['true_finite_geometry_feasible']):
            raise ValueError('A metric direction must have actual same-objective descent and true geometry')
        if phase == 'restoration' and trial.get('accepted') and not (
                isinstance(trial.get('actual_positive_physical_g'), (int, float))
                and trial['actual_positive_physical_g'] < value['old_actual_maximum_positive_physical_g']):
            raise ValueError('A restored trial needs real physical violation decrease, independently of tau')
        trials.append(dict(index=trial['index'], alpha=trial['alpha'], accepted=trial['accepted'],
            actual_Phi_descent=trial.get('actual_Phi_descent'),
            actual_positive_physical_g=trial.get('actual_positive_physical_g'),
            full_true_geometry_read=trial.get('full_true_geometry_read'),
            true_finite_geometry_feasible=trial.get('physically_feasible'),
            domain_feasible=trial.get('domain_feasible'),
            statistics=statistic(trial.get('statistics'),profile),
            full_geometry=geometric(trial.get('full_geometry'), envelope_check=envelope_check),
            endpoint_roots=endpoint_roots(trial.get('endpoint_roots')),
            actual_seconds=trial.get('actual_seconds'), actual_read_error=trial.get('actual_read_error')))
    result['trials'] = trials
    return result





def extra_bindings(report,topic,driver,envelope_binding):
    answer={}
    for role,function in (('analytic_J3_binding','read_actual'),('root_packets','validate_entry_report'),
                          ('batched_geometry_binding','bind_report')):
        relative,expected=load_pins(driver)[role];path=topic/relative
        if sha(path)!=expected:raise ValueError('Changed complete entry helper: '+role)
        spec=importlib.util.spec_from_file_location('_entry_pure_'+expected,path)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        fn=getattr(module,function)
        if role=='analytic_J3_binding':
            chart=module.independent_chart_binding
            if sha(chart.__code__.co_filename)!=expected:raise ValueError('Changed complete chart binding')
            answer['independent_fixed_target']=chart(report,envelope_binding)
        if sha(fn.__code__.co_filename)!=expected:raise ValueError('Changed actual pure entry function')
        if role=='batched_geometry_binding':
            answer[role],answer['full_geometry_check']=fn(report,
                source_by_role=report['source_sha256_by_role'],
                geometry_source=topic/load_pins(driver)['geometry'][0])
            continue
        answer[role]=(fn(report,roles=report['source_sha256_by_role'],source_directory=path.parent)
            if role=='analytic_J3_binding' else fn(report,reread_packets=True,reread_arrays=True))
    return answer


def mathematical_progress_binding(report,topic,driver):
    return _routine_formulas_v4.reader_mathematical_progress_binding(DRIVER_SHA, importlib, load_pins, sha, sys, report, topic, driver)


def read_report(repo, report_path, *, verify_final_bundle=False):
    topic = Path(repo).resolve()/'topics/visible-flex-larger-amplitude'
    driver = topic/'scripts/resume_20261126/fullclosed_fixed_fejer_r728_demanded_qp.py'
    if sha(driver) != DRIVER_SHA:
        raise ValueError('The complete actual driver body differs from the bound source')
    report = json.loads(Path(report_path).read_text())
    if report.get('schema') != REPORT_SCHEMA or report.get('source_sha256') != DRIVER_SHA:
        raise ValueError('This reader accepts only its complete actual SO3 report; no old schema relabeling')
    for role, (relative, expected) in load_pins(driver).items():
        if report['source_sha256_by_role'].get(role) != expected or sha(topic/relative) != expected:
            raise ValueError('The actual complete source role changed: '+role)
    model = report['representation']
    fixed = report['fixed_scalar_metric']
    base_model = model['base_complete_model']
    reference = base_model['complete_axisymmetric_reference_model']
    profile = reference['fixed_scalar_metric_identity_sha256']
    roles = report['source_sha256_by_role']
    frame_binding = frame_reuse_binding(report,model,roles,topic/load_pins(driver)['frame_C1'][0])
    matrix_binding,matrix_read = detached_matrix_binding(report,model,roles,topic/load_pins(driver)['stage_matrices'][0])
    adjacent_binding,adjacent_read = adjacent_frame_binding(report,model,roles,topic/load_pins(driver)['adjacent_matrices'][0])
    envelope_binding,envelope_check,envelope_row_check = material_envelope_binding(topic,report,roles,driver)
    transfer_binding,prior_final_seed = transferred_envelope_binding(topic,report,model,roles,driver)
    extra=extra_bindings(report,topic,driver,envelope_binding)
    envelope_check.full_geometry_check=extra['full_geometry_check']
    independent_target=extra['independent_fixed_target']
    if (canonical(model) != report['model_identity_sha256']
            or canonical(base_model) != model['base_model_identity_sha256']
            or model['source_sha256'] != roles['endpoint']
            or model['base_source_sha256'] != roles['meridian']
            or base_model['source_sha256'] != roles['meridian']
            or model['base_schema'] != base_model['schema']
            or base_model['initial_reference_bundle_sha256'] != report['bundle_sha256']
            or canonical(reference) != base_model['initial_reference_model_identity_sha256']
            or canonical(reference['fixed_scalar_profile_definition']) != profile
            or fixed['exact_profile_definition'] != reference['fixed_scalar_profile_definition']
            or model['fixed_scalar_profile_definition'] != reference['fixed_scalar_profile_definition']
            or base_model['fixed_scalar_profile_definition'] != reference['fixed_scalar_profile_definition']
            or report['independent_reference_binding']['reference_model_identity_sha256'] != canonical(reference)
            or report['independent_reference_binding']['fixed_scalar_metric_identity_sha256'] != profile
            or reference['source_sha256'] != roles['reference']
            or fixed['identity_sha256'] != profile
            or canonical(fixed['exact_profile_definition']) != profile
            or fixed.get('target_fixed_before_first_direction') is not True
            or fixed.get('target_recomputed_from_current_field') is not False
            or fixed.get('moving_mean_projection') is not False
            or fixed.get('all_metric_mean_constraints_retained') is not True
            or model['fixed_scalar_metric_identity_sha256'] != profile
            or base_model['fixed_scalar_metric_identity_sha256'] != profile
            or model.get('radial_Gram_error_identically_zero') is not False
            or model.get('accurate_zero_root_radial_Gram_error_identically_zero') is not True
            or model.get('mathematical_field_definition_requires_exact_implicit_root') is not True
            or model.get('implicit_root_is_not_a_new_independent_free_field') is not True
            or model.get('all_current_free_core_coefficients_retained') is not True
            or model.get('all_original_rotation_variables_retained') is not True
            or model.get('current_height_free') is not True
            or report.get('radial_metric_error_identically_zero') is not False
            or report.get('accurate_zero_root_radial_metric_identity') is not True
            or report.get('radial_Gram_uses_complete_hprime_Delta') is not True
            or report.get('numerical_radial_Gram_row_retained') is not True
            or report.get('endpoint_implicit_J_separate_from_Newton') is not True):
        raise ValueError('Keep the exact fixed target and full WORKING physical lift in every numerical Gram row')
    centered_binding = centering_binding(report,model,roles)
    frozen_input, moment_identity = bind_literal_input(topic,report,model,roles,profile)
    supported = supported_seed_binding(report,model,roles,frozen_input,profile)
    if (model.get('schema') != OPERATOR_SCHEMA
            or model.get('frozen_moment_Q_definition') != frozen_input['definition']
            or model.get('frozen_moment_Q_definition_identity_sha256') != moment_identity
            or report.get('frozen_moment_Q_definition_identity_sha256') != moment_identity
            or model.get('moment_Q_recomputed_from_current_field') is not False
            or model.get('moment_Q_is_an_exact_integral_inverse_claimed') is not False
            or report.get('moment_Q_recomputed_from_current_free_point') is not False
            or report.get('old_zero_field_or_root_certificate_inherited') is not False
            or model.get('historical_original_three_root_algorithm_source_sha256') != roles['moment_original_endpoint']):
        raise ValueError('Do not replace, recompute or relabel the fixed moment-Q mathematical control input')
    working = report['working_evaluation']
    if (working.get('fixed_moment_Q_definition_identity_sha256') != moment_identity
            or working.get('old_endpoint_coordinate_ball_certificate_inherited') is not False):
        raise ValueError('The new coordinate ball has its own declared scope and no inherited old certificate')
    count,nodes = normal_dimensions(model)
    normal_dimensions(report,model)
    normal_dimensions(working,model)
    if (working['exact_relative_bubble_nodes'] != model['exact_relative_bubble_nodes']
            or working['exact_relative_gamma_nodes'] != model['exact_relative_gamma_nodes']
            or working['endpoint_root_policy'] != model['root_normal_policy']
            or float(working['endpoint_root_policy']['control_radius']).hex() != model['root_control_radius_hex']
            or working.get('quadrature_error_enclosed') is not False
            or working.get('root_error_enclosed') is not False
            or working.get('evaluation_refinement_changes_exact_target') is not False):
        raise ValueError('The actual numerical normal-root/evaluation policy is not an error enclosure')
    for container in (model,report):
        for key in ('stationary_KKT_selection_used','continuous_horizontal_ODE_solution_claimed',
                    'per_angle_adaptive_normal_partition'):
            if container.get(key) is not False:
                raise ValueError('This fixed-plane numerical field cannot claim '+key)
        if container.get('common_partition_for_all_angles_and_free_points') is not True:
            raise ValueError('Every actual angle/candidate must use the SAME complete exact partition')
        if any(key in container for key in ('KKT_dimension','selected_KKT_stationary_branch','implicit_control_cost')):
            raise ValueError('A normal-plane field cannot retain a stationary-KKT dimension or cost label')
    if (model.get('normal_partition_is_part_of_selected_field_definition') is not True
            or model.get('fixed_finite_normal_planes_are_distinct_selection') is not True
            or report.get('normal_auxiliary_nodes_are_physical_flex') is not False
            or report.get('normal_selection_changes_fixed_g') is not False
            or report.get('numerical_normal_stage_iterations_differentiated') is not False
            or report.get('final_implicit_J_uses_all_normal_stage_equations') is not True
            or report.get('previous_normal_frame_full_parameter_chain_retained') is not True
            or report.get('original_zero_control_target_full_parameter_chain_retained') is not True):
        raise ValueError('Keep the common finite selection and its COMPLETE upstream implicit derivative chain')
    if report.get('final_reference_centred_closure_is_separately_checked') is not True:
        raise ValueError('A normalized stage residual cannot replace the final complete centred closure tolerance')
    snapshot_count = bind_snapshots(report,model,roles)
    seed = report.get('direct_base_seed')
    if seed is not None and (seed.get('actual_base_model_identity_sha256') != canonical(base_model)
            or seed.get('all_original_variables_copied') is not True
            or seed.get('old_Phi_or_certificates_inherited') is not False):
        raise ValueError('An original-variable seed changes the physical field and needs a fresh baseline')
    norm = report['coordinate_norm']
    if canonical({key: value for key, value in norm.items() if key != 'norm_identity_sha256'}) != norm['norm_identity_sha256']:
        raise ValueError('The actual full new coordinate norm identity changed')
    initial, final = statistic(report.get('initial'),profile), statistic(report.get('final_statistics'),profile)
    if initial is not None and final is not None:
        for key in ('p', 'epsilon', 'scale', 'normalization'):
            if initial[key] != final[key]:
                raise ValueError('Never subtract Phi from different target definitions or positive measures')
    metrics = [direction(value,profile, envelope_check=envelope_check, envelope_row_check=envelope_row_check) for value in report.get('metric_directions', [])]
    restoration = [direction(value,profile, envelope_check=envelope_check, envelope_row_check=envelope_row_check) for value in report.get('restoration_directions', [])]
    final_geometry = geometric(report.get('final_geometry'), envelope_check=envelope_check)
    if report.get('complete') is True:
        if final is None or final_geometry is None:
            raise ValueError('A complete actual budget needs the final full field read')
        if bool(report.get('final_true_sampled_geometry_feasible')) != final_geometry['true_finite_geometry_feasible']:
            raise ValueError('A common slack or partial screen was mistaken for final physical feasibility')
        if report['actual_metric_directions'] != len(metrics) or report['actual_restoration_directions'] != len(restoration):
            raise ValueError('Only actual complete recorded directions count')
        if verify_final_bundle:
            path = Path(report['final_bundle'])
            if sha(path) != report['final_bundle_sha256']:
                raise ValueError('The actual returned full SO3 bundle differs from the source report')
    metadata = report.get('latest_operator_metadata', {})
    endpoint = endpoint_metadata(metadata, model, roles, working, supported, frame_binding)
    failed_initial = report.get('actual_initial_read_error') is not None
    if failed_initial and (report.get('complete') is True
            or report.get('initial_failed_candidate_is_not_an_accepted_field') is not True
            or metrics or restoration or report.get('final_bundle_sha256') is not None):
        raise ValueError('An initial endpoint/field-read failure is not a completed or accepted candidate')
    if report.get('complete') is True and endpoint is None:
        raise ValueError('A complete zero-closure budget needs its actual endpoint diagnostics')
    return dict(schema='actual-fixed-fejer-r728-demanded-SO3-readout-v1',
        mathematical_observation=mathematical_progress_binding(report,topic,driver),
        reader_sha256=sha(__file__), report_path=str(Path(report_path).resolve()),
        report_sha256=sha(report_path), report_bytes=Path(report_path).stat().st_size,
        actual_driver_sha256=DRIVER_SHA, actual_source_commit=report['source_commit'],
        workflow_trigger_commit=report.get('workflow_trigger_commit'),
        github_run_id=report.get('github_run_id'), complete=report.get('complete') is True,
        initial_reference_bundle_sha256=report['bundle_sha256'],
        model_identity_sha256=report['model_identity_sha256'],
        reference_centering=centered_binding,analytic_stage_jacobian=extra['analytic_J3_binding'],
        analytic_normal_frame=extra['analytic_J3_binding']['analytic_normal_frame'],
        detached_closure_value_reuse=extra['analytic_J3_binding']['detached_closure_value_reuse'],
        detached_meridian_value_reuse=extra['analytic_J3_binding']['detached_meridian_value_reuse'],
        mutable_evaluation_progress_not_used_as_scientific_input=True,
        normal_root_packets=extra['root_packets'],
        normal_frame_C1_binding=frame_binding,
        detached_stage_matrix_binding=matrix_binding,
        detached_stage_matrix_diagnostics=matrix_read(metadata),
        adjacent_normal_frame_matrix_binding=adjacent_binding,
        adjacent_normal_frame_matrix_diagnostics=adjacent_read(metadata),
        material_envelope_binding=envelope_binding,
        batched_geometry_binding=extra['batched_geometry_binding'],
        independent_fixed_target_binding=independent_target,
        actual_fixed_reference_input_binding=independent_target['actual_fixed_recipe_input_binding'],
        predeclared_mathematical_target_identity_sha256=independent_target['mathematical_target_identity_sha256'],
        predeclared_new_fixed_fejer_target=True,
        historical_literal_requests_reinterpreted_not_same_physical_points=True,
        previous_target_completion_or_unknown_typed_history_reconstructed=False,
        material_envelope_transfer=transfer_binding,
        prior_envelope_final_variable_seed=prior_final_seed,
        initial_full_variable_point_sha256=report['initial_full_variable_point_sha256'],
        material_envelope_diagnostics=envelope_binding['actual_metadata'],
        normal_frame_C1_diagnostics=None if endpoint is None else endpoint['normal_frame_C1_reuse'],
        reference_calibration_diagnostics=None if endpoint is None else endpoint['reference_calibration'],
        base_model_identity_sha256=model['base_model_identity_sha256'],
        supported_unit_seed_definition=supported['definition'],
        supported_unit_seed_identity_sha256=supported['identity_sha256'],
        supported_unit_seed_binding=supported['binding'],
        seed_diagnostics=None if endpoint is None else endpoint['fixed_supported_unit_seed'],
        seed_mean_inverse_is_not_current_normal_control_inverse_certificate=True,
        old_independent_base_checkpoint_relabelled=False,
        actual_endpoint_source_sha256=roles['endpoint'],
        actual_base_source_sha256=roles['meridian'],
        moment_input_binding_mode=report['moment_input_binding_mode'],
        actual_reference_initial_full_point_sha256=report['actual_reference_initial_full_point_sha256'],
        actual_bound_current_point_snapshot_count=snapshot_count,
        snapshot_values_backfilled_from_other_points=False,
        implicit_control_dimension=6,normal_increment_dimension=3,implicit_dimension_per_stage=9,
        normal_stage_count=count,exact_normal_step_nodes=[str(v) for v in nodes],
        complete_first_angular_implicit_dimension=6*count,complete_second_angular_implicit_dimension=9*count,
        exact_relative_gamma_nodes=model['exact_relative_gamma_nodes'],
        stationary_KKT_selection_used=False,continuous_horizontal_ODE_solution_claimed=False,
        common_partition_for_all_angles_and_free_points=True,per_angle_adaptive_normal_partition=False,
        final_implicit_J_uses_all_normal_stage_equations=True,
        direct_base_seed=seed,
        frozen_moment_Q_definition=frozen_input['definition'],
        frozen_moment_Q_definition_identity_sha256=moment_identity,
        frozen_moment_Q_input_provenance=frozen_input['provenance'],
        frozen_moment_Q_input_record=report['frozen_moment_Q_input_record'],
        moment_Q_recomputed_from_current_free_point=False,
        old_zero_field_or_root_certificate_inherited=False,
        old_endpoint_coordinate_ball_certificate_inherited=False,
        new_zero_closure_seed_changes_physical_field=report['new_zero_closure_seed_changes_physical_field'],
        fixed_scalar_metric_identity_sha256=profile,
        independent_reference_binding=report['independent_reference_binding'],
        actual_new_initial_bundle_sha256=report.get('initial_new_bundle', {}).get('sha256'),
        actual_final_bundle_sha256=report.get('final_bundle_sha256'),
        initial=initial, final=final,
        initial_Phi=None if initial is None else initial['Phi'],
        final_Phi=None if final is None else final['Phi'],
        initial_max_relative_gram=None if initial is None else initial['max_relative_gram'],
        final_max_relative_gram=None if final is None else final['max_relative_gram'],
        initial_maximum_physical_g=(report.get('initial_geometry') or {}).get('maximum_physical_g'),
        final_maximum_physical_g=(report.get('final_geometry') or {}).get('maximum_physical_g'),
        final_finite_geometry_passed=None if final_geometry is None else final_geometry['true_finite_geometry_feasible'],
        actual_same_objective_change=None if initial is None or final is None else final['Phi']-initial['Phi'],
        old_parent_Phi_subtracted_from_new_field=False,
        initial_geometry=geometric(report.get('initial_geometry'), envelope_check=envelope_check), final_geometry=final_geometry,
        actual_metric_directions=metrics, actual_restoration_directions=restoration,
        actual_metric_direction_count=len(metrics), actual_restoration_direction_count=len(restoration),
        actual_accepted_metric_direction_count=sum(bool(v['accepted']) for v in metrics),
        actual_accepted_restoration_direction_count=sum(bool(v['accepted']) for v in restoration),
        final_damping=report.get('final_damping'), final_restoration_damping=report.get('final_restoration_damping'),
        coordinate_norm=norm, working_evaluation=working,
        endpoint_diagnostics=endpoint,
        actual_operator_counts=metadata.get('actual_field_counts'),
        actual_endpoint_counts=metadata.get('endpoint_counts'),
        actual_initial_read_error=report.get('actual_initial_read_error'),
        initial_endpoint_roots=endpoint_roots(report.get('initial_endpoint_roots')),
        initial_failed_candidate_is_not_an_accepted_field=report.get('initial_failed_candidate_is_not_an_accepted_field'),
        current_statistics=statistic(report.get('current'),profile),
        radial_metric_error_identically_zero_in_exact_definition=True,
        radial_identity_scope=report['radial_identity_scope'],
        numerical_radial_Gram_row_retained=True,
        radial_Gram_uses_complete_hprime_Delta=True,
        working_radial_metric_error_identically_zero=False,
        exact_radial_identity_requires_exact_reference_and_final_implicit_roots=True,
        raw_quadrature_defect_is_not_the_centred_root_residual=True,
        endpoint_implicit_J_separate_from_Newton=True,
        initial_position_counts=report['initial_permanent_position_counts'],
        final_position_counts=report.get('final_permanent_position_counts'),
        history=report['history'], stop_reason=report.get('stop_reason'),
        total_actual_seconds=report.get('total_actual_seconds'),
        initial_actual_setup_and_full_read_seconds=report.get('initial_actual_setup_and_full_read_seconds'),
        peak_rss_KiB=report.get('peak_rss_KiB'),
        sample_target_reached=report.get('sample_target_reached'),
        raw_scientific_arrays_recomputed=False, J_calls_by_reader=0, Jtranspose_calls_by_reader=0,
        continuous_metric_or_geometry_certified=False,
        complete_uniform_IFT_conditions_verified=False,
        complete_continuous_root_branch_certified=False,
        endpoint_root_error_enclosed=False, integration_error_enclosed=False,
        angular_root_jets_outward_enclosed=False,
        global_nonexistence_inferred_from_numerical_root_failure=False,
        refinement_convergence_claimed=False, closed_isometry_accepted=False,
        common_slack_residual_is_geometric_feasibility=False,
        quadrature_normalization_inverse_root_errors_certified=False,
        limitations=report.get('limitations', 'Actual incomplete numerical budget; no scientific success inferred'))


def main():
    return _routine_formulas_v4.reader_main(Path, __doc__, argparse, json, read_report)


if __name__ == '__main__':
    main()
