#!/usr/bin/env python3
"""Run frozen 87f actual-DN prefix with a separate complete tmpfs storage root.

This is an honest additional OS entry. The integral64/full-CSR/QR driver is
really delegated in-process under its unchanged argv and retains its own
execution record and checker. The old native4/chord3/eight-outer mathematics
is unchanged. Native binary inputs/outputs stay in the original ordinary DN
work directory; only the complete prefix output/three stores use tmpfs.
"""
import os
for _key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'
import argparse
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_actual_dn_integral_qr_driver_v2 as original
import prefix_tmpfs_complete_jacobian_driver as resource
import prefix_tmpfs_post_qr_phase_driver as phase_resource
import tmpfs_complete_prefix_budget as joint
import tmpfs_post_qr_phase_budget as post_qr
import actual_dn_tmpfs_phase_budget as phase
import native_complete_memory as native_memory

SCHEMA = 'original-actual-DN-integral64-complete-prefix-tmpfs-execution-v1'
RESOURCE_PROFILE = 'original-integral64-complete-prefix-QR-additional-tmpfs-phase-gates-v1'
TERMINAL_NAME = 'actual-dn-tmpfs-prefix-execution.json'
EXPECTED = {
    HERE/'prefix_actual_dn_integral_qr_driver_v2.py':
        '87fcbc52f7c148abf1517bf91eaa94f033cba7d79fd3914e65eba88161c2c0cd',
    HERE/'prefix_tmpfs_complete_jacobian_driver.py':
        '469f271cb36fa10b2d33940a961f6b925d58378b21495a7fa194e87fbfc0e179',
    HERE/'tmpfs_complete_prefix_budget.py':
        'ebbf5cd325dd73692f8534869a187adc920f01c16117bbdba5dc454a3db6b8ce',
    HERE/'prefix_tmpfs_post_qr_phase_driver.py':
        'f3ebb4936ef1cbcce2b1647a49e739436a569dd3ba1461244fe602b1181d5dda',
    HERE/'tmpfs_post_qr_phase_budget.py':
        '7dc36a14291120421e91ba14e0a7949af94fda8e09b715d8ad37d8999ded98c4',
}


def source_files():
    for path, expected in EXPECTED.items():
        if joint.sha(path) != expected:
            raise ValueError('The frozen original DN/tmpfs dependency changed: '+str(path))
    phase_resource.source_contract()
    # Use the explicit frozen dependency closure, not the set of arbitrary
    # modules loaded in this interpreter. A reader imports extra providers;
    # those cannot retroactively alter the real producer's source inventory.
    frozen = resource.assembly.contract()['frozen_dependency_hashes']
    return list(dict.fromkeys([Path(__file__).resolve(), Path(phase.__file__).resolve(),
        *EXPECTED, *resource.EXPECTED, *original.source_files(), *map(Path, frozen),
        *native_memory.source_files()]))


def description():
    return dict(schema=SCHEMA, execution_resource_profile=RESOURCE_PROFILE,
        source=joint.ref(__file__), source_hashes={str(p):joint.sha(p) for p in source_files()},
        delegated_original_entry=joint.ref(original.__file__),
        delegated_original_profile=original.RESOURCE_PROFILE,
        additional_prefix_budget_source=joint.ref(phase.__file__),
        full_prefix_tmpfs_gate_source=joint.ref(phase_resource.__file__),
        post_QR_budget_source=joint.ref(post_qr.__file__),
        actual_constructor_and_mapping_returns_required_for_phase_transition=True,
        original_DN_minimum_disk_spare_bytes=512*joint.MIB,
        prefix_only_tmpfs_storage=True, native_binary_and_trace_storage_moved_to_tmpfs=False,
        persistent_Node_observed_without_RAM_credit=True,
        native_active_phase_peak_RAM_bound_claimed=False,
        original_full_H_J_audit_and_8outer_gates_changed=False,
        source_description_constructs_no_core_or_native_request=True)


def delegated(arguments, block):
    if type(block) is not int or block != 8:
        raise ValueError('Keep the original complete radial RHS/Jacobian block eight')
    return [str(Path(original.__file__).resolve()), '--rhs-block', '8', *map(str, arguments)]


def native_context(arguments):
    option = resource.option
    runtime = Path(option(arguments, '--tail-config')).resolve(strict=True)
    dn_root = joint.ordinary_path(runtime.parent)
    mount = phase.filesystem(dn_root)
    if mount['filesystem_type'] in ('tmpfs', 'ramfs'):
        raise ValueError('This prefix-only route requires native output on a non-memory-backed filesystem')
    settings = json.loads(Path(option(arguments, '--core-config')).read_text())
    if settings.get('homotopy') != 1 or settings.get('curvature_blend') != 1:
        raise ValueError('This original DN prefix entry requires the real lambda-one design source')
    config = json.loads(runtime.read_text())
    manifest = Path(os.environ['VISIBLE_FLEX_NATIVE_MANIFEST']).resolve(strict=True)
    source = Path(option(arguments, '--source-topic')).resolve(strict=True)
    trace = Path(config['traceFile'])
    runs = Path(os.environ['VISIBLE_FLEX_NATIVE_RUN_DIR'])
    if (runtime != dn_root/'runtime-tail-settings.json'
            or source != dn_root/'native-source'
            or manifest != source/'native-manifest.json'
            or trace != dn_root/'worker-trace.jsonl' or runs != dn_root/'native-runs'
            or os.environ.get('VISIBLE_FLEX_NATIVE_MANIFEST_SHA256') != joint.sha(manifest)):
        raise ValueError('The original actual-DN native/runtime source paths differ')
    prepared = native_memory.verify_prepared_native(manifest)
    environment = native_memory.execution_environment(manifest, trace)
    if any(os.environ.get(key) != value for key, value in environment.items()):
        raise ValueError('The actual complete native-memory environment differs')
    native = json.loads(manifest.read_text())
    if native['execution_provider']['workers'] != 4 or config.get('chordMaxCorrections') != 3:
        raise ValueError('Keep the original native4 and chord3 execution')
    for path in (source, runtime, manifest):
        joint.ordinary_path(path, device=mount['st_dev'])
    return dict(native_work_directory=str(dn_root), actual_native_mount=mount,
        source_topic=str(source), runtime_tail_config=joint.ref(runtime),
        native_manifest=joint.ref(manifest), native_run_directory=str(runs),
        original_trace_path=str(trace), prepared_native_memory=prepared,
        actual_native_memory_environment=environment,
        native_active_phase_RAM_not_estimated_by_prefix_budget=True,
        no_native_file_relocated_or_reencoded=True)


def check_execution(path, actual_argv, wrapper, portable, block, expected_sha=None):
    path, wrapper, portable = map(lambda p:Path(p).resolve(), (path, wrapper, portable))
    actual_argv = list(map(str, actual_argv))
    if (wrapper != Path(__file__).resolve() or portable != original.PORTABLE or block != 8
            or actual_argv[1:4] != [str(wrapper), '--rhs-block', '8']
            or path.name != TERMINAL_NAME
            or (expected_sha is not None and joint.sha(path) != expected_sha)):
        raise ValueError('The explicit additional tmpfs prefix command/source differs')
    arguments = actual_argv[4:]
    out = Path(resource.option(arguments, '--outdir')).resolve()
    data = json.loads(path.read_text())
    sources = {str(p):joint.sha(p) for p in source_files()}
    expected = dict(schema=SCHEMA, execution_resource_profile=RESOURCE_PROFILE,
        actual_outer_command=actual_argv[1:],
        delegated_in_process_command=delegated(arguments, block),
        original_portable_argv=[actual_argv[0], str(portable), *arguments],
        original_DN_minimum_prefix_disk_spare_bytes=512*joint.MIB,
        source_hashes=sources, wrapper_returned_normally=True,
        all_owned_resource_and_client_hooks_restored=True,
        original_integral64_entry_relabelled_as_OS_child=False,
        source_only_prefix_bound_claimed_as_native_phase_peak=False,
        added_model_Jacobian_native_or_audit_calls=0,
        original_numerical_or_scientific_gates_changed=False,
        prefix_tmpfs_root=str(out.parent), actual_prefix_outdir=str(out),
        complete_original_packet_output_capacity=phase.packet_allowance(arguments))
    if path.parent != out or any(data.get(key) != value for key, value in expected.items()):
        raise ValueError('The complete additional tmpfs prefix execution differs')
    start = joint.small_json(Path(data['start_record']['path']))
    if (joint.ref(data['start_record']['path']) != data['start_record']
            or Path(data['start_record']['path']) != out.with_name(out.name+'-tmpfs-DN-prefix-start.json')
            or start.get('source_hashes') != sources
            or start.get('wrapper_returned_normally') is not False
            or start.get('actual_outer_command') != expected['actual_outer_command']):
        raise ValueError('The additional prefix terminal lacks its real immutable start')
    resource_ref = data['additional_resource_execution']
    if joint.ref(resource_ref['path']) != resource_ref:
        raise ValueError('The real additional tmpfs resource terminal changed')
    receipt = joint.small_json(resource_ref['path'])
    if (Path(resource_ref['path']) != out.parent/'tmpfs-joint-budget/execution.json'
            or receipt.get('schema') != post_qr.SCHEMA
            or receipt.get('status') != 'delegated_original_entry_returned_no_scientific_acceptance_inferred'
            or receipt.get('actual_child_outdir') != str(out)
            or receipt.get('owned_resource_hooks_restored') is not True
            or receipt.get('full_original_mathematical_and_storage_bodies_retained') is not True
            or receipt.get('accepted_scientific_field_inferred') is not False):
        raise ValueError('The original whole-prefix tmpfs resource scope was not returned')
    owner_ref = receipt['owner']
    if joint.ref(owner_ref['path']) != owner_ref:
        raise ValueError('The actual private tmpfs owner changed')
    owner = joint.small_json(owner_ref['path'])
    if (owner.get('source_hashes') != sources
            or owner.get('actual_command') != expected['actual_outer_command']
            or owner.get('delegated_in_process_command') != expected['delegated_in_process_command']
            or owner.get('actual_child_outdir') != str(out)
            or owner.get('tmpfs_root') != str(out.parent)
            or owner.get('initial_input_references', {}).get('native_context') != data['native_context']
            or owner.get('initial_input_references', {}).get('packet_output_capacity')
               != expected['complete_original_packet_output_capacity']):
        raise ValueError('The real prefix owner does not bind its distinct native/source roots')
    observation = data['sequential_native_observation']
    if (observation.get('schema') != phase.SCHEMA
            or observation.get('active_call') is not None
            or observation.get('clients_constructed') != 1
            or observation.get('clients_closed') != 1
            or observation.get('last_original_worker_returncode') != 0
            or observation.get('owned_loader_and_client_hooks_restored') is not True
            or observation.get('private_portable_modules_loaded') != 1
            or observation.get('private_portable_modules_restored') != 1
            or observation.get('observed_Node_or_tmpfs_RSS_credited_as_available_RAM') is not False
            or observation.get('observations_not_a_native_peak_RAM_bound') is not True):
        raise ValueError('The real sequential tail/prefix lifecycle was not returned')
    for name in ('coupled_source', 'client_source', 'portable_source'):
        if joint.ref(observation[name]['path']) != observation[name]:
            raise ValueError('The original observed source changed')
    native = data['native_context']
    for name in ('runtime_tail_config', 'native_manifest'):
        if joint.ref(native[name]['path']) != native[name]:
            raise ValueError('The actual native/runtime binding changed')
    if (Path(native['native_work_directory']) in out.parents
            or native.get('native_active_phase_RAM_not_estimated_by_prefix_budget') is not True
            or native['actual_native_mount']['filesystem_type'] in ('tmpfs', 'ramfs')):
        raise ValueError('The distinct prefix/native storage scope differs')
    inner = data['delegated_original_execution']
    if (Path(inner['path']) != out/original.TERMINAL_NAME
            or original.ref(inner['path']) != inner):
        raise ValueError('The frozen fifth prefix execution comes from another output')
    original.check_execution(inner['path'], [actual_argv[0], *delegated(arguments, block)],
        original.__file__, portable, block, inner['sha256'])
    # The coordinator/reader separately rechecks all original prepared/native
    # request receipts; this additional check does not replace those gates.
    return original.ref(path)


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--rhs-block', type=int, default=8)
    parser.add_argument('--describe', action='store_true')
    options, arguments = parser.parse_known_args()
    command = list(sys.argv)
    inner_command = delegated(arguments, options.rhs_block)
    contract = description()
    if options.describe:
        print(json.dumps(contract, indent=2, allow_nan=False), flush=True)
        return
    if '--help' in arguments or '-h' in arguments:
        previous_argv = sys.argv
        sys.argv = inner_command
        try:
            return original.main()
        finally:
            sys.argv = previous_argv
    native = native_context(arguments)
    out = joint.ordinary_path(Path(resource.option(arguments, '--outdir')), must_exist=False)
    if out.name != 'actual' or Path(native['native_work_directory']) in out.parents:
        raise ValueError('Use a separate fresh private /tmp prefix root/actual')
    estimate, initial = phase.initial_context(arguments)
    packets = phase.packet_allowance(arguments)
    observer = phase.SequentialNativeObservation(native['source_topic'], original.PORTABLE,
        out/'tail', packets['maximum_original_client_queries'])
    initial.update(native_context=native, packet_output_capacity=packets,
                   native_phase_RAM_not_inferred_from_prefix_budget=True)
    guard = phase.DNPrefixJointBudget(out.parent, out,
        memory_reader=resource.budget.memory, initial_estimate=estimate,
        source_hashes=contract['source_hashes'], actual_command=command,
        delegated_command=inner_command, input_references=initial,
        storage_owner_contracts=resource.source_contract()['storage_owner_contracts'],
        native_observer=observer, packet_capacity=packets)
    start = out.with_name(out.name+'-tmpfs-DN-prefix-start.json')
    record = dict(schema=SCHEMA, execution_resource_profile=RESOURCE_PROFILE,
        actual_outer_command=command, delegated_in_process_command=inner_command,
        original_portable_argv=[sys.executable, str(original.PORTABLE), *arguments],
        original_DN_minimum_prefix_disk_spare_bytes=512*joint.MIB,
        source_hashes=contract['source_hashes'], wrapper_returned_normally=False,
        all_owned_resource_and_client_hooks_restored=False,
        original_integral64_entry_relabelled_as_OS_child=False,
        source_only_prefix_bound_claimed_as_native_phase_peak=False,
        added_model_Jacobian_native_or_audit_calls=0,
        original_numerical_or_scientific_gates_changed=False,
        prefix_tmpfs_root=str(out.parent), actual_prefix_outdir=str(out),
        native_context=native, complete_original_packet_output_capacity=packets)
    with start.open('x') as stream:
        stream.write(json.dumps(record, indent=2, allow_nan=False)+'\n')
    restore_resource = restore_observer = None
    resource_state = None
    status = 'additional_resource_entry_started'
    exception = None
    started = time.monotonic()
    previous_argv = sys.argv
    try:
        guard.gate('initial_actual_DN_prefix_tmpfs_capacity')
        resource_state, restore_resource = phase_resource.install_hooks(guard)
        event = original.module('_actual_DN_tmpfs_observer_event_scope', original.EVENT)
        loader_owner = event.previous.original.storage_driver.previous
        restore_observer = observer.install_loader(loader_owner)
        observer.active_inner = True
        sys.argv = inner_command
        value = original.main()
        record['wrapper_returned_normally'] = True
        status = 'delegated_original_entry_returned_no_scientific_acceptance_inferred'
        return value
    except BaseException as error:
        status = 'delegated_or_additional_resource_entry_interrupted_or_failed'
        exception = type(error).__module__+'.'+type(error).__qualname__+': '+str(error)[:2048]
        raise
    finally:
        sys.argv = previous_argv
        observer.active_inner = False
        try:
            if restore_observer is not None:
                restore_observer()
        finally:
            try:
                if restore_resource is not None:
                    restore_resource()
            finally:
                restored = ((restore_resource is None or resource_state['restored'])
                    and (restore_observer is None or observer.records['owned_loader_and_client_hooks_restored']))
                record['all_owned_resource_and_client_hooks_restored'] = restored
                record['sequential_native_observation'] = observer.records
                record['start_record'] = joint.ref(start)
                record['seconds_this_outer'] = time.monotonic()-started
                if exception is not None:
                    record['actual_exception'] = exception
                guard.finish(status, hooks_restored=restored, exception=exception)
                record['additional_resource_execution'] = joint.ref(guard.directory/'execution.json')
                inner = out/original.TERMINAL_NAME
                if inner.is_file():
                    record['delegated_original_execution'] = original.ref(inner)
                if out.is_dir():
                    with (out/TERMINAL_NAME).open('x') as stream:
                        stream.write(json.dumps(record, indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
