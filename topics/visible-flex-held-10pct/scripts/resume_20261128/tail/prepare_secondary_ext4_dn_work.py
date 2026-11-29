#!/usr/bin/env python3
"""Stage exact existing native/source bytes in a fresh ordinary DN work.

This command copies the already compiled generic binary, runs the original
chord installer and the current complete-memory/staged-write source installer,
then checks the frozen fifth bootstrap contract. It invokes no compiler,
native binary, client, core, model, Jacobian, BVP, port exporter or audit.
The explicit M24 bootstrap binds executable/source provenance only; the true
lambda-one coordinator must still prepare its actual final M-specific scope.
"""
import argparse
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
sys.path.insert(0, str(HERE))
import native_complete_memory as memory
import native_request_write_budget as staged
import continue_original_actual_dn_integral_memory_qr as coordinator
import import_literal_lambda_one_for_dn as literal

SCHEMA = 'ordinary-secondary-filesystem-source-native-bootstrap-v1'
MIB = 2**20
COPY_SPARE = 64*MIB


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(MIB), b''):
            digest.update(chunk)
    return digest.hexdigest()


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def read(path):
    return json.loads(Path(path).read_text())


def checked(value):
    path = Path(value['path']).resolve(strict=True)
    if sha(path) != value['sha256'] or ('bytes' in value and path.stat().st_size != value['bytes']):
        raise ValueError('A genuine original source/binary receipt changed: '+str(path))
    return path


def ordinary(path, *, exists=True):
    path = Path(path).absolute()
    if '..' in path.parts:
        raise ValueError('Use literal ordinary owned paths without parent traversal')
    for candidate in (path, *path.parents):
        try:
            info = candidate.lstat()
        except FileNotFoundError:
            if candidate == path and exists:
                raise
            continue
        if stat.S_ISLNK(info.st_mode):
            raise ValueError('No source, binary or owner path may be a symbolic link')
    return path


def inventory(root):
    root = ordinary(root)
    result = {}
    for path in sorted(root.rglob('*')):
        if '__pycache__' in path.parts or path.suffix == '.pyc':
            continue
        ordinary(path)
        if path.is_file():
            result[str(path.relative_to(root))] = ref(path)
        elif not path.is_dir():
            raise ValueError('Only complete ordinary source files/directories may be staged')
    return result


def write(path, value):
    path = Path(path)
    temporary = path.with_name(path.name+'.tmp')
    with temporary.open('x') as stream:
        stream.write(json.dumps(value, indent=2, allow_nan=False)+'\n')
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def copy_bytes(source, target):
    source, target = ordinary(source), ordinary(target, exists=False)
    before = ref(source)
    if target.exists():
        raise FileExistsError(target)
    if shutil.disk_usage(target.parent).free < before['bytes']+COPY_SPARE:
        raise OSError('The literal source copy and its independent 64MiB spare do not fit')
    with source.open('rb') as src, target.open('xb') as dst:
        shutil.copyfileobj(src, dst, length=MIB)
        dst.flush()
        os.fsync(dst.fileno())
    target.chmod(stat.S_IMODE(source.stat().st_mode))
    after = ref(target)
    if (ref(source) != before or after['sha256'] != before['sha256']
            or after['bytes'] != before['bytes']):
        raise ValueError('The complete original copied bytes differ')
    return dict(original=before, copied=after, byte_length_and_full_SHA_equal=True,
        original_file_changed_or_removed=False, new_compilation_claimed=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('repo', 'source-work', 'execution-root', 'root-receipt', 'outdir'):
        parser.add_argument('--'+name, type=Path, required=True)
    args = parser.parse_args()
    repo = ordinary(args.repo)
    source_work = ordinary(args.source_work)
    root = ordinary(args.execution_root)
    root_receipt = ordinary(args.root_receipt)
    out = ordinary(args.outdir, exists=False)
    root_state = read(root_receipt)
    root_owner = root/'execution-root-owner.json'
    if (repo != REPO or out.parent != root or out.exists()
            or root_state.get('exclusive_new_directory') != str(root)
            or root_state.get('created_root_device') != root.stat().st_dev
            or root_state.get('created_root_mode') != 0o700
            or root_state.get('actual_write_read_fsync_succeeded') is not True
            or root_state.get('library_file_identity_or_publication_claimed') is not False
            or sha(root_owner) != root_state.get('owner_sha256')
            or stat.S_IMODE(root.stat().st_mode) != 0o700
            or repo == out or repo in out.parents):
        raise ValueError('Use the genuinely created independent ordinary execution root and fresh child')
    # Bind the recorded mount to the current OS without listing unrelated
    # directory entries or treating the earlier free-space sample as current.
    mount_lines = [row.split() for row in Path('/proc/mounts').read_text().splitlines()]
    matching = [row for row in mount_lines if row[1] == '/workspace/library-files']
    if (len(matching) != 1 or matching[0][2] != 'ext4'
            or root.stat().st_dev != root_state['mount_device']):
        raise ValueError('The current owned execution root is not the recorded ordinary ext4')

    setup_path = source_work/'recovery-setup.json'
    setup = read(setup_path)
    old_compile_path = checked(setup['actual_compilation'])
    old_compile = read(old_compile_path)
    binary = source_work/'frozen_flow_batch'
    native_code = SCRIPTS/'resume_n4_tail/native_extended'
    if (old_compile.get('status') != 'actual_compile_completed'
            or old_compile.get('actual_child_returncode') != 0
            or checked(old_compile['executable']) != binary
            or checked(old_compile['source']) != native_code/'frozen_flow_production.cpp'
            or checked(old_compile['header']) != native_code/'frozen_flow.h'
            or sha(binary) != setup['generated']['frozen_flow_batch']):
        raise ValueError('The existing generic binary lacks its actual original compile/source identity')
    periodic = source_work/'periodic-source'
    original_inventory = inventory(periodic)
    required = (8*sum(row['bytes'] for row in original_inventory.values())
        +2*binary.stat().st_size+COPY_SPARE)
    observed_free = shutil.disk_usage(root).free
    if observed_free < required:
        raise OSError('The complete small source staging and explicit copy spare do not fit')
    installers = (SCRIPTS/'resume_m3/install_bounded_chord_tail.py',
                  HERE/'prepare_native_complete_memory.py')
    sources = list(dict.fromkeys([Path(__file__).resolve(), *installers,
        Path(coordinator.__file__), Path(literal.__file__), *memory.source_files(),
        native_code/'prepare_recovered_native.py', native_code/'frozen_flow_production.cpp',
        native_code/'frozen_flow.h']))
    for name in ('native_request_write_budget.py','native_request_write_budget.mjs',
                 'parallel_native_write_budget.py','prepare_native_request_write_budget.py'):
        if HERE/name not in sources:
            sources.append(HERE/name)
    source_hashes = {str(path): sha(path) for path in sources}
    started = time.monotonic()
    out.mkdir(mode=0o700)
    provenance = out/'original-provenance'
    provenance.mkdir(mode=0o700)
    state = dict(schema=SCHEMA, status='copying_actual_original_binary_and_receipts',
        source=ref(__file__), actual_command=[sys.executable, *sys.argv],
        created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        execution_root=ref(root_owner), root_storage_observation=ref(root_receipt),
        actual_owned_work=str(out), current_device=out.stat().st_dev,
        complete_source_preparation_spare_bytes=COPY_SPARE,
        estimated_small_source_copy_bytes_and_spare=required,
        observed_free_before_preparation_bytes=observed_free,
        source_hashes=source_hashes, original_periodic_source_inventory=original_inventory,
        original_compile=ref(old_compile_path), original_setup=ref(setup_path),
        new_compilation_executed=False, old_original_compile_relabelled=False,
        native_binary_executed=False, client_or_core_constructed=False,
        port_exported=False, original_or_new_BVP_J_or_audit_executed=False,
        lambda_one_source_imported=False, final_native_scope_inferred_from_bootstrap=False,
        accepted_DN=False, complete_surface=False, copies=[], commands=[])
    state_path = out/'source-preparation.json'
    write(state_path, state)
    try:
        state['copies'].append(copy_bytes(binary, out/'frozen_flow_batch'))
        for name, path in (('original-native-compile.json', old_compile_path),
                           ('original-recovery-setup.json', setup_path),
                           ('original-chord-install.json', source_work/'chord-install.json')):
            state['copies'].append(copy_bytes(path, provenance/name))
        write(state_path, state)
        commands = (
            ('original_chord_source_install', [sys.executable, str(installers[0]),
                '--copy-from', str(periodic), '--source-topic', str(out/'chord-source'),
                '--manifest', str(out/'chord-install.json')]),
            ('complete_memory_staged_native_bootstrap_source_install', [sys.executable, str(installers[1]),
                '--source-topic', str(out/'chord-source'), '--dest', str(out/'native-tail24'),
                '--native-cli', str(out/'frozen_flow_batch'), '--modes', '24',
                '--spacing', '3', '--quadrature', '512', '--steps', '16', '--workers', '4']))
        for name, command in commands:
            if shutil.disk_usage(out).free < required:
                raise OSError('Actual free ordinary disk changed before the next original source installer')
            row = dict(name=name, argv=command, status='running',
                source=ref(command[1]), free_bytes_before=shutil.disk_usage(out).free)
            state['commands'].append(row)
            state['status'] = name
            write(state_path, state)
            command_start = time.monotonic()
            with (out/(name+'.stdout')).open('xb') as stdout, (out/(name+'.stderr')).open('xb') as stderr:
                child = subprocess.Popen(command, cwd=repo, stdout=stdout, stderr=stderr)
                row['actual_child_pid'] = child.pid
                write(state_path, state)
                code = child.wait()
            row.update(status='actually_returned', returncode=code,
                actual_seconds=time.monotonic()-command_start,
                stdout=ref(out/(name+'.stdout')), stderr=ref(out/(name+'.stderr')))
            write(state_path, state)
            if code:
                raise RuntimeError(name+' returned '+str(code))
        manifest = out/'native-tail24/native-manifest.json'
        coordinator.verify_references(read(manifest))
        write_check = staged.verify_prepared_manifest(manifest)
        memory_check = memory.verify_prepared_native(manifest)
        if (inventory(periodic) != original_inventory
                or source_hashes != {str(path): sha(path) for path in sources}
                or ref(old_compile_path) != state['original_compile']
                or ref(setup_path) != state['original_setup']):
            raise ValueError('An original input or exact source changed during source-only preparation')
        fresh_setup = dict(schema=SCHEMA, status='actual_source_and_native_bootstrap_ready',
            scope=__doc__, source=ref(__file__), actual_preparation_record=str(state_path),
            actual_commands=[row['argv'] for row in state['commands']],
            actual_returncodes=[row['returncode'] for row in state['commands']],
            generated={'frozen_flow_batch':sha(out/'frozen_flow_batch'),
                       'native-tail24/native-manifest.json':sha(manifest)},
            original_binary_compile_provenance=state['original_compile'],
            original_compile_receipt_copy=state['copies'][1], actual_binary_copy=state['copies'][0],
            actual_chord_install=ref(out/'chord-install.json'),
            actual_native_staged_write_preparation=write_check,
            actual_native_complete_memory_preparation=memory_check,
            new_compilation_executed=False, original_all_in_one_setup_executed=False,
            BVP_executed=False, tail_executed=False, client_or_core_constructed=False,
            bootstrap_native_scope=dict(M=24,spacing=3,quadrature=512,steps=16,workers=4),
            bootstrap_scope_is_final_field_scope=False,
            final_true_M_native4_scope_prepared_by_original_coordinator=True)
        write(out/'recovery-setup.json', fresh_setup)
        bootstrap_check = literal.check_bootstrap(repo, out, coordinator)
        state.update(status='actual_complete_source_and_native_bootstrap_preparation_returned',
            generated_setup=ref(out/'recovery-setup.json'), actual_fifth_bootstrap_gate=bootstrap_check,
            actual_complete_memory_source_gate=memory_check,
            actual_staged_native_write_source_gate=write_check,
            complete_new_chord_source_inventory=inventory(out/'chord-source'),
            complete_new_native_source_inventory=inventory(out/'native-tail24'),
            complete_new_memory_input_inventory=inventory(out/'native-tail24-memory-input'),
            actual_environment=dict(python=sys.executable, python_version=sys.version,
                platform=platform.platform()), actual_seconds=time.monotonic()-started,
            free_bytes_after=shutil.disk_usage(out).free,
            unfilled_future_gate='A real accepted lambda-one source, exact final port/baseline and true final-M runtime remain required; no numerical field was made here.')
        write(state_path, state)
        print(json.dumps(dict(status=state['status'], actual_work=str(out),
            preparation=ref(state_path), setup=ref(out/'recovery-setup.json'),
            native_manifest=ref(manifest), memory_sidecar=memory_check['manifest'],
            actual_seconds=state['actual_seconds'], native_calls=0,
            actual_installer_returncodes=state['actual_returncodes'] if 'actual_returncodes' in state
                else [row['returncode'] for row in state['commands']]), allow_nan=False), flush=True)
        return 0
    except BaseException as error:
        state.update(status='actual_source_preparation_failed_or_interrupted',
            actual_exception=type(error).__name__+': '+str(error),
            actual_seconds=time.monotonic()-started)
        write(state_path, state)
        raise


if __name__ == '__main__':
    sys.exit(main())
