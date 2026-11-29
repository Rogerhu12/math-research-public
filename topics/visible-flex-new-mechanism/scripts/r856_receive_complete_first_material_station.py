"""Read and restore every byte and charge of the failed first R856 material station."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO, plain, receive, require, space


SOURCE = dict(run_id=46248087009, job_id=141299727167,
              head_sha='58d0d94a2ddaf2083267be3c3fb19b4e934540e5',
              naturally_completed_at='2026-11-29T09:59:02Z', expected_conclusion='failure',
              artifact_id=15305900460, artifact_bytes=4160850,
              artifact_sha256='9ca8bb34f279adc57f2b717a65570f626074f1af0ceb30c4713e17b53e46e66c')
IDENTITY = 'f48b072a49f6e4a89eb4157a7fae35fcc72591bf225ee075c0d4ff9608e54f3f'
REQUEST = '1ec904c8a0aac65bba4e4e7332f11489e8bc4082d3ad38d7d388393eba441836'
DOCS = ('input-identity.json', 'continuation.json', 'cost.jsonl', 'terminal.json',
        'original-parent-costs-and-independent-frontiers.json')
KINDS = ('r802_five_actual_position_columns_with_all_six_jets',
         'r802_original_quantity_r796_fixed_source_complete_orthogonal_metric',
         'r805_true_source_compensating_axial_six_jets', 'r811_exact_folded_material_input_row',
         'r856_actual_station_native_half_six_or_control_interval')


def checksum(raw):
    return sha256(raw).hexdigest()


def save(path, data):
    path.write_bytes((plain(data) + '\n').encode())


def check_member(member):
    name = member.filename
    p = PurePosixPath(name)
    require(name and not p.is_absolute() and '..' not in p.parts and '\\' not in name
            and p.as_posix() == name.rstrip('/') and not (member.flag_bits & 1)
            and stat.S_IFMT(member.external_attr >> 16) in (0, stat.S_IFDIR, stat.S_IFREG),
            'invalid path or member type in the completed checkpoint')
    return name


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--original-request', type=Path, required=True)
    p.add_argument('--new-ancestor-administration', type=Path, required=True)
    p.add_argument('--state', type=Path, required=True)
    args = p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS') == 'true' and
            os.environ.get('GITHUB_REPOSITORY', '').lower() == REPO.lower(),
            'use the public completed-artifact transport')
    request = args.original_request.read_bytes()
    require(checksum(request) == REQUEST, 'different published first scientific request')
    sources = json.loads(request)['source_sha256']
    require(len(sources) == 225, 'different original source set')
    out, anc = args.state, args.new_ancestor_administration
    require(not out.exists() and anc.is_dir() and not (anc / 'paid').exists()
            and not (anc / 'cost.jsonl').exists(), 'ambiguous source or destination state')
    out.parent.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(prefix='r856-225-', dir=out.parent) as temp:
        work = Path(temp)
        archive = work / 'complete-original.zip'
        debit = receive(SOURCE, archive)
        stage = work / 'restored'
        stage.mkdir()
        with ZipFile(archive) as z:
            members = z.infolist()
            names = [check_member(m) for m in members]
            require(len(names) == len(set(names)), 'duplicate original member')
            roots = [s.removesuffix('input-identity.json') for s in names
                     if PurePosixPath(s).name == 'input-identity.json' and
                     checksum(plain(json.loads(z.read(s))).encode()) == IDENTITY]
            require(len(roots) == 1, 'different or ambiguous mathematical identity')
            prefix = roots[0]
            space(stage, sum(m.file_size for m in members))
            inventory = {}
            for m, name in zip(members, names, strict=True):
                require(name.startswith(prefix), 'unexpected object outside the scientific archive root')
                rel = name[len(prefix):].rstrip('/')
                if not rel:
                    continue
                path = stage / rel
                if m.is_dir():
                    path.mkdir(parents=True, exist_ok=True)
                    continue
                path.parent.mkdir(parents=True, exist_ok=True)
                raw = z.read(m)
                require(len(raw) == m.file_size, 'short completed archive member')
                with path.open('xb') as f:
                    f.write(raw)
                inventory[rel] = dict(bytes=len(raw), sha256=checksum(raw), crc32=m.CRC,
                                      compressed_bytes=m.compress_size)

        rawdocs = {n: (stage / n).read_bytes() for n in DOCS}
        inp, st, term, parents = (json.loads(rawdocs[x]) for x in (DOCS[0], DOCS[1], DOCS[3], DOCS[4]))
        run = str(SOURCE['run_id']) + '-1'
        require(all(sources.get('topics/visible-flex-new-mechanism/scripts/' + n) == h for n, h in inp['sha256'].items())
                and IDENTITY == st['identity'] == term['input_identity'] and term['run'] == run
                and term['reason'] == 'source_or_scientific_failure' and term['error'] == "KeyError('source')"
                and term['next'] is None and term['phase_index'] == st['index'] == 0
                and term['accepted'] == st['accepted'] == 0 and term['records'] == st['records'] == []
                and term['current'] == st['current'] and term['retained'] == st['retained'] == []
                and term['parents'] == parents, 'different original failure, provider or continuation')
        pos = st['current']
        row = st['donor_order'][st['index']]
        require([pos['phase'], pos['degree'], pos['parent_q'], pos['origin']] == row
                and pos['fields'] == [], 'different frontier in the original R850 donor sequence')

        starts, saved, ended = Counter(), {}, Counter()
        kinds = defaultdict(Counter)
        other = []
        lines = rawdocs['cost.jsonl'].splitlines()
        for line in lines:
            r = json.loads(line)
            k, event = r['kind'], r['event']
            uid = plain([IDENTITY, k, r['key']])
            require(r['run'] == run and event in ('start', 'saved', 'failed', 'deferred'), 'different cost row')
            kinds[k][event] += 1
            if event == 'start':
                starts[uid] += 1
                continue
            ended[uid] += 1
            kinds[k]['scientific_seconds'] += r['scientific_seconds']
            if event != 'saved':
                other.append(r)
                continue
            file = 'paid/' + k + '-' + checksum(uid.encode()) + '.npz'
            require(file not in saved and r['file'] == file[5:] and inventory[file]['bytes'] == r['bytes'],
                    'different or repeated saved source key')
            kinds[k]['archive_seconds'] += r['archive_seconds']
            with np.load(BytesIO((stage / file).read_bytes()), allow_pickle=False) as payload:
                meta = json.loads(payload['meta'].tobytes())
                require(plain(meta['semantic']) == uid, 'different NPZ semantic or wrong source key')
            saved[file] = dict(kind=k, key=r['key'], **inventory[file])
        require(set(saved) == {s for s in inventory if s.startswith('paid/') and s.endswith('.npz')}
                and Counter(z['kind'] for z in saved.values()) == Counter(KINDS)
                and all(ended[k] <= starts[k] for k in ended)
                and all(term['unit_counts'].get('finished_' + k, 0) == n['saved']
                        and term['unit_counts'].get('started_' + k, 0) == n['start'] for k, n in kinds.items()),
                'different saved objects or original accounting')
        prior = stage / 'previous-natural' / run
        prior.mkdir(parents=True, exist_ok=False)
        for name, raw in rawdocs.items():
            (prior / name).write_bytes(raw)
        save(prior / 'complete-member-inventory.json', inventory)
        save(prior / 'original-archive-transport.json', debit)
        receipt = dict(source=SOURCE, identity=IDENTITY, original_request_sha256=REQUEST,
                       native_documents={n: inventory[n] for n in DOCS}, files=len(inventory),
                       all_member_entries=len(members), original_saved_objects=saved, original_cost_rows=len(lines),
                       original_fees_by_kind={k: dict(n) for k, n in kinds.items()},
                       original_unclosed_starts=dict(starts - ended), failed_or_deferred=other,
                       published_error=term['error'], original_transaction_frontier=term['next'],
                       original_control_frontier=pos, source_row='r811_exact_folded_material_input_row',
                       return_path='first unfinished rational station gather on original donor',
                       archive_seconds=term['archive_io'], wall_seconds=term['wall'],
                       new_scientific_evaluations=0, old_log_reads=0)
        save(prior / 'restoration.json', receipt)
        shutil.move(str(anc), str(prior / 'new-ancestor-administration'))
        stage.rename(out)
    print('R856_ORIGINAL_MATERIAL_FAILURE_RECEIVED', plain(receipt), flush=True)


if __name__ == '__main__':
    main()
