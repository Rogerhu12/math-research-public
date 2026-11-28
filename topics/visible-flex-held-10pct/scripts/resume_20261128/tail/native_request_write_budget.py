#!/usr/bin/env python3
"""Exact per-request native binary capacity and staged lossless text writes.

This helper changes storage scheduling only. It never evaluates a state, a
coefficient, a residual, a Jacobian or a native acceptance gate. The original
parallel wrapper supplies the already validated wire layout and keeps its
original round-robin stage assignment and merge order. All native stdout and
stderr bytes are copied unchanged in finite chunks. An actual next text/JSON
buffer is measured before writing; no fixed spare is called a bound on an
unbounded history. Current physical disk allocation, not mapped logical size,
is credited. A statvfs observation cannot guarantee future shared free space.
"""
import contextlib
import hashlib
import json
import math
import os
from pathlib import Path
import stat
import struct
import subprocess
import tempfile
import threading
import time

SCHEMA = 'original-native-request-staged-exact-write-budget-v1'
KERNEL_SHA256 = 'e5a7d3b0a1021aae54fabcd3c5baae0558cab4246b4a10cfdeb31b6d275a8ddf'
PARALLEL_SHA256 = '9177a8499517695deebf00907c64bdc08adc5e5fd2229c8987a2a7ac8ef6bb42'
MIB = 2**20
LOG_CHUNK = 64*1024
MINIMUM_SPARE_BYTES = 16*MIB
MAX_OBSERVATION_BYTES = 256*1024


def checked_reference(value, *, expected_path=None):
    """Read a real retained file; scientific bytes are hashed in bounded chunks."""
    if (not isinstance(value, dict) or not {'path', 'sha256'} <= set(value)
            or set(value)-{'path', 'sha256', 'bytes'}):
        raise ValueError('Require an exact original file reference, with optional actual byte count')
    path = Path(value['path']).resolve()
    if expected_path is not None and path != Path(expected_path).resolve():
        raise ValueError('The original native artifact has another owned path')
    if ref(path) != dict(path=str(path), sha256=value['sha256']):
        raise ValueError('The bound native artifact changed: '+str(path))
    if 'bytes' in value and value['bytes'] != path.stat().st_size:
        raise ValueError('The bound original file byte count differs')
    return path


def _load_json(path):
    return json.loads(Path(path).read_text())


def verify_prepared_manifest(manifest_path):
    """Bind a genuinely prepared I/O-only provider, without executing native.

    The original intermediate manifest is historical: its adapter and plan
    paths were intentionally updated by this new installer. Their exact old
    bytes are recovered from the declared source/plan edits and hashed; other
    original owned mathematical files are checked directly and unchanged.
    """
    here = Path(__file__).resolve().parent
    native = here.parents[1]/'resume_n4_tail/native_extended'
    manifest_path = Path(manifest_path).resolve()
    owner = manifest_path.parent
    manifest = _load_json(manifest_path)
    if (manifest.get('schema') != 'n4-native-batch-adapter-v1'
            or manifest.get('staged_write_budget_schema') != SCHEMA
            or Path(manifest['source_topic']).resolve() != owner
            or manifest.get('preparation_only') is not True):
        raise ValueError('An explicit freshly prepared staged-write native manifest is required')
    checked_reference(manifest['installer'], expected_path=here/'prepare_native_request_write_budget.py')
    checked_reference(manifest['original_installer'], expected_path=native/'prepare_recovered_native.py')
    files = manifest['native_files']
    for value in [*files.values(), *manifest.get('runtime_libraries', [])]:
        checked_reference(value)
    expected_paths = dict(cpp=native/'frozen_flow_production.cpp', header=native/'frozen_flow.h',
        parallel_wrapper=here/'parallel_native_write_budget.py',
        original_parallel_wrapper=native/'parallel_native_batch.py',
        write_budget_python=Path(__file__), parallel_plan=owner/'native-parallel-plan.json')
    for name,path in expected_paths.items():
        checked_reference(files[name], expected_path=path)
    if files['cpp']['sha256'] != KERNEL_SHA256 or files['original_parallel_wrapper']['sha256'] != PARALLEL_SHA256:
        raise ValueError('The original native kernel/parallel source differs')
    owned = {str(Path(value['path']).resolve()):value for value in manifest['owned_sources']}
    if len(owned) != len(manifest['owned_sources']):
        raise ValueError('The native owned-source inventory repeats a path')
    actual_owned = {str(path.resolve()) for path in owner.rglob('*.mjs')}
    if set(owned) != actual_owned:
        raise ValueError('The actual complete owned native source inventory differs')
    for value in owned.values():
        checked_reference(value)
    policy = manifest['staged_write_budget']
    installed_node = owner/'scripts/native_request_write_budget.mjs'
    checked_reference(policy['node_write_budget_source'], expected_path=installed_node)
    if ref(installed_node)['sha256'] != ref(here/'native_request_write_budget.mjs')['sha256']:
        raise ValueError('The installed actual Node budget source differs')
    spare = integer(policy['minimum_spare_bytes'], 'explicit native write spare', MINIMUM_SPARE_BYTES)
    if (policy.get('schema') != SCHEMA or policy.get('original_retention_policy') is not False
            or policy.get('every_actual_text_write_measured') is not True
            or policy.get('native_binary_capacity_includes_all_children') is not True
            or policy.get('bounded_latest_resource_observations') is not True
            or policy.get('no_total_future_history_bound_claimed') is not True):
        raise ValueError('The complete staged-write policy differs')
    provider = manifest['execution_provider']
    workers = integer(provider['workers'], 'declared complete original worker count', 1, 4)
    if (provider.get('wrapper') != files['parallel_wrapper']
            or provider.get('original_wrapper') != files['original_parallel_wrapper']
            or provider.get('plan') != files['parallel_plan']
            or provider.get('staged_write_budget_schema') != SCHEMA):
        raise ValueError('The actual native provider selection is not the new explicit wrapper')
    plan = _load_json(files['parallel_plan']['path'])
    expected_plan_policy = dict(schema=SCHEMA, minimum_spare_bytes=spare,
        original_retention_policy=False, original_parallel_source=files['original_parallel_wrapper'],
        write_budget_source=files['write_budget_python'], parallel_provider_source=files['parallel_wrapper'],
        literal_kernel_source=files['cpp'])
    if (set(plan) != {'native_cli', 'workers', 'retain_shards', 'staged_write_budget'}
            or plan['native_cli'] != files['executable'] or plan['workers'] != workers
            or plan['retain_shards'] is not False or plan['staged_write_budget'] != expected_plan_policy):
        raise ValueError('The original complete worker plan or retention policy changed')
    receipt_path = owner/'native-write-budget-preparation.json'
    receipt = _load_json(receipt_path)
    if (receipt.get('schema') != SCHEMA
            or receipt.get('status') != 'original_native_with_explicit_staged_writes_prepared'
            or receipt.get('source') != manifest['installer']
            or receipt.get('final_native_manifest') != ref(manifest_path)
            or receipt.get('final_parallel_plan') != files['parallel_plan']
            or receipt.get('original_installer_returncode') != 0
            or receipt.get('actual_python_compile_count') != 3
            or receipt.get('native_process_executed') is not False
            or receipt.get('original_outer_or_fixed_source_kind_adapter_selected') is not False
            or receipt.get('new_accepted_field') is not False
            or receipt.get('original_scientific_gates_changed') is not False):
        raise ValueError('The new native preparation has no actual separate source/syntax receipt')
    previous_path = checked_reference(receipt['original_intermediate_manifest'],
        expected_path=owner/'native-manifest-before-write-budget.json')
    previous = _load_json(previous_path)
    for key in ('schema', 'source_topic', 'original_source_topic', 'fixed_scope',
                'source_patches', 'gate_scope', 'provenance_scope', 'runtime_libraries', 'preparation_only'):
        if previous.get(key) != manifest.get(key):
            raise ValueError('The original numerical native preparation contract changed: '+key)
    if previous.get('installer') != manifest['original_installer']:
        raise ValueError('The actual original preparation installer differs')
    for key in ('executable', 'cpp', 'header'):
        if previous['native_files'][key] != files[key]:
            raise ValueError('The original native kernel/executable dependency changed')
    if previous['native_files']['parallel_wrapper'] != files['original_parallel_wrapper']:
        raise ValueError('The actual original parallel source was replaced without provenance')
    old_plan = {key:value for key,value in plan.items() if key != 'staged_write_budget'}
    old_plan_bytes = (json.dumps(old_plan, indent=2)+'\n').encode()
    if hashlib.sha256(old_plan_bytes).hexdigest() != previous['native_files']['parallel_plan']['sha256']:
        raise ValueError('Removing the declared storage policy fails to recover the exact old plan')
    source_contract = manifest['write_budget_source_contract']
    if receipt['source_contract'] != source_contract:
        raise ValueError('The new adapter preparation receipt has another exact source edit')
    wanted = dict(reverse_declared_IO_changes_reproduce_original_prepared_adapter=True,
        original_native_kernel_and_factory_unchanged=True,
        original_full_state_Jacobian_wire_and_numeric_input_bytes_unchanged=True,
        original_parallel_stage_assignment_and_merge_order_unchanged=True,
        parent_spawnSync_maxBuffer_unchanged=True, source_provider_relabelled_as_old_execution=False,
        original_installer_sha256=manifest['original_installer']['sha256'])
    if any(source_contract.get(key) != value for key,value in wanted.items()):
        raise ValueError('The new native source preparation changed an undeclared scientific responsibility')
    adapter = owner/'scripts/native_batch_adapter.mjs'
    reconstructed = adapter.read_text()
    for change in reversed(source_contract['declared_IO_source_replacements']):
        if reconstructed.count(change['after']) != 1:
            raise ValueError('The declared native I/O source edit is not uniquely reversible')
        reconstructed = reconstructed.replace(change['after'], change['before'], 1)
    old_owned = {str(Path(value['path']).resolve()):value for value in previous['owned_sources']}
    if set(owned) != set(old_owned)|{str(installed_node)}:
        raise ValueError('The new native source inventory changes more than its explicit Node helper')
    for name,value in old_owned.items():
        if name == str(adapter):
            digest = hashlib.sha256(reconstructed.encode()).hexdigest()
            if (digest != value['sha256']
                    or digest != source_contract['original_preparation_adapter_sha256']
                    or ref(adapter)['sha256'] != source_contract['installed_adapter_sha256']):
                raise ValueError('The exact original prepared adapter was not recovered')
        elif owned[name] != value:
            raise ValueError('An original complete mathematical owned source changed: '+name)
    for name in ('original_factory_before', 'original_core_before'):
        checked_reference(source_contract[name])
    syntax = receipt['real_node_syntax_checks']
    if len(syntax) != 3 or any(row.get('returncode') != 0 for row in syntax):
        raise ValueError('The actual prepared Node sources lack the complete syntax-check receipt')
    for row in syntax:
        checked_reference(row['source'])
    return dict(schema=SCHEMA, verifier=ref(__file__), manifest=ref(manifest_path),
        preparation=ref(receipt_path), original_intermediate_manifest=ref(previous_path),
        original_full_numerical_sources_and_plan_recovered=True,
        actual_native_provider=files['parallel_wrapper'], workers=workers,
        fixed_scope=manifest['fixed_scope'], minimum_spare_bytes=spare,
        source_preparation_only=True, actual_native_request_checked=False,
        mathematical_or_outer_acceptance_inferred=False)


def input_wire_extent(path):
    """Read only integer layout fields; skip all states/coefficient payloads."""
    path = Path(path)
    length = path.stat().st_size
    with path.open('rb') as stream:
        header = stream.read(140)
        if len(header) != 140 or header[:8] != b'VFN4LD01':
            raise ValueError('The actual original native input header is truncated')
        abi,modes,angular,spacing,nq,iterations,halves,stages,jac = struct.unpack_from('<9i', header, 8)
        if (abi != 1 or not 1 <= modes <= 64 or not 0 < nq <= 1048576
                or halves != 20 or iterations != 30 or not 0 < stages <= 1048576 or jac not in (0,1)):
            raise ValueError('The actual native wire layout is outside the original ABI')
        common = 140+8*(halves+nq*(2*modes+1))
        stop, blocks = common, []
        for _ in range(stages):
            stream.seek(stop)
            row = stream.read(8)
            if len(row) != 8:
                raise ValueError('The original full stage header is truncated')
            steps,points = struct.unpack('<2i', row)
            if not 0 < steps <= 1048576 or not 0 < points <= 1048576:
                raise ValueError('The original stage geometry extent is invalid')
            size = 8+8*(2*modes+2+points*(modes+12))+36*steps
            blocks.append(size)
            stop += size
            if stop > length:
                raise ValueError('The actual original complete stage body is truncated')
    if stop != length:
        raise ValueError('The actual original input has unexpected trailing bytes')
    return dict(modes=modes, angular=angular, spacing=spacing, independent_nodes=nq,
        stages=stages, with_jacobian=bool(jac), common_header_bytes=common,
        complete_input_bytes=length, original_stage_byte_lengths=blocks,
        token=header[44:108].decode('ascii'))


def _same_reference(left, right):
    return all(left.get(key) == right.get(key) for key in ('path','sha256'))


def _check_original_child_reference(value, path, *, expected_bytes=None, original_cleanup=False):
    """Keep the original successful shard-cleanup contract explicit."""
    path = Path(path).resolve()
    if (not isinstance(value,dict) or set(value) != {'path','sha256','bytes'}
            or Path(value['path']).resolve() != path
            or not isinstance(value['sha256'],str) or len(value['sha256']) != 64
            or any(c not in '0123456789abcdef' for c in value['sha256'])
            or type(value['bytes']) is not int or value['bytes'] < 0
            or (expected_bytes is not None and value['bytes'] != expected_bytes)):
        raise ValueError('The actual original child reference/whole byte length differs')
    if path.exists():
        checked_reference(value,expected_path=path)
    elif not original_cleanup:
        raise ValueError('A retained original child artifact is missing')


def verify_request_receipts(record_path, manifest_path):
    """Check one actual returned original request; never rerun a stage or J.

    Domain-failure and engineering records remain their original categories.
    Only complete resource receipts are asserted here; original field/H/J/
    residual/audit gates remain solely responsible for scientific acceptance.
    Success-cleaned child shards are not claimed to be retained or rehashed.
    """
    here = Path(__file__).resolve().parent
    manifest_path, record_path = map(lambda p:Path(p).resolve(), (manifest_path, record_path))
    manifest, outcome = _load_json(manifest_path), _load_json(record_path)
    binding = ref(manifest_path)
    if manifest.get('staged_write_budget_schema') != SCHEMA or outcome.get('manifest') != binding:
        raise ValueError('The actual request has another staged native manifest')
    root = record_path.parent
    call = integer(outcome['call'], 'actual original call ordinal', 1)
    jac = outcome['withJac']
    if type(jac) is not bool:
        raise ValueError('The actual original request must declare its full-J Boolean')
    prefix = root/('%04d-%s'%(call, 'jac' if jac else 'state'))
    if record_path != Path(str(prefix)+'-record.json'):
        raise ValueError('The original call/record filename identity differs')
    inp = checked_reference(outcome['input'], expected_path=Path(str(prefix)+'-input.bin'))
    out = Path(str(prefix)+'-output.bin')
    for name in ('stdout','stderr'):
        checked_reference(outcome[name], expected_path=Path(str(prefix)+'-'+name+'.txt'))
    if outcome.get('output') is not None:
        checked_reference(outcome['output'], expected_path=out)
    preparation = _load_json(manifest_path.parent/'native-write-budget-preparation.json')
    expected_command = [preparation['original_installer_command'][0],
        manifest['native_files']['parallel_wrapper']['path'],str(inp),str(out),
        '--plan',manifest['native_files']['parallel_plan']['path']]
    if outcome.get('command') != expected_command:
        raise ValueError('The actual parent command did not select the original staged native provider')
    extent = input_wire_extent(inp)
    scope = manifest['fixed_scope']
    if (extent['modes'] != scope['M'] or extent['angular'] != scope['quadrature']
            or extent['spacing'] != scope['spacing'] or extent['with_jacobian'] != jac
            or extent['independent_nodes'] != scope['quadrature']//math.gcd(scope['quadrature'],scope['spacing'])
            or extent['token'] != outcome['payload_token']
            or outcome.get('full_output_preserved') is not True
            or outcome.get('original_equations_or_gates_changed') is not False):
        raise ValueError('The actual complete native request scope or untouched wire identity differs')
    workers = manifest['execution_provider']['workers']
    capacity = binary_capacity(extent['complete_input_bytes'],extent['common_header_bytes'],
        extent['modes'],extent['stages'],workers,jac)
    start_path = checked_reference(outcome['native_write_budget_start'],
        expected_path=Path(str(prefix)+'-write-budget-start.json'))
    start = _load_json(start_path)
    expected_scope = dict(scope,stageCount=extent['stages'])
    if (start.get('schema') != SCHEMA or start.get('scope') != expected_scope
            or start.get('manifest') != binding or start.get('input') != outcome['input']
            or start.get('withJac') is not jac or start.get('original_parallel_workers') != workers
            or start.get('original_retention_policy') is not False
            or start.get('every_later_text_Buffer_or_JSON_measured_before_write') is not True
            or start.get('Python_children_have_independent_staged_write_gates') is not True
            or start.get('complete_existing_history_in_statfs') is not True
            or start.get('native_or_mathematical_acceptance') is not False):
        raise ValueError('The actual request lacks its original complete prewrite admission')
    cap = start['binary_capacity']
    if (cap.get('workers') != capacity['workers']
            or int(cap['ordinary_record_bytes']) != capacity['failure_record_capacity']['ordinary_record_bytes']
            or int(cap['successful_output_bytes']) != capacity['parent_successful_output_bytes']
            or int(cap['maximum_failure_record_bytes']) != 4107
            or int(cap['extra_per_output_for_possible_failure']) != capacity['failure_record_capacity']['additional_failure_capacity_bytes']
            or int(cap['successful_binary_bytes_before_original_cleanup']) != capacity['total_successful_binary_bytes_before_original_shard_cleanup']
            or int(cap['all_binary_upper_before_original_cleanup']) != capacity['total_binary_upper_bytes_before_original_shard_cleanup']
            or cap['binary_file_count'] != 2+2*capacity['workers']
            or cap.get('original_child_shard_retention_policy_unchanged') is not True):
        raise ValueError('The actual admitted native wire capacity differs from all original files')
    gate = start['actual_prewrite_observation']
    spare = manifest['staged_write_budget']['minimum_spare_bytes']
    required = (int(gate['forthcoming_data_upper_bytes'])+int(gate['conservative_file_end_padding_bytes'])
                +int(gate['bounded_latest_double_write_bytes'])+spare)
    if (gate.get('schema') != SCHEMA or gate.get('phase') != 'before_entire_original_native_request'
            or gate.get('allowed') is not True
            or int(gate['forthcoming_data_upper_bytes']) != int(cap['all_binary_upper_before_original_cleanup'])
            or int(gate['explicit_spare_bytes']) != spare or int(gate['required_bytes']) != required
            or int(gate['actual_available_bytes']) < required
            or gate.get('prior_history_already_in_observed_free') is not True
            or gate.get('shared_future_free_guaranteed') is not False
            or gate.get('original_scientific_gates_changed') is not False):
        raise ValueError('The actual native binary admission lacks its real complete free-space comparison')
    parallel_path = Path(str(out)+'.parallel.json')
    parallel = _load_json(parallel_path)
    checked_reference(parallel['source'],expected_path=here/'parallel_native_write_budget.py')
    if (not _same_reference(parallel['plan'],manifest['native_files']['parallel_plan'])
            or not _same_reference(parallel['native_cli'],manifest['native_files']['executable'])
            or not _same_reference(parallel['original_input'],outcome['input'])
            or parallel.get('stages') != extent['stages'] or parallel.get('modes') != extent['modes']
            or parallel.get('with_jacobian') is not jac or parallel.get('workers') != capacity['workers']
            or parallel.get('numeric_stage_bytes_copied_exactly') is not True
            or parallel.get('parent_returncode') != outcome['returncode']):
        raise ValueError('The actual original parallel terminal has another full request')
    receipt_path = checked_reference(parallel['staged_write_budget'],
        expected_path=Path(str(out)+'.write-budget.json'))
    receipt = _load_json(receipt_path)
    wanted = dict(schema=SCHEMA,source=ref(__file__),original_kernel_sha256=KERNEL_SHA256,
        original_parallel_source_sha256=PARALLEL_SHA256,source_input=outcome['input'],
        actual_parent_returncode=outcome['returncode'],original_native_success=parallel['success'],
        original_acceptance_not_changed=True,original_binary_capacity=capacity,
        original_round_robin_partition_and_merge_order_retained=True,
        complete_log_transfer_returned=True,scientific_binary_bytes_not_changed_by_storage_helper=True,
        lossless_stdio_chunk_bytes=LOG_CHUNK,original_shard_retention_policy_not_changed=True,
        current_native_request_finished=True,complete_outer_acceptance=False)
    if any(receipt.get(key) != value for key,value in wanted.items()):
        raise ValueError('The native request has no complete original-byte/lossless-log write receipt')
    if receipt['text_statistics'].get('log_bytes_truncated') != 0:
        raise ValueError('An actual native text stream was truncated')
    directory = Path(str(out)+'.parallel-work')
    expected_paths = {str(out):capacity['parent_any_wire_output_upper_bytes']}
    for child in range(capacity['workers']):
        indices = range(child,extent['stages'],capacity['workers'])
        expected_paths[str(directory/('child-%02d-input.bin'%child))] = extent['common_header_bytes']+sum(
            extent['original_stage_byte_lengths'][j] for j in indices)
        expected_paths[str(directory/('child-%02d-output.bin'%child))] = output_capacity(
            extent['modes'],len(indices),jac)['any_original_wire_output_upper_bytes']
    completed = receipt['completed_binary_paths']
    if set(completed) != set(expected_paths):
        raise ValueError('The complete actual parent/child binary ledger lost a path')
    for path,upper in expected_paths.items():
        row = completed[path]
        size = row.get('actual_bytes')
        if (row.get('byte_capacity') != upper
                or row.get('completion_means_no_future_writer_not_mathematical_acceptance') is not True
                or (size is not None and (type(size) is not int or not 0 <= size <= upper))):
            raise ValueError('The actual completed binary capacity or observed length differs')
        if Path(path).exists() and Path(path).stat().st_size != size:
            raise ValueError('A retained actual binary has another observed byte length')
    status = outcome.get('status')
    if status not in ('complete','native_stage_failure','engineering_failure'):
        raise ValueError('The actual original request has an unknown terminal category')
    if status in ('complete','native_stage_failure'):
        if (len(parallel['records']) != capacity['workers'] or outcome.get('signal') is not None
                or outcome.get('spawn_error') is not None or any(row['actual_bytes'] is None for row in completed.values())):
            raise ValueError('The actual original wire terminal lacks all returned workers/files')
        if status == 'complete' and (outcome['returncode'] != 0 or parallel['success'] is not True
                or outcome.get('returned_flow_count') != extent['stages']
                or out.stat().st_size != capacity['parent_successful_output_bytes']):
            raise ValueError('The complete original native return is not the full output')
        if status == 'native_stage_failure' and (outcome['returncode'] != 3 or parallel['success'] is not False):
            raise ValueError('An original domain failure was relabelled as another return')
        for child in range(capacity['workers']):
            path = str(directory/('child-%02d-input.bin'%child))
            if completed[path]['actual_bytes'] != expected_paths[path]:
                raise ValueError('A returned original child did not receive its complete input body')
    if 'complete_output' in parallel:
        if (outcome.get('output') is None
                or not _same_reference(parallel['complete_output'],outcome['output'])):
            raise ValueError('The original parent merged output differs from the actual native return')
        checked_reference(parallel['complete_output'],expected_path=out)
    elif status in ('complete','native_stage_failure'):
        raise ValueError('The original successful/domain wire has no complete parent-output reference')
    original_cleanup = parallel['success'] is True and manifest['staged_write_budget']['original_retention_policy'] is False
    child_records = parallel['records']
    if not isinstance(child_records,list) or len(child_records) > capacity['workers']:
        raise ValueError('The actual original worker terminal inventory is invalid')
    for child,row in enumerate(child_records):
        child_in = directory/('child-%02d-input.bin'%child)
        child_out = directory/('child-%02d-output.bin'%child)
        indices = range(child,extent['stages'],capacity['workers'])
        if (row.get('child') != child or row.get('stages') != len(indices)
                or row.get('command') != [manifest['native_files']['executable']['path'],str(child_in),str(child_out)]
                or type(row.get('returncode')) is not int
                or (status in ('complete','native_stage_failure') and row['returncode'] not in (0,3))):
            raise ValueError('The actual child command, original partition or terminal differs')
        _check_original_child_reference(row['input'],child_in,
            expected_bytes=expected_paths[str(child_in)],original_cleanup=original_cleanup)
        for stream_name in ('stdout','stderr'):
            _check_original_child_reference(row[stream_name],directory/('child-%02d-%s.txt'%(child,stream_name)),
                original_cleanup=original_cleanup)
        if 'output' in row:
            _check_original_child_reference(row['output'],child_out,
                expected_bytes=completed[str(child_out)]['actual_bytes'],original_cleanup=original_cleanup)
        elif status in ('complete','native_stage_failure'):
            raise ValueError('The original completed child wire has no full output reference')
    stats = outcome['native_write_budget_pre_record_statistics']
    if (stats.get('schema') != SCHEMA or stats.get('no_text_or_scientific_payload_truncated') is not True
            or stats.get('total_future_history_bound_claimed') is not False
            or int(stats['spare_bytes']) != spare):
        raise ValueError('The actual Node record lost its complete staged-write scope')
    return dict(schema=SCHEMA,verifier=ref(__file__),record=ref(record_path),
        manifest=binding,request_start=ref(start_path),parallel_terminal=ref(parallel_path),
        request_write_receipt=ref(receipt_path),original_call=call,original_status=status,
        original_returncode=outcome['returncode'],with_jacobian=jac,
        stages=extent['stages'],modes=extent['modes'],workers=capacity['workers'],
        complete_binary_capacity_before_original_cleanup=capacity['total_binary_upper_bytes_before_original_shard_cleanup'],
        actual_parent_and_all_recorded_child_commands_checked=True,
        complete_child_input_lengths_and_original_terminals_checked=True,
        successful_child_shards_claimed_retained=False,actual_native_request_receipts_checked=True,
        original_math_or_DN_acceptance_inferred=False)


def verify_complete_run_receipts(run_directory, manifest_path):
    """Check a returned evaluator's entire real event/record inventory only."""
    prepared = verify_prepared_manifest(manifest_path)
    root = Path(run_directory).resolve()
    events_path = root/'events.jsonl'
    starts,terminals,static_starts,static_returns = {},{},[],[]
    with events_path.open() as stream:
        for line in stream:
            row = json.loads(line)
            kind = row.get('event')
            if kind == 'static_prepare_start':
                static_starts.append(row)
            elif kind == 'static_prepare_complete':
                static_returns.append(row)
            elif kind == 'batch_start':
                call = integer(row['call'],'actual original start call',1)
                if call in starts or call != len(starts)+1:
                    raise ValueError('The original native start sequence is not complete and unique')
                starts[call] = row
            elif kind == 'batch_terminal':
                call = integer(row['call'],'actual original terminal call',1)
                if call not in starts or call in terminals or call != len(terminals)+1:
                    raise ValueError('The original native terminal has no unique prior start')
                terminals[call] = row
            else:
                raise ValueError('The actual native event source has an unknown record')
    if (len(static_starts) != 1 or len(static_returns) != 1 or not starts
            or set(starts) != set(terminals) or static_starts[0].get('manifest') != prepared['manifest']):
        raise ValueError('The actual complete native run has unfinished original events')
    checked_reference(static_returns[0]['metadata'],expected_path=root/'static-metadata.json.gz')
    reports = []
    for call,row in terminals.items():
        path = checked_reference(row['record'])
        if path.parent != root:
            raise ValueError('The actual native terminal refers to another evaluator')
        outcome = _load_json(path)
        if (outcome['call'] != call or outcome.get('status') != row.get('status')
                or outcome.get('returncode') != row.get('returncode') or outcome.get('signal') != row.get('signal')
                or outcome['input'] != starts[call]['input'] or outcome['withJac'] is not starts[call]['withJac']
                or outcome['payload_token'] != starts[call]['token']):
            raise ValueError('The actual original native event and return record differ')
        reports.append(verify_request_receipts(path,manifest_path))
    if {str(path.resolve()) for path in root.glob('*-record.json')} != {r['record']['path'] for r in reports}:
        raise ValueError('The actual complete native record inventory has unbound extra entries')
    return dict(schema=SCHEMA,verifier=ref(__file__),prepared_native=prepared,
        run_directory=str(root),events=ref(events_path),actual_completed_requests=reports,
        request_count=len(reports),full_J_requests=sum(r['with_jacobian'] for r in reports),
        actual_resource_receipts_complete=True,original_field_acceptance_not_replaced=True,
        original_native_math_or_outer_acceptance_inferred=False)


def ref(path):
    path = Path(path).resolve()
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(MIB), b''):
            digest.update(block)
    return dict(path=str(path), sha256=digest.hexdigest())


def integer(value, name, low=0, high=None):
    if type(value) is not int or value < low or (high is not None and value > high):
        raise ValueError('Invalid exact native budget integer: '+name)
    return value


def output_capacity(modes, stages, with_jacobian):
    """Success and any original error[4096] wire return, without an assumed root."""
    integer(modes, 'modes', 1, 64)
    integer(stages, 'stages', 1, 1048576)
    if type(with_jacobian) is not bool:
        raise ValueError('Require the actual original with-Jacobian Boolean')
    record = 72+8*(2*modes+2)*(1+int(with_jacobian)*2*modes)
    successful = 88+stages*record
    # The actual CLI passes char error[4096] to vf_run_stage. The latter
    # copies min(cap-1, strlen(what)) and appends a terminator. The wire has
    # stage/status/length = 12 bytes plus at most 4095 message bytes.
    error_record = 12+4095
    extra = max(0, error_record-record)
    return dict(ordinary_record_bytes=record, successful_output_bytes=successful,
        maximal_failed_record_bytes=error_record,
        additional_failure_capacity_bytes=extra,
        any_original_wire_output_upper_bytes=successful+extra,
        failure_capacity_is_not_an_observed_domain_failure=True)


def binary_capacity(input_bytes, common_bytes, modes, stages, workers, with_jacobian):
    integer(input_bytes, 'complete input', 1)
    integer(common_bytes, 'complete common header', 140)
    integer(workers, 'declared workers', 1, 4)
    out = output_capacity(modes, stages, with_jacobian)
    if input_bytes <= common_bytes:
        raise ValueError('The full input must contain every original stage body')
    count = min(workers, stages)
    child_inputs = input_bytes+(count-1)*common_bytes
    child_success_outputs = out['successful_output_bytes']+(count-1)*88
    child_upper = child_success_outputs+count*out['additional_failure_capacity_bytes']
    success_total = input_bytes+child_inputs+out['successful_output_bytes']+child_success_outputs
    upper = input_bytes+child_inputs+out['any_original_wire_output_upper_bytes']+child_upper
    return dict(schema=SCHEMA, modes=modes, stages=stages, workers=count,
        with_jacobian=with_jacobian, parent_input_bytes=input_bytes,
        common_header_bytes=common_bytes, all_child_input_bytes=child_inputs,
        parent_successful_output_bytes=out['successful_output_bytes'],
        all_child_successful_output_bytes=child_success_outputs,
        parent_any_wire_output_upper_bytes=out['any_original_wire_output_upper_bytes'],
        all_child_any_wire_output_upper_bytes=child_upper,
        total_successful_binary_bytes_before_original_shard_cleanup=success_total,
        total_binary_upper_bytes_before_original_shard_cleanup=upper,
        failure_record_capacity=out,
        all_original_child_bodies_and_parent_merge_paid=True,
        original_retention_policy_unchanged=True,
        these_are_lengths_not_a_native_execution=True)


def _rounded(value, block):
    return ((int(value)+block-1)//block)*block


class RequestWriteBudget:
    """One owned request; original binary paths are known before any child starts."""
    def __init__(self, source, destination, shape, workers, *, spare_bytes=MINIMUM_SPARE_BYTES):
        self.source, self.destination = Path(source).resolve(), Path(destination).resolve()
        self.directory = Path(str(self.destination)+'.parallel-work')
        self.metadata = Path(str(self.destination)+'.parallel.json')
        self.observation_path = Path(str(self.destination)+'.write-budget-latest.json')
        self.receipt_path = Path(str(self.destination)+'.write-budget.json')
        self.root = self.destination.parent
        if not self.root.is_dir() or self.root.is_symlink():
            raise ValueError('The original owned parent output directory must exist')
        self.device = self.root.stat().st_dev
        self.spare_bytes = integer(spare_bytes, 'explicit storage spare', MINIMUM_SPARE_BYTES)
        self.workers = min(integer(workers, 'workers', 1, 4), shape['count'])
        self.shape = {key:shape[key] for key in ('modes', 'count', 'jac')}
        self.common_bytes = len(shape['header'])
        self.capacity = binary_capacity(self.source.stat().st_size, self.common_bytes,
            shape['modes'], shape['count'], self.workers, bool(shape['jac']))
        self.lock = threading.RLock()
        self.condition = threading.Condition(self.lock)
        self.started = time.monotonic()
        self.pending = {}
        self.completed = {}
        self.children = {}
        self.text_statistics = dict(full_chunks_written=0, full_bytes_written=0,
            log_bytes_truncated=0, text_json_writes=0)
        self.wait_observations = 0
        self.last_observation = None
        self._register(self.destination, self.capacity['parent_any_wire_output_upper_bytes'])
        for child in range(self.workers):
            indices = range(child, shape['count'], self.workers)
            inp = self.directory/('child-%02d-input.bin'%child)
            out = self.directory/('child-%02d-output.bin'%child)
            payload = self.common_bytes+sum(shape['spans'][j][1]-shape['spans'][j][0] for j in indices)
            cap = output_capacity(shape['modes'], len(indices), bool(shape['jac']))
            self._register(inp, payload)
            self._register(out, cap['any_original_wire_output_upper_bytes'])
        if sum(v for p,v in self.pending.items() if p.name.endswith('-input.bin')) != self.capacity['all_child_input_bytes']:
            raise ValueError('The full original child-input sum differs from its exact wire formula')
        if any(p.exists() or p.is_symlink() for p in
               (self.directory, self.metadata, self.observation_path, self.receipt_path, self.destination)):
            raise FileExistsError('The complete budget belongs to one fresh original request')

    def _register(self, path, upper):
        path = Path(path).resolve()
        if path != self.destination and path.parent != self.directory:
            raise ValueError('An unknown binary output entered this owned request')
        self.pending[path] = integer(upper, 'complete binary capacity', 1)

    def _observed_binary_remaining(self, block):
        """Observe files before statvfs; old observations only overreserve new writes."""
        remaining, detail = 0, []
        for path, upper in self.pending.items():
            paid = length = 0
            try:
                value = path.lstat()
            except FileNotFoundError:
                value = None
            if value is not None:
                if not stat.S_ISREG(value.st_mode) or value.st_dev != self.device:
                    raise ValueError('Native binary storage is not an ordinary owned same-device file')
                length = value.st_size
                if length > upper:
                    raise ValueError('An original native binary exceeded its proved wire capacity')
                # Allocation credit concerns disk only. It is never RAM or a
                # mathematical assertion. Unallocated delayed writes get no credit.
                paid = min(_rounded(upper, block), (length//block)*block,
                           512*value.st_blocks)
            future = _rounded(upper, block)-paid
            remaining += future
            detail.append(dict(path=str(path), byte_capacity=upper,
                observed_length=length, observed_physical_allocation_credit_bytes=paid,
                unallocated_binary_upper_bytes=future))
        return remaining, detail

    def _save_observation_if_space(self, record):
        """Only one bounded latest file; no append on resource-wait iterations."""
        payload = (json.dumps(record, sort_keys=True, allow_nan=False)+'\n').encode()
        if len(payload) > MAX_OBSERVATION_BYTES:
            raise ValueError('The bounded resource observation schema grew unexpectedly')
        fs = os.statvfs(self.root)
        block = fs.f_frsize or fs.f_bsize
        if fs.f_bavail*block < 2*_rounded(len(payload), block)+self.spare_bytes:
            return False
        fd, name = tempfile.mkstemp(prefix=self.destination.name+'.budget-', suffix='.tmp', dir=self.root)
        try:
            with os.fdopen(fd, 'wb') as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(name, self.observation_path)
        finally:
            if os.path.exists(name):
                os.unlink(name)
        return True

    def _wait(self, phase, additional_text_bytes=0):
        integer(additional_text_bytes, 'actual next complete text buffer', 0)
        waited = 0
        while True:
            before = os.statvfs(self.root)
            block = before.f_frsize or before.f_bsize
            pending, detail = self._observed_binary_remaining(block)
            # Read true free space AFTER paid allocation observations. New
            # kernel growth between the two reads can only make this estimate
            # conservative; other tenants can still change space afterwards.
            fs = os.statvfs(self.root)
            if (fs.f_frsize or fs.f_bsize) != block:
                raise RuntimeError('The actual filesystem allocation unit changed')
            journal = 2*_rounded(MAX_OBSERVATION_BYTES, block)
            required = pending+_rounded(additional_text_bytes, block)+journal+self.spare_bytes
            free = fs.f_bavail*block
            inode_need = len(self.pending)+16
            inode_ok = fs.f_files == 0 or fs.f_favail >= inode_need
            record = dict(schema=SCHEMA, phase=phase, seconds=time.monotonic()-self.started,
                waited_seconds=waited, allowed=free >= required and inode_ok,
                actual_available_bytes=free, required_bytes=required,
                complete_future_binary_upper_bytes=pending,
                actual_next_text_buffer_bytes=additional_text_bytes,
                bounded_observation_double_write_upper_bytes=journal,
                explicit_spare_bytes=self.spare_bytes,
                actual_available_inodes=fs.f_favail, requested_inode_spare=inode_need,
                allocation_unit_bytes=block, known_binary_paths=len(detail),
                actual_child_process_count=len(self.children),
                allocation_credit_is_disk_not_RSS=True,
                other_tenants_future_free_space_guaranteed=False,
                original_scientific_gates_changed=False)
            self.last_observation = record
            if waited == 0 or record['allowed']:
                self._save_observation_if_space(record)
            if record['allowed']:
                return record
            self.wait_observations += 1
            self.condition.wait(timeout=5)
            waited += 5

    def create_original_directory(self):
        with self.lock:
            self._wait('before_original_all_child_files')
            self.directory.mkdir(parents=True, exist_ok=False)

    def _finish_binary(self, path):
        path = Path(path).resolve()
        with self.lock:
            if path not in self.pending:
                return
            upper = self.pending[path]
            value = path.stat() if path.exists() else None
            if value is not None and (value.st_size > upper or not stat.S_ISREG(value.st_mode)):
                raise ValueError('The original completed binary differs from its full capacity')
            self.completed[str(path)] = dict(byte_capacity=upper,
                actual_bytes=None if value is None else value.st_size,
                completion_means_no_future_writer_not_mathematical_acceptance=True)
            del self.pending[path]
            self.condition.notify_all()

    @contextlib.contextmanager
    def binary_writer(self, path):
        path = Path(path).resolve()
        if path not in self.pending:
            raise ValueError('An unknown native binary writer was requested')
        with self.lock:
            self._wait('before_original_binary_open')
            stream = path.open('xb', buffering=0)
        budget = self
        class Writer:
            def write(self, data):
                view = memoryview(data)
                with budget.lock:
                    if stream.tell()+view.nbytes > budget.pending[path]:
                        raise ValueError('An original write exceeds this file full binary capacity')
                    budget._wait('before_original_binary_chunk')
                    done = 0
                    while done < view.nbytes:
                        written = stream.write(view[done:])
                        if written is None or written <= 0:
                            raise OSError('Original complete binary write made no progress')
                        done += written
                    return done
        try:
            yield Writer()
        finally:
            stream.close()
            self._finish_binary(path)

    def write_binary(self, path, data):
        with self.binary_writer(path) as stream:
            result = stream.write(data)
        return result

    def write_text_exact(self, path, text):
        data = text.encode('utf-8') if isinstance(text, str) else bytes(text)
        path = Path(path).resolve()
        if path.parent not in (self.root, self.directory):
            raise ValueError('The exact text write is outside this owned native request')
        with self.lock:
            self._wait('before_complete_known_text_or_JSON', len(data))
            with path.open('xb') as stream:
                stream.write(data)
            self.text_statistics['text_json_writes'] += 1
            self.text_statistics['full_bytes_written'] += len(data)
        return len(data)

    def spawn_original(self, command, stdout_path, stderr_path, output_path):
        """Same command and original concurrent stage partition; lossless pipes only."""
        stdout_path, stderr_path, output_path = map(lambda p:Path(p).resolve(),
                                                    (stdout_path, stderr_path, output_path))
        if output_path not in self.pending:
            raise ValueError('The original native output is not in this request ledger')
        with self.lock:
            self._wait('before_original_native_child_and_lossless_logs')
            so = stdout_path.open('xb', buffering=0)
            try:
                se = stderr_path.open('xb', buffering=0)
            except BaseException:
                so.close()
                raise
        try:
            process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        except BaseException:
            so.close()
            se.close()
            raise
        state = dict(process=process, output=output_path, threads=[], errors=[], joined=False)
        self.children[process.pid] = state
        def drain(pipe, stream):
            try:
                while True:
                    block = pipe.read(LOG_CHUNK)
                    if not block:
                        break
                    with self.lock:
                        self._wait('before_exact_lossless_native_log_chunk', len(block))
                        done = 0
                        while done < len(block):
                            size = stream.write(block[done:])
                            if size is None or size <= 0:
                                raise OSError('Original native log write made no progress')
                            done += size
                        self.text_statistics['full_chunks_written'] += 1
                        self.text_statistics['full_bytes_written'] += len(block)
            except BaseException as error:
                state['errors'].append(error)
            finally:
                pipe.close()
                stream.close()
        for pipe, stream in ((process.stdout, so), (process.stderr, se)):
            thread = threading.Thread(target=drain, args=(pipe, stream), daemon=False)
            state['threads'].append(thread)
            thread.start()
        return process

    def join_original_logs(self, process, *, raise_errors=True):
        """Call only after the original wait/poll proved the child returned."""
        state = self.children.get(process.pid)
        if state is None or state['process'] is not process or process.poll() is None:
            raise RuntimeError('An actual original child terminal is required before retiring output')
        if state['joined']:
            if state['errors'] and raise_errors:
                raise state['errors'][0]
            return [dict(type=type(error).__name__, message=str(error)) for error in state['errors']]
        self._finish_binary(state['output'])
        for thread in state['threads']:
            thread.join()
        state['joined'] = True
        if state['errors'] and raise_errors:
            raise state['errors'][0]
        return [dict(type=type(error).__name__, message=str(error)) for error in state['errors']]

    def finish_before_original_retention(self, result):
        """Keep a scalar receipt before the original optional shard cleanup."""
        if any(not item['joined'] for item in self.children.values()):
            raise RuntimeError('Every actually started original child must have returned')
        # An engineering interruption can leave a declared-but-never-created
        # binary path. Its owner has returned and will never write it now.
        for path in list(self.pending):
            self._finish_binary(path)
        receipt = dict(schema=SCHEMA, source=ref(__file__), original_kernel_sha256=KERNEL_SHA256,
            original_parallel_source_sha256=PARALLEL_SHA256, source_input=ref(self.source),
            actual_parent_returncode=result.get('parent_returncode'),
            original_native_success=result.get('success') is True,
            original_acceptance_not_changed=True, original_binary_capacity=self.capacity,
            completed_binary_paths=self.completed, text_statistics=dict(self.text_statistics),
            resource_wait_observations=self.wait_observations,
            original_round_robin_partition_and_merge_order_retained=True,
            complete_log_transfer_returned=not any(item['errors'] for item in self.children.values()),
            scientific_binary_bytes_not_changed_by_storage_helper=True,
            lossless_stdio_chunk_bytes=LOG_CHUNK,
            original_shard_retention_policy_not_changed=True,
            current_native_request_finished=True, complete_outer_acceptance=False)
        self.write_text_exact(self.receipt_path, json.dumps(receipt, indent=2, allow_nan=False)+'\n')
        return ref(self.receipt_path)
