"""Materialize four exact old H080 ZIPs from the signed 472 preservation artifact.

This module installs no global replacement and imports no numerical library.
Call materialize(original_spec, target, cache_dir=..., receipt_path=...) only at
an explicitly registered download boundary. Other archive identities must keep
using their original downloader. The returned receipt distinguishes an already
verified target from a ZIP decoded from the real newer storage artifact.
"""
import argparse
import ast
from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import json
import math
from pathlib import Path
import re
import struct
import tempfile
import time
import urllib.error
import urllib.request
from unittest.mock import patch
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
REQUEST = ['parameters/materialize_four_preserved_H080_original_native_archives_4f20805d.json', '038ccbcc84057e5407dbdc8afec7579d7dbe3f81b58a1fb4f78d5b9855502846']
ORIGINAL_IDS = (15722124435, 15723762624, 15734418475, 15745522640)
IDENTITY_KEYS = ('run_id', 'source_commit', 'archive_id', 'archive_name',
                 'archive_bytes', 'archive_sha256')
ORIGINAL_RECOVER_SHA256 = 'e00dc492192dabf4816ccf776523b4083595dd2ea5a4be23c0a6b98368eaf51a'
CONTAINER_SCHEMA = 'q151-signed-native-zip-byte-container-v1'


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def checked_bytes(path, size, sha):
    check(path.is_file() and not path.is_symlink(), 'Expected a regular signed file')
    data = path.read_bytes()
    check((size is None or len(data) == size) and digest(data) == sha,
          'Signed file bytes or digest differ')
    return data


def relative_file(path):
    result = BASE / path
    check(result.resolve().is_relative_to(BASE), 'Signed reference leaves the engineering directory')
    return result


def signed_json(spec):
    return json.loads(checked_bytes(relative_file(spec['path']), spec['bytes'], spec['sha256']))


def registration():
    p = json.loads(checked_bytes(relative_file(REQUEST[0]), None, REQUEST[1]))
    check(p['schema'] == 'q151-four-preserved-H080-original-ZIP-materializer-v1',
          'Different materializer registration')
    report, run = (signed_json(p[key]) for key in ('preservation_report', 'preservation_run'))
    backup = p['backup_archive']
    check(report['schema'] == 'q151-four-original-native-zips-preserved-v1' and
          report['all_preserved'] is True and report['preserved_count'] == 4 and
          report['new_integrations'] == report['new_equilibria'] == 0 and
          report['transport'] == p['transport'] and report['rate_wait'] == p['rate_wait'] and
          int(run['run_id']) == backup['run_id'] and run['source_sha'] == backup['source_commit'] and
          run['solver_step'] == run['source_recovery'] == 'success' and
          run['script_sha256'] == report['entry'][1] and
          run['job']['script'] == Path(report['entry'][0]).name and
          run['job']['args'][:4] == ['--plan', '{task}/' + report['request'][0],
                                    '--plan-sha256', report['request'][1]],
          'Different actual preservation producer')
    recorded_report = run['outputs'][Path(p['preservation_report']['path']).name]
    check(recorded_report['bytes'] == p['preservation_report']['bytes'] and
          recorded_report['sha256'] == p['preservation_report']['sha256'],
          'Different actual preservation receipt member')
    rows = report['containers']
    check(tuple(row['original']['archive_id'] for row in rows) == ORIGINAL_IDS,
          'Different original archive selection')
    for row in rows:
        original, member = row['original'], row['container']
        output = run['outputs'][member['file']]
        check(row['status'] == 'preserved' and row['phase'] == 'complete' and
              row['byte_exact_roundtrip'] is True and
              original['run_id'] == 46926975423 and
              original['source_commit'] == '8107bf2058b0a19ba98825ade2fe11a7da122696' and
              member['file'] == 'native_archive_' + str(original['archive_id']) + '.npz' and
              member['array'] == 'archive_bytes' and member['dtype'] == 'uint8' and
              member['shape'] == [original['archive_bytes']] and
              member['payload_sha256'] == original['archive_sha256'] and
              (output['bytes'], output['sha256']) == (member['bytes'], member['sha256']) and
              output['npy_raw_payload_sha256']['archive_bytes.npy'] == original['archive_sha256'],
              'Different signed original or preserved container')
    return p, rows, run


def select(spec, rows):
    check(isinstance(spec, dict), 'Expected the original archive registration')
    rows = [row for row in rows if row['original']['archive_id'] == spec.get('archive_id')]
    check(len(rows) == 1 and all(spec.get(k) == rows[0]['original'][k] for k in IDENTITY_KEYS),
          'Archive does not match one of the four exact original registrations')
    return rows[0]


def standard_module(path, sha, name):
    checked_bytes(path, None, sha)
    spec = importlib.util.spec_from_file_location(name, path)
    check(spec is not None and spec.loader is not None, 'Cannot load signed standard-library helper')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def original_transport(p):
    # Only the two unchanged signed function bodies are compiled. The donor's
    # unrelated top-level NumPy import must not affect a caller's frozen profile.
    path = relative_file(p['transport'][0])
    source = checked_bytes(path, None, p['transport'][1])
    parsed = ast.parse(source, filename=str(path))
    names = ('require', 'archive_download')
    body = [node for node in parsed.body if isinstance(node, ast.FunctionDef) and node.name in names]
    check(tuple(node.name for node in body) == names, 'Different signed transport function layout')
    recovery = BASE.parent / 'scripts/resume_a1252693/recover_artifacts.py'
    recover = standard_module(recovery, ORIGINAL_RECOVER_SHA256, '_q151_original_archive_recovery')
    env = dict(__file__=str(path), recover=recover, urllib=urllib, hashlib=hashlib)
    exec(compile(ast.Module(body=body, type_ignores=[]), str(path), 'exec'), env)
    limits = standard_module(relative_file(p['rate_wait'][0]), p['rate_wait'][1],
                             '_q151_materializer_official_rate_wait')
    check(limits.ORIGINAL_SHA256 == ORIGINAL_RECOVER_SHA256, 'Different recovery helper contract')
    return env['archive_download'], limits


def backup_file(p, folder, deadline):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    spec = p['backup_archive']
    target = folder / ('preserved-storage-' + str(spec['archive_id']) + '.zip')
    if target.exists() or target.is_symlink():
        checked_bytes(target, spec['archive_bytes'], spec['archive_sha256'])
        return target, True, 0.
    download, limits = original_transport(p)
    if deadline is None:
        deadline = time.time() + limits.WAIT_BUDGET_SECONDS
    check(isinstance(deadline, (int, float)) and math.isfinite(deadline) and deadline > time.time(),
          'Invalid or expired rate-wait deadline')
    original_open = urllib.request.OpenerDirector.open
    waiter = limits.RateWait(original_open, deadline)
    def limited_open(opener, fullurl, *args, **kwargs):
        return waiter.open(opener, fullurl, *args, **kwargs)
    with tempfile.NamedTemporaryFile(prefix=target.name + '.', suffix='.partial',
                                     dir=folder, delete=False) as stream:
        temporary = Path(stream.name)
    try:
        with patch.object(urllib.request.OpenerDirector, 'open', limited_open):
            download(spec, temporary)
        checked_bytes(temporary, spec['archive_bytes'], spec['archive_sha256'])
        if target.exists() or target.is_symlink():
            checked_bytes(target, spec['archive_bytes'], spec['archive_sha256'])
        else:
            temporary.replace(target)
    finally:
        if temporary.exists():
            temporary.unlink()
    return target, False, waiter.waited


def npy_parts(data):
    check(data[:6] == b'\x93NUMPY' and len(data) >= 10, 'Different NPY magic')
    version = tuple(data[6:8])
    check(version in ((1, 0), (2, 0), (3, 0)), 'Unsupported signed NPY version')
    width = 2 if version == (1, 0) else 4
    check(len(data) >= 8 + width, 'Truncated NPY header length')
    length = struct.unpack('<H' if width == 2 else '<I', data[8:8 + width])[0]
    end = 8 + width + length
    check(0 < length < 65536 and end <= len(data), 'Invalid NPY header length')
    header = ast.literal_eval(data[8 + width:end].decode('utf-8' if version == (3, 0) else 'latin1'))
    check(isinstance(header, dict) and set(header) == {'descr', 'fortran_order', 'shape'} and
          header['fortran_order'] is False and isinstance(header['shape'], tuple),
          'Different NPY layout')
    return header, data[end:]


def exact_member(archive, name, maximum, size=None, sha=None):
    item = archive.getinfo(name)
    check(not item.is_dir() and not (item.flag_bits & 1) and 0 < item.file_size <= maximum and
          (size is None or item.file_size == size), 'Different registered ZIP member size or kind')
    data = archive.read(name)
    check(len(data) == item.file_size and (sha is None or digest(data) == sha),
          'Different registered ZIP member bytes')
    return data


def decode_original(archive_path, row, run):
    member, original = row['container'], row['original']
    with ZipFile(archive_path) as archive:
        check(len(archive.namelist()) == len(set(archive.namelist())), 'Duplicate storage ZIP member')
        data = exact_member(archive, member['file'], 5000000, member['bytes'], member['sha256'])
    with ZipFile(io.BytesIO(data)) as container:
        names = container.namelist()
        check(len(names) == 2 and set(names) == {'metadata.npy', 'archive_bytes.npy'},
              'Different byte-container members')
        meta_header, meta_payload = npy_parts(exact_member(container, 'metadata.npy', 65536))
        unicode_type = re.fullmatch(r'([<>])U([1-9][0-9]*)', meta_header['descr'])
        check(meta_header['shape'] == () and unicode_type is not None and
              len(meta_payload) == int(unicode_type.group(2)) * 4,
              'Different scalar Unicode metadata layout')
        check(digest(meta_payload) == run['outputs'][member['file']]['npy_raw_payload_sha256']['metadata.npy'],
              'Different actual metadata array payload')
        metadata = json.loads(meta_payload.decode('utf-32-le' if unicode_type.group(1) == '<' else 'utf-32-be'))
        check(metadata == dict(schema=CONTAINER_SCHEMA, original=original, array='archive_bytes'),
              'Different stored original ZIP identity')
        header, payload = npy_parts(exact_member(container, 'archive_bytes.npy', original['archive_bytes'] + 65536))
        check(header['descr'] == '|u1' and header['shape'] == (original['archive_bytes'],) and
              len(payload) == original['archive_bytes'] and digest(payload) == original['archive_sha256'],
              'Recovered original ZIP differs')
        return payload


def atomic_bytes(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    check(not path.is_symlink(), 'Refuse a symlink destination')
    with tempfile.NamedTemporaryFile(prefix=path.name + '.', suffix='.partial',
                                     dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        stream.write(data)
    try:
        temporary.replace(path)
    finally:
        if temporary.exists():
            temporary.unlink()


def materialize(spec, target, *, cache_dir, receipt_path=None, rate_wait_deadline=None):
    """Return provenance for exact original bytes; do not install a dispatcher."""
    p, rows, run = registration()
    row = select(spec, rows)
    original = row['original']
    target = Path(target)
    report = dict(schema='q151-materialized-preserved-original-native-zip-v1',
        materializer=[str(HERE.relative_to(BASE)), digest(HERE.read_bytes())],
        request=REQUEST, original=original,
        preservation=dict(commit=p['preservation_commit'], report=p['preservation_report'],
                          run=p['preservation_run'], backup_archive=p['backup_archive'],
                          container=row['container']),
        original_api_queried=False, original_zip_members_read=0,
        new_integrations=0, new_equilibria=0, container_verified=False,
        actual_rate_wait_seconds=0.)
    if target.exists() or target.is_symlink():
        checked_bytes(target, original['archive_bytes'], original['archive_sha256'])
        report['mode'] = 'verified_existing_original'
    else:
        backup, cached, waited = backup_file(p, cache_dir, rate_wait_deadline)
        check(target.resolve() != backup.resolve(), 'Original and storage ZIP destinations coincide')
        payload = decode_original(backup, row, run)
        if target.exists() or target.is_symlink():
            checked_bytes(target, original['archive_bytes'], original['archive_sha256'])
        else:
            atomic_bytes(target, payload)
        checked_bytes(target, original['archive_bytes'], original['archive_sha256'])
        report.update(mode='decoded_signed_container', container_verified=True,
                      storage_zip_reused=cached, actual_rate_wait_seconds=waited)
    report['target'] = dict(file=target.name, bytes=original['archive_bytes'], sha256=original['archive_sha256'])
    report['finished_utc'] = datetime.now(timezone.utc).isoformat()
    if receipt_path is not None:
        receipt_path = Path(receipt_path)
        check(receipt_path.resolve() != target.resolve(), 'Receipt would replace the original ZIP')
        data = encoded(report)
        check(len(data) < 10000, 'Oversized materialization receipt')
        atomic_bytes(receipt_path, data)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive-id', type=int, choices=ORIGINAL_IDS, required=True)
    parser.add_argument('--target', type=Path, required=True)
    parser.add_argument('--cache-dir', type=Path, required=True)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--rate-wait-deadline', type=float)
    args = parser.parse_args()
    _, rows, _ = registration()
    original = next(row['original'] for row in rows if row['original']['archive_id'] == args.archive_id)
    result = materialize(original, args.target, cache_dir=args.cache_dir, receipt_path=args.receipt,
                         rate_wait_deadline=args.rate_wait_deadline)
    print(json.dumps(result, separators=(',', ':'), allow_nan=False))


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        code = getattr(exc, 'code', None)
        print(json.dumps(dict(status='failed', error_type=type(exc).__name__,
                              http_status=code if isinstance(code, int) else None)))
        raise SystemExit(1) from None
