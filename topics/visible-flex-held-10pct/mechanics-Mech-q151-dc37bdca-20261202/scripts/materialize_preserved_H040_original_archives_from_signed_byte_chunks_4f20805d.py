"""Materialize only the three registered H040 original ZIPs from signed backup byte chunks."""
import argparse
import ast
import hashlib
import importlib
import importlib.util
import io
import json
from pathlib import Path, PurePosixPath
import re
import struct
import tempfile
import time
import urllib.error
import urllib.request
from unittest.mock import patch
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
CHUNK_BYTES = 4000000
KEYS = ('run_id', 'source_commit', 'archive_id', 'archive_name', 'archive_bytes', 'archive_sha256')
TRANSPORT = ['scripts/receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d.py',
             '593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491']
RATE = ['scripts/recover_artifacts_with_official_rate_limit_wait_4f20805d.py',
        '3f4871a046ed8c278993fe8c53ac014bf0152dedff678831e0c95441e07b7819']
PRESERVER = ['scripts/preserve_registered_original_archives_as_signed_byte_chunks_4f20805d.py',
             '3d259dea666b47a0bfeda47928f6e62d1e201e3bc0c1ad8b96d1946571ff7875']
REQUESTS = {
    15787883570: ['parameters/preserve_H040_soft_free270_K24_original_archive_as_signed_byte_chunks_4f20805d.json',
                 '80d58839003a39ed0922d3f0b4fd8e381aa463c7029d35de7f374f8a09ee93f4'],
    15804165732: ['parameters/preserve_H040_soft_free270_M12_and_M16_original_archives_as_signed_byte_chunks_4f20805d.json',
                 '80a0d725347a132af3a3733488079ae07f165328c14269b96e1c33b6557e106b'],
    15821174461: ['parameters/preserve_H040_soft_free270_M12_and_M16_original_archives_as_signed_byte_chunks_4f20805d.json',
                 '80a0d725347a132af3a3733488079ae07f165328c14269b96e1c33b6557e106b'],
}
ORIGINALS = {
    15787883570: dict(run_id=47232027285, source_commit='1eea012cad2887c94491c3ef9238157d538f0ccb',
        archive_id=15787883570,
        archive_name='q151-extension-47232027285-1-contact-H040-soft-270-K20-to-K24-on-fine-pads',
        archive_bytes=19710079,
        archive_sha256='deba8c9c2390010407751fcdad010114d864e7b4f11456a9e672a3cf43aa2023'),
    15804165732: dict(run_id=47250893159, source_commit='cfa29ff7ca451e3af62d97c6607312dbb7a6b51a',
        archive_id=15804165732,
        archive_name='q151-extension-47250893159-1-contact-H040-soft-out270-K24-M8-to-M12-on-fine-pads',
        archive_bytes=41465820,
        archive_sha256='ae8b49253706a6bc94519a6e63d703eea196ecf0d37a01584bfd762d8464e2e6'),
    15821174461: dict(run_id=47261821872, source_commit='424e85e6bb714c12861dae4b117ec92898f8f8f2',
        archive_id=15821174461,
        archive_name='q151-extension-47261821872-1-contact-H040-soft-out270-K24-M12-to-M16-same-fine-pads',
        archive_bytes=70929200,
        archive_sha256='d055a50e3904915ed0611d5d33403704a4790e9c4eb5ce2a5111ba5a5d002fd7'),
}
SCHEMA = 'q151-H040-original-zip-materialization-from-signed-byte-chunks-v1'
CHUNK_SCHEMA = 'q151-signed-native-zip-byte-chunk-v1'


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(path):
    value = hashlib.sha256()
    with Path(path).open('rb') as stream:
        while block := stream.read(CHUNK_BYTES):
            value.update(block)
    return value.hexdigest()


def signed_bytes(ref):
    check(isinstance(ref, (list, tuple)) and len(ref) == 2 and
          all(isinstance(v, str) for v in ref) and
          re.fullmatch('[0-9a-f]{64}', ref[1]) is not None,
          'Invalid signed local input')
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and path.is_file(), 'Missing signed local input')
    data = path.read_bytes()
    check(len(data) < 100000 and sha(data) == ref[1], 'Different signed local input')
    return path, data


def signed(ref):
    return json.loads(signed_bytes(ref)[1])


def original_identity(value):
    check(isinstance(value, dict) and set(value) == set(KEYS), 'Original ZIP requires exactly six registered fields')
    result = {key: value[key] for key in KEYS}
    check(type(result['archive_id']) is int and
          result == ORIGINALS.get(result['archive_id']), 'Unregistered original ZIP')
    return result


def settings(plan_ref, original):
    plan = signed(plan_ref)
    check(plan['schema'] == SCHEMA and plan['entry'] == [str(HERE.relative_to(BASE)), digest(HERE)] and
          plan['preserver'] == PRESERVER and plan['transport'] == TRANSPORT and plan['rate_wait'] == RATE and
          plan['chunk_bytes'] == CHUNK_BYTES, 'Different materialization entry or protocol')
    bindings = plan['bindings']
    check(isinstance(bindings, list) and len(bindings) == len(ORIGINALS) and
          [v['original']['archive_id'] for v in bindings] == list(ORIGINALS),
          'Different original ZIP binding inventory')
    for binding in bindings:
        old = original_identity(binding['original'])
        check(binding['preservation_request'] == REQUESTS[old['archive_id']],
              'Different original preservation request')
    selected = next(v for v in bindings if v['original'] == original)
    return selected


def signed_module(ref):
    path, _ = signed_bytes(ref)
    module = importlib.import_module(path.stem)
    check(Path(module.__file__).resolve() == path, 'Different imported byte-transport helper')
    return module


def download_backup(spec, target):
    # Extract only the original two I/O functions; do not import the NumPy receiver.
    source_path, source = signed_bytes(TRANSPORT)
    limits = signed_module(RATE)
    recover_path = BASE.parent / 'scripts' / 'resume_a1252693' / 'recover_artifacts.py'
    check(recover_path.is_file() and digest(recover_path) == limits.ORIGINAL_SHA256,
          'Different original metadata and credential helper')
    module_spec = importlib.util.spec_from_file_location('_q151_chunk_recovery_transport_4f20805d', recover_path)
    check(module_spec is not None and module_spec.loader is not None, 'Cannot load original metadata helper')
    recover = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(recover)
    tree = ast.parse(source.decode('utf-8'), filename=str(source_path))
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and
             node.name in ('require', 'archive_download')]
    check([node.name for node in nodes] == ['require', 'archive_download'],
          'Different signed archive-download functions')
    scope = dict(recover=recover, urllib=urllib, hashlib=hashlib)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source_path), 'exec'), scope)
    original_open = urllib.request.OpenerDirector.open
    waiter = limits.RateWait(original_open, time.time() + limits.WAIT_BUDGET_SECONDS)

    def limited_open(opener, fullurl, *args, **kwargs):
        return waiter.open(opener, fullurl, *args, **kwargs)

    with patch.object(urllib.request.OpenerDirector, 'open', limited_open):
        scope['archive_download'](spec, target)
    return waiter.waited


def check_backup(spec):
    check(isinstance(spec, dict) and all(key in spec for key in KEYS) and
          type(spec['archive_id']) is int and spec['archive_id'] > 0 and
          type(spec['run_id']) is int and spec['run_id'] > 0 and
          type(spec['archive_bytes']) is int and spec['archive_bytes'] > 0 and
          re.fullmatch('[0-9a-f]{40}', spec['source_commit']) is not None and
          re.fullmatch('[0-9a-f]{64}', spec['archive_sha256']) is not None and
          spec['archive_name'].startswith('q151-extension-' + str(spec['run_id']) + '-') and
          spec['archive_id'] not in ORIGINALS, 'Missing or invalid actual backup archive')
    return spec


def backup_file(spec, work_dir):
    work_dir.mkdir(parents=True, exist_ok=True)
    destination = work_dir / ('backup_' + str(spec['archive_id']) + '.zip')
    if destination.exists():
        check(destination.is_file() and destination.stat().st_size == spec['archive_bytes'] and
              digest(destination) == spec['archive_sha256'], 'Different cached backup ZIP')
        return destination, 'verified_cached_backup', 0.
    with tempfile.NamedTemporaryFile(prefix=destination.name + '.', suffix='.partial',
                                     dir=work_dir, delete=False) as stream:
        temporary = Path(stream.name)
    try:
        waited = download_backup(spec, temporary)
        check(temporary.stat().st_size == spec['archive_bytes'] and
              digest(temporary) == spec['archive_sha256'], 'Different downloaded backup ZIP')
        temporary.replace(destination)
    finally:
        if temporary.exists():
            temporary.unlink()
    return destination, 'downloaded_registered_backup', waited


def safe_member(name):
    check(isinstance(name, str) and name and '\\' not in name and
          not PurePosixPath(name).is_absolute() and '..' not in PurePosixPath(name).parts and
          PurePosixPath(name).as_posix() == name, 'Invalid archive member name')
    return name


def read_member(archive, name, size, fingerprint, limit):
    name = safe_member(name)
    check(type(size) is int and 0 < size < limit and
          re.fullmatch('[0-9a-f]{64}', fingerprint) is not None,
          'Invalid registered member signature')
    check(archive.getinfo(name).file_size == size, 'Different registered member size')
    data = archive.read(name)
    check(len(data) == size and sha(data) == fingerprint, 'Different registered member bytes')
    return data


def npy(data):
    check(len(data) >= 10 and data[:6] == b'\x93NUMPY', 'Invalid NPY magic')
    version = tuple(data[6:8])
    check(version in ((1, 0), (2, 0), (3, 0)), 'Unsupported NPY version')
    width = 2 if version == (1, 0) else 4
    start = 8 + width
    check(len(data) >= start, 'Truncated NPY header length')
    size = struct.unpack('<H' if width == 2 else '<I', data[8:start])[0]
    check(0 < size <= 65536 and start + size <= len(data), 'Invalid NPY header size')
    header = ast.literal_eval(data[start:start + size].decode('utf-8' if version == (3, 0) else 'latin1'))
    check(isinstance(header, dict) and set(header) == {'descr', 'fortran_order', 'shape'} and
          header['fortran_order'] is False and isinstance(header['shape'], tuple) and
          all(type(v) is int and v >= 0 for v in header['shape']), 'Invalid NPY layout')
    return header['descr'], header['shape'], data[start + size:]


def unpack_chunk(data, metadata):
    with ZipFile(io.BytesIO(data)) as archive:
        names = archive.namelist()
        check(len(names) == 2 and set(names) == {'metadata.npy', 'archive_bytes.npy'},
              'Different NPZ members')
        check(archive.getinfo('metadata.npy').file_size < 65536 and
              archive.getinfo('archive_bytes.npy').file_size <= CHUNK_BYTES + 65536,
              'Oversized NPY member')
        dtype, shape, raw = npy(archive.read('metadata.npy'))
        check(isinstance(dtype, str) and re.fullmatch('[<>]U[1-9][0-9]*', dtype) is not None and shape == (),
              'Metadata is not a scalar Unicode array')
        characters = int(dtype[2:])
        check(4 * characters == len(raw), 'Different Unicode scalar payload length')
        text = raw.decode('utf-32-le' if dtype[0] == '<' else 'utf-32-be').rstrip('\x00')
        check(json.loads(text) == metadata, 'Different byte-chunk metadata')
        dtype, shape, payload = npy(archive.read('archive_bytes.npy'))
        check(dtype == '|u1' and shape == (metadata['bytes'],) and len(payload) == metadata['bytes'] and
              sha(payload) == metadata['payload_sha256'], 'Different uint8 byte-chunk payload')
        return payload


def selected_record(archive, ref, binding, original):
    check(isinstance(ref, dict) and set(ref) == {'member', 'bytes', 'sha256'}, 'Missing actual backup receipt')
    data = read_member(archive, ref['member'], ref['bytes'], ref['sha256'], 20000)
    receipt = json.loads(data)
    request = signed(binding['preservation_request'])
    check(request['entry'] == PRESERVER and request['transport'] == TRANSPORT and
          request['rate_wait'] == RATE and request['chunk_bytes'] == CHUNK_BYTES and
          receipt['schema'] == 'q151-registered-original-zips-preserved-in-byte-chunks-v1' and
          receipt['entry'] == PRESERVER and receipt['request'] == binding['preservation_request'] and
          receipt['transport'] == TRANSPORT and receipt['rate_wait'] == RATE and
          receipt['chunk_bytes'] == CHUNK_BYTES, 'Different signed preservation receipt')
    records = receipt['archives']
    check(isinstance(records, list) and len(records) <= len(request['archives']) and
          [v['original'] for v in records] == request['archives'][:len(records)],
          'Different original archive records')
    matches = [(i, v) for i, v in enumerate(records)
               if {key: v['original'][key] for key in KEYS} == original]
    check(len(matches) == 1, 'Original ZIP has no unique preservation record')
    index, record = matches[0]
    count = (original['archive_bytes'] + CHUNK_BYTES - 1) // CHUNK_BYTES
    check(record['status'] == 'preserved' and record['phase'] == 'complete' and
          record['byte_exact_roundtrip'] is True and record['chunk_count'] == count and
          len(record['chunks']) == count and record['reconstructed_bytes'] == original['archive_bytes'] and
          record['reconstructed_sha256'] == original['archive_sha256'],
          'Original ZIP was not completely preserved')
    return index, record


def materialize(plan_ref, original_spec, target_zip, work_dir):
    """Return the actual delivery record; all binary I/O remains inside the caller's Actions job."""
    original = original_identity(original_spec)
    binding = settings(plan_ref, original)
    target, work = Path(target_zip), Path(work_dir)
    result = dict(schema=SCHEMA, original=original, delivery=None,
        target=dict(file=str(target), bytes=original['archive_bytes'], sha256=original['archive_sha256']),
        original_zip_bytes_verified=False, actual_container_verified=False,
        original_archive_downloaded=False, backup=None, backup_receipt=None,
        backup_delivery=None, selected_original_record=None, chunks=[])
    if target.exists():
        check(target.is_file() and target.stat().st_size == original['archive_bytes'] and
              digest(target) == original['archive_sha256'], 'Different existing original ZIP')
        result.update(delivery='verified_existing_original_zip', original_zip_bytes_verified=True)
        return result
    check(binding['backup'] is not None and binding['receipt'] is not None,
          'Actual backup archive and receipt have not been bound')
    backup = check_backup(binding['backup'])
    path, delivery, waited = backup_file(backup, work)
    target.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path) as archive:
        names = archive.namelist()
        check(len(names) == len(set(names)), 'Duplicate backup ZIP member')
        index, record = selected_record(archive, binding['receipt'], binding, original)
        spec = record['original']
        with tempfile.NamedTemporaryFile(prefix=target.name + '.', suffix='.partial',
                                         dir=target.parent, delete=False) as stream:
            temporary = Path(stream.name)
        total = 0
        whole = hashlib.sha256()
        try:
            with temporary.open('wb') as output:
                for i, row in enumerate(record['chunks']):
                    name = 'original_archive_' + str(original['archive_id']) + '_part_' + str(i).zfill(4) + '.npz'
                    expected_bytes = min(CHUNK_BYTES, original['archive_bytes'] - total)
                    check(row['file'] == name and row['array'] == 'archive_bytes' and row['dtype'] == 'uint8' and
                          row['shape'] == [expected_bytes] and row['chunk_index'] == i and
                          row['chunk_count'] == record['chunk_count'] and row['offset'] == total and
                          row['byte_exact_roundtrip'] is True, 'Different chunk order, shape or offset')
                    matches = [value for value in names if PurePosixPath(value).name == name]
                    check(len(matches) == 1, 'Named NPZ chunk is not a unique archive member')
                    member = matches[0]
                    data = read_member(archive, member, row['bytes'], row['sha256'], 5000000)
                    metadata = dict(schema=CHUNK_SCHEMA, original=spec, array='archive_bytes',
                                    chunk_index=i, chunk_count=record['chunk_count'], offset=total,
                                    bytes=expected_bytes, payload_sha256=row['payload_sha256'])
                    payload = unpack_chunk(data, metadata)
                    output.write(payload)
                    whole.update(payload)
                    result['chunks'].append(dict(file=name, archive_member=member,
                        bytes=row['bytes'], sha256=row['sha256'], offset=total,
                        payload_bytes=len(payload), payload_sha256=sha(payload)))
                    total += len(payload)
            check(total == original['archive_bytes'] and whole.hexdigest() == original['archive_sha256'] and
                  temporary.stat().st_size == original['archive_bytes'] and
                  digest(temporary) == original['archive_sha256'], 'Different reconstructed original ZIP')
            check(not target.exists(), 'Original ZIP target appeared during materialization')
            temporary.replace(target)
        finally:
            if temporary.exists():
                temporary.unlink()
    result.update(delivery='reconstructed_from_signed_backup_chunks',
        original_zip_bytes_verified=True, actual_container_verified=True,
        backup=backup, backup_receipt=binding['receipt'], backup_delivery=delivery,
        selected_original_record=index, actual_rate_wait_seconds=waited)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', required=True, type=Path)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--archive-id', required=True, type=int, choices=list(ORIGINALS))
    parser.add_argument('--target', required=True, type=Path)
    parser.add_argument('--work-dir', required=True, type=Path)
    parser.add_argument('--receipt-out', required=True, type=Path)
    args = parser.parse_args()
    value = materialize([str(args.plan.resolve().relative_to(BASE)), args.plan_sha256],
                        ORIGINALS[args.archive_id], args.target, args.work_dir)
    data = (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()
    check(len(data) < 95000, 'Large materialization delivery record')
    args.receipt_out.parent.mkdir(parents=True, exist_ok=True)
    args.receipt_out.write_bytes(data)
