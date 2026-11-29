#!/usr/bin/env python3
"""Resume one exact complete state with retained CSR and original incremental QR.

The independent ordinary-disk entry names the real retained first-J reader.
Only that first original sys_jac call may borrow the proven same-state matrix;
every subsequent Jacobian follows the original complete assembly. All original
unknowns, equations, complete QR/refinement, strict science gates, actual phase
budgets, literal initialization, one-shot RHS and optional captures remain.
The old CSR stays readonly and receives no new disk or logical RAM credit.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import sys
from types import FunctionType

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'analytic')]
import prefix_incremental_complete_ext4_driver as original
import incremental_postprune_csr_restart as retained

EXPECTED_ORIGINAL = '15a42bd459b9ba1f445fc5044908827697b6cd5edcf151ea2521fd13e217d603'
EXPECTED_RETAINED = '30918c3925f73b1ae6ad19d47495ba2082718b38e74046bcdacca562b765577e'
SCHEMA = 'ordinary-ext4-strict-same-state-first-CSR-original-incremental-QR-v2'
PRIOR_ENTRY = HERE / 'prefix_retained_incremental_ext4_driver.py'
EXPECTED_PRIOR_ENTRY = 'c0afbd68c1395aaa7ba56d01177fbaf0c0afef9293d1a273ac3a02b1d41528b3'
CONTROL_FLAGS = ('--retained-csr-candidate', '--complete-storage-identity', '--retained-owner-terminal')
OWNER_SOURCE_HASHES = {
    str(HERE / 'observe_owned_original_command_v4.py'): '865765c7cc19e3ae0e998eda86fe8cf69a96af47f56164948102c37301d86f9f',
    str(HERE / 'owned_process_session.py'): '690b0f0cb313b319e20a721ce861803e3dd3288afda3e09419190b1aeb19c96f',
    str(HERE / 'actual_process_memory_limits.py'): '1e208cfbcf58ff9c9dd9e794b4426eb8c1767d707bcfc0fcf6e78cc734071114',
}
DERIVATIONS = {}
sha, reference = original.sha, original.ref


def sources():
    if sha(PRIOR_ENTRY) != EXPECTED_PRIOR_ENTRY:
        raise ValueError('The frozen earlier retained-entry history changed')
    if sha(original.__file__) != EXPECTED_ORIGINAL:
        raise ValueError('The actual complete incremental entry changed')
    if sha(retained.__file__) != EXPECTED_RETAINED:
        raise ValueError('The explicit same-state incremental reader changed')
    result = dict(original.sources())
    result[str(PRIOR_ENTRY.resolve())] = EXPECTED_PRIOR_ENTRY
    result.update({str(Path(original.__file__).resolve()): EXPECTED_ORIGINAL,
                   str(Path(retained.__file__).resolve()): EXPECTED_RETAINED,
                   str(Path(__file__).resolve()): sha(__file__)})
    return result


def declared_to_delegated(command):
    """Remove precisely the three owned outer controls, preserving all else."""
    if not isinstance(command, list) or command.count('--') != 1:
        raise ValueError('One complete declared outer command is required')
    answer = list(command)
    original_scientific = command[command.index('--')+1:]
    for flag in CONTROL_FLAGS:
        if answer.count(flag) != 1:
            raise ValueError('One exact outer-control pair is required: ' + flag)
        index = answer.index(flag)
        if index < 3 or index+1 >= answer.index('--'):
            raise ValueError('Outer controls must precede the complete scientific delimiter')
        del answer[index:index+2]
    if answer[answer.index('--')+1:] != original_scientific:
        raise RuntimeError('The complete scientific argument list changed in delegation')
    return answer


def require_old_owner_identity(first, cleanup, old_command):
    left, right = first.get('actual_leader_identity', {}), cleanup.get('leader', {})
    fields = ('pid', 'pgid', 'sid', 'start_ticks', 'uid')
    if (any(not isinstance(left.get(key), int) for key in fields)
            or any(left[key] != right.get(key) for key in fields)
            or first.get('source_hashes') != OWNER_SOURCE_HASHES):
        raise ValueError('The genuine started and joined owner identities differ')
    for path, digest in OWNER_SOURCE_HASHES.items():
        if old_command['source_hashes'].get(path) != digest or sha(path) != digest:
            raise ValueError('The three actual owner sources differ from the bound command')
    return dict(stable_leader_fields=list(fields), all_stable_leader_fields_equal=True,
        original_three_owner_sources_exact=True, owner_sources_in_full_command=True,
        process_state_and_parent_pid_not_used_as_stable_identity=True)


def clone(function, replacements):
    """Preserve the complete frozen function code, changing named API globals."""
    namespace = dict(function.__globals__)
    namespace.update(replacements)
    answer = FunctionType(function.__code__, namespace, function.__name__,
                          function.__defaults__, function.__closure__)
    answer.__kwdefaults__ = function.__kwdefaults__
    if answer.__code__ is not function.__code__:
        raise ValueError('The original function code identity was not retained')
    return answer


_derive = clone(original.derive, {'DERIVATIONS': DERIVATIONS})


def derive(label, source, edits, namespace):
    edits = list(edits)
    if label == 'ordinary_owner_and_complete_literal_input':
        edits.extend([
            ("every_J_uses_original_complete_assembly=True, retained_CSR_replay_installed=False,",
             "first_J_requires_exact_complete_retained_CSR_validation=True,\n"
             "        subsequent_J_uses_original_complete_assembly=True, retained_CSR_replay_installed=True,"),
            ("kind='ordinary_ext4_fresh_complete_incremental_material_stage_entry'",
             "kind='ordinary_ext4_retained_first_J_incremental_material_stage_entry'"),
            ("status='ordinary_incremental_complete_stage_metadata_ready_no_BVP'",
             "status='ordinary_retained_first_J_incremental_metadata_ready_no_BVP'"),
        ])
    if label == 'unchanged_one_shot_RHS_and_existing_table_capture':
        namespace = dict(namespace)
        namespace['_retained_declared_delegate'] = declared_to_delegated
        edits.extend([
            ('    if actual != declared:\n',
             '    if actual != _retained_declared_delegate(declared):\n'),
            ('actual_OS_command=command, actual_command_record=ref(command_record),',
             'actual_in_process_entry_command=command, actual_OS_command_from_record=declared,\n'
             '        exact_three_outer_controls_removed_for_delegation=True, actual_command_record=ref(command_record),'),
            ('original_full_fresh_Jacobian_assembly_retained=True)',
             'original_full_later_Jacobian_assembly_retained=True,\n'
             '        explicit_first_same_state_complete_Jacobian_replay=True)'),
        ])
    if label == 'unchanged_optional_core_observer':
        edits.append(('actual_OS_command=actual_argv, delegated_original_full_stage_command=list(sys.argv),',
            'actual_in_process_observer_command=actual_argv, outer_OS_command_record=ref(args.core_rule_command_record),\n'
            '        delegated_original_full_stage_command=list(sys.argv),'))
    return _derive(label, source, edits, namespace)


def save_execution_record(record):
    """Persist observed hook progress only after the original root exists."""
    root_value = record.get('numerical_root')
    if root_value is None:
        return
    root = Path(root_value)
    if not root.is_dir():
        return
    path = root / 'retained-incremental-complete-stage-execution.json'
    temporary = path.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
    temporary.replace(path)


def build_entry(replay, record):
    """Use the complete 15a entry bodies and explicitly owned callback choices."""
    sources()

    def install_resource_choices(resource_record):
        if replay is None:
            raise ValueError('A verified same-state replay object is required for execution')
        restore_original = original.install_resource_choices(resource_record)
        policy = original.active.disk_policy
        before_adopt = policy.adopt_store_for_before_qr
        try:
            restore_retained = replay.install_adoption(original.active)
        except BaseException:
            restore_original()
            raise
        try:
            selected_adopt = policy.adopt_store_for_before_qr
            if selected_adopt is before_adopt:
                raise ValueError('The explicit incremental retained-store dispatch was not installed')
            record['same_state_adoption_installed_after_original_resource_choices'] = True
            resource_record['explicit_retained_first_J_source'] = reference(retained.__file__)
            resource_record['old_CSR_borrowed_readonly_without_disk_or_RAM_credit'] = True
            save_execution_record(record)
        except BaseException as error:
            record['resource_installation_metadata_exception'] = dict(
                type=type(error).__name__, message=str(error))
            try:
                try:
                    restore_retained()
                finally:
                    restore_original()
            finally:
                record['actual_retained_adoption_identity_restored'] = (
                    policy.adopt_store_for_before_qr is before_adopt)
                record['actual_original_resource_choices_restored'] = (
                    resource_record.get('actual_owned_resource_choices_restored') is True)
            raise

        def restore():
            errors = []
            try:
                restore_retained()
            except BaseException as error:
                errors.append('retained adoption: ' + type(error).__name__ + ': ' + str(error))
            record['actual_retained_adoption_identity_restored'] = (
                policy.adopt_store_for_before_qr is before_adopt and not errors)
            try:
                restore_original()
            except BaseException as error:
                errors.append('original resource choices: ' + type(error).__name__ + ': ' + str(error))
            record['actual_original_resource_choices_restored'] = (
                resource_record.get('actual_owned_resource_choices_restored') is True)
            record['resource_restore_errors'] = errors
            save_execution_record(record)
            if errors or not record['actual_retained_adoption_identity_restored']:
                raise RuntimeError('Owned retained/incremental callbacks did not restore: ' + repr(errors))
        return restore

    provider = clone(original.run_original_integral, dict(
        __file__=__file__, __doc__=__doc__, SCHEMA=SCHEMA,
        DERIVATIONS=DERIVATIONS, sources=sources,
        install_resource_choices=install_resource_choices))
    builder = clone(original.build_entry, dict(
        __file__=__file__, __doc__=__doc__, DERIVATIONS=DERIVATIONS,
        sources=sources, derive=derive, run_original_integral=provider))
    return builder()


def describe():
    build_entry(None, {})
    return dict(schema=SCHEMA, scope=__doc__, source=reference(__file__),
        source_hashes=sources(), source_derivations=DERIVATIONS,
        original_builder_and_resource_provider_code_objects_retained=True,
        first_J_same_state_reader_explicit=True,
        subsequent_J_original_complete_assembly=True,
        original_incremental_QR_and_phase_budget_unchanged=True,
        model_RHS_CSR_or_BVP_called=False)


def main():
    if sys.argv[1:] == ['--describe']:
        print(json.dumps(describe(), indent=2, allow_nan=False))
        return 0
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('retained-csr-candidate', 'complete-storage-identity', 'retained-owner-terminal'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--prepare-only', action='store_true')
    args, forwarded = parser.parse_known_args()
    if forwarded.count('--') != 1:
        raise ValueError('Retain one delimiter and the complete original scientific arguments')
    scientific = forwarded[forwarded.index('--')+1:]
    out = Path(original.ordinary.option(scientific, '--outdir')).resolve()
    root = Path(original.ordinary.option(forwarded, '--numerical-root')).resolve()
    command_path = Path(original.ordinary.option(forwarded, '--stage-command-record')).resolve(strict=True)
    if out.parent != root:
        raise ValueError('The complete numerical output must belong to the declared new root')
    actual_os_argv = [sys.executable, '-u', *sys.argv]
    command_expected = [value for value in actual_os_argv if value != '--prepare-only']
    command_record = json.loads(command_path.read_text())
    if (command_record['command'] != command_expected
            or Path(command_expected[2]).resolve() != Path(__file__).resolve()):
        raise ValueError('The new immutable command must name this actual retained/incremental entry')
    sources()
    candidate = json.loads(args.retained_csr_candidate.read_text())
    terminal = json.loads(args.retained_owner_terminal.read_text())
    cleanup = terminal.get('owned_session_cleanup', {})
    first_path = args.retained_owner_terminal.parent / 'first-original-command-started.json'
    first = json.loads(first_path.read_text())
    old_command_path = Path(first['command_record']).resolve(strict=True)
    old_command = json.loads(old_command_path.read_text())
    actual_old_identity = require_old_owner_identity(first, cleanup, old_command)
    if (terminal.get('event') != 'actual_original_command_joined'
            or not isinstance(terminal.get('actual_returncode'), int)
            or terminal['actual_returncode'] != candidate.get('actual_returncode')
            or cleanup.get('remaining_live_members') != 0
            or cleanup != candidate.get('owned_session_cleanup')
            or first.get('event') != 'actual_original_command_started'
            or sha(old_command_path) != first['command_record_sha256']
            or first['command'] != old_command['command']
            or old_command['command'] != candidate.get('actual_command')
            or old_command['source_hashes'] != candidate.get('actual_bound_source_and_input_hashes')
            or Path(original.ordinary.option(first['command'], '--outdir')).resolve()
               != Path(candidate['actual_child_outdir']).resolve()):
        raise ValueError('The genuine old command, candidate and fully joined owner must agree')
    delegated = [sys.executable, '-u', str(Path(original.integral.__file__).resolve()), *scientific]
    replay = retained.Replay(args.retained_csr_candidate, args.complete_storage_identity,
                             delegated, out)
    record = dict(schema=SCHEMA, scope=__doc__, source=reference(__file__),
        source_hashes=sources(), actual_OS_argv=actual_os_argv,
        command_record=reference(command_path),
        delegated_original_integral_argv=delegated,
        candidate=reference(args.retained_csr_candidate),
        complete_storage_identity=reference(args.complete_storage_identity),
        actual_old_owner_terminal=reference(args.retained_owner_terminal),
        actual_old_first_start=reference(first_path),
        actual_old_command=reference(old_command_path), actual_old_identity=actual_old_identity,
        declared_control_delegation=dict(exact_outer_control_flags=list(CONTROL_FLAGS),
            complete_outer_OS_command_checked_before_delegation=True,
            complete_original_scientific_argv_preserved=True),
        numerical_root=str(root), actual_child_outdir=str(out),
        old_backing_modified_or_relocated=False, old_backing_disk_credit_bytes=0,
        logical_mapped_RAM_credit_bytes=0, candidate_safe_for_reuse_inferred_from_metadata=False,
        original_complete_unknowns_QR_refinement_and_scientific_gates_unchanged=True,
        accepted_BVP_inferred=False, numerical_entry_called=False,
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    entry = build_entry(replay, record)
    before_argv = sys.argv
    prepared_argv = [str(Path(__file__).resolve()), *forwarded]
    if args.prepare_only:
        sys.argv = [prepared_argv[0], '--prepare-only', *prepared_argv[1:]]
        try:
            result = entry()
        finally:
            sys.argv = before_argv
        print(json.dumps(dict(schema=SCHEMA, strict_retained_metadata_ready=True,
            candidate=record['candidate'], complete_storage_identity=record['complete_storage_identity'],
            numerical_root_created=False, complete_CSR_read_or_factored=False,
            model_RHS_J_or_BVP_called=False, actual_original_prepare_return=result),
            indent=2, allow_nan=False))
        return result

    before_event = original.event.derive_event_main
    event_record, restore_event = replay.install_budget_event(original.event)
    record['actual_first_J_budget_event_adapter'] = event_record

    def save():
        save_execution_record(record)

    sys.argv = prepared_argv
    record['numerical_entry_called'] = True
    try:
        result = entry()
        record['actual_delegated_entry_returned'] = True
        record['actual_delegated_entry_return_value'] = result
        return result
    except BaseException as error:
        record['actual_delegated_exception'] = dict(type=type(error).__name__, message=str(error))
        raise
    finally:
        try:
            restore_event()
            record['event_restore_returned'] = True
        except BaseException as error:
            record['event_restore_exception'] = dict(type=type(error).__name__, message=str(error))
            raise
        finally:
            sys.argv = before_argv
            record['actual_event_identity_restored'] = original.event.derive_event_main is before_event
            record['actual_OS_argv_restored'] = sys.argv is before_argv
            record['finished_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            save()


if __name__ == '__main__':
    sys.exit(main())
