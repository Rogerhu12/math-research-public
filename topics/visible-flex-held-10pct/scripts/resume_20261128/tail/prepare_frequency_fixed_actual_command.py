#!/usr/bin/env python3
"""Prepare honest same-g frequency inputs, then a genuine original owner command.

Both phases require a truly accepted own fixed-metric parent.  Preparation
writes an explicit new numerical baseline and commands for the frozen bounded
complete-port exporter and complete-memory native installer.  It invokes
neither.  Finalization requires their actual returned files and original
source gates before writing an original fixed-g owner command.  All old
nodes/PPoly, parameter scales and exact lift remain the original model's job.
"""
from __future__ import annotations

import argparse
import copy
import gzip
import json
import math
from pathlib import Path
import shutil
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ANALYTIC = BASE/'analytic'
DESIGN = BASE/'design'
REPO = HERE.parents[4]
SCHEMA = 'true-own-parent-ordinary-full-frequency-input-and-owner-preparation-v1'
PINS = {
    'tail/prepare_same_mode_fixed_actual_command.py':
        'e5dc45e8f7fe687f89f072165e61983afc97f0022744d2fd99b6512d4e07e796',
    'tail/prepare_native_complete_memory.py':
        '3a8adcd30240ad0825552899eaae08f27083dd97b0ffb346ec658d9734f239ca',
    'tail/native_complete_memory.py':
        'bcc23f6d18f55a7410fb098fd5085b7fed503cc79cd897bb5daebba1940befb6',
    'design/export_bounded_point_cache_port.py':
        '052f587495fa1a5178a9c13183dcc53f07d986d525b392e964a7265c065a4074',
    'design/bounded_tail_point_cache.mjs':
        '7cc1a5109bd654d8b69b3dfec9120097d9d76ff12bae38f99aebbfdbce626946',
}


def helpers():
    import hashlib
    for name,wanted in PINS.items():
        path = BASE/name
        if hashlib.sha256(path.read_bytes()).hexdigest() != wanted:
            raise ValueError('A reviewed frequency preparation source changed: '+name)
    import prepare_same_mode_fixed_actual_command as shared
    import native_complete_memory as memory
    if (Path(shared.__file__).resolve() != HERE/'prepare_same_mode_fixed_actual_command.py'
            or Path(memory.__file__).resolve() != HERE/'native_complete_memory.py'):
        raise ValueError('Use the current explicitly bound source tree')
    return shared,memory


def describe():
    shared,memory = helpers()
    return dict(schema=SCHEMA,source=shared.ref(__file__),
        sources={name:shared.ref(BASE/name) for name in PINS},
        unchanged_same_mode_helpers=shared.source_contract(),
        true_own_accepted_parent_required=True,
        first_anchor_must_first_return_as_an_own_fixed_field=True,
        strict_frequency_increase=True,current_original_native_maximum_modes=64,
        baseline_changes=['modes','quadrature'],
        original_native_RK_steps_preserved=True,
        complete_finite_mean_primitive_and_original_fixed_problem_unchanged=True,
        cap_cylinder_and_full_time_interval_require_the_same_separate_geometry_contract=True,
        closed_surface_geometry_or_time_contract_created=False,
        numerical_port_source='original complete bounded-point-cache worker startup',
        port_return_requires_all_actual_lower_mode_binary_compatibility_checks=True,
        target_native_source='original complete-memory plus staged-write provider',
        final_command_only_after_true_port_and_prepared_native_return=True,
        numerical_or_source_installation_subprocess_started=False,
        a_command_or_unaccepted_initializer_is_not_an_accepted_field=True)


def parent(work,source,expected_owner):
    shared,memory = helpers()
    work = Path(work).resolve(strict=True)
    source = shared.inside(work,source,'The accepted own fixed parent')
    ordinary = shared.ordinary_work_contract(work,expected_owner)
    model = shared.load_model()
    source_ref = shared.ref(source)
    if shared.read(source).get('model_kind') != model.KIND:
        raise ValueError('Frequency preparation starts from a genuine own fixed return')
    context = model.accepted_input(source,repo=REPO)
    if context['role'] != shared.OWN_ROLE:
        raise ValueError('Do not relabel an anchor/design record as an own fixed return')
    record = context['record']
    M = record['modes']
    if type(M) is not int or not 1 <= M <= 64:
        raise ValueError('The original complete native ABI scope changed')
    runtime = shared.read(shared.checked(context['tail_settings']))
    baseline = shared.read(shared.checked(context['base_tail_settings']))
    port = shared.read(shared.checked(context['port']))
    keys = set(model.RUNTIME_CONFIG_KEYS)
    if (keys != {'traceFile','chordMaxCorrections','initialCheckpoint'}
            or any(key in baseline for key in keys)
            or {k:v for k,v in runtime.items() if k not in keys} != baseline
            or runtime.get('chordMaxCorrections') != 3 or baseline['modes'] != M
            or port['modes'] != [3*j for j in range(1,M+1)]
            or port['source']['config_sha256'] != context['base_tail_settings']['sha256']
            or port['parameters'] != record['fixed_problem']['physical_tail_parameters']
            or dict(port['cut'],_prefix_bridge=record['frozen_profile']['prefix_bridge'])
                != record['fixed_problem']['physical_tail_cut']):
        raise ValueError('The real parent baseline/port does not define its complete fixed metric')
    final_packet = shared.inside(work,shared.checked(context['final_packet']),
                                 'The actual parent final physical-H packet')
    native_manifest = shared.inside(work,shared.checked(record['native_manifest']),
                                    'The actually prepared parent native manifest')
    native = memory.verify_prepared_native(native_manifest)
    native_data = shared.read(native_manifest)
    wanted = dict(M=M,spacing=3,quadrature=runtime['quadrature'],steps=runtime['steps'],
                  projectionFloor=.05,orientation=1,cuspAwareFlow=True)
    if (native_data['fixed_scope'] != wanted
            or native_data['execution_provider']['workers'] not in (2,4)):
        raise ValueError('The actual parent native scope differs from its complete runtime')
    original_topic = shared.inside(work,native['original_source_topic'],
                                   'The original complete chord source tree')
    executable = shared.inside(work,shared.checked(native_data['native_files']['executable']),
                               'The actual original compiled native executable')
    # Check the complete original input tree without copying/patching it here.
    _,input_source_contract = memory.source_contract(original_topic)
    with gzip.open(final_packet,'rt') as stream:
        packet = json.load(stream)
    transition = memory.verify_parent_packet_sources(packet['source_sha256'],native_manifest)
    del packet
    references = [source_ref,context['raw'],context['physical'],context['final_packet'],
        context['final_height_binding'],context['port'],context['base_tail_settings'],
        context['tail_settings'],shared.ref(native_manifest),native['manifest'],
        native_data['native_files']['executable']]
    references.extend(record['fixed_problem'][key] for key in (
        'actual_anchor','coupling_summary','anchor_raw','anchor_physical',
        'anchor_final_physical_height_binding','anchor_final_physical_packet',
        'anchor_port','original_anchor_gate'))
    for item in references:
        shared.checked(item)
    return dict(shared=shared,memory=memory,model=model,work=work,source=source,
        source_ref=source_ref,ordinary=ordinary,context=context,record=record,M=M,
        baseline=baseline,runtime=runtime,port=port,packet=final_packet,
        native_manifest=native_manifest,native=native,native_data=native_data,
        original_topic=original_topic,executable=executable,
        input_source_contract=input_source_contract,transition=transition,references=references)


def immutable_parent(state):
    return dict(source_run=state['source_ref'],parent_role=state['context']['role'],
        fixed_problem=state['record']['fixed_problem'],
        anchor_source_kind=state['context']['anchor_source_kind'],
        complete_input_references=state['references'],
        source_modes=state['M'],source_angular=state['record']['angular'],
        source_mean_nodes=state['context']['mean_nodes'],
        source_gates=state['context']['gates'],
        original_source_topic=str(state['original_topic']),
        original_input_source_contract=state['input_source_contract'],
        original_parent_native_transition=state['transition'])


def checked_gates(context,tol,bc_tol,physical_bc_tol):
    result = dict(tol=tol,
        bc_tol=context['gates']['bc_tol'] if bc_tol is None else bc_tol,
        physical_bc_tol=context['gates']['physical_bc_tol'] if physical_bc_tol is None else physical_bc_tol)
    for key,limit in (('tol',1e-6),('bc_tol',1e-7),('physical_bc_tol',2e-9)):
        value = result[key]
        if (type(value) not in (int,float) or not math.isfinite(value)
                or not 0 < value <= min(limit,context['gates'][key])):
            raise ValueError('An original complete acceptance gate was weakened: '+key)
    if result['tol'] >= context['gates']['tol']:
        raise ValueError('The original fixed refinement requires strictly tighter radial tolerance')
    return result


def prepare(args):
    contract = describe()
    state = parent(args.work,args.source_run,args.execution_root_owner_sha256)
    shared,model = state['shared'],state['model']
    work = state['work'];out = shared.inside(work,args.outdir,'The new frequency preparation')
    if out.exists() or not state['M'] < args.modes <= 64:
        raise ValueError('Require a new scope and a strict complete frequency increase within the original ABI')
    if (args.radial_refine < 1 or args.max_nodes < state['record']['raw_return']['nodes']
            or args.angular is not None and args.angular < 1):
        raise ValueError('Preserve every parent node and use positive complete resolutions')
    if args.inherit_owned_session is False and __import__('os').environ.get('GITHUB_ACTIONS') == 'true':
        raise ValueError('CI must explicitly inherit its actual owned session')
    target_gates = checked_gates(state['context'],args.tol,args.bc_tol,args.physical_bc_tol)
    minimum = max(int(state['runtime']['quadrature']),12*args.modes+1)
    quadrature = args.quadrature if args.quadrature is not None else 1 << (minimum-1).bit_length()
    if (type(quadrature) is not int or quadrature < minimum or quadrature & (quadrature-1)):
        raise ValueError('Keep every source quadrature point count and the original power-of-two scope above 12M')
    target = copy.deepcopy(state['baseline'])
    target.update(modes=args.modes,quadrature=quadrature)
    if ({k:v for k,v in target.items() if k not in ('modes','quadrature')}
            != {k:v for k,v in state['baseline'].items() if k not in ('modes','quadrature')}):
        raise ValueError('This frequency step may not change a physical parameter or original RK step count')
    source_port = shared.checked(state['context']['port'])
    copy_bytes = source_port.stat().st_size if work not in source_port.parents else 0
    if shutil.disk_usage(work).free < copy_bytes+32*2**20:
        raise OSError('The exact metadata/input copy and 32 MiB preparation spare are unavailable')
    out.mkdir(parents=True,exist_ok=False)
    old_port,port_copy = shared.copy_or_reuse(work,source_port,out/'original-complete-port.json',
                                            'accepted_own_lower_mode_port')
    base_path = out/'frequency-baseline.json'
    runtime_path = out/'frequency-runtime.json'
    shared.write_new(base_path,target)
    runtime = copy.deepcopy(target)
    runtime.update(initialCheckpoint=str(state['packet']),chordMaxCorrections=3,
                   traceFile=str(out/'fixed-actual-native-trace.jsonl'))
    shared.write_new(runtime_path,runtime)
    port_out,native_out = out/'complete-port',out/'native'
    port_command = [sys.executable,'-u',str(DESIGN/'export_bounded_point_cache_port.py'),
        '--source-topic',str(state['original_topic']),'--config',str(base_path),
        '--baseline-port',str(old_port),'--outdir',str(port_out)]
    native_command = [sys.executable,'-u',str(HERE/'prepare_native_complete_memory.py'),
        '--source-topic',str(state['original_topic']),'--dest',str(native_out),
        '--native-cli',str(state['executable']),'--modes',str(args.modes),
        '--spacing','3','--quadrature',str(quadrature),'--steps',str(runtime['steps']),
        '--workers',str(state['native_data']['execution_provider']['workers']),
        '--minimum-native-write-spare-mib','16']
    target_angular = max(state['record']['angular'],32*args.modes,args.angular or 0)
    record = dict(schema=SCHEMA,status='true_own_frequency_input_commands_prepared',
        source=shared.ref(__file__),preparation_source_contract=contract,
        ordinary_work=state['ordinary'],parent=immutable_parent(state),
        target_modes=args.modes,target_angular=target_angular,
        target_quadrature=quadrature,unchanged_native_RK_steps=runtime['steps'],
        target_gates=target_gates,radial_refine=args.radial_refine,
        maximum_nodes=args.max_nodes,verbose=args.verbose,
        inherited_owned_session=bool(args.inherit_owned_session),
        prepared_baseline=shared.ref(base_path),prepared_runtime=shared.ref(runtime_path),
        accepted_lower_mode_port=shared.ref(old_port),original_port_copy=port_copy,
        native_executable=shared.ref(state['executable']),
        complete_port_output=str(port_out/'linear-port.json'),
        complete_port_execution=str(port_out/'execution.json'),
        complete_native_manifest=str(native_out/'native-manifest.json'),
        complete_native_memory_manifest=str(native_out/'native-complete-memory.json'),
        actual_fixed_output=str(out/'fixed-actual'),
        exact_port_export_command=port_command,exact_native_preparation_command=native_command,
        commands_require_an_actual_external_owner_and_their_original_resource_gates=True,
        selected_mean_nodes=state['context']['mean_nodes'],
        complete_finite_mean_and_fixed_problem_unchanged=True,
        numerical_port_or_native_preparation_called=False,
        prefix_factory_lift_J_BVP_or_tail_solve_called=False,
        a_production_owner_command_is_not_yet_available=True,
        original_full_state_warm_remesh_and_exact_prefix_lift_deferred_to_original_step=True,
        input_copy_spare_bytes=32*2**20,
        preparation_spare_is_not_a_full_port_prefix_or_native_history_resource_budget=True)
    for item in state['references']:
        shared.checked(item)
    if describe() != contract or immutable_parent(state) != record['parent']:
        raise ValueError('A complete bound parent or preparation source changed')
    if shared.ordinary_work_contract(work,args.execution_root_owner_sha256) != state['ordinary']:
        raise ValueError('The ordinary execution owner changed')
    shared.write_new(out/'input-plan.json',record)
    print(json.dumps(dict(status=record['status'],input_plan=shared.ref(out/'input-plan.json'),
        actual_commands_started=False)),flush=True)
    return record


def finalize(args):
    shared,memory = helpers()
    plan_ref = shared.ref(args.input_plan)
    plan = shared.read(args.input_plan)
    if (plan.get('schema') != SCHEMA
            or plan.get('status') != 'true_own_frequency_input_commands_prepared'
            or plan['preparation_source_contract'] != describe()):
        raise ValueError('Use this explicit unchanged two-stage frequency plan')
    work = Path(plan['ordinary_work']['work']).resolve()
    state = parent(work,plan['parent']['source_run']['path'],plan['ordinary_work']['owner']['sha256'])
    if immutable_parent(state) != plan['parent'] or state['ordinary'] != plan['ordinary_work']:
        raise ValueError('The genuine accepted parent or complete fixed problem changed')
    out = Path(args.input_plan).resolve().parent
    if (work not in out.parents or Path(plan['actual_fixed_output']).resolve() != out/'fixed-actual'
            or (out/'owner-command.json').exists() or (out/'fixed-actual').exists()):
        raise ValueError('The final command must retain its unused owned scope')
    expected_paths = {
        'complete_port_output':out/'complete-port/linear-port.json',
        'complete_port_execution':out/'complete-port/execution.json',
        'complete_native_manifest':out/'native/native-manifest.json',
        'complete_native_memory_manifest':out/'native/native-complete-memory.json',
    }
    if (any(Path(plan[key]).resolve() != wanted for key,wanted in expected_paths.items())
            or Path(plan['prepared_baseline']['path']).resolve() != out/'frequency-baseline.json'
            or Path(plan['prepared_runtime']['path']).resolve() != out/'frequency-runtime.json'
            or type(plan['target_modes']) is not int
            or not state['M'] < plan['target_modes'] <= 64
            or type(plan['target_quadrature']) is not int
            or plan['target_quadrature'] <= 12*plan['target_modes']
            or plan['target_quadrature'] < state['runtime']['quadrature']
            or plan['target_quadrature'] & (plan['target_quadrature']-1)
            or type(plan['target_angular']) is not int
            or plan['target_angular'] < max(state['record']['angular'],32*plan['target_modes'])
            or plan['selected_mean_nodes'] != state['context']['mean_nodes']
            or type(plan['radial_refine']) is not int or plan['radial_refine'] < 1
            or type(plan['maximum_nodes']) is not int
            or plan['maximum_nodes'] < state['record']['raw_return']['nodes']
            or type(plan['inherited_owned_session']) is not bool):
        raise ValueError('The exact owned paths, complete resolution or frozen mean changed')
    baseline = shared.read(shared.checked(plan['prepared_baseline']))
    runtime = shared.read(shared.checked(plan['prepared_runtime']))
    if ({k:v for k,v in runtime.items() if k not in state['model'].RUNTIME_CONFIG_KEYS} != baseline
            or runtime['initialCheckpoint'] != str(state['packet'])
            or runtime['chordMaxCorrections'] != 3
            or runtime['traceFile'] != str(out/'fixed-actual-native-trace.jsonl')
            or baseline['modes'] != plan['target_modes']
            or baseline['quadrature'] != plan['target_quadrature']
            or runtime['steps'] != state['runtime']['steps']
            or {k:v for k,v in baseline.items() if k not in ('modes','quadrature')}
                != {k:v for k,v in state['baseline'].items() if k not in ('modes','quadrature')}):
        raise ValueError('The complete planned numerical resolution or frozen physical target changed')
    checked_gates(state['context'],**plan['target_gates'])
    port_path = shared.inside(work,plan['complete_port_output'],'The actual complete new port')
    execution_path = shared.inside(work,plan['complete_port_execution'],'The actual port execution')
    port_ref,execution_ref = shared.ref(port_path),shared.ref(execution_path)
    port,execution = shared.read(port_path),shared.read(execution_path)
    if (execution.get('status') != 'complete_actual_port_and_existing_common_modes_returned'
            or execution.get('actual_exporter_returncode') != 0
            or execution.get('kind') != 'complete_original_port_with_bounded_point_cache_execution'
            or execution.get('entry') != shared.ref(DESIGN/'export_bounded_point_cache_port.py')
            or execution.get('cache_entry') != shared.ref(DESIGN/'bounded_tail_point_cache.mjs')
            or execution.get('config') != plan['prepared_baseline']
            or execution.get('baseline_port') != plan['accepted_lower_mode_port']
            or execution.get('complete_port') != port_ref
            or Path(execution['original_source']).resolve() != state['original_topic']):
        raise ValueError('The complete bounded-port exporter did not actually return for this true parent and baseline')
    names = {'parameters','cut','common_modes','common_linear_slopes',
             'complete_target_modes','complete_target_linear_slopes'}
    checks = execution['actual_existing_lower_mode_compatibility']
    if set(checks) != names or any(checks[key] is not True for key in names):
        raise ValueError('Every original complete lower-mode compatibility check must actually pass')
    exporter = state['model'].module('_fixed_frequency_actual_bounded_port',
                                     DESIGN/'export_bounded_point_cache_port.py')
    original_exporter = exporter.SCRIPTS/'resume_m3/recovered_q021/export_original_worker_port.py'
    old_port = shared.read(shared.checked(plan['accepted_lower_mode_port']))
    M,oldM = plan['target_modes'],state['M']
    if (port['source']['config_sha256'] != plan['prepared_baseline']['sha256']
            or port['modes'] != [3*j for j in range(1,M+1)]
            or len(port['linearSlope']) != M
            or not all(type(x) in (int,float) and math.isfinite(x) for x in port['linearSlope'])
            or not exporter.numeric_same(old_port['parameters'],port['parameters'])
            or not exporter.numeric_same(old_port['cut'],port['cut'])
            or not exporter.numeric_same(old_port['modes'],port['modes'][:oldM])
            or not exporter.numeric_same(old_port['linearSlope'],port['linearSlope'][:oldM])):
        raise ValueError('The actual full new port differs from the unchanged physical target or returned comparison')
    source = Path(execution['actual_source']).resolve()
    if source != port_path.parent/'source' or source.is_symlink():
        raise ValueError('The actual bounded-port source is not its own exact source clone')
    raw_inventory = {name:row['sha256'] for name,row in memory.inventory(state['original_topic']).items()}
    wanted_inventory = dict(raw_inventory)
    wanted_inventory[memory.RECALIBRATION] = memory.BOUNDED_RECALIBRATION_SHA256
    wanted_inventory['scripts/held10-bounded-point-cache.mjs'] = shared.ref(memory.CACHE)['sha256']
    actual_inventory = {name:row['sha256'] for name,row in memory.inventory(source).items()}
    expected_exporter_command = [sys.executable,str(original_exporter),
        '--source-topic',str(source),'--config',plan['prepared_baseline']['path'],
        '--out',str(port_path)]
    if (execution['original_source_relative_sha256'] != raw_inventory
            or execution['actual_source_relative_sha256'] != wanted_inventory
            or actual_inventory != wanted_inventory
            or execution['original_exporter'] != shared.ref(original_exporter)
            or execution['original_exporter']['sha256'] != exporter.ORIGINAL_EXPORTER
            or execution['command'] != expected_exporter_command
            or port['source']['client_sha256'] != shared.ref(source/'scripts/950f-tail-client-v3.py')['sha256']
            or set(port['source']['source_sha256']) != memory.PACKET_NAMES
            or any(shared.ref(source/'scripts'/name)['sha256'] != digest
                   for name,digest in port['source']['source_sha256'].items())):
        raise ValueError('The actual complete port source/command is not the frozen exact bounded-cache clone')
    if (shared.read(port_path.with_suffix('.unused_worker_exit.json'))
            != execution['original_worker_exit_events']
            or shared.read(port_path.parent/'point-cache-storage.json') != execution['actual_cache_storage']):
        raise ValueError('The complete actual worker terminal/storage receipts changed')
    exits = execution['original_worker_exit_events']['events']
    if not exits or any(event.get('returncode') != 0 or event.get('calls') != 0 for event in exits):
        raise ValueError('The actual linear-only worker was not completely closed')
    if execution['actual_cache_storage']['peak_packed_bytes'] > 64*2**20:
        raise ValueError('The actual bounded-cache storage contract failed')
    native_manifest = shared.inside(work,plan['complete_native_manifest'],'The new complete native scope')
    native = memory.verify_prepared_native(native_manifest)
    native_data = shared.read(native_manifest)
    wanted = dict(M=M,spacing=3,quadrature=runtime['quadrature'],steps=runtime['steps'],
                  projectionFloor=.05,orientation=1,cuspAwareFlow=True)
    if (native['manifest']['path'] != plan['complete_native_memory_manifest']
            or Path(native['original_source_topic']).resolve() != state['original_topic']
            or native_data['fixed_scope'] != wanted
            or native_data['execution_provider']['workers']
                != state['native_data']['execution_provider']['workers']
            or native_data['native_files']['executable'] != plan['native_executable']):
        raise ValueError('The true complete native source or numerical scope differs from this plan')
    with gzip.open(state['packet'],'rt') as stream:
        packet = json.load(stream)
    transition = memory.verify_parent_packet_sources(packet['source_sha256'],native_manifest)
    del packet
    owner_mode = '--inherit-owned-session' if plan['inherited_owned_session'] else '--own-child-session'
    command = [sys.executable,'-u',str(ANALYTIC/'run_qr_fixed_support_actual_once.py'),
        '--process-record',str(out/'actual-process.json'),'--console',str(out/'actual-console.log'),
        owner_mode,'--','--repo',str(REPO),'--work',str(work),
        '--source-run',str(state['source']),'--native-source',str(native_manifest.parent),
        '--native-memory-manifest',plan['complete_native_memory_manifest'],
        '--base-tail-config',plan['prepared_baseline']['path'],
        '--tail-config',plan['prepared_runtime']['path'],'--port',str(port_path),
        '--outdir',plan['actual_fixed_output'],'--modes',str(M),
        '--angular',str(plan['target_angular']),'--tol',str(plan['target_gates']['tol']),
        '--bc-tol',str(plan['target_gates']['bc_tol']),
        '--physical-bc-tol',str(plan['target_gates']['physical_bc_tol']),
        '--radial-refine',str(plan['radial_refine']),'--max-nodes',str(plan['maximum_nodes']),
        '--verbose',str(plan['verbose']),'--resource-mode','complete-jacobian']
    resources = state['model'].module('_frequency_owner_original_complete_resources',
        ANALYTIC/'qr_fixed_support_actual_complete_jacobian_resources.py')
    source_hashes = dict(resources.sources())
    for path in [Path(__file__),*[BASE/name for name in PINS],
                 *state['model'].reviewed_source_paths(),*memory.source_files()]:
        source_hashes[str(path.resolve())] = shared.ref(path)['sha256']
    for item in [*state['references'],plan_ref,plan['prepared_baseline'],plan['prepared_runtime'],
                 plan['accepted_lower_mode_port'],port_ref,execution_ref,native['manifest']]:
        shared.checked(item)
    if describe() != plan['preparation_source_contract']:
        raise ValueError('A frozen actual command source changed')
    report = dict(schema=SCHEMA,status='true_own_frequency_original_owner_command_prepared',
        source=shared.ref(__file__),source_hashes=source_hashes,input_plan=plan_ref,
        parent=plan['parent'],ordinary_work=state['ordinary'],
        actual_complete_port=port_ref,actual_complete_port_execution=execution_ref,
        actual_complete_port_source_relative_sha256=actual_inventory,
        actual_native_manifest=shared.ref(native_manifest),
        actual_native_memory_manifest=native['manifest'],
        actual_native_memory_preparation=native,actual_parent_native_transition=transition,
        selected_baseline=plan['prepared_baseline'],selected_runtime=plan['prepared_runtime'],
        source_modes=oldM,target_modes=M,source_mean_nodes=state['context']['mean_nodes'],
        target_angular=plan['target_angular'],target_quadrature=runtime['quadrature'],
        original_native_RK_steps=runtime['steps'],target_gates=plan['target_gates'],
        complete_fixed_problem_and_mean_unchanged=True,
        all_original_nodes_PPoly_parameters_and_exact_lift_retained_by_original_prepare=True,
        actual_owner_argv=command,actual_process_record=str(out/'actual-process.json'),
        actual_fixed_run=str(Path(plan['actual_fixed_output'])/'run.json'),
        all_original_per_phase_prefix_and_per_request_native_gates_still_execute=True,
        target_field_factory_lift_J_BVP_or_full_H_solve_not_yet_executed=True,
        owner_or_waiter_started=False,actual_frequency_refinement_accepted=False,
        convergence_or_README_completion_claimed=False)
    if shutil.disk_usage(out).free < 16*2**20+len(json.dumps(report,allow_nan=False).encode()):
        raise OSError('Preserve the complete command plus an independent 16 MiB metadata spare')
    shared.write_new(out/'owner-command.json',report)
    print(json.dumps(dict(status=report['status'],command=shared.ref(out/'owner-command.json'),
                         actual_owner_started=False)),flush=True)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action',required=True)
    sub.add_parser('describe')
    item = sub.add_parser('prepare')
    for name in ('work','source-run','outdir'):
        item.add_argument('--'+name,type=Path,required=True)
    item.add_argument('--execution-root-owner-sha256',required=True)
    item.add_argument('--modes',type=int,required=True)
    item.add_argument('--quadrature',type=int)
    item.add_argument('--angular',type=int)
    item.add_argument('--tol',type=float,required=True)
    item.add_argument('--bc-tol',type=float)
    item.add_argument('--physical-bc-tol',type=float)
    item.add_argument('--radial-refine',type=int,default=1)
    item.add_argument('--max-nodes',type=int,default=6000)
    item.add_argument('--verbose',type=int,default=2)
    ownership = item.add_mutually_exclusive_group(required=True)
    ownership.add_argument('--own-child-session',action='store_true')
    ownership.add_argument('--inherit-owned-session',action='store_true')
    item = sub.add_parser('finalize')
    item.add_argument('--input-plan',type=Path,required=True)
    args = parser.parse_args()
    if args.action == 'describe':
        print(json.dumps(describe(),indent=2,allow_nan=False),flush=True)
    else:
        globals()[args.action](args)


if __name__ == '__main__':
    main()
