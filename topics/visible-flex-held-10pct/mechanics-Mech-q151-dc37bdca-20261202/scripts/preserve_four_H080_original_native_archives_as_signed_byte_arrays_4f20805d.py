"""Preserve four registered native ZIP byte streams in artifact-only uint8 NPZ containers."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import importlib
import json
from pathlib import Path
import time
import urllib.request
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
TRANSPORT = ['scripts/receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d.py',
             '593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491']
RATE = ['scripts/recover_artifacts_with_official_rate_limit_wait_4f20805d.py',
        '3f4871a046ed8c278993fe8c53ac014bf0152dedff678831e0c95441e07b7819']
SOURCE = '8107bf2058b0a19ba98825ade2fe11a7da122696'
IDS = (15722124435, 15723762624, 15734418475, 15745522640)
OUTPUT = 'preserved_four_H080_native_archive_bytes.json'
SCHEMA = 'q151-signed-native-zip-byte-container-v1'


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
          tuple(v['archive_id'] for v in p['archives']) == IDS, 'Different registered archive selection')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    transport = signed_module(TRANSPORT)
    limits = signed_module(RATE)
    check(digest(Path(transport.recover.__file__)) == limits.ORIGINAL_SHA256,
          'Different original metadata and credential helper')
    receipt = dict(schema='q151-four-original-native-zips-preserved-v1',
        entry=p['entry'], request=[str(a.plan.resolve().relative_to(BASE)), a.plan_sha256],
        transport=TRANSPORT, rate_wait=RATE, started_utc=datetime.now(timezone.utc).isoformat(),
        containers=[], all_preserved=False, new_integrations=0, new_equilibria=0,
        original_zip_members_read=0, binary_git_files=0,
        restoration="Read the named uint8 archive_bytes array with allow_pickle=False, write its tobytes() as the original ZIP, and require the recorded original bytes/SHA256 before use.")
    output = a.out / OUTPUT
    save(output, receipt)
    original_open = urllib.request.OpenerDirector.open
    waiter = limits.RateWait(original_open, time.time() + limits.WAIT_BUDGET_SECONDS)

    def limited_open(opener, fullurl, *args, **kwargs):
        return waiter.open(opener, fullurl, *args, **kwargs)

    failures = 0
    with patch.object(urllib.request.OpenerDirector, 'open', limited_open):
        for spec in p['archives']:
            check(spec['run_id'] == 46926975423 and spec['source_commit'] == SOURCE and
                  spec['archive_name'].startswith('q151-extension-46926975423-1-contact-h080-') and
                  0 < spec['archive_bytes'] < 5000000, 'Different original native archive')
            record = dict(original=spec, status='started', phase='download')
            receipt['containers'].append(record)
            save(output, receipt)
            raw = a.grid_dir / (str(spec['archive_id']) + '.zip')
            destination = a.out / ('native_archive_' + str(spec['archive_id']) + '.npz')
            temporary = destination.with_suffix('.partial')
            try:
                transport.archive_download(spec, raw)
                record['phase'] = 'verify_original'
                data = raw.read_bytes()
                check(len(data) == spec['archive_bytes'] and sha256(data).hexdigest() == spec['archive_sha256'],
                      'Different original ZIP bytes')
                metadata = dict(schema=SCHEMA, original=spec, array='archive_bytes')
                record['phase'] = 'pack'
                with temporary.open('wb') as stream:
                    np.savez_compressed(stream, metadata=np.array(json.dumps(metadata, separators=(',', ':'))),
                                        archive_bytes=np.frombuffer(data, dtype=np.uint8))
                record['phase'] = 'verify_container'
                with np.load(temporary, allow_pickle=False) as stored:
                    check(set(stored.files) == {'metadata', 'archive_bytes'} and
                          json.loads(stored['metadata'].item()) == metadata, 'Different container identity')
                    payload = stored['archive_bytes']
                    check(payload.dtype == np.dtype('uint8') and payload.shape == (len(data),) and
                          payload.tobytes() == data, 'Different recovered original ZIP byte stream')
                check(temporary.stat().st_size < 5000000, 'Container exceeds file-size limit')
                temporary.replace(destination)
                record.update(status='preserved', phase='complete',
                    container=dict(file=destination.name, bytes=destination.stat().st_size,
                                   sha256=digest(destination), array='archive_bytes', dtype='uint8',
                                   shape=[len(data)], payload_sha256=spec['archive_sha256']),
                    byte_exact_roundtrip=True)
            except Exception as exc:
                failures += 1
                code = getattr(exc, 'code', None)
                record.update(status='failed', error_type=type(exc).__name__,
                              http_status=code if isinstance(code, int) else None)
                # Do not print signed URLs, headers, credentials, or binary data.
            finally:
                if temporary.exists():
                    temporary.unlink()
                save(output, receipt)
    receipt.update(all_preserved=(failures == 0 and len(receipt['containers']) == 4),
                   preserved_count=sum(r['status'] == 'preserved' for r in receipt['containers']),
                   finished_utc=datetime.now(timezone.utc).isoformat(),
                   actual_rate_wait_seconds=waiter.waited)
    save(output, receipt)
    if failures:
        raise RuntimeError('One or more original ZIPs were not preserved; verified containers and the receipt remain available')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
