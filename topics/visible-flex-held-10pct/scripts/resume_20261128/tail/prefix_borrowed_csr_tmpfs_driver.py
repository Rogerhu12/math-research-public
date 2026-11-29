#!/usr/bin/env python3
"""Explicit first-CSR disk allocation successor, with unchanged full science.

All arguments of the frozen retained-CSR/core-rule entry pass unchanged. The
additional --retire-borrowed-after-use option authorizes only the exact old
temporary backing after actual first consumption and proved reference death.
--prepare-only reads source, metadata and the already declared complete small
nodal inputs; it creates no numerical root or matrix and unlinks nothing.

The complete original budget return stays intact. Its actual pre-J free-disk
condition gains an explicit borrowed-original allocation account; actual disk
observations are never replaced. Every original mathematical and RAM gate,
all complete later Jacobians, full QR/refinement and readonly replay checks stay.
"""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys
from types import FunctionType, SimpleNamespace

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path[:0] = [str(HERE), str(BASE/'design'), str(BASE/'analytic')]
import borrowed_csr_tmpfs_allocation as allocation_module
import prefix_tmpfs_post_qr_phase_driver as phase
import tmpfs_complete_prefix_budget as full
import retained_postprune_csr_restart as replay_module
import prefix_complete_jacobian_event_driver as event_module
import prefix_retained_csr_core_rule_driver as previous

SCHEMA = 'original-complete-prefix-retained-CSR-explicit-borrowed-disk-allocation-v1'
EXPECTED = {
    BASE/'design/prefix_retained_csr_core_rule_driver.py':
        '13c0bc0d37e6a9f1f41ebd429557af0ce02d343bef745b96111423bcbf772ab8',
    BASE/'design/prefix_retained_csr_tmpfs_driver.py':
        '9ae00b86a8e5c1413379e3c1bf53df9fbe37650f2d83a73ce87ee0b0c2cf823f',
    BASE/'analytic/retained_postprune_csr_restart.py':
        'ee65a76ed23a5697191f24399113488e801165274f304be01905266a1cc9b657',
    HERE/'prefix_tmpfs_post_qr_phase_driver.py':
        'f3ebb4936ef1cbcce2b1647a49e739436a569dd3ba1461244fe602b1181d5dda',
    HERE/'tmpfs_post_qr_phase_budget.py':
        '7dc36a14291120421e91ba14e0a7949af94fda8e09b715d8ad37d8999ded98c4',
}
DISK_CALLBACK = '_held10_explicit_borrowed_original_disk_account'


def option(arguments, flag):
    return phase.original.option(arguments, flag)


def source_contract():
    for path, expected in EXPECTED.items():
        if full.sha(path) != expected:
            raise ValueError('A frozen explicit borrowed-allocation predecessor changed: '+str(path))
    result = phase.source_contract()
    result.update(schema=SCHEMA, source=full.ref(__file__),
        allocation_source=full.ref(allocation_module.__file__),
        frozen_previous_retained_core_rule_entry=full.ref(previous.__file__),
        original_science_and_RAM_gates_unchanged=True,
        all_original_resource_gates_and_exact_return_values_retained=False,
        original_budget_estimate_and_actual_memory_disk_observations_unchanged=True,
        explicit_resource_difference='First matching old CSR disk allocation; retained-old later capacity',
        actual_QR_constructor_and_full_scientific_code_objects_unchanged=True,
        old_owner_is_not_new_storage_owner=True, old_file_RAM_credit_bytes=0)
    for path in (*EXPECTED, Path(__file__), Path(allocation_module.__file__)):
        result['source_hashes'][str(path.resolve())] = full.sha(path)
    return result


def derive_disk_account(before, after, record):
    """Three reversible resource-only changes after the frozen replay adapter."""
    edits = (
        ('                disk=shutil.disk_usage(out)\n',
         '                borrowed_disk_account='+DISK_CALLBACK+'(count,estimate,out)\n'
         '                disk_needed=borrowed_disk_account[\'remaining_free_bytes_required\']\n'
         '                disk=shutil.disk_usage(out)\n'),
        ('                    complete_actual_phase_backing_plus_margin_bytes=disk_needed,\n',
         '                    complete_actual_phase_backing_plus_margin_bytes=borrowed_disk_account[\'unchanged_complete_phase_backing_plus_margin_bytes\'],\n'
         '                    explicit_borrowed_original_allocation=borrowed_disk_account,\n'
         '                    previous_backing_gone_claim_applies_only_to_new_output_owned_roots=True,\n'),
        ('                        or disk_needed>disk.total):\n',
         '                        or borrowed_disk_account[\'full_tmpfs_capacity_required_bytes\']>disk.total):\n'))
    adjusted = after
    for old, new in edits:
        if adjusted.count(old) != 1:
            raise ValueError('The exact original pre-J resource-only anchor changed')
        adjusted = adjusted.replace(old, new)
    inverse = adjusted
    for old, new in reversed(edits):
        if inverse.count(new) != 1:
            raise ValueError('The explicit resource-only inverse is ambiguous')
        inverse = inverse.replace(new, old)
    if inverse != after:
        raise ValueError('An undeclared original numerical or resource edit was introduced')
    if adjusted.count('_held10_retained_complete_first_sys_jac(') != 1:
        raise ValueError('The frozen strict first-J replay must remain the sole original call replacement')
    updated = dict(record)
    updated.update(executed_main_sha256=hashlib.sha256(adjusted.encode()).hexdigest(),
        exact_changes=[*record['exact_changes'], *[dict(before=o, after=n) for o, n in edits]],
        explicit_borrowed_allocation_schema=allocation_module.SCHEMA,
        explicit_borrowed_allocation_source=full.ref(allocation_module.__file__),
        explicit_resource_adapter_source=full.ref(__file__),
        before_borrowed_allocation_derived_main_sha256=hashlib.sha256(after.encode()).hexdigest(),
        reversing_new_resource_changes_restores_exact_frozen_replay_derived_main=True,
        original_pre_J_free_disk_condition_explicitly_adjusted=True,
        original_full_budget_return_RAM_condition_and_real_disk_usage_unchanged=True,
        first_J_replay_verification_failure_never_falls_back_to_new_assembly=True,
        original_complete_scientific_equations_and_acceptance_changed=False)
    return before, adjusted, updated


def install_event_capture(ledger):
    """Wrap replay installation; preserve its actual callback and restore order."""
    cls = replay_module.Replay
    original_method = cls.install_budget_event
    installs = []

    def install(replay, actual_event):
        ledger.bind_replay(replay)
        if 'first_jac' in replay.__dict__:
            raise RuntimeError('Another owner already wraps the first-J method')
        original_first = replay.first_jac
        def first(*values, **keywords):
            matrix = original_first(*values, **keywords)
            if not ledger.views:
                ledger.capture_consumed(replay, matrix)
            return matrix
        replay.first_jac = first
        try:
            original_state, original_restore = original_method(replay, actual_event)
        except BaseException:
            del replay.first_jac
            raise
        prior = actual_event.derive_event_main
        namespace = actual_event.budget_driver.__dict__
        callback = ledger.original_disk_account
        if DISK_CALLBACK in namespace:
            original_restore()
            del replay.first_jac
            raise RuntimeError('Another owner installed an old-allocation disk callback')
        def derived():
            return derive_disk_account(*prior())
        namespace[DISK_CALLBACK] = callback
        actual_event.derive_event_main = derived
        state = dict(kind='explicit_borrowed_original_disk_and_weak_lifetime_adapter',
            source=full.ref(__file__), installed=True, restored=False,
            original_frozen_replay_adapter=original_state,
            only_weak_scientific_object_observation_added=True,
            no_extra_original_first_J_or_other_numerical_call=True)
        installs.append(state)
        def restore():
            conflicts = []
            if actual_event.derive_event_main is derived:
                actual_event.derive_event_main = prior
            else:
                conflicts.append('derive_event_main')
            if namespace.get(DISK_CALLBACK) is callback:
                del namespace[DISK_CALLBACK]
            else:
                conflicts.append(DISK_CALLBACK)
            error = None
            try:
                original_restore()
                state['actual_frozen_replay_restore_returned'] = True
            except BaseException as caught:
                error = caught
                state['actual_frozen_replay_restore_exception'] = type(caught).__name__+': '+str(caught)
            finally:
                if replay.__dict__.get('first_jac') is first:
                    del replay.first_jac
                else:
                    conflicts.append('first_jac')
                state['restoration_conflicts'] = conflicts
                state['restored'] = error is None and not conflicts
            if error is not None:
                raise error
            if conflicts:
                raise RuntimeError('Another owner changed the explicit old-allocation hooks')
        return state, restore

    cls.install_budget_event = install
    def restore():
        if cls.install_budget_event is not install:
            raise RuntimeError('Another owner changed the replay-install observer')
        cls.install_budget_event = original_method
    return installs, restore


def make_main(ledger):
    contract = source_contract
    def build():
        namespace = dict(phase.original.main.__globals__)
        joint = SimpleNamespace(**vars(full))
        class BoundBudget(allocation_module.BorrowedJointBudget):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, allocation=ledger, **kwargs)
        joint.JointBudget = BoundBudget
        namespace.update(__file__=str(Path(__file__).resolve()), __doc__=__doc__,
            SCHEMA=SCHEMA, joint=joint, source_contract=contract,
            # Resolve at actual main entry, after frozen 9ae installs its
            # adoption wrapper around the unchanged phase-v2 lifecycle hooks.
            install_hooks=phase.install_hooks)
        result = FunctionType(phase.original.main.__code__, namespace,
            phase.original.main.__name__, phase.original.main.__defaults__,
            phase.original.main.__closure__)
        result.__kwdefaults__ = dict(phase.original.main.__kwdefaults__ or {})
        return result
    return build


def identities():
    constructor = phase.original.assembly.AdoptedBeforeQRMappedBlockQR.__init__
    return dict(event_derive=event_module.derive_event_main,
        phase_install=phase.install_hooks, phase_build=phase.build_main,
        replay_install=replay_module.Replay.install_budget_event,
        adoption=constructor.__globals__['CompleteCSRBeforeQRStore'],
        constructor_code=constructor.__code__)


def restored_identities(before):
    after = identities()
    result = {key: after[key] is value for key, value in before.items()}
    namespace = event_module.budget_driver.__dict__
    result.update(disk_callback_removed=DISK_CALLBACK not in namespace,
        strict_replay_callback_removed='_held10_retained_complete_first_sys_jac' not in namespace)
    phase.original.assembly.contract()
    result['eight_original_numerical_code_identities_preserved'] = True
    return result


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--retire-borrowed-after-use', action='store_true')
    args, forwarded = parser.parse_known_args()
    if '--help' in forwarded or '-h' in forwarded:
        print(__doc__)
        print('Delegate every frozen retained-CSR/core-rule option after this entry; optionally --retire-borrowed-after-use.')
        return 0
    contract = source_contract()
    candidate = Path(option(forwarded, '--retained-csr-candidate'))
    terminal = Path(option(forwarded, '--retained-owner-terminal'))
    root = Path(option(forwarded, '--tmpfs-root'))
    scientific = forwarded[forwarded.index('--')+1:]
    out = Path(option(scientific, '--outdir'))
    ledger = allocation_module.BorrowedAllocation(candidate, terminal, root, out,
        retire_after_use=args.retire_borrowed_after_use)
    actual_argv, before = list(sys.argv), identities()
    record = dict(schema=SCHEMA, source=full.ref(__file__), source_contract=contract,
        actual_OS_command=actual_argv, delegated_frozen_core_rule_command=[previous.__file__, *forwarded],
        allocation=ledger.evidence(), scientific_acceptance_inferred=False,
        original_numerical_entry_started=False, owned_hooks_restored=False)
    old_argv, old_build = sys.argv, phase.build_main
    installations, restore_event_capture = install_event_capture(ledger)
    phase.build_main = make_main(ledger)
    sys.argv = [previous.__file__, *forwarded]
    record['replay_event_observer_installations'] = installations
    try:
        record['original_numerical_entry_started'] = '--prepare-only' not in forwarded
        value = previous.main()
        record['actual_frozen_previous_returned'] = True
        if '--prepare-only' in forwarded:
            estimate, _ = phase.original.initial_context(scientific)
            context = full.context(estimate, 'actual_complete_header_metadata_preparation')
            memory = phase.original.budget.memory()
            unchanged = full.required(context, memory, 0)
            needed = allocation_module.allocation_requirements(unchanged,
                old_blocks=ledger.blocks, old_capacity=ledger.capacity,
                first_replay_phase=True)
            record.update(prepare_only=True, original_header_estimate=estimate,
                explicit_first_allocation_requirements=needed,
                actual_memory_observation=memory,
                matrix_or_model_or_J_or_BVP_called=False, numerical_root_created=root.exists())
        return value
    except BaseException as error:
        record['actual_exception'] = type(error).__module__+'.'+type(error).__qualname__+': '+str(error)
        raise
    finally:
        phase.build_main = old_build
        sys.argv = old_argv
        try:
            restore_event_capture()
            record['actual_outer_event_install_restore_returned'] = True
        finally:
            # Check actual live identities, not frozen 9ae's unconditional
            # finally boolean. Every real restoration must have returned.
            checks = restored_identities(before)
            record['actual_final_identity_checks'] = checks
            record['owned_hooks_restored'] = all(checks.values()) and all(
                row['restored'] for row in installations)
            record['retirement'] = ledger.retirement
            if root.is_dir():
                full.atomic_json(root/'borrowed-original-allocation-execution.json', record)
            elif record.get('prepare_only') and record.get('actual_frozen_previous_returned'):
                print(json.dumps(record, indent=2, allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
