"""Preserve registered original ZIP bytes in ordered artifact-only uint8 NPZ chunks."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import importlib
import json
from pathlib import Path
import re
import time
import urllib.request
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
TRANSPORT = ['scripts/receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d.py',
             '593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491']
RATE = ['scripts/recover_artifacts_with_official_rate_limit_wait_4f20805d.py',
        '3f4871a046ed8c278993fe8c53ac014bf0152dedff678831e0c95441e07b7819']
OUTPUT = 'preserved_registered_original_archive_byte_chunks.json'
SCHEMA = 'q151-signed-native-zip-byte-chunk-v1'
CHUNK_BYTES = 4000000


def check(ok, why):
    if not ok:
        raise ValueError(why)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def save(path, value):
    data = encoded(value)
    check(len(data) < 20000, 'Large byte-preservation receipt')
    temporary = path.with_suffix('.tmp')
    temporary.write_bytes(data)
    temporary.replace(path)


def signed_module(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path) == ref[1], 'Different signed download helper')
    module = importlib.import_module(path.stem)
    check(Path(module.__file__).resolve() == path, 'Different imported download helper')
    return module


def run(a):
    import numpy as np
    check(digest(a.plan) == a.plan_sha256, 'Different preservation request')
    p = json.loads(a.plan.read_bytes())
    check(p['entry'] == [str(HERE.relative_to(BASE)), digest(HERE)] and
          p['transport'] == TRANSPORT and p['rate_wait'] == RATE and
          p['chunk_bytes'] == CHUNK_BYTES and 1 <= len(p['archives']) <= 3,
          'Different registered archive selection')
    ids = [v['archive_id'] for v in p['archives']]
    check(len(ids) == len(set(ids)), 'Duplicate registered archive')
    for spec in p['archives']:
        check(type(spec['archive_id']) is int and spec['archive_id'] > 0 and
              type(spec['run_id']) is int and spec['run_id'] > 0 and
              type(spec['archive_bytes']) is int and spec['archive_bytes'] > 0 and
              re.fullmatch('[0-9a-f]{40}', spec['source_commit']) is not None and
              re.fullmatch('[0-9a-f]{64}', spec['archive_sha256']) is not None and
              spec['archive_name'].startswith('q151-extension-' + str(spec['run_id']) + '-'),
              'Invalid original archive identity')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    transport = signed_module(TRANSPORT)
    limits = signed_module(RATE)
    check(digest(Path(transport.recover.__file__)) == limits.ORIGINAL_SHA256,
          'Different original metadata and credential helper')
    receipt = dict(schema='q151-registered-original-zips-preserved-in-byte-chunks-v1',
        entry=p['entry'], request=[str(a.plan.resolve().relative_to(BASE)), a.plan_sha256],
        transport=TRANSPORT, rate_wait=RATE, started_utc=datetime.now(timezone.utc).isoformat(),
        archives=[], all_preserved=False, new_integrations=0, new_equilibria=0,
        original_zip_members_read=0, binary_git_files=0, chunk_bytes=CHUNK_BYTES,
        restoration="Verify every named NPZ container and its metadata/payload signatures; concatenate its uint8 archive_bytes arrays in chunk_index/offset order, then require the recorded original total bytes/SHA256 before using the recovered ZIP.")
    output = a.out / OUTPUT
    save(output, receipt)
    original_open = urllib.request.OpenerDirector.open
    waiter = limits.RateWait(original_open, time.time() + limits.WAIT_BUDGET_SECONDS)

    def limited_open(opener, fullurl, *args, **kwargs):
        return waiter.open(opener, fullurl, *args, **kwargs)

    failures = 0
    with patch.object(urllib.request.OpenerDirector, 'open', limited_open):
        for spec in p['archives']:
            record = dict(original=spec, status='started', phase='download', chunks=[])
            receipt['archives'].append(record)
            save(output, receipt)
            raw = a.grid_dir / (str(spec['archive_id']) + '.zip')
            temporary = None
            try:
                transport.archive_download(spec, raw)
                record['phase'] = 'verify_original'
                data = raw.read_bytes()
                check(len(data) == spec['archive_bytes'] and sha256(data).hexdigest() == spec['archive_sha256'],
                      'Different original ZIP bytes')
                count = (len(data) + CHUNK_BYTES - 1) // CHUNK_BYTES
                recovered_sha = sha256()
                recovered_bytes = 0
                for index, offset in enumerate(range(0, len(data), CHUNK_BYTES)):
                    chunk = data[offset:offset + CHUNK_BYTES]
                    payload_sha = sha256(chunk).hexdigest()
                    destination = a.out / ('original_archive_' + str(spec['archive_id']) +
                                           '_part_' + str(index).zfill(4) + '.npz')
                    temporary = destination.with_suffix('.partial')
                    metadata = dict(schema=SCHEMA, original=spec, array='archive_bytes',
                                    chunk_index=index, chunk_count=count, offset=offset,
                                    bytes=len(chunk), payload_sha256=payload_sha)
                    record['phase'] = 'pack_chunk_' + str(index)
                    with temporary.open('wb') as stream:
                        np.savez_compressed(stream, metadata=np.array(json.dumps(metadata, separators=(',', ':'))),
                                            archive_bytes=np.frombuffer(chunk, dtype=np.uint8))
                    record['phase'] = 'verify_chunk_' + str(index)
                    with np.load(temporary, allow_pickle=False) as stored:
                        check(set(stored.files) == {'metadata', 'archive_bytes'} and
                              json.loads(stored['metadata'].item()) == metadata, 'Different chunk identity')
                        payload = stored['archive_bytes']
                        check(payload.dtype == np.dtype('uint8') and payload.shape == (len(chunk),) and
                              payload.tobytes() == chunk, 'Different recovered original ZIP bytes')
                        recovered = payload.tobytes()
                        check(sha256(recovered).hexdigest() == payload_sha and offset == recovered_bytes,
                              'Different chunk hash or original byte offset')
                        recovered_sha.update(recovered)
                        recovered_bytes += len(recovered)
                    check(temporary.stat().st_size < 5000000, 'Container exceeds file-size limit')
                    temporary.replace(destination)
                    temporary = None
                    record['chunks'].append(dict(file=destination.name, bytes=destination.stat().st_size,
                        sha256=digest(destination), array='archive_bytes', dtype='uint8', shape=[len(chunk)],
                        chunk_index=index, chunk_count=count, offset=offset, payload_sha256=payload_sha,
                        byte_exact_roundtrip=True))
                    save(output, receipt)
                check(recovered_bytes == spec['archive_bytes'] and
                      recovered_sha.hexdigest() == spec['archive_sha256'] and
                      len(record['chunks']) == count, 'Different reconstructed whole ZIP')
                record.update(status='preserved', phase='complete', chunk_count=count,
                              reconstructed_bytes=recovered_bytes, reconstructed_sha256=recovered_sha.hexdigest(),
                              byte_exact_roundtrip=True)
            except Exception as exc:
                failures += 1
                code = getattr(exc, 'code', None)
                record.update(status='failed', error_type=type(exc).__name__,
                              http_status=code if isinstance(code, int) else None)
                # Do not print signed URLs, headers, credentials, or binary data.
            finally:
                if temporary is not None and temporary.exists():
                    temporary.unlink()
                save(output, receipt)
    receipt.update(all_preserved=(failures == 0 and len(receipt['archives']) == len(p['archives'])),
                   preserved_count=sum(r['status'] == 'preserved' for r in receipt['archives']),
                   finished_utc=datetime.now(timezone.utc).isoformat(),
                   actual_rate_wait_seconds=waiter.waited)
    save(output, receipt)
    if failures:
        raise RuntimeError('One or more original ZIPs were not preserved; verified chunks and the receipt remain available')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
