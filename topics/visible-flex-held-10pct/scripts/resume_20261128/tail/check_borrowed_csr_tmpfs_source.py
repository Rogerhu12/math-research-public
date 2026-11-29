#!/usr/bin/env python3
"""Source/real-metadata check only; never run a model, J, replay or cleanup."""
import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_borrowed_csr_tmpfs_driver as entry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepared-command', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    if args.output.exists():
        raise FileExistsError('Preserve any previous actual source-only observation')
    prepared = json.loads(args.prepared_command.read_text())
    command = prepared['command']
    if Path(command[2]) != Path(entry.previous.__file__):
        raise ValueError('Use the real frozen retained-CSR/core-rule command record')
    forwarded = command[3:]
    scientific = forwarded[forwarded.index('--')+1:]
    source_refs = {}
    for path in (Path(__file__), Path(entry.__file__), Path(entry.allocation_module.__file__)):
        compile(path.read_text(), str(path), 'exec')
        source_refs[str(path)] = entry.full.ref(path)
    contract = entry.source_contract()
    ledger = entry.allocation_module.BorrowedAllocation(
        entry.option(forwarded, '--retained-csr-candidate'),
        entry.option(forwarded, '--retained-owner-terminal'),
        entry.option(forwarded, '--tmpfs-root'), entry.option(scientific, '--outdir'),
        retire_after_use=True)
    replay = entry.replay_module.Replay(
        entry.option(forwarded, '--retained-csr-candidate'),
        entry.option(forwarded, '--complete-storage-identity'),
        [sys.executable, '-u', str(entry.BASE/'design/prefix_complete_jacobian_integral_driver.py'),
         *scientific], Path(entry.option(scientific, '--outdir')))
    before = entry.identities()
    installs, restore = entry.install_event_capture(ledger)
    try:
        state, restore_replay = replay.install_budget_event(entry.event_module)
        try:
            original, derived, change = entry.event_module.derive_event_main()
            compile(derived, '<source-only-explicit-borrowed-disk-main>', 'exec')
            reverse = derived
            for edit in reversed(change['exact_changes']):
                if reverse.count(edit['after']) != 1:
                    raise ValueError('The full composed resource/replay inverse is ambiguous')
                reverse = reverse.replace(edit['after'], edit['before'])
            if reverse != original:
                raise ValueError('The six composed explicit edits do not restore original main')
            unchanged_main = entry.make_main(ledger)()
            if unchanged_main.__code__ is not entry.phase.original.main.__code__:
                raise ValueError('The original thin main code object changed')
        finally:
            restore_replay()
    finally:
        restore()
    actual_restore = entry.restored_identities(before)
    if not all(actual_restore.values()) or not all(row['restored'] for row in installs):
        raise RuntimeError('The real source-only hook installation did not restore')
    estimate, header = entry.phase.original.initial_context(scientific)
    ctx = entry.full.context(estimate, 'real_NPY_header_source_only_scalar_check')
    memory = entry.phase.original.budget.memory()
    base = entry.full.required(ctx, memory, 0)
    first = entry.allocation_module.allocation_requirements(base,
        old_blocks=ledger.blocks, old_capacity=ledger.capacity, first_replay_phase=True)
    next_retained = entry.allocation_module.allocation_requirements(base,
        old_blocks=ledger.blocks, old_capacity=ledger.capacity, first_replay_phase=False)
    after_retirement = entry.allocation_module.allocation_requirements(base,
        old_blocks=ledger.blocks, old_capacity=ledger.capacity, first_replay_phase=False, retired=True)
    if (first['joint_remaining_RAM_required_bytes'] != base['joint_remaining_RAM_required_bytes']
            or first['remaining_tmpfs_free_bytes_required'] != base['remaining_tmpfs_free_bytes_required']-ledger.blocks
            or next_retained['joint_remaining_RAM_required_bytes'] != base['joint_remaining_RAM_required_bytes']+ledger.capacity
            or next_retained['remaining_tmpfs_free_bytes_required'] != base['remaining_tmpfs_free_bytes_required']
            or after_retirement['joint_remaining_RAM_required_bytes'] != base['joint_remaining_RAM_required_bytes']
            or after_retirement['remaining_tmpfs_free_bytes_required'] != base['remaining_tmpfs_free_bytes_required']):
        raise ValueError('The exact integer first/retained/retired allocation accounts differ')
    # Use the actual full original CLI's prepare-only path, still without a
    # numerical root, then independently check all real restoration identities.
    prior_argv = sys.argv
    output = io.StringIO()
    try:
        sys.argv = [str(Path(entry.__file__)), '--retire-borrowed-after-use',
            '--prepare-only', *forwarded]
        with contextlib.redirect_stdout(output):
            actual_return = entry.main()
    finally:
        sys.argv = prior_argv
    if actual_return != 0 or ledger.root.exists():
        raise RuntimeError('The actual metadata-only entry did not return without a numerical root')
    emitted = output.getvalue()
    if '"owned_hooks_restored": true' not in emitted:
        raise RuntimeError('The actual prepare entry did not report real completed restoration')
    ledger.verify_immutable()
    result = dict(kind='actual_borrowed_CSR_tmpfs_source_and_real_metadata_check',
        source=entry.full.ref(__file__), sources=source_refs,
        prepared_command=entry.full.ref(args.prepared_command),
        allocation=ledger.evidence(), actual_source_contract=contract,
        original_complete_header_evidence=header,
        actual_prepare_only_returncode=actual_return,
        actual_prepare_stdout_sha256=hashlib.sha256(emitted.encode()).hexdigest(),
        actual_prepare_stdout_bytes=len(emitted.encode()),
        source_compilations=3, full_composed_reversible_edits=len(change['exact_changes']),
        derived_main_sha256=change['executed_main_sha256'],
        actual_hook_restoration=actual_restore,
        real_replay_source_only_hook_restored=[row['restored'] for row in installs],
        initial_first_allocation_scalar_requirements=first,
        conditional_later_retained_scalar_requirements=next_retained,
        conditional_later_retired_scalar_requirements=after_retirement,
        pure_scalar_cases_are_not_actual_lifecycle_transitions=True,
        complete_CSR_bytes_read_or_hashed=False, matrix_or_factor_constructed=False,
        actual_replay_first_J_called=False, actual_weak_lifetime_captured=False,
        any_old_backing_removed=False, numerical_root_created=False,
        model_RHS_J_native_BVP_or_acceptance_audit_called=False,
        highest_accepted_lambda_or_metric_claim_not_changed=True,
        elapsed_seconds=time.monotonic()-started,
        process_peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x') as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(json.dumps(dict(status='actual_source_only_and_metadata_checks_returned',
        report=entry.full.ref(args.output), seconds=result['elapsed_seconds'],
        peak_RSS_KiB=result['process_peak_RSS_KiB']), allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
