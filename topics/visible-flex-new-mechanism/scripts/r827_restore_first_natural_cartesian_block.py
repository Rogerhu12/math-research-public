"""Restore every original R827 object and its exact pending inherited Cartesian block. Pure byte transport."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import time
import zipfile

import completed_artifact_prefetch_20261128 as transport
from r760_completed_paid23_prefetch import CheckpointBytes, checked_member


RUN = 46223294760
ID = '8b08b2c1789b944f2b970f2b947e23d9e9276f473a6f650cef004c2aa506b24e'
Q = dict(dtype='<f8', shape=[3269], sha256='94c0efb57ed6d1221d7381535c108996a4c6684f5dc8ee6afea07090bc4aee7e')
KIND = 'r805_exact_original_Cartesian_block_with_partial_full_label_inheritance'
KEY = [1.,5,1,'validation',2,
       dict(dtype='<f8',shape=[1623],sha256='1036570a4d90c7418b4d9171eb32e8c830b62bedda0d700727996ab7fb7675e8'),
       dict(dtype='<f8',shape=[6],sha256='5249fb03c795b6d8c9fb0a02372770b0d5559ae7b9b0d4bece96f59f4e6e9794'),
       dict(dtype='<f8',shape=[55],sha256='39354ca95efc154cd3f494ba3828779997dbd71138d8cf02cb192835cb5444b1')]
ARTIFACT = '95adabe37ea94d49f901c96240a2c02f264f011d2b4a55985ea60fa76522ad44'
ROOTS = ('input-identity.json', 'terminal.json', 'continuation.json', 'cost.jsonl', 'original-parent-costs-and-independent-frontiers.json')
require = transport.require
plain = transport.plain
digest = transport.digest


def semantic_name(kind, key):
    return kind + '-' + digest(plain([ID, kind, key]).encode()) + '.npz'


def check_state(directory, files, spec, donors):
    def obj(name):
        return json.loads((directory / (name + '.json')).read_bytes())
    inp, end, st = (obj(name) for name in ('input-identity', 'terminal', 'continuation'))
    require(digest(plain(inp).encode()) == ID == end['input_identity'], 'different original R827 science')
    settings = inp['settings']
    for label, parent in donors.items():
        old = (parent / 'completed-provider-receipt.json').read_bytes()
        require(digest(old) == settings['receipts'][label], 'different native donor receipt ' + label)
    require(settings['level'] == 1 and settings['iterations'] == 8, 'different level or original iterations')
    require(end['run'] == str(RUN) + '-1' and end['accepted'] == st['accepted'] == 0 and
            end['reason'] == 'exact_next_unpaid_at_clock' and end['error'] is None and
            end['next'] == dict(kind=KIND, key=KEY, run=end['run']),
            'different natural unpaid material operation')
    require(st['identity'] == ID and settings['model'] == 'R827 source-speed normalized literal annulus' and
            st['current'] == end['current'] and st['current']['q'] == Q and
            st['index'] == end['phase_index'] == 0 and st['degree'] == 5 and
            st['iteration'] == end['current']['iteration'] == 0 and st['donor_order'][0] == 1.,
            'different native continuation')
    q = st['q']
    require(len(q) == 3269 and digest(struct.pack('<3269d', *q)) == Q['sha256'],
            'different complete native accepted-or-initial material field')
    require(digest(plain(end).encode()) == 'a1edbafd7dea44dad7ee015ba532149227c270d8f22c580ea7002a64a3f438d5',
            'different full original terminal content')
    events, saved, kinds = Counter(), set(), Counter()
    with (directory / 'cost.jsonl').open('rb') as stream:
        for line in stream:
            row = json.loads(line)
            events[row['event']] += 1
            if row['event'] != 'saved':
                continue
            kind, key = row['kind'], row['key']
            name = semantic_name(kind, key)
            n = 'paid/' + name
            require(row['file'] == name and n not in saved and n in files and
                    files[n][0] == row['bytes'], 'different native object or duplicated payment')
            saved.add(n)
            kinds[kind] += 1
    require(saved == {n for n in files if n.startswith('paid/')} and
            'paid/' + semantic_name(KIND, KEY) not in saved, 'wrong original paid object set or pending unit')
    require(dict(events) == spec['original_events'] and events['saved'] == 17044 and
            kinds == Counter({k.removeprefix('finished_'):v for k,v in end['unit_counts'].items() if k.startswith('finished_')}) and
            kinds[KIND] == 735 and kinds['r827_true_all_column_Householder_leaf'] == 735 and
            kinds['r802_five_actual_position_columns_with_all_six_jets'] == 288,
            'different exclusive native counts or historical costs')
    return dict(events=dict(events), saved_by_kind=dict(kinds), accepted=0, q=Q, exact_next=end['next'])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for key in ('provider','state','meridian','cartesian','angular','donor-transport','bootstrap'):
        ap.add_argument('--' + key, required=True, type=Path)
    a = ap.parse_args()
    require(os.environ.get('GITHUB_ACTIONS') == 'true' and os.environ.get('GITHUB_REPOSITORY','').lower() == transport.REPO.lower(),
            'public allocation only')
    start = time.monotonic()
    spec = json.loads(a.provider.read_bytes())
    require(spec['run_id'] == RUN and spec['job_id'] == 141222590715 and spec['artifact_id'] == 15296309834 and
            spec['artifact_bytes'] == 18828735251 and spec['artifact_sha256'] == ARTIFACT and
            spec['input_identity'] == ID and spec['current_q'] == Q and
            isinstance(spec['strong_etag'],str) and spec['strong_etag'].startswith('"'),
            'different original source or official strong ETag')
    require(not a.state.exists() and a.donor_transport.is_dir() and a.bootstrap.is_file(),
            'ambiguous original checkout or missing separately staged ancestor transport')
    stage = a.state.with_name(a.state.name + '.restoring')
    require(not stage.exists(), 'ambiguous incomplete transport')
    stage.mkdir(parents=True)
    provider = transport.verified_metadata(spec)
    with CheckpointBytes(spec) as reader, zipfile.ZipFile(reader) as archive:
        entries = archive.infolist()
        names = [e.filename for e in entries]
        total = sum(e.file_size for e in entries)
        require(len(set(names)) == len(entries) == spec['archive_members'] and total == spec['uncompressed_bytes']
                and digest(plain(names).encode()) == spec['ordered_names_sha256'] and reader.etag == spec['strong_etag'],
                'different original directory, extent or strong ETag')
        for entry in entries:
            checked_member(entry)
        idx = [dict(name=e.filename, bytes=e.file_size, compressed=e.compress_size, CRC32=e.CRC,
                    local_header=e.header_offset, method=e.compress_type) for e in entries]
        idxbytes = plain(idx).encode()
        require(dict(bytes=len(idxbytes),sha256=digest(idxbytes)) == spec['full_member_index'],
                'different original member name, CRC, compression or header offset')
        cap = transport.space(stage, total + 6 * 2**30)
        files = {}
        for entry in sorted(entries, key=lambda e:e.header_offset):
            reader.hash_until(entry.header_offset)
            target = stage / entry.filename
            if entry.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            size = 0
            sha = hashlib.sha256()
            with archive.open(entry) as src, target.open('xb') as dst:
                for block in iter(lambda:src.read(2**20),b''):
                    sha.update(block)
                    size += len(block)
                    dst.write(block)
            require(size == entry.file_size, 'truncated original ' + entry.filename)
            files[entry.filename] = [size, sha.hexdigest()]
        reader.hash_until(reader.length)
        require(reader.hashed == reader.length and reader.ordered.hexdigest() == ARTIFACT, 'full natural ZIP hash differs')
        receive = dict(provider=provider, strong_etag=reader.etag, original_zip_bytes=reader.hashed,
                       zip_sha256=reader.ordered.hexdigest(), ranges=reader.ranges, bytes_received=reader.bytes_received,
                       restored_bytes=total, free_space=cap, duplicate_disk_zip_bytes=0)
    docs = spec['native_documents']
    require(set(ROOTS) <= set(docs) and all(files[n] == [v['bytes'],v['sha256']] for n,v in docs.items()),
            'different original native document or cumulative journal')
    counts = check_state(stage, files, spec, dict(meridian=a.meridian,cartesian=a.cartesian,angular=a.angular))
    snapshot = stage / 'previous-natural' / str(RUN)
    snapshot.mkdir(parents=True, exist_ok=False)
    for n in ROOTS:
        shutil.copyfile(stage/n,snapshot/n)
    ns = snapshot / 'new-ancestor-administration'
    shutil.copytree(a.donor_transport, ns)
    shutil.copyfile(a.bootstrap,ns/'new-upload-bootstrap.json')
    (snapshot/'full-original-member-inventory.json').write_bytes(idxbytes)
    (snapshot/'all-original-member-hashes.json').write_text(plain(files)+'\n')
    report = dict(source=spec, receipt=receive, original=counts, administrative_seconds=time.monotonic()-start,
                  old_science_evaluations=0, new_science_evaluations=0, old_logs_read=0)
    (snapshot/'restored-checkpoint-receipt.json').write_text(plain(report)+'\n')
    stage.rename(a.state)
    transport.emit(report)


if __name__ == '__main__':
    main()
