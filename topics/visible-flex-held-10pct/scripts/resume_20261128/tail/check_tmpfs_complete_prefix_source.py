#!/usr/bin/env python3
"""One source/resource check only: no core, matrix, QR, native or BVP call."""
import argparse
import json
from pathlib import Path
import resource
import subprocess
import sys
import time
import uuid

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_tmpfs_complete_jacobian_driver as entry
joint, budget, assembly, allocator = entry.joint, entry.budget, entry.assembly, entry.allocator


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--original-command', required=True, type=Path)
    parser.add_argument('--report', required=True, type=Path)
    args = parser.parse_args()
    if args.report.exists():
        raise FileExistsError(args.report)
    started = time.monotonic()
    command_record = joint.small_json(args.original_command)
    command = command_record['command']
    if (command[1] != '-u' or Path(command[2]).resolve()
            != Path(entry.original.__file__).resolve()):
        raise ValueError('This check requires the actual prepared ef490 command')
    for name in ('tmpfs_complete_prefix_budget.py', 'prefix_tmpfs_complete_jacobian_driver.py',
                 'check_tmpfs_complete_prefix_source.py'):
        p = HERE/name
        compile(p.read_text(), str(p), 'exec')
    contract = entry.source_contract()
    estimate, initial = entry.initial_context(command[3:])
    ctx = joint.context(estimate, 'source_only_actual_literal_headers_not_a_pre_J_execution')
    memory = budget.memory()
    at_zero = joint.required(ctx, memory, 0)
    at_full = joint.required(ctx, memory, ctx['full_tmpfs_backing_bound_bytes'])
    if (at_zero['joint_remaining_RAM_required_bytes'] != at_full['joint_remaining_RAM_required_bytes']
            or at_zero['remaining_tmpfs_free_bytes_required']-at_full['remaining_tmpfs_free_bytes_required']
                != ctx['full_tmpfs_backing_bound_bytes']):
        raise AssertionError('Allocated disk capacity was incorrectly credited as RAM')

    class SourceOnlyProbe:
        def __init__(self):
            self.events = []
            self.contexts = []
            self.memory_reads = 0
        def bind_estimate(self, value):
            self.contexts.append(joint.context(value, 'source_only_scalar_budget_call'))
        def gate(self, phase):
            # This is explicitly not a resource approval or a scientific run.
            self.events.append(phase)
        def observe_original_memory(self, value):
            self.memory_reads += 1
    probe = SourceOnlyProbe()
    before = dict(budget=budget.budget, memory=budget.memory,
        trim=allocator.collect_and_trim,
        pair=assembly.original_partials._FullPartialPair.create,
        CSR=assembly.AssembledCSRStore.__init__,
        factor=assembly.ReclaimedCompleteFactorStore.__init__,
        adopt=assembly.AdoptedBeforeQRMappedBlockQR.__init__.__globals__['CompleteCSRBeforeQRStore'])
    hook_state, restore = entry.install_hooks(probe)
    try:
        during = assembly.contract()['code_identity']
        observed = budget.memory()
        assert probe.events == [] and probe.memory_reads == 1
        assert observed['available_bytes'] >= 0
        trim = allocator.collect_and_trim()
        assert trim['only_unallocated_allocator_pages_trimmed'] is True
        assert probe.events == ['after_original_collect_and_trim']
        options = dict(baseline_mib=estimate['non_J_baseline_bytes']/budget.MIB,
            misc_mib=64., external_mib=512., jacobian_block=8, assembly_block=16,
            max_nodes=int(entry.option(command[3:], '--max-nodes')),
            minimum_disk_reserve_mib=128.)
        original_value = before['budget'](ctx['n'], ctx['nodes'], ctx['parameters'], **options)
        wrapped_value = budget.budget(ctx['n'], ctx['nodes'], ctx['parameters'], **options)
        assert wrapped_value == original_value
        assert probe.events[-1] == 'actual_current_mesh_pre_J'
        assert probe.contexts[-1]['original_budget_json_sha256'] == joint.context(
            original_value, 'comparison')['original_budget_json_sha256']
    finally:
        restore()
    after = dict(budget=budget.budget, memory=budget.memory,
        trim=allocator.collect_and_trim,
        pair=assembly.original_partials._FullPartialPair.create,
        CSR=assembly.AssembledCSRStore.__init__,
        factor=assembly.ReclaimedCompleteFactorStore.__init__,
        adopt=assembly.AdoptedBeforeQRMappedBlockQR.__init__.__globals__['CompleteCSRBeforeQRStore'])
    assert all(after[name] is function for name, function in before.items())
    assert all(assembly.contract()['code_identity'].values())
    assert hook_state['restored'] and not hook_state['restoration_conflicts']

    root = Path('/tmp')/('held10-tmpfs-source-observation-'+uuid.uuid4().hex)
    guard = joint.JointBudget(root, root/'no-scientific-child-created',
        memory_reader=budget.memory, initial_estimate=estimate,
        source_hashes=contract['source_hashes'], actual_command=list(sys.argv),
        delegated_command=None, input_references=initial,
        storage_owner_contracts=contract['storage_owner_contracts'])
    snapshot = guard.snapshot('source_only_nonblocking_tmpfs_observation')
    assert all(row['file_count'] == 0 for row in snapshot['current_owned_backing'].values())
    assert not guard.out.exists()
    guard.finish('source_only_observation_no_original_entry_executed', hooks_restored=True)
    calls = []
    for flags in (['--help'], ['--describe']):
        result = subprocess.run([sys.executable, str(Path(entry.__file__)), *flags],
            capture_output=True, text=True, check=False)
        calls.append(dict(arguments=flags, returncode=result.returncode,
            stdout_bytes=len(result.stdout.encode()), stderr=result.stderr[-2000:]))
        if result.returncode != 0:
            raise AssertionError('A source-only CLI did not return normally')
    report = dict(status='tmpfs_source_and_resource_only_checks_completed',
        source=joint.ref(__file__), source_hashes=contract['source_hashes'],
        original_command=joint.ref(args.original_command),
        actual_literal_restart_headers=initial, original_scalar_budget=estimate,
        protected_original_code_identity_during_hooks=during,
        hook_installation_and_restoration=hook_state,
        source_only_probe_events=probe.events,
        original_memory_read_did_not_wait_or_write=True,
        original_collect_and_trim_completed_before_extra_probe_callback=True,
        pure_original_budget_value_equal_after_hook=True,
        allocated_backing_integer_extremes=dict(zero=at_zero, full=at_full,
            explicitly_counterfactual_capacity_inputs_not_actual_backing=True),
        actual_nonblocking_tmpfs_observation=snapshot,
        actual_observation_owner=joint.ref(guard.directory/'owner.json'),
        all_original_sources_unchanged=True, actual_CLI_calls=calls,
        actual_core_instances=0, actual_scientific_evaluations=0,
        actual_partial_or_CSR_or_factor_constructions=0,
        actual_native_or_BVP_calls=0, accepted_field_inferred=False,
        original_numeric_or_storage_matrices_not_retested=True,
        elapsed_seconds=time.monotonic()-started,
        peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    joint.atomic_json(args.report, report)
    print(json.dumps(dict(status=report['status'], report=joint.ref(args.report),
        elapsed_seconds=report['elapsed_seconds'], peak_RSS_KiB=report['peak_RSS_KiB'])), flush=True)


if __name__ == '__main__':
    main()
