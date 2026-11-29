#!/usr/bin/env python3
"""Use an explicitly relocated same-state CSR under the original ext4 gates.

This ordinary-disk entry does not install a tmpfs budget, change the full
original RAM/disk estimate, or change any mathematical acceptance test. The
first exact pre-J state may use the independently verified relocated matrix;
subsequent Jacobians follow the complete original assembly. Old candidate,
layout, owner and scientific-state evidence remain in their original roles.
"""
import argparse
import datetime
import hashlib
import importlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path[:0] = [str(HERE), str(BASE / 'analytic')]
import prefix_complete_jacobian_integral_driver as integral

EXPECTED_INTEGRAL = 'ef4906f66d024aefcabce211d2d4ba5333e64dd3fe99b0e638957401fe89dbad'
EXPECTED_EVENT = 'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a'
EXPECTED_REPLAY = 'f53ddc1c75cf66c3914986e99064b92f0eacb53e2bfe343209eb677bb365f5b4'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def reference(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def option(arguments, flag):
    if arguments.count(flag) != 1:
        raise ValueError('The complete original argument must occur once: ' + flag)
    return arguments[arguments.index(flag) + 1]


def read_ref(value):
    path = Path(value['path'])
    if sha(path) != value['sha256']:
        raise ValueError('An actual immutable evidence file changed: ' + str(path))
    return json.loads(path.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('retained-csr-candidate', 'complete-storage-identity',
                 'retained-owner-terminal', 'relocation-record',
                 'relocation-copy-terminal', 'execution-root', 'numerical-root'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--execution-root-owner-sha256', required=True)
    parser.add_argument('--replay-source-sha256', required=True)
    parser.add_argument('--source-retirement-record', type=Path)
    parser.add_argument('--prepare-only', action='store_true')
    args, forwarded = parser.parse_known_args()
    if not forwarded or forwarded[0] != '--' or forwarded.count('--') != 1:
        raise ValueError('Use one delimiter before all unchanged ef490 scientific arguments')
    scientific = forwarded[1:]
    execution_root = args.execution_root.resolve(strict=True)
    root = args.numerical_root.resolve()
    out = Path(option(scientific, '--outdir')).resolve()
    owner_path = execution_root / 'execution-root-owner.json'
    if sha(owner_path) != args.execution_root_owner_sha256:
        raise ValueError('The actual authorized ordinary-disk execution owner changed')
    owner = json.loads(owner_path.read_text())
    if (owner.get('kind') != 'exclusive_local_temporary_execution_root'
            or owner.get('temporary_reproducible_execution_storage') is not True
            or owner.get('exclusive_new_directory') != str(execution_root)
            or execution_root.stat().st_dev != owner.get('mount_device')
            or root.parent != execution_root or out.parent != root
            or root.exists() or out.exists()):
        raise ValueError('Require one fresh direct numerical root on the genuine owned ext4')
    if Path(option(scientific, '--raw-restart')).resolve() != Path(
            option(scientific, '--literal-nodal-restart')).resolve():
        raise ValueError('Both restart options must identify the complete same-state input')
    expected = ((Path(integral.__file__), EXPECTED_INTEGRAL),
                (Path(integral.previous.__file__), EXPECTED_EVENT),
                (BASE / 'analytic/relocated_postprune_csr_restart.py', EXPECTED_REPLAY))
    if args.replay_source_sha256 != EXPECTED_REPLAY:
        raise ValueError('The exact independent relocated reader SHA is required')
    for path, digest in expected:
        if sha(path) != digest:
            raise ValueError('A frozen complete continuation source changed: ' + str(path))

    candidate = json.loads(args.retained_csr_candidate.read_text())
    old_terminal = json.loads(args.retained_owner_terminal.read_text())
    if (old_terminal.get('event') != 'actual_original_command_joined'
            or old_terminal.get('owned_session_cleanup', {}).get('remaining_live_members') != 0
            or old_terminal.get('actual_returncode') != candidate.get('actual_returncode')
            or old_terminal.get('owned_session_cleanup') != candidate.get('owned_session_cleanup')):
        raise ValueError('The genuine previous numerical owner must have joined')
    relocation = json.loads(args.relocation_record.read_text())
    copied = json.loads(args.relocation_copy_terminal.read_text())
    if (copied.get('event') != 'actual_original_command_joined'
            or copied.get('actual_returncode') != 0
            or copied.get('owned_session_cleanup', {}).get('remaining_live_members') != 0):
        raise ValueError('The complete copy must actually have returned and joined successfully')
    copy_start = json.loads((args.relocation_copy_terminal.parent / 'first-original-command-started.json').read_text())
    copy_command_path = Path(copy_start['command_record'])
    if sha(copy_command_path) != copy_start['command_record_sha256']:
        raise ValueError('The actual completed copy command changed')
    copy_command = json.loads(copy_command_path.read_text())
    if (copy_start.get('command') != copy_command['command']
            or Path(option(copy_command['command'], '--outdir')).resolve() != args.relocation_record.parent.resolve()
            or Path(option(copy_command['command'], '--candidate')).resolve() != args.retained_csr_candidate.resolve()
            or relocation['source_candidate']['sha256'] != sha(args.retained_csr_candidate)):
        raise ValueError('The actual joined copy does not identify this full matrix relocation')
    if args.source_retirement_record is not None:
        retirement = json.loads(args.source_retirement_record.read_text())
        if (retirement.get('kind') != 'actual_joined_verified_CSR_relocation_old_temporary_backing_retired'
                or retirement.get('old_backing_unlinked') is not True
                or retirement.get('relocation', {}).get('sha256') != sha(args.relocation_record)
                or Path(relocation['source_backing']['path']).exists()):
            raise ValueError('The declared old temporary source retirement is not established')

    replay_module = importlib.import_module('relocated_postprune_csr_restart')
    delegated = [sys.executable, '-u', str(Path(integral.__file__).resolve()), *scientific]
    replay = replay_module.Replay(args.retained_csr_candidate, args.complete_storage_identity,
        delegated, out, relocation_record=args.relocation_record)
    event_module = integral.previous
    assembly = event_module.previous.original.assembly
    if assembly is not event_module.previous.original.storage_driver.assembly:
        raise RuntimeError('The original complete budget and factor must share their assembler')
    record = dict(kind='ordinary_ext4_relocated_same_state_complete_CSR_entry', scope=__doc__,
        created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        source=reference(__file__), actual_OS_command=list(sys.argv),
        delegated_original_integral_command=delegated,
        sources={str(path): digest for path, digest in expected},
        original_execution_root_owner=reference(owner_path), numerical_root=str(root),
        actual_child_outdir=str(out), relocation=reference(args.relocation_record),
        actual_joined_copy_terminal=reference(args.relocation_copy_terminal),
        source_retirement=(reference(args.source_retirement_record) if args.source_retirement_record else None),
        original_candidate=reference(args.retained_csr_candidate),
        full_storage_identity=reference(args.complete_storage_identity),
        actual_old_numeric_terminal=reference(args.retained_owner_terminal),
        relocation_reader_preparation=replay.preparation,
        original_full_RAM_disk_and_scientific_gates_unchanged=True,
        additional_tmpfs_B_W_gate_installed=False, logical_or_mincore_RAM_credit_bytes=0,
        old_original_candidate_or_owner_relabelled=False,
        complete_original_postconstructor_QR_factor_mapper_retained=True,
        accepted_field_inferred=False, numerical_entry_called=False,
        prepare_only=args.prepare_only)
    if args.prepare_only:
        print(json.dumps(dict(status='complete_relocated_ext4_metadata_ready_no_BVP',
            source=record['source'], reader_preparation=replay.preparation,
            numerical_root_created=False, complete_matrix_current_hashes_checked=False,
            model_or_J_or_BVP_called=False), indent=2, allow_nan=False))
        return 0

    root.mkdir(mode=0o700)
    execution = root / 'relocated-ext4-restart-execution.json'
    original_argv = sys.argv
    original_event = event_module.derive_event_main
    namespace = assembly.AdoptedBeforeQRMappedBlockQR.__init__.__globals__
    original_adopter = namespace['CompleteCSRBeforeQRStore']
    restore_event = restore_adopter = None
    numerical_error = None

    def save():
        temporary = execution.with_suffix('.json.tmp')
        temporary.write_text(json.dumps(record, indent=2, allow_nan=False) + '\n')
        temporary.replace(execution)

    try:
        event_record, restore_event = replay.install_budget_event(event_module)
        restore_adopter = replay.install_adoption(assembly)
        record['actual_first_same_state_event_hook'] = event_record
        record['ordinary_direct_original_adopter_installed'] = True
        sys.argv = [str(Path(integral.__file__).resolve()), *scientific]
        record['numerical_entry_called'] = True
        save()
        result = integral.main()
        record['actual_original_entry_returned'] = True
        record['actual_original_entry_return_value'] = result
        return result
    except BaseException as error:
        numerical_error = error
        record['actual_exception'] = dict(type=type(error).__name__, message=str(error))
        raise
    finally:
        restoration_errors = []
        for label, restore in (('ordinary_adopter', restore_adopter), ('first_J_event', restore_event)):
            if restore is not None:
                try:
                    restore()
                except BaseException as error:
                    restoration_errors.append(dict(hook=label, type=type(error).__name__, message=str(error)))
        sys.argv = original_argv
        record['actual_hook_restoration'] = dict(
            event_identity_restored=event_module.derive_event_main is original_event,
            adopter_identity_restored=namespace.get('CompleteCSRBeforeQRStore') is original_adopter,
            errors=restoration_errors)
        record['finished_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        save()
        if numerical_error is None and (restoration_errors
                or event_module.derive_event_main is not original_event
                or namespace.get('CompleteCSRBeforeQRStore') is not original_adopter):
            raise RuntimeError('The actual ordinary-disk restart hooks did not restore their owners')


if __name__ == '__main__':
    sys.exit(main())
