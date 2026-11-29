#!/usr/bin/env python3
"""Resume one complete same-state CSR under the independent tmpfs phase entry.

Only the first exact original pre-J state may consume the retained postprune
matrix. The original resource/nodal gates run before that decision; every
later Jacobian uses the unchanged complete original assembly. The old owner,
storage identity and source state are explicit inputs, not an accepted field.
No old storage is moved, rewritten, relabelled or cleaned by this entry.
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
EXPECTED_PHASE = 'f3ebb4936ef1cbcce2b1647a49e739436a569dd3ba1461244fe602b1181d5dda'
EXPECTED_INTEGRAL = 'ef4906f66d024aefcabce211d2d4ba5333e64dd3fe99b0e638957401fe89dbad'
EXPECTED_EVENT = 'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def reference(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def option(arguments, flag):
    if arguments.count(flag) != 1:
        raise ValueError('The actual delegated argument must occur exactly once: '+flag)
    index = arguments.index(flag)
    if index+1 == len(arguments):
        raise ValueError('A delegated option value is missing: '+flag)
    return arguments[index+1]


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=(
        'Forward --tmpfs-root /tmp/fresh-owner -- followed by every original '
        'ef490 scientific argument. --prepare-only checks metadata and the '
        'complete nodal identity without creating the numerical root.'))
    parser.add_argument('--retained-csr-candidate', type=Path, required=True)
    parser.add_argument('--complete-storage-identity', type=Path, required=True)
    parser.add_argument('--retained-owner-terminal', type=Path, required=True)
    parser.add_argument('--replay-source-sha256', required=True)
    parser.add_argument('--prepare-only', action='store_true')
    args, forwarded = parser.parse_known_args()
    if forwarded.count('--') != 1:
        raise ValueError('Use exactly one delimiter before the original scientific arguments')
    delimiter = forwarded.index('--')
    outer_parser = argparse.ArgumentParser(add_help=False)
    outer_parser.add_argument('--tmpfs-root', type=Path, required=True)
    outer = outer_parser.parse_args(forwarded[:delimiter])
    scientific = forwarded[delimiter+1:]
    root = outer.tmpfs_root.resolve()
    outdir = Path(option(scientific, '--outdir')).resolve()
    if outdir.parent != root or root.exists() or outdir.exists():
        raise FileExistsError('A new unique tmpfs root and direct numerical child are required')
    raw = Path(option(scientific, '--raw-restart')).resolve()
    literal = Path(option(scientific, '--literal-nodal-restart')).resolve()
    if raw != literal:
        raise ValueError('Both explicit restart arguments must name the same complete input')
    if (len(args.replay_source_sha256) != 64
            or any(c not in '0123456789abcdef' for c in args.replay_source_sha256)):
        raise ValueError('The exact frozen replay source SHA256 is required')

    paths = {
        'phase': BASE/'tail/prefix_tmpfs_post_qr_phase_driver.py',
        'replay': BASE/'analytic/retained_postprune_csr_restart.py',
        'integral': HERE/'prefix_complete_jacobian_integral_driver.py',
        'event': HERE/'prefix_complete_jacobian_event_driver.py',
    }
    expected = dict(phase=EXPECTED_PHASE, replay=args.replay_source_sha256,
                    integral=EXPECTED_INTEGRAL, event=EXPECTED_EVENT)
    for name, path in paths.items():
        if sha(path) != expected[name]:
            raise ValueError('A declared frozen continuation source changed: '+str(path))
    terminal = json.loads(args.retained_owner_terminal.read_text())
    candidate = json.loads(args.retained_csr_candidate.read_text())
    cleanup = terminal.get('owned_session_cleanup', {})
    if (terminal.get('event') != 'actual_original_command_joined'
            or not isinstance(terminal.get('actual_returncode'), int)
            or terminal['actual_returncode'] != candidate.get('actual_returncode')
            or cleanup.get('remaining_live_members') != 0
            or cleanup != candidate.get('owned_session_cleanup')):
        raise ValueError('The actual old owner must have joined with no remaining members')

    sys.path[:0] = [str(HERE), str(BASE/'tail'), str(BASE/'analytic')]
    phase = importlib.import_module('prefix_tmpfs_post_qr_phase_driver')
    replay_module = importlib.import_module('retained_postprune_csr_restart')
    event_module = importlib.import_module('prefix_complete_jacobian_event_driver')
    if (phase.original.original.previous is not event_module
            or Path(phase.original.original.__file__).resolve() != paths['integral']):
        raise ValueError('The phase entry must delegate the actual frozen integral/event loader')
    delegated = [sys.executable, '-u', str(paths['integral']), *scientific]
    replay = replay_module.Replay(args.retained_csr_candidate,
        args.complete_storage_identity, delegated, outdir)
    phase_contract = phase.source_contract()
    record = dict(kind='explicit_same_state_retained_CSR_tmpfs_phase_entry',
        scope=__doc__, prepared_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        actual_OS_command=list(sys.argv), delegated_phase_command=[
            sys.executable, '-u', str(paths['phase']), *forwarded],
        delegated_original_integral_command=delegated,
        source=reference(__file__), sources={name: reference(path) for name, path in paths.items()},
        candidate=reference(args.retained_csr_candidate),
        complete_storage_identity=reference(args.complete_storage_identity),
        actual_old_owner_terminal=reference(args.retained_owner_terminal),
        complete_restart_input=reference(raw), original_old_owner_cleanup=cleanup,
        phase_source_contract=phase_contract,
        no_old_backing_or_original_source_modified=True,
        old_file_bytes_are_not_new_owner_disk_credit=True,
        retained_CSR_safe_for_reuse_not_inferred_from_metadata=True,
        original_mathematical_acceptance_gates_changed=False,
        original_numerical_entry_started=False, prepare_only=args.prepare_only)
    if args.prepare_only:
        print(json.dumps(dict(kind=record['kind'], metadata_and_nodal_identity_checked=True,
            numerical_root_created=False, complete_CSR_read_or_factored=False,
            model_RHS_J_or_BVP_called=False, source=record['source'],
            candidate=record['candidate'], complete_restart_input=record['complete_restart_input']),
            indent=2, allow_nan=False))
        return 0

    execution_file = root/'retained-csr-restart-execution.json'
    original_hooks = phase.install_hooks
    original_argv = sys.argv
    event_record, restore_event = replay.install_budget_event(event_module)
    record['actual_budget_event_adapter'] = event_record

    def save():
        if not root.is_dir():
            return
        temporary = execution_file.with_suffix('.json.tmp')
        temporary.write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
        temporary.replace(execution_file)

    def hooks(guard):
        state, restore_phase = original_hooks(guard)
        try:
            restore_adoption = replay.install_adoption(phase.original.assembly)
        except BaseException:
            restore_phase()
            raise
        record['actual_phase_hooks_installed_before_replay_adoption'] = True
        save()

        def restore():
            try:
                restore_adoption()
            finally:
                restore_phase()
        return state, restore

    phase.install_hooks = hooks
    sys.argv = [str(paths['phase']), *forwarded]
    record['original_numerical_entry_started'] = True
    try:
        result = phase.main()
        record['actual_delegated_entry_returned'] = True
        record['actual_delegated_entry_return_value'] = result
        return result
    except BaseException as error:
        record['actual_delegated_exception'] = dict(type=type(error).__name__, message=str(error))
        raise
    finally:
        phase.install_hooks = original_hooks
        try:
            restore_event()
        finally:
            sys.argv = original_argv
            record['own_metadata_hooks_restored'] = True
            record['returned_or_raised_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            save()


if __name__ == '__main__':
    sys.exit(main())
