#!/usr/bin/env python3
"""Copy one genuinely joined complete CSR to a separately owned ext4 root.

The old candidate/layout/owner keep their original paths and bytes. Copying
does not accept a field or pay the new first-J state/prune checks. Retirement
is a separate invocation after the actual copy process has joined; it removes
only the original, exactly identified temporary backing after durable intent.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import time

MIB = 1024 * 1024
KIND = 'complete_postprune_CSR_literal_ext4_relocation_v1'


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(MIB), b''):
            digest.update(block)
    return digest.hexdigest()


def reference(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def read_reference(value):
    path = Path(value['path'])
    if path.is_symlink() or sha(path) != value['sha256']:
        raise ValueError('An immutable evidence reference changed: ' + str(path))
    return json.loads(path.read_text())


def identity(value):
    return {name: getattr(value, name) for name in
            ('st_dev', 'st_ino', 'st_size', 'st_mtime_ns')}


def ordinary(value):
    if (not stat.S_ISREG(value.st_mode) or value.st_uid != os.getuid()
            or value.st_nlink != 1):
        raise ValueError('Require a single-link ordinary file owned by this task user')


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_new(path, value):
    path = Path(path)
    with path.open('x') as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    sync_directory(path.parent)


def resources(path):
    memory = {line.split(':')[0]: int(line.split()[1]) * 1024
              for line in Path('/proc/meminfo').read_text().splitlines()
              if line.startswith(('MemAvailable:', 'Shmem:', 'SwapTotal:'))}
    return dict(memory=memory, available_disk_bytes=shutil.disk_usage(path).free)


def check_no_numeric_waiter(receipt_path):
    receipt = json.loads(Path(receipt_path).read_text())
    if (receipt.get('kind') != 'actual_owned_prelaunch_waiter_cancelled_and_joined_without_numeric_child'
            or receipt.get('actual_tool_returncode') != 4
            or receipt.get('numerical_child_started') is not False
            or receipt.get('actual_observer_invoked') is not False
            or receipt.get('numerical_root_created') is not False
            or receipt.get('observer_created') is not False):
        raise ValueError('The sole previous resource waiter must really join without a numerical child')
    row = read_reference(receipt['actual_waiter_cancellation'])
    if (row.get('event') != 'actual_matched_prelaunch_cancellation'
            or row.get('numerical_child_started') is not False
            or row.get('actual_observer_invoked') is not False):
        raise ValueError('The original matching prelaunch cancellation is required')
    command = read_reference(receipt['bound_command'])
    if (row['command_record'] != receipt['bound_command']['path']
            or row['command_record_sha256'] != receipt['bound_command']['sha256']):
        raise ValueError('The cancelled waiter command differs')
    request = read_reference(receipt['termination_request'])
    expected = dict(scope='held10-owned-original-command-control-v1',
                    outdir=row['observer_outdir'], nonce=row['control_nonce'],
                    action='terminate_owned_command')
    if any(request.get(name) != value for name, value in expected.items()):
        raise ValueError('The cancellation must identify the actual unique owner')
    if Path(row['observer_outdir']).exists() or Path(row['numerical_root']).exists():
        raise RuntimeError('A numerical root/owner now exists; do not relocate its candidate')
    return receipt, command


def effective_arrays(manifest):
    stats = manifest['statistics']
    if (stats.get('original_zero_compactions') != 1
            or stats.get('mapped_arrays_readonly_after_original_prune') is not True
            or stats.get('assembly_complete') is not True):
        raise ValueError('Only the complete original postprune matrix is eligible')
    n, m, k = (stats['dimensions'][key] for key in ('n', 'nodes', 'parameters'))
    nnz = stats['post_original_zero_compaction_nnz']
    rows = []
    for value in manifest['arrays']:
        name = value['field']
        if name not in ('data', 'indices', 'indptr'):
            raise ValueError('Unexpected full CSR field')
        width = {'<f8': 8, '<i4': 4, '<i8': 8}[value['dtype']]
        count = n * m + k + 1 if name == 'indptr' else nnz
        if not 0 < count <= value['shape'][0]:
            raise ValueError('The effective complete array exceeds its original layout')
        rows.append(dict(field=name, offset=value['offset'], nbytes=count * width,
                         dtype=value['dtype'], shape=[count],
                         expected_sha256=stats['post_original_zero_compaction_CSR_hashes'][name]))
    if [row['field'] for row in rows] != ['data', 'indices', 'indptr']:
        raise ValueError('All three original fields in their original order are required')
    return rows


def verify_destination(fd, file_bytes, rows, chunk_bytes):
    os.lseek(fd, 0, os.SEEK_SET)
    whole = hashlib.sha256()
    fields = {row['field']: hashlib.sha256() for row in rows}
    start = 0
    while start < file_bytes:
        block = os.read(fd, min(chunk_bytes, file_bytes - start))
        if not block:
            raise IOError('The independent destination is incomplete')
        whole.update(block)
        view = memoryview(block)
        stop = start + len(block)
        for row in rows:
            lo, hi = max(start, row['offset']), min(stop, row['offset'] + row['nbytes'])
            if lo < hi:
                fields[row['field']].update(view[lo - start:hi - start])
        os.posix_fadvise(fd, start, len(block), os.POSIX_FADV_DONTNEED)
        start = stop
    if os.read(fd, 1):
        raise IOError('The destination has undeclared extra bytes')
    observed = {name: value.hexdigest() for name, value in fields.items()}
    for row in rows:
        if observed[row['field']] != row['expected_sha256']:
            raise IOError('The actual effective postprune CSR hash differs: ' + row['field'])
    return whole.hexdigest(), observed


def copy(args):
    started = time.monotonic()
    cancellation, cancelled_command = check_no_numeric_waiter(args.waiter_join)
    root = args.execution_root.resolve(strict=True)
    root_owner = root / 'execution-root-owner.json'
    if sha(root_owner) != args.execution_root_owner_sha256:
        raise ValueError('The explicitly authorized execution root changed')
    owner = json.loads(root_owner.read_text())
    if (owner.get('kind') != 'exclusive_local_temporary_execution_root'
            or owner.get('temporary_reproducible_execution_storage') is not True
            or owner.get('exclusive_new_directory') != str(root)
            or root.stat().st_dev != owner.get('mount_device')):
        raise ValueError('This is not the actual separately owned execution root')
    mount = [line for line in Path('/proc/mounts').read_text().splitlines()
             if line.split()[1] == '/workspace/library-files']
    if len(mount) != 1 or mount[0].split()[2] != 'ext4' or 'rw' not in mount[0].split()[3].split(','):
        raise ValueError('The declared separate filesystem must actually be writable ext4')
    candidate = json.loads(args.candidate.read_text())
    terminal = json.loads(args.old_owner_terminal.read_text())
    if (candidate.get('safe_for_reuse') is not False
            or candidate.get('owned_session_cleanup', {}).get('remaining_live_members') != 0
            or terminal.get('event') != 'actual_original_command_joined'
            or terminal.get('owned_session_cleanup') != candidate['owned_session_cleanup']):
        raise ValueError('The original numerical owner must really have joined')
    actual_candidate = Path(cancelled_command['command'][
        cancelled_command['command'].index('--retained-csr-candidate') + 1])
    if actual_candidate.resolve() != args.candidate.resolve():
        raise ValueError('The stopped future owner used a different matrix candidate')
    manifest = read_reference(candidate['manifest'])
    read_reference(candidate['owner_file'])
    rows = effective_arrays(manifest)
    source = Path(candidate['backing_file'])
    out = args.outdir.resolve()
    if out.parent != root or out.exists() or source.is_symlink():
        raise FileExistsError('Use one fresh direct child of the actual owned ext4 root')
    file_bytes = candidate['actual_backing_file_bytes']
    if file_bytes != manifest['file_bytes'] or args.chunk_mib < 1 or args.disk_margin_mib < 128:
        raise ValueError('Keep the exact full capacity and explicit migration spare')
    required = file_bytes + args.disk_margin_mib * MIB
    before_resources = resources(root)
    if before_resources['available_disk_bytes'] < required:
        raise MemoryError('The full independent copy and explicit migration spare do not fit')
    source_fd = os.open(source, os.O_RDONLY | os.O_NOFOLLOW)
    destination_fd = None
    try:
        before = os.fstat(source_fd)
        ordinary(before)
        if before.st_size != file_bytes or before.st_dev == root.stat().st_dev:
            raise ValueError('Require the exact original complete file on a distinct filesystem')
        out.mkdir(mode=0o700)
        migration_owner = out / 'relocation-owner.json'
        write_new(migration_owner, dict(kind='owned_independent_temporary_complete_CSR_relocation',
            temporary_reproducible_execution_storage=True,
            created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            source=reference(__file__), destination_directory=str(out),
            execution_root_owner=reference(root_owner), source_candidate=reference(args.candidate),
            cancelled_waiter=reference(args.waiter_join), planned_file_bytes=file_bytes))
        destination = out / 'all-arrays.bin'
        destination_fd = os.open(destination, os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600)
        os.posix_fallocate(destination_fd, 0, file_bytes)
        full_source = hashlib.sha256()
        start = 0
        while start < file_bytes:
            block = os.read(source_fd, min(args.chunk_mib * MIB, file_bytes - start))
            if not block:
                raise IOError('The original complete backing ended early')
            full_source.update(block)
            view = memoryview(block)
            written = 0
            while written < len(block):
                count = os.write(destination_fd, view[written:])
                if count <= 0:
                    raise IOError('The independent complete copy stopped writing')
                written += count
            os.fdatasync(destination_fd)
            os.posix_fadvise(destination_fd, start, len(block), os.POSIX_FADV_DONTNEED)
            start += len(block)
        if os.read(source_fd, 1):
            raise IOError('The source has undeclared extra bytes')
        os.fsync(destination_fd)
        complete_sha, field_hashes = verify_destination(
            destination_fd, file_bytes, rows, args.chunk_mib * MIB)
        if complete_sha != full_source.hexdigest() or identity(before) != identity(os.fstat(source_fd)):
            raise IOError('The full source/destination bytes or original file identity changed')
        destination_stat = os.fstat(destination_fd)
        ordinary(destination_stat)
        if ((before.st_dev, before.st_ino) == (destination_stat.st_dev, destination_stat.st_ino)
                or destination_stat.st_dev != root.stat().st_dev):
            raise ValueError('The destination is not an independent file on the declared ext4')
        report = dict(kind=KIND, source=reference(__file__),
            created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            source_candidate=reference(args.candidate), source_layout=candidate['manifest'],
            source_owner=candidate['owner_file'], original_numerical_terminal=reference(args.old_owner_terminal),
            cancelled_prelaunch_waiter=reference(args.waiter_join),
            source_backing=dict(path=str(source), bytes=file_bytes, sha256=full_source.hexdigest(), stat=identity(before)),
            destination_backing=dict(path=str(destination), bytes=file_bytes, sha256=complete_sha, stat=identity(destination_stat)),
            destination_owner=reference(root_owner), destination_root=str(root),
            migration_owner=reference(migration_owner),
            copy_complete_fsynced=True, independent_regular_copy_no_symlink_or_hardlink=True,
            original_layout_and_candidate_unchanged=True,
            actual_effective_postprune_CSR_hashes=field_hashes,
            original_effective_postprune_CSR_ranges=rows,
            full_original_padding_and_unused_capacity_bytes_retained=True,
            old_backing_retired_by_copy=False,
            actual_resources_before=before_resources, actual_resources_after=resources(root),
            chunk_bytes=args.chunk_mib * MIB, disk_migration_margin_bytes=args.disk_margin_mib * MIB,
            model_or_matrix_arithmetic_or_BVP_called=False,
            source_fields_or_original_metadata_modified=False,
            numerical_same_state_first_J_gate_still_required=True,
            accepted_BVP_inferred=False, elapsed_seconds=time.monotonic() - started)
    finally:
        os.close(source_fd)
        if destination_fd is not None:
            os.close(destination_fd)
    sync_directory(out)
    report['all_copy_and_verification_descriptors_closed'] = True
    receipt = out / 'relocation.json'
    write_new(receipt, report)
    print(json.dumps(dict(status='complete_literal_ext4_copy_verified_source_preserved',
                          relocation=reference(receipt)), indent=2), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('candidate', 'old-owner-terminal', 'waiter-join', 'execution-root', 'outdir'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--execution-root-owner-sha256', required=True)
    parser.add_argument('--chunk-mib', type=int, default=8)
    parser.add_argument('--disk-margin-mib', type=int, default=512)
    copy(parser.parse_args())


if __name__ == '__main__':
    main()
