"""Restore the first naturally completed R809 allocation, keeping every old paid unit.

Only byte checks and original metadata are used here. The immutable R809 entry
receives its first request unchanged and resumes by replaying its saved decisions.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import time
import zipfile

from completed_artifact_prefetch_20261128 import plain, require, space, verified_metadata
from r760_completed_paid23_prefetch import CheckpointBytes, checked_member


FINGERPRINT = '5df20d3e9c026b993bbda46eb43fcaecbd6b1a3da72f4c9a3881ac7dfaed3fe5'
NEXT = 'r809_s2_mixture_0x0.0p+0_q_e69c601327a83df94892c31add4eeb787fe760d73dd066de8529658e923bc806_work'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def native_pack(obj):
    # The original R785 pack used by R809.Book preserves insertion order.
    return json.dumps(obj, ensure_ascii=True, allow_nan=False, separators=(',', ':')).encode()


def verify_frontier(final, journal, spec):
    units = {}
    arrays = {}
    for line in journal.splitlines():
        record = json.loads(line)
        key = record['key']
        require(record['fingerprint'] == FINGERPRINT and key not in units,
                'Different original fingerprint or duplicate scientific key.')
        units[key] = record
        value = record['data']
        if isinstance(value, dict) and value.get('kind') == 'npz':
            name = 'a_' + sha(key.encode()) + '.npz'
            require(value['name'] == name and name not in arrays, 'Wrong original array receipt.')
            arrays[name] = value
    require(sha(plain(sorted(units)).encode()) == spec['original_keys_sha256'],
            'Different original scientific key set.')
    accepted = [row['data'] for key, row in units.items() if key.endswith('_accepted')]
    counts = (len(units), len(accepted), sum('_complete_column_' in k for k in units),
              sum(k.endswith('_all_singular_directions') for k in units),
              sum(k.endswith('_pair') for k in units))
    require(counts == (27361, 27, 8060, 28, 264)
            and counts == tuple(final[k] for k in ('retained_units', 'accepted', 'complete_columns',
                                                   'complete_svd', 'all_trial_pairs')),
            'Incomplete original scientific inventory.')
    require(final['kind'] == 'paid_partial' and final['error'] is None and final['actual'] is None
            and final['fingerprint'] == FINGERPRINT and NEXT == final['next'] == spec['next']
            and NEXT not in units and accepted[-1] == final['last_accepted'],
            'Different natural endpoint or different unpaid work key.')
    x = accepted[-1]['x']
    require(len(x) == 667 and sha(struct.pack('<667d', *x)) == spec['last_accepted_x_sha256'],
            'The true 667-parameter accepted field differs.')
    seconds = sum(row['seconds'] for row in units.values())
    require(abs(seconds - final['exclusive_science_seconds']) < 1e-7,
            'Original natural cost journal differs from the native endpoint.')
    return arrays, counts


def main():
    require(os.environ.get('GITHUB_ACTIONS') == 'true' and
            os.environ.get('GITHUB_REPOSITORY', '').lower() == 'rogerhu12/math-research-public',
            'The exact checkpoint may be restored only in the public allocation.')
    started = time.monotonic()
    req = json.loads(Path(os.environ['R809_RESUME_REQUEST']).read_bytes())
    old_path = Path(os.environ['R809_REQUEST'])
    old_bytes = old_path.read_bytes()
    require(sha(old_bytes) == req['source_sha256'][str(old_path)], 'Different original request.')
    original = json.loads(old_bytes)
    cfg = json.loads(Path(original['common_parameters']['configuration']).read_bytes())
    ident = native_pack(dict(sources=original['source_sha256'], originals=original['completed_sources'], cfg=cfg))
    require(sha(ident) == FINGERPRINT and len(original['source_sha256']) == 90,
            'Original non-sorted science fingerprint or source count differs.')
    pin_path = Path(req['original_allocation_checkpoint'])
    pin_bytes = pin_path.read_bytes()
    require(sha(pin_bytes) == req['source_sha256'][str(pin_path)], 'Different protected original checkpoint.')
    spec = json.loads(pin_bytes)
    require(spec['native_fingerprint'] == FINGERPRINT and spec['artifact_id'] == 15293181805
            and spec['artifact_sha256'] == '718e67d61559bab819cc7e2f67740e73767f1b06f318c48c1263d9e73666f5e9',
            'Different original R809 allocation.')
    root = Path(os.environ['RUNNER_TEMP']) / 'r809-paid'
    fresh = root / 'transport.json'
    require(root.is_dir() and fresh.is_file() and json.loads(fresh.read_bytes())['completed']
            and set(p.name for p in root.iterdir()) == {'transport.json'},
            'Original R799 and R792 source files must be received before this exact checkpoint.')
    history = root / 'previous-natural' / str(spec['run_id'])
    history.mkdir(parents=True, exist_ok=False)
    fresh.rename(history / 'new-ancestor-transport.json')
    report = dict(run_id=spec['run_id'], complete=False, new_science=0, original_log_reads=0)
    try:
        provider = verified_metadata(spec)
        with CheckpointBytes(spec) as reader, zipfile.ZipFile(reader) as archive:
            infos = archive.infolist()
            ordered_names = [it.filename for it in infos]
            names = set(ordered_names)
            require(len(names) == len(infos) == spec['member_count']
                    and sha(plain(ordered_names).encode()) == spec['original_archive_ordered_names_sha256']
                    and sum(it.file_size for it in infos) == spec['uncompressed_bytes']
                    and reader.etag == spec['strong_etag'], 'Original native archive inventory or ETag differs.')
            for it in infos:
                require(len(checked_member(it).parts) == 1 and not it.is_dir(), 'Unexpected original member path.')
            capacity = space(root, spec['uncompressed_bytes'] + 6 * 2**30)
            docs = spec['documents']
            raw = {name: archive.read(name) for name in docs}
            require(all((len(buf), sha(buf)) == (docs[name]['bytes'], docs[name]['sha256'])
                        for name, buf in raw.items()), 'Different original native metadata.')
            final = json.loads(raw['final.json'])
            arrays, counts = verify_frontier(final, raw['units.jsonl'], spec)
            require(names == set(arrays) | set(docs),
                    'Native archive does not exactly cover each original data receipt and the four native documents.')
            for it in sorted(infos, key=lambda item: item.header_offset):
                reader.hash_until(it.header_offset)
                target = root / it.filename
                ref = arrays[it.filename] if it.filename in arrays else docs[it.filename]
                digest = hashlib.sha256()
                with archive.open(it) as source, target.open('xb') as out:
                    for chunk in iter(lambda: source.read(1024 * 1024), b''):
                        digest.update(chunk)
                        out.write(chunk)
                require(target.stat().st_size == it.file_size == ref['bytes'] and digest.hexdigest() == ref['sha256'],
                        'Different original member bytes at ' + it.filename)
            reader.hash_until(reader.length)
            require(reader.hashed == reader.length and reader.ordered.hexdigest() == spec['artifact_sha256'],
                    'Whole original ZIP digest differs.')
            for name in docs:
                # The native entry appends units and replaces final. Preserve the original snapshots by value.
                shutil.copyfile(root / name, history / name)
            report.update(complete=True, provider=provider, strong_etag=reader.etag,
                          full_zip_sha256=reader.ordered.hexdigest(), zip_bytes_hashed=reader.hashed,
                          received_bytes=reader.bytes_received, ranges=reader.ranges, native_units=counts[0],
                          typed_arrays=len(arrays), accepted=counts[1], complete_columns=counts[2],
                          complete_svd=counts[3], all_trial_pairs=counts[4], pending=NEXT,
                          last_accepted_x_sha256=spec['last_accepted_x_sha256'], original_seconds=final['exclusive_science_seconds'],
                          original_allocation_wall=final['allocation_wall'], free_space=capacity)
    finally:
        report['new_administrative_seconds'] = time.monotonic() - started
        (history / 'full-native-byte-restoration.json').write_text(plain(report) + '\n')
        print('R809_EXACT_RESTORE', plain(report), flush=True)


if __name__ == '__main__':
    main()
