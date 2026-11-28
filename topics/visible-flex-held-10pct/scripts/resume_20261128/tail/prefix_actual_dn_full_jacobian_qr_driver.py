#!/usr/bin/env python3
"""Run original actual DN with full-partial/direct-CSR/postconstructor-QR storage.

The unchanged portable driver owns every full-height native call, all original
outer iterations, complete residuals, domain rules and final finite gates.
This independent prefix resource identity retains every original partial,
node, parameter, endpoint row, CSR entry and QR factor. It selects the explicit
postconstructor factor mapper, not the separately prepared incremental mapper.
The pre-J budget covers the declared prefix phases and bounded prefix writes.
It does not bound the whole native trial history or prove shared free space
will stay available. Native per-request storage needs its separate contract.
No accepted field or successful large-J resource execution is created here.
"""
import os
for _key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCRIPTS = ROOT.parent
DESIGN = ROOT/'design'
ANALYTIC = ROOT/'analytic'
PORTABLE = SCRIPTS/'resume_m3/portable_prefix_continue.py'
QR = DESIGN/'prefix_complete_jacobian_qr_driver.py'
INNER_QR = ROOT/'prefix_block_qr_driver_v3.py'
BASE = DESIGN/'prefix_mapped_chord_metric_driver.py'
V5 = DESIGN/'prefix_resource_driver_v5.py'
SCHEMA = 'original-actual-dn-complete-prefix-partials-csr-qr-execution-v1'
MINIMUM_DISK_RESERVE_MIB = 512
ASSEMBLY_BLOCK = 16


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=sha(path))


def load(path):
    return json.loads(Path(path).read_text())


def checked(value):
    if not isinstance(value, dict) or set(value) != {'path', 'sha256'}:
        raise ValueError('Require an exact path/hash execution reference')
    path = Path(value['path']).resolve()
    if value != ref(path):
        raise ValueError('Changed complete full-J execution evidence: '+str(path))
    return path


def rows(path):
    with Path(path).open() as stream:
        for line in stream:
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError('An execution journal row is not an object')
            yield value


def source_group(group):
    if not isinstance(group, dict) or not group:
        raise ValueError('Require the real nonempty execution source group')
    for name, digest in group.items():
        if not isinstance(digest, str) or len(digest) != 64 or sha(name) != digest:
            raise ValueError('The bound full-J execution source changed: '+str(name))


def source_files():
    """Bind the selected full stack; original input/model hashes are also kept."""
    design = (
        'prefix_complete_jacobian_budget_driver.py',
        'complete_streamed_jacobian_memory_budget.py',
        'complete_mapped_jacobian_partials.py',
        'prefix_mapped_chord_metric_driver.py', 'metric_audit_observer_v2.py',
        'prefix_mapped_chord_checkpoint_driver.py', 'accepted_newton_nodal_checkpoint.py',
        'prefix_csr_prefactor_budget_driver.py', 'complete_prefactor_memory_budget.py',
        'complete_mapped_memory_budget.py', 'complete_csr_memory_budget_v2.py',
        'complete_csr_memory_budget.py', 'complete_csr_prefactor_mmap.py',
        'complete_factor_mmap.py', 'actual_process_memory_limits.py',
        'literal_design_nodal_restart.py', 'exception_safe_radial_batches.py',
        'prefix_csr_assembly_driver.py', 'direct_csr_collocation.py',
        'prefix_resource_driver_v5.py', 'analytic_delta_jac_adapter.py',
        'nodal_jac_checkpoint.py', 'prefix_resource_driver_v4.py',
        'material_core_evaluate_cache.py', 'prefix_resource_driver_v2.py',
        'cached_fourier_tables.py', 'prefix_resource_driver.py')
    analytic = ('complete_streamed_csr_disk_policy_v2.py',
        'complete_streamed_csr_assembly.py', 'complete_mapped_storage_reclamation_v3.py',
        'material_delta_column.py')
    return [Path(__file__).resolve(), QR, INNER_QR, ROOT/'block_qr_v2.py', PORTABLE,
        SCRIPTS/'resume_20261126/streamed_release_prefix_driver.py',
        SCRIPTS/'resume_m3/round_raw_lib/analytic_adaptive_core_jac.py',
        *[DESIGN/name for name in design], *[ANALYTIC/name for name in analytic]]


def delegated_argv(original_arguments, block):
    if type(block) is not int or block != 8:
        raise ValueError('This full-J resource profile requires original block eight')
    return [str(QR), '--mmap-disk-margin-mib', str(MINIMUM_DISK_RESERVE_MIB),
            '--base-driver', str(BASE), '--rhs-block', str(block),
            '--memory-external-margin-mib', '512',
            '--storage-disk-margin-mib', str(MINIMUM_DISK_RESERVE_MIB),
            '--assembly-block', str(ASSEMBLY_BLOCK), *map(str, original_arguments)]


def inner_qr_argv(original_arguments, block):
    return [str(INNER_QR), *delegated_argv(original_arguments, block)[3:]]


def base_argv(original_arguments, block):
    return [str(BASE), *inner_qr_argv(original_arguments, block)[3:]]


def resource_argv(original_arguments, block):
    return [str(V5), '--rhs-block', str(block), *map(str, original_arguments)]


def evidence_paths(out):
    out = Path(out)
    internal = ('radial-batching.json', 'fourier-table-cache.json',
        'material-core-evaluate-cache.json', 'analytical-delta-and-nodal-checkpoints.json',
        'complete-Jacobian-storage-execution.json', 'complete-J-partial-storage.jsonl',
        'latest-complete-prefactor-storage-budget.json',
        'accepted-newton-checkpoint-execution.json', 'metric-audit-observer-execution.json')
    result = {name:out/name for name in internal}
    for suffix in ('block-qr.jsonl', 'direct-csr.jsonl', 'flow-lifecycle.jsonl',
                   'prefactor-nodal-budget.jsonl', 'csr-prefactor-mapped.jsonl'):
        result[suffix] = out.with_name(out.name+'-'+suffix)
    return result


def check_partial_pairs(path, statistics):
    """Every full returned tensor and its actual release, with no tensor reopen."""
    allocated, returned, released = {}, {}, set()
    total_bytes = total_columns = 0
    for row in rows(path):
        kind, ordinal = row.get('event'), row.get('ordinal')
        if kind == 'complete_original_partial_pair_allocated':
            layout = row['layout']
            if (ordinal in allocated or layout.get('ordinal') != ordinal
                    or layout.get('order') != 'C'
                    or layout.get('all_full_nodes_state_columns_and_parameters_retained') is not True
                    or layout['actual_disk_available_before_allocation'] <
                       layout['disk_required_for_this_pair_and_external_margin']):
                raise ValueError('The full original partial allocation has an unpaid or duplicate start')
            allocated[ordinal] = row
        elif kind == 'complete_original_partial_pair_return':
            if ordinal not in allocated or ordinal in returned:
                raise ValueError('The full partial return lacks its unique real allocation')
            n, m, k = (row[name] for name in ('n', 'm', 'k'))
            layout = allocated[ordinal]['layout']
            if (any(type(v) is not int or v < 1 for v in (n, m, k))
                    or row.get('dy_shape') != [n, n, m] or row.get('dp_shape') != [n, k, m]
                    or layout.get('shapes') != [[n, n, m], [n, k, m]]
                    or row.get('dy_strides') != [8*n*m, 8*m, 8]
                    or row.get('dp_strides') != [8*k*m, 8*m, 8]
                    or row.get('dy_dtype') not in ('<f8', '>f8')
                    or row.get('dp_dtype') != row['dy_dtype']
                    or layout.get('dtype') != row['dy_dtype']
                    or row.get('filled_radial_columns') != m
                    or row.get('original_radial_batch') != 8
                    or row.get('full_array_shapes_strides_and_dtype_preserved') is not True
                    or row.get('full_pair_bytes') != 8*n*(n+k)*m):
                raise ValueError('The original complete partial tensor layout or filled domain changed')
            returned[ordinal] = row
            total_bytes += row['full_pair_bytes']
            total_columns += m
        elif kind == 'complete_original_partial_pair_no_longer_referenced':
            if (ordinal not in returned or ordinal in released
                    or row.get('only_owned_reproducible_partials_removed') is not True):
                raise ValueError('The original complete partials have no unique real retirement')
            released.add(ordinal)
    if (set(allocated) != set(returned) or set(returned) != released
            or statistics.get('full_tensor_pairs') != len(returned)
            or statistics.get('original_complete_arrays_released') != 2*len(returned)
            or statistics.get('full_logical_tensor_bytes') != total_bytes
            or statistics.get('filled_radial_columns') != total_columns):
        raise ValueError('The complete partial ledger and final actual statistics differ')
    return dict(full_pairs=len(returned), complete_original_partial_columns=total_columns,
                trace=ref(path))


def check_adopted_trace(path, expected_command, expected_factors):
    """Actual same-CSR adoption plus all postconstructor factors and full solves."""
    requests, ended = [], []
    starts, returned, allowed, solves = {}, {}, set(), []
    for row in rows(path):
        kind = row.get('event')
        if kind == 'complete_original_Jacobian_storage_and_adopted_QR_requested':
            requests.append(row)
        elif kind == 'complete_adopted_CSR_factor_constructor_start':
            ordinal, release = row['ordinal'], row['actual_partial_release']
            if (ordinal in starts or row.get('existing_CSR_not_copied') is not True
                    or release.get('no_live_partial_pairs') is not True
                    or release.get('no_owned_partial_backing_directories') is not True
                    or release.get('mathematical_state_or_checkpoint_removed') is not False
                    or row['current_disk_available_bytes'] < row['additional_factor_disk_required_bytes']):
                raise ValueError('Full partials or current factor backing have not been paid')
            starts[ordinal] = row
        elif kind == 'actual_adopted_CSR_released_before_recursive_QR_gate':
            if (row['ordinal'] not in starts
                    or row.get('logical_mapped_bytes_credited_as_RSS') is not False):
                raise ValueError('The real before-QR gate has another source or fictitious RSS credit')
            if row.get('allowed') is True:
                allowed.add(row['ordinal'])
        elif kind == 'complete_adopted_CSR_and_QR_mapped_return':
            ordinal = row['ordinal']
            if ordinal in returned or ordinal not in starts or ordinal not in allowed:
                raise ValueError('The complete factor return has no admitted actual start')
            if (row.get('composite_complete_CSR_is_mapped') is not True
                    or row.get('second_CSR_copy_created') is not False
                    or row['CSR_storage'].get('last_solve_page_release', {}).get(
                        'clean_mapped_pages_advised_DONTNEED') is not True):
                raise ValueError('The original same complete CSR was not retained and released')
            returned[ordinal] = row
        elif kind == 'complete_mapped_solve_return_or_exception':
            if (row['ordinal'] not in returned
                    or row.get('full_original_residual_and_refinement_checks_retained') is not True):
                raise ValueError('The complete original solve is not bound to its returned factor')
            for name in ('CSR_storage', 'factor_component_storage'):
                if row[name].get('last_solve_page_release', {}).get(
                        'clean_mapped_pages_advised_DONTNEED') is not True:
                    raise ValueError('Both full stores must release pages before original nonlinear work')
            solves.append(row)
        elif kind == 'complete_direct_Jacobian_storage_entry_return_or_exception':
            ended.append(row)
    if (len(requests) != 1 or len(ended) != 1
            or requests[0].get('actual_command') != list(map(str, expected_command))
            or requests[0].get('every_original_state_parameter_node_and_boundary_retained') is not True
            or requests[0].get('original_metric_observer_and_Newton_checkpoints_retained') is not True
            or requests[0].get('original_nonlinear_or_acceptance_changed') is not False
            or set(starts) != set(expected_factors) or set(returned) != set(expected_factors)
            or ended[0].get('complete_factors_requested') != len(expected_factors)
            or ended[0].get('owned_hooks_restored') is not True
            or ended[0].get('original_nonlinear_or_acceptance_changed') is not False
            or bool(expected_factors) != bool(solves)):
        raise ValueError('The genuine complete partial/CSR/QR trace is incomplete')
    source_group(requests[0]['source_hashes'])
    return dict(complete_factors=len(returned), recorded_mapped_solve_returns=len(solves),
                source_trace=ref(path), original_math_or_gates_changed=False)


def check_full_jacobian_trace(out, expected_base, expected_factors):
    paths = evidence_paths(out)
    full = load(paths['complete-Jacobian-storage-execution.json'])
    if (full.get('actual_command') != list(map(str, expected_base))
            or full.get('all_original_mathematical_gates_retained') is not True
            or full.get('full_current_nodal_fields_or_checkpoints_removed') is not False
            or full.get('assembly_installation', {}).get('full_original_layout_preserved') is not True):
        raise ValueError('The full original Jacobian/base identity changed')
    source_group(full['source_hashes'])
    stats = full['full_partial_storage']
    if (stats.get('writable_C_order_complete_tensors') is not True
            or stats.get('original_batch_calls_or_numerical_arithmetic_changed') is not False
            or stats.get('file_cache_advice_is_not_proof_of_charge_reduction') is not True):
        raise ValueError('The original full partial storage contract changed')
    count = stats.get('full_tensor_pairs')
    if type(count) is not int or count < 0:
        raise ValueError('The real partial-pair count is missing')
    if count:
        check_partial_pairs(paths['complete-J-partial-storage.jsonl'], stats)
    elif stats.get('original_complete_arrays_released') != 0:
        raise ValueError('A no-pair original call has fictitious release statistics')
    assembly = full['full_CSR_assembly']
    if not isinstance(assembly, list) or len(assembly) != len(expected_factors):
        raise ValueError('Every original factor needs its complete direct-CSR return')
    for row in assembly:
        dimensions = row['dimensions']
        n, m, k = (dimensions[name] for name in ('n', 'nodes', 'parameters'))
        if (any(type(value) is not int for value in (n, m, k))
                or n < 1 or m < 2 or k < 1
                or row.get('complete_intervals_written') != m-1):
            raise ValueError('The complete original CSR does not cover every actual interval')
        for key in ('assembly_complete', 'complete_final_arrays_bound_to_same_CSR',
                    'complete_CSR_object_preserved', 'original_full_width_endpoint_rows_written',
                    'complete_original_middle_parameter_update_retained',
                    'original_block_formula_operation_order_preserved',
                    'original_parameter_middle_update_preserved', 'original_scientific_gates_not_changed'):
            if row.get(key) is not True:
                raise ValueError('Incomplete original CSR assembly field: '+key)
        for key in ('anonymous_complete_CSR_created', 'second_complete_CSR_copy_created',
                    'stored_zero_entries_removed_during_assembly',
                    'input_partial_arrays_retained_by_store', 'original_QR_arithmetic_changed'):
            if row.get(key) is not False:
                raise ValueError('The direct original full-CSR storage changed: '+key)
    permitted, after_assembly = set(), set()
    if expected_factors:
        for row in rows(paths['prefactor-nodal-budget.jsonl']):
            if row.get('event') == 'actual_complete_partials_released_after_sys_jac':
                ordinal = row['ordinal']
                if (ordinal in after_assembly or row.get('no_live_partial_pairs') is not True
                        or row.get('no_owned_partial_backing_directories') is not True
                        or row.get('mathematical_state_or_checkpoint_removed') is not False):
                    raise ValueError('The original full-partial lifetime is not discharged')
                after_assembly.add(ordinal)
            elif row.get('event') == 'actual_full_Jacobian_phase_budget_observation':
                gate = row['gate']
                estimate = gate['estimate']
                reserve = estimate['remaining_disk_write_budget']
                if (gate.get('actual_command') != list(map(str, expected_base))
                        or gate.get('mapped_logical_bytes_credited_as_RSS') is not False
                        or gate.get('original_scientific_gates_changed') is not False
                        or gate.get('original_previous_CSR_and_factor_backing_gone') is not True
                        or estimate.get('complete_original_partial_tensors_anonymous') is not False
                        or estimate.get('all_complete_warm_QR_and_solve_phases_retained') is not True
                        or estimate.get('original_Jacobian_radial_block') != 8
                        or estimate['external_margin_bytes'] < 512*2**20
                        or reserve['minimum_reserve_bytes'] < MINIMUM_DISK_RESERVE_MIB*2**20
                        or reserve.get('every_new_J_rechecks_actual_disk_and_recomputes_mesh_reserve') is not True
                        or gate['actual_dynamic_disk_reserve_bytes'] != reserve['actual_dynamic_reserve_bytes']
                        or gate['complete_actual_phase_backing_plus_margin_bytes'] !=
                           estimate['disk_backing']['total_backing_and_manifest_upper_bytes']
                           +reserve['actual_dynamic_reserve_bytes']):
                    raise ValueError('A current complete phase budget lost an original dependency')
                source_group(gate['source_hashes'])
                if gate.get('allowed') is True:
                    if gate.get('RAM_allowed') is not True or gate.get('disk_allowed') is not True:
                        raise ValueError('A complete admitted stage did not pass both real resource gates')
                    permitted.add(gate['ordinal'])
        if permitted != set(expected_factors) or after_assembly != set(expected_factors):
            raise ValueError('Every actual full factor needs its own complete pre-J and lifetime receipts')
        latest = load(paths['latest-complete-prefactor-storage-budget.json'])
        if latest.get('allowed') is not True or latest.get('ordinal') != max(expected_factors):
            raise ValueError('The last full-J storage gate is not the last returned original factor')
        projected = []
        for row in rows(paths['direct-csr.jsonl']):
            if row.get('event') != 'complete_CSR_assembly_return':
                raise ValueError('An unknown original direct-CSR execution event was joined')
            projected.append({k:v for k,v in row.items() if k not in ('event', 'elapsed_seconds')})
        if projected != assembly:
            raise ValueError('The original direct-CSR journal and final complete assembly records differ')
    return dict(full_source_record=ref(paths['complete-Jacobian-storage-execution.json']),
                complete_factors=len(expected_factors), full_partial_pairs=count,
                prefix_budget_does_not_cover_all_native_trial_history=True)


def check_execution(path, actual_argv, wrapper, portable, block, expected_sha=None):
    """Read honest source/storage provenance; original finite gates accept fields."""
    path, wrapper, portable = map(lambda p:Path(p).resolve(), (path, wrapper, portable))
    if expected_sha is not None and sha(path) != expected_sha:
        raise ValueError('The saved original actual-DN full-J execution changed')
    actual_argv = list(map(str, actual_argv))
    if (wrapper != Path(__file__).resolve() or portable != PORTABLE
            or type(block) is not int or block != 8
            or actual_argv[1:4] != [str(wrapper), '--rhs-block', str(block)]):
        raise ValueError('The actual full-J prefix wrapper/argument identity differs')
    arguments = actual_argv[4:]
    delegated = delegated_argv(arguments, block)
    wanted = dict(schema=SCHEMA, command=actual_argv[1:],
        original_portable_argv=[actual_argv[0], str(PORTABLE), *arguments],
        delegated_in_process_application_argv=delegated,
        original_inner_QR_application_argv=inner_qr_argv(arguments, block),
        radial_rhs_jacobian_block=8, requested_radial_CSR_assembly_block=ASSEMBLY_BLOCK,
        wrapper_returned_normally=True, original_equations_changed=False,
        original_outer_native_or_acceptance_gates_changed=False,
        full_native_J_replaced_by_prefix_QR=False,
        numerical_prefix_linear_arithmetic_changed=True,
        original_additive_delta_column_analytical=True,
        complete_prefix_partials_direct_CSR_and_all_factors_mapped=True,
        post_original_QR_constructor_factor_mapping=True,
        second_complete_CSR_copy_created=False,
        incremental_factor_storage_selected=False,
        old_anonymous_QR_execution_claimed=False,
        old_prefactor_only_execution_claimed=False,
        external_RAM_margin_mib=512,
        minimum_prefix_disk_reserve_mib=MINIMUM_DISK_RESERVE_MIB,
        prefix_budget_does_not_bound_entire_native_trial_history=True,
        bound_sources_unchanged_at_return=True)
    record = load(path)
    if any(record.get(key) != value for key,value in wanted.items()):
        raise ValueError('The actual full-partial/direct-CSR QR execution contract differs')
    sources = {str(p):sha(p) for p in source_files()}
    if record.get('source_hashes') != sources:
        raise ValueError('The complete original resource source bindings differ')
    start_path = checked(record['start_record'])
    if start_path != path.parent.with_name(path.parent.name+'-actual-dn-full-jacobian-qr-start.json'):
        raise ValueError('The full-J execution has another immutable start record')
    start = load(start_path)
    if (start.get('wrapper_returned_normally') is not False
            or start.get('source_hashes') != sources
            or any(start.get(key) != value for key,value in wanted.items()
                   if key not in ('wrapper_returned_normally', 'bound_sources_unchanged_at_return'))):
        raise ValueError('The full-J execution does not continue its real immutable start')
    paths, bound = evidence_paths(path.parent), record.get('evidence', {})
    optional = {'complete-J-partial-storage.jsonl', 'latest-complete-prefactor-storage-budget.json',
                'accepted-newton-checkpoint-execution.json', 'prefactor-nodal-budget.jsonl',
                'direct-csr.jsonl'}
    if not set(paths)-optional <= set(bound) or set(bound)-set(paths):
        raise ValueError('The actual original full-J sidecars are incomplete')
    for name, value in bound.items():
        if checked(value) != paths[name].resolve():
            raise ValueError('An original full-J execution sidecar has another real output')
    radial = load(paths['radial-batching.json'])
    if (radial.get('command') != resource_argv(arguments, block)
            or radial.get('wrapper_sha256') != sha(DESIGN/'prefix_resource_driver.py')
            or radial.get('original_driver_sha256') != sha(PORTABLE)
            or radial.get('radial_rhs_jacobian_block') != block
            or radial.get('initial_domain_rhs_batched') is not True
            or radial.get('original_all_nodes_and_components_evaluated') is not True
            or radial.get('mathematical_parameters_changed') is not False
            or radial.get('original_gates_relaxed') is not False):
        raise ValueError('The complete original entry/RHS/J radial evaluation differs')
    observer = load(paths['metric-audit-observer-execution.json'])
    if (observer.get('actual_command') != base_argv(arguments, block)
            or observer.get('added_model_or_RHS_or_J_or_FFT_calls') != 0
            or observer.get('original_acceptance_gates_changed') is not False
            or observer.get('old_accepted_audits_rerun') is not False):
        raise ValueError('The original metric observer introduced another audit or changed a gate')
    source_group(observer['source_hashes'])
    factors, returned, solves, begin, end = set(), set(), 0, None, None
    for row in rows(paths['block-qr.jsonl']):
        kind = row.get('event')
        if kind == 'replacement_requested':
            if begin is not None:
                raise ValueError('More than one actual original complete QR process was joined')
            begin = row
        elif kind == 'factor_start':
            if row['factor'] in factors:
                raise ValueError('A complete original factor identifier is repeated')
            factors.add(row['factor'])
        elif kind == 'factor_return':
            if row['factor'] not in factors or row['factor'] in returned:
                raise ValueError('A complete QR factor has no unique real start')
            returned.add(row['factor'])
        elif kind == 'solve_return':
            if row['factor'] not in returned:
                raise ValueError('An original full solve lacks a complete returned factor')
            solves += 1
        elif kind == 'driver_return_or_exception':
            if end is not None:
                raise ValueError('More than one complete QR terminal was joined')
            end = row
    if (begin is None or end is None or begin.get('command') != inner_qr_argv(arguments, block)
            or begin.get('equations_changed') is not False
            or begin.get('original_nonlinear_gates_changed') is not False
            or factors != returned or end.get('factor_count') != len(factors)):
        raise ValueError('The complete original QR factor/solve trace is incomplete')
    source_group(begin['source_hashes'])
    source_group(end['source_hashes'])
    if factors and (not solves or not {
            'accepted-newton-checkpoint-execution.json', 'prefactor-nodal-budget.jsonl',
            'direct-csr.jsonl', 'latest-complete-prefactor-storage-budget.json'} <= set(bound)):
        raise ValueError('The full original factors lack their nodal/storage receipts')
    adopted = check_adopted_trace(paths['csr-prefactor-mapped.jsonl'], delegated, factors)
    if adopted['recorded_mapped_solve_returns'] != solves:
        raise ValueError('The original full solves and complete mapped solve returns differ')
    check_full_jacobian_trace(path.parent, base_argv(arguments, block), factors)
    return ref(path)


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--rhs-block', type=int, default=8)
    options, arguments = parser.parse_known_args()
    command = list(sys.argv)
    delegated = delegated_argv(arguments, options.rhs_block)
    sys.path[:0] = [str(ROOT), str(DESIGN), str(ANALYTIC)]
    spec = importlib.util.spec_from_file_location('_actual_dn_full_jacobian_qr_driver', QR)
    qr = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = qr
    spec.loader.exec_module(qr)
    if '--help' in arguments or '-h' in arguments:
        sys.argv = delegated
        return qr.main()
    for flag in ('--outdir', '--raw-restart', '--tail-config', '--modes', '--core-module'):
        if arguments.count(flag) != 1:
            raise ValueError('An original actual-DN command needs exactly one '+flag)
    forbidden = ('--skip-audit', '--probe-only', '--base-driver', '--assembly-block',
                 '--mmap-disk-margin-mib', '--memory-external-margin-mib',
                 '--storage-disk-margin-mib')
    if any(flag in arguments for flag in forbidden):
        raise ValueError('No alternate solver, storage profile or unpaid original gate may enter')
    out = Path(arguments[arguments.index('--outdir')+1]).resolve()
    if out.exists():
        raise FileExistsError(out)
    sources = {str(p):sha(p) for p in source_files()}
    start = out.with_name(out.name+'-actual-dn-full-jacobian-qr-start.json')
    record = dict(schema=SCHEMA, scope=__doc__, command=command,
        original_portable_argv=[sys.executable, str(PORTABLE), *arguments],
        delegated_in_process_application_argv=delegated,
        original_inner_QR_application_argv=inner_qr_argv(arguments, options.rhs_block),
        delegated_is_in_process_not_a_fabricated_OS_child=True,
        radial_rhs_jacobian_block=options.rhs_block, requested_radial_CSR_assembly_block=ASSEMBLY_BLOCK,
        source_hashes=sources, wrapper_returned_normally=False,
        original_equations_changed=False, original_outer_native_or_acceptance_gates_changed=False,
        full_native_J_replaced_by_prefix_QR=False,
        numerical_prefix_linear_arithmetic_changed=True, original_additive_delta_column_analytical=True,
        original_complete_state_and_all_support_columns_retained=True,
        complete_prefix_partials_direct_CSR_and_all_factors_mapped=True,
        post_original_QR_constructor_factor_mapping=True,
        second_complete_CSR_copy_created=False, incremental_factor_storage_selected=False,
        old_anonymous_QR_execution_claimed=False, old_prefactor_only_execution_claimed=False,
        external_RAM_margin_mib=512, minimum_prefix_disk_reserve_mib=MINIMUM_DISK_RESERVE_MIB,
        prefix_budget_does_not_bound_entire_native_trial_history=True,
        floating_point_bit_identity_claimed=False, complete_surface=False)
    with start.open('x') as stream:
        stream.write(json.dumps(record, indent=2, allow_nan=False)+'\n')
    begin = time.monotonic()
    sys.argv = delegated
    try:
        value = qr.main()
        record['wrapper_returned_normally'] = True
        return value
    except BaseException as error:
        record['exception'] = type(error).__name__+': '+str(error)
        raise
    finally:
        sys.argv = command
        record['seconds_this_wrapper'] = time.monotonic()-begin
        record['start_record'] = ref(start)
        record['evidence'] = {name:ref(path) for name,path in evidence_paths(out).items() if path.is_file()}
        record['bound_sources_unchanged_at_return'] = (
            sources == {str(p):sha(p) for p in source_files()})
        if out.is_dir():
            with (out/'actual-dn-full-jacobian-qr-execution.json').open('x') as stream:
                stream.write(json.dumps(record, indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
