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


DRIVER_SHA = "a359ab4907b22719b01ed5a6de65e61859d313c68d4a4d3b4fe0e0822d7effd3"
REPORT_SCHEMA = "complete-fixed-fejer-halfwave-R729-demanded-SO3-QP-v1"


OPERATOR_SCHEMA = "complete-fixed-fejer-paired-halfwave-detached-meridian-normal-layer-v1"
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


def _retained_frame_reader():
    path=Path(__file__).with_name("fixed_fejer_R729_retained_halfwave_frame_readout.py")
    expected="124fe3ec3778f70bc5149dbb85c419063fd09e01c1048a3e2485f3ceb825436c"
    if sha(path)!=expected:
        raise ValueError('Keep the complete original frame readout in its bound pure source')
    spec=importlib.util.spec_from_file_location('_R729_retained_frame_'+expected,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def frame_reuse_metadata(value,model,roles,binding):
    return _retained_frame_reader().frame_reuse_metadata(value,model,roles,binding)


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
    return _routine_formulas_v4.reader_bind_literal_input(importlib, sha, sys, topic, report, model, roles, profile)


def supported_seed_binding(report, model, roles, frozen_input, profile):
    """Check one complete seed identity through report, normal layer, base and input."""
    return _routine_formulas_v4.supported_seed_binding(canonical, report, model, roles, frozen_input, profile)


def supported_seed_metadata(value, model, roles, supported):
    """Read actual frozen-reference work; do not promote it to current normal roots."""
    return _routine_formulas_v4.supported_seed_metadata(math, value, model, roles, supported)

def endpoint_metadata(value, model, source_by_role, working_evaluation, supported, frame_binding):
    """Actual current/all-attempted scopes and the FULL selected finite-chain model."""
    return _routine_formulas_v4.reader_endpoint_metadata(calibration_metadata, canonical, endpoint_roots, frame_reuse_metadata, normal_dimensions, supported_seed_metadata, value, model, source_by_role, working_evaluation, supported, frame_binding)

def statistic(value, profile):
    return _routine_formulas_v4.reader_statistic(endpoint_roots, value, profile)


def geometric(value, *, envelope_check):
    return _routine_formulas_v4.reader_geometric(math, value, envelope_check=envelope_check)


def direction(value, profile, *, envelope_check, envelope_row_check):
    return _routine_formulas_v4.reader_direction(endpoint_roots, geometric, statistic, value, profile, envelope_check=envelope_check, envelope_row_check=envelope_row_check)





def extra_bindings(report,topic,driver,envelope_binding):
    return _routine_formulas_v4.reader_extra_bindings(importlib, load_pins, sha, report, topic, driver, envelope_binding)


def mathematical_progress_binding(report,topic,driver):
    return _routine_formulas_v4.reader_mathematical_progress_binding(DRIVER_SHA, importlib, load_pins, sha, sys, report, topic, driver)


def read_report(repo, report_path, *, verify_final_bundle=False):
    return _routine_formulas_v4.source_family_v5_1_read_report(DRIVER_SHA, OPERATOR_SCHEMA, Path, REPORT_SCHEMA, __file__, _retained_frame_reader, adjacent_frame_binding, bind_literal_input, bind_snapshots, canonical, centering_binding, detached_matrix_binding, direction, endpoint_metadata, endpoint_roots, extra_bindings, frame_reuse_binding, geometric, json, load_pins, material_envelope_binding, mathematical_progress_binding, normal_dimensions, sha, statistic, supported_seed_binding, transferred_envelope_binding, repo, report_path, 'scripts/resume_20261126/fullclosed_fixed_fejer_halfwave_R729_demanded_qp.py', verify_final_bundle=verify_final_bundle)


def main():
    return _routine_formulas_v4.reader_main(Path, __doc__, argparse, json, read_report)


if __name__ == '__main__':
    main()
