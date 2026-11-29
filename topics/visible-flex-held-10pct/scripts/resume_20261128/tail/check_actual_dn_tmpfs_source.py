#!/usr/bin/env python3
"""Check only real sources and owned loader restoration; construct no field.

This check imports the actual restored shared Python sources and installs the
new native-client observation methods, but never constructs a client or calls
its methods.  It does not create a production tmpfs owner, run a resource gate,
load a checkpoint array, build a core, factor a matrix or make a native call.
"""
import argparse
import json
from pathlib import Path
import resource as process_resource
import subprocess
import sys
import time
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_actual_dn_tmpfs_qr_driver as entry
import continue_original_actual_dn_tmpfs_prefix_qr as coordinator


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-topic', type=Path, required=True,
        help='Existing exact shared-source tree; imported read-only, never run')
    parser.add_argument('--report', type=Path, required=True)
    args = parser.parse_args()
    begin = time.monotonic()
    if args.report.exists():
        raise FileExistsError(args.report)
    source = args.source_topic.resolve(strict=True)
    files = [HERE/name for name in (
        'actual_dn_tmpfs_phase_budget.py', 'prefix_actual_dn_tmpfs_qr_driver.py',
        'continue_original_actual_dn_tmpfs_prefix_qr.py',
        'tmpfs_prefix_qr_actual_coupled_prefix.py', 'check_actual_dn_tmpfs_source.py')]
    for path in files:
        compile(path.read_bytes(), str(path), 'exec')
    contract = entry.description()
    before_inventory = dict(contract['source_hashes'])
    import tmpfs_prefix_qr_actual_coupled_prefix as reader
    after_inventory = entry.description()['source_hashes']
    if before_inventory != after_inventory:
        raise RuntimeError('Importing the reader changed the actual producer inventory')
    if coordinator.qr_execution is not entry or reader.qr_execution is not entry:
        raise RuntimeError('The real coordinator/reader do not select this prefix entry')
    if reader.CHORD_SHA != entry.joint.sha(coordinator.__file__):
        raise RuntimeError('The distinct reader is not pinned to the actual producer')
    if (not coordinator.SOURCE_DERIVATION[
            'reverse_declared_storage_and_identity_edits_recovers_complete_original_source']
            or not reader.SOURCE_DERIVATION[
            'reverse_declared_edits_recovers_complete_original_reader']):
        raise RuntimeError('A declared identity/path change is not exactly reversible')

    original = entry.original
    resource = entry.resource
    event = original.module('_source_only_actual_DN_tmpfs_event_owner', original.EVENT)
    loader_owner = event.previous.original.storage_driver.previous
    expected_owner = resource.original.previous.previous.original.storage_driver.previous
    if loader_owner is not expected_owner:
        raise RuntimeError('The actual integral and tmpfs stacks have different loader owners')
    original_loader = loader_owner.load_module
    phase_guard = SimpleNamespace(execution_phase=entry.post_qr.FULL)
    hook_state, restore_resource = entry.phase_resource.install_hooks(phase_guard)
    observer = entry.phase.SequentialNativeObservation(source, original.PORTABLE,
        args.report.parent/'unused-observer-only-prefix'/'tail', 24)
    restore_observer = None
    cls = None
    original_methods = None
    portable = None
    try:
        restore_observer = observer.install_loader(loader_owner)
        portable = loader_owner.load_module('_source_only_actual_DN_portable', original.PORTABLE)
        coupled = portable.module('_source_only_actual_DN_coupled', observer.coupled)
        cls = coupled.client.WeightedTailPort
        if len(observer.methods) != 3:
            raise RuntimeError('The actual original client class was not intercepted once')
        original_methods = {name: before for owner, name, before, after in observer.methods}
        if any(owner is not cls or getattr(cls, name) is not after
               for owner, name, before, after in observer.methods):
            raise RuntimeError('The actual native-client method bindings differ')
        if not all(resource.assembly.contract()['code_identity'].values()):
            raise RuntimeError('An original protected complete arithmetic code object changed')
        if observer.records['clients_constructed'] or observer.records['actual_solve_method_calls']:
            raise RuntimeError('A source-only check unexpectedly executed a native operation')
    finally:
        try:
            if restore_observer is not None:
                restore_observer()
        finally:
            restore_resource()
    if (loader_owner.load_module is not original_loader
            or not hook_state['restored'] or not hook_state['post_QR_metadata_hooks_restored']
            or not observer.records['owned_loader_and_client_hooks_restored']
            or observer.records['private_portable_modules_loaded'] != 1
            or observer.records['private_portable_modules_restored'] != 1
            or cls is None or original_methods is None
            or any(getattr(cls, name) is not function for name, function in original_methods.items())):
        raise RuntimeError('The real additional source hooks did not all restore')
    if entry.description()['source_hashes'] != before_inventory:
        raise RuntimeError('Read-only actual source loading changed the frozen inventory')

    cli = []
    for path in (Path(entry.__file__), Path(coordinator.__file__), Path(reader.__file__)):
        for flag in ('--help', '--describe'):
            result = subprocess.run([sys.executable, str(path), flag],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            if result.returncode:
                raise RuntimeError(path.name+' '+flag+' failed: '+result.stderr[-3000:])
            cli.append(dict(source=entry.joint.ref(path), flag=flag,
                returncode=result.returncode, stdout_bytes=len(result.stdout.encode()),
                stderr_bytes=len(result.stderr.encode())))
    report = dict(kind='source_only_sixth_actual_DN_prefix_tmpfs_entry_check',
        status='actual_compile_import_reversible_source_and_loader_checks_returned',
        source=entry.joint.ref(__file__),
        compiled_sources=[entry.joint.ref(path) for path in files],
        canonical_complete_dependency_count=len(before_inventory),
        source_hashes=before_inventory,
        canonical_producer_inventory_stable_after_actual_reader_and_shared_imports=True,
        actual_coordinator_schema=coordinator.SCHEMA, actual_source_kind=reader.SOURCE_KIND,
        coordinator_source_derivation=coordinator.SOURCE_DERIVATION,
        reader_source_derivation=reader.SOURCE_DERIVATION,
        actual_original_loader_module=entry.joint.ref(loader_owner.__file__),
        actual_original_portable_source=entry.joint.ref(original.PORTABLE),
        actual_restored_shared_sources={name: entry.joint.ref(source/'scripts'/name)
            for name in ('db6f-prefix-coupled.py', '950f-tail-client-v3.py',
                         '950f-prefix-adaptive-chart-bvp-v2.py', '950f-prefix-warped-bvp.py')},
        original_eight_protected_code_identities=resource.assembly.contract()['code_identity'],
        actual_metadata_resource_hook_installation_and_restoration=hook_state,
        actual_client_class_observation_without_instance=observer.records,
        all_actual_original_loader_and_client_methods_restored=True,
        packet_capacity_for_original_four_warm_factor_list=entry.phase.packet_allowance(
            ['--tail-warmup', '.25', '.5', '.75', '.9']),
        source_only_packet_capacity_is_not_native_RAM_or_unbounded_stderr_guarantee=True,
        real_client_instances_created=0, core_instances_created=0,
        raw_scientific_array_values_loaded=0, numerical_J_or_factor_calls=0,
        production_resource_gates_executed=0, native_calls=0, model_audits=0,
        actual_QR_mapping_or_prefix_native_transitions_executed=False,
        positive_lambda_one_DN_field_available_to_this_check=False,
        old_sources_or_scientific_files_modified=False,
        CLI_checks=cli, actual_seconds=time.monotonic()-begin,
        peak_process_RSS_KiB=process_resource.getrusage(process_resource.RUSAGE_SELF).ru_maxrss)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    with args.report.open('x') as stream:
        stream.write(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps(dict(status=report['status'], report=entry.joint.ref(args.report),
        source_count=len(before_inventory), compile_count=len(files), CLI_count=len(cli),
        actual_seconds=report['actual_seconds'], peak_RSS_KiB=report['peak_process_RSS_KiB']),
        allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
