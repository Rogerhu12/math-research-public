#!/usr/bin/env python3
"""Run a fresh complete material stage on the explicitly owned ordinary disk.

Every Jacobian is assembled by the original complete mapped-partial/CSR/QR
entry. This entry has no retained-matrix branch and no tmpfs accounting. It
checks the immutable command, the complete literal nodal header and the actual
ordinary filesystem before delegating all scientific arguments unchanged.
"""
import argparse
import ctypes
import datetime
import hashlib
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_complete_jacobian_integral_driver as integral

EXPECTED_INTEGRAL = 'ef4906f66d024aefcabce211d2d4ba5333e64dd3fe99b0e638957401fe89dbad'
EXPECTED_EVENT = 'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a'


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def reference(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def option(arguments, flag):
    if arguments.count(flag) != 1:
        raise ValueError('Require one explicit complete-stage option: ' + flag)
    return arguments[arguments.index(flag) + 1]


def filesystem_magic(path):
    libc = ctypes.CDLL(None, use_errno=True)
    function = libc.statfs
    function.argtypes = (ctypes.c_char_p, ctypes.c_void_p)
    function.restype = ctypes.c_int
    buffer = ctypes.create_string_buffer(256)
    if function(os.fsencode(path), ctypes.byref(buffer)) != 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code), str(path))
    return int(ctypes.c_long.from_buffer(buffer).value)


def complete_literal_header(path, modes):
    import numpy as np
    before = reference(path)
    fields = {}
    with np.load(path, allow_pickle=False) as saved:
        values = {name: saved[name] for name in ('x', 'y', 'p', 'pscale')}
    x, y, p, scales = (values[name] for name in ('x', 'y', 'p', 'pscale'))
    if (x.ndim != 1 or len(x) < 2 or y.shape != (3 * modes + 1, len(x))
            or p.shape != (modes,) or scales.shape != (modes - 1,)
            or x[0] != 0. or x[-1] != 1. or not np.all(np.diff(x) > 0)
            or not np.all(scales > 0)
            or any(value.dtype != np.dtype('float64')
                   or not value.flags.c_contiguous or not np.all(np.isfinite(value))
                   for value in values.values())):
        raise ValueError('Require all finite literal nodes, states, parameters and scales')
    for name, value in values.items():
        fields[name] = dict(shape=list(value.shape), dtype=value.dtype.str,
            C_order_byte_sha256=hashlib.sha256(value.tobytes(order='C')).hexdigest())
    if reference(path) != before:
        raise ValueError('The complete initializer changed while checking its header')
    return dict(file=before, nodes=len(x), states=y.shape[0], parameters=len(p), fields=fields)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('execution-root', 'numerical-root', 'stage-command-record'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--execution-root-owner-sha256', required=True)
    parser.add_argument('--prepare-only', action='store_true')
    args, forwarded = parser.parse_known_args()
    if not forwarded or forwarded[0] != '--' or forwarded.count('--') != 1:
        raise ValueError('One delimiter must precede the unchanged complete scientific arguments')
    scientific = forwarded[1:]
    execution_root = args.execution_root.resolve(strict=True)
    root = args.numerical_root.resolve()
    out = Path(option(scientific, '--outdir')).resolve()
    owner_path = execution_root / 'execution-root-owner.json'
    if sha(owner_path) != args.execution_root_owner_sha256:
        raise ValueError('The actual authorized ordinary-disk owner changed')
    owner = json.loads(owner_path.read_text())
    if (owner.get('kind') != 'exclusive_local_temporary_execution_root'
            or owner.get('temporary_reproducible_execution_storage') is not True
            or owner.get('exclusive_new_directory') != str(execution_root)
            or execution_root.stat().st_dev != owner.get('mount_device')
            or filesystem_magic(execution_root) != 0xEF53
            or root.parent != execution_root or out.parent != root
            or root.exists() or out.exists()):
        raise ValueError('Require a fresh direct numerical root on the genuine owned ext4')
    if (float(option(scientific, '--tol')) != 2e-7
            or option(scientific, '--rhs-block') != '8'
            or float(option(scientific, '--memory-external-margin-mib')) < 512
            or float(option(scientific, '--storage-disk-margin-mib')) < 128
            or float(option(scientific, '--mmap-disk-margin-mib')) < 128):
        raise ValueError('Retain the original strict complete scientific and resource gates')
    for flag in ('--retained-csr-candidate', '--relocation-record', '--tmpfs-root', '--tail-config'):
        if flag in scientific:
            raise ValueError('This independent full-J material stage does not consume ' + flag)
    raw = Path(option(scientific, '--raw-restart')).resolve(strict=True)
    if raw != Path(option(scientific, '--literal-nodal-restart')).resolve(strict=True):
        raise ValueError('Both restart paths must identify the same complete literal initializer')
    expected = ((Path(integral.__file__), EXPECTED_INTEGRAL),
                (Path(integral.previous.__file__), EXPECTED_EVENT))
    for path, digest in expected:
        if sha(path) != digest:
            raise ValueError('A frozen complete original entry changed: ' + str(path))
    command_record = json.loads(args.stage_command_record.read_text())
    command = command_record['command']
    if (command.count('--') != 1 or command[command.index('--') + 1:] != scientific
            or Path(option(command, '--execution-root')).resolve() != execution_root
            or Path(option(command, '--numerical-root')).resolve() != root
            or Path(option(command, '--stage-command-record')).resolve() != args.stage_command_record.resolve()
            or option(command, '--execution-root-owner-sha256') != args.execution_root_owner_sha256):
        raise ValueError('The immutable stage command does not identify this complete execution')
    for filename, expected_sha in command_record['source_hashes'].items():
        if sha(filename) != expected_sha:
            raise ValueError('An immutable complete-stage source or input changed: ' + filename)
    header = complete_literal_header(raw, int(option(scientific, '--modes')))
    record = dict(kind='ordinary_ext4_fresh_complete_material_stage_entry',
        source=reference(__file__), started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        actual_entry_argv=list(sys.argv), actual_command_record=reference(args.stage_command_record),
        delegated_original_integral_command=[sys.executable, '-u', str(Path(integral.__file__).resolve()), *scientific],
        original_execution_root_owner=reference(owner_path), numerical_root=str(root),
        actual_child_outdir=str(out), complete_literal_initializer=header,
        original_full_RAM_disk_and_scientific_gates_unchanged=True,
        every_J_uses_original_complete_assembly=True, retained_CSR_replay_installed=False,
        additional_tmpfs_backing_RAM_charge_bytes=0, logical_mapped_RAM_credit_bytes=0,
        additional_model_or_Jacobian_calls=0, numerical_entry_called=False, accepted_BVP_inferred=False)
    if args.prepare_only:
        print(json.dumps(dict(status='ordinary_fresh_complete_stage_metadata_ready_no_BVP',
            source=record['source'], complete_literal_initializer=header,
            numerical_root_created=False, model_or_J_or_BVP_called=False), indent=2, allow_nan=False))
        return 0
    root.mkdir(mode=0o700)
    receipt = root / 'ordinary-complete-stage-execution.json'
    original_argv = sys.argv

    def save():
        temporary = receipt.with_suffix('.json.tmp')
        temporary.write_text(json.dumps(record, indent=2, allow_nan=False) + '\n')
        temporary.replace(receipt)

    try:
        sys.argv = [str(Path(integral.__file__).resolve()), *scientific]
        record['numerical_entry_called'] = True
        save()
        result = integral.main()
        record['actual_original_entry_returned'] = True
        record['actual_original_entry_return_value'] = result
        return result
    except BaseException as error:
        record['actual_exception'] = dict(type=type(error).__name__, message=str(error))
        raise
    finally:
        sys.argv = original_argv
        record['finished_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        save()


if __name__ == '__main__':
    sys.exit(main())
