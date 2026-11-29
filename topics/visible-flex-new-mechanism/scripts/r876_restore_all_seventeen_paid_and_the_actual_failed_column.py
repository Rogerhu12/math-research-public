"""Recover the complete failed R876-135 allocation, including every paid native and its original parents."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r851_native_paid_book import aid, plain, save_json, sha
from r862_receive_all_3884_native_and_three_differentials import safe, pin
from r876_receive_complete_finite_secants_and_all_retained_world_models import verify_saved


def main():
    parser = argparse.ArgumentParser()
    for name in ('provider', 'original-request', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    require(os.environ.get('GITHUB_ACTIONS') == 'true' and os.environ.get('GITHUB_REPOSITORY', '').lower() == REPO.lower(),
            'public original-byte allocation required')
    spec = json.loads(args.provider.read_bytes())
    request_raw = args.original_request.read_bytes()
    request = json.loads(request_raw)
    require(pin(request_raw) == spec['actual135_request'] and len(request['source_sha256']) == 135, 'different original request')
    stage = args.out.with_name(args.out.name + '.receiving')
    require(not args.out.exists() and not stage.exists(), 'occupied original output')
    stage.mkdir(parents=True)
    run, identity = spec['original_run_id'], spec['identity']
    archive = stage.parent / ('r876-' + run + '-original.zip')
    require(not archive.exists(), 'occupied original archive output')
    space(stage, 2 * spec['source']['artifact_bytes'] + 2**30)
    transfer = receive(spec['source'], archive)
    hashes = {}
    with ZipFile(archive) as source:
        infos = source.infolist()
        names = [safe(i) for i in infos]
        require(len(set(names)) == len(names), 'duplicate original name')
        members = set(names)
        roots = [n[:-len('final.json')] for n in names if PurePosixPath(n).name == 'final.json']
        roots = [p for p in roots if all(p + key in members for key in (
            'cost.jsonl', 'continuation.json', 'input-identity.json', 'upload-bootstrap.json',
            'original-parent/complete-r876-physical-parent.json', 'original-parent/r880-complete/receipt.json'))]
        require(len(roots) == 1, 'ambiguous failed 135 root')
        root = roots[0]
        space(stage, sum(i.file_size for i in infos if not i.is_dir()) + 2**30)
        for info in infos:
            if info.is_dir():
                continue
            require(info.filename.startswith(root), 'unexpected sibling in science artifact')
            name = info.filename[len(root):]
            dest = stage / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            digest = hashlib.sha256()
            with source.open(info) as inp, dest.open('xb') as out:
                for block in iter(lambda: inp.read(2**20), b''):
                    out.write(block)
                    digest.update(block)
            require(dest.stat().st_size == info.file_size, 'incomplete original ' + name)
            hashes[name] = dict(bytes=info.file_size, sha256=digest.hexdigest())

    def read(name):
        return json.loads((stage / name).read_bytes())

    parent = 'original-parent/'
    parent_receipt = read(parent + 'complete-r876-physical-parent.json')
    old105 = read(parent + 'r876-parent-all-member-hashes.json')
    old880 = read(parent + 'r880-complete/receipt.json')
    require(all(hashes.get(parent + n) == value for n, value in old105.items()), 'different member of original 105')
    for source, name, tag in ((parent_receipt, 'r876-immutable-original105.zip', 'actual_r862_105'),
                              (old880, 'r880-complete/complete-original880.zip', 'actual_r880_84')):
        descriptor = source['source']
        require(descriptor == request['scope'][tag] and hashes[parent + name] == dict(
            bytes=descriptor['artifact_bytes'], sha256=descriptor['artifact_sha256']), 'different complete physical parent')
    r880files = read(parent + 'r880-complete/all-member-hashes.json')
    require(len(r880files) == old880['all_members'] and old880['counted_events']['saved'] == 578 and
            hashes[parent + 'r880-complete/final.json'] == old880['official_final'] and
            r880files['cost.jsonl'] == old880['cost'], 'different certified material expense')
    final = read('final.json')
    state = read('continuation.json')
    definition = read('input-identity.json')
    current = state['current']
    require(hashes['final.json'] == spec['native_terminal_with_lf'] and
            sha(plain(definition).encode()) == state['identity'] == final['identity'] == identity and
            definition['source'] == request['scope']['scientific_bindings'] and final['actual'] == state and
            final['kind'] == 'scientific_error' and final['error'] == spec['error'] and final['next'] is None and
            final['new_native_units'] == 17 and final['current_allocation_exclusive_science'] == spec['exclusive_science_seconds']
            and final['current_allocation_archive_io'] == spec['archive_io_seconds'] and
            state['stage'] == current['stage'] == current['iteration'] == state['accepted'] == current['accepted'] == 0
            and state['frozen'] is None and state['history'] == current['records'] == [] and
            len(state['q']) == 112 and state['q'] == current['inputq'] and set(current['initial']) == {'0', '1'},
            'different stage, current physical point, original failure or bill')
    require(final['old_paid'] == parent_receipt['original_75']['paid_total'] == 3884 and
            final['original_84'] == parent_receipt['original_84'] and final['original_94_failure'] == parent_receipt['original_failed_94']
            and final['original_100_failure'] == parent_receipt['original_failed_100']
            and final['original_105']['actual_native'] == parent_receipt['original_physical_native'] == 57 and
            final['original_105']['actual_cost'] == parent_receipt['original_physical_cost'] and
            final['original_R880']['original_cost'] == old880['cost'] and final['original_parent_values_read'] == [18, 0] and
            final['old_columns'] == [106, 198, 506] and final['old_normalized_columns_used'] == 0, 'different ancestral costs')
    events, stack, saved, failures = Counter(), [], {}, []
    with (stage / 'cost.jsonl').open('rb') as ledger:
        for line in ledger:
            row = json.loads(line)
            kind, key, event = (row[k] for k in ('kind', 'key', 'event'))
            name = kind + '-' + sha(plain([identity, kind, key]).encode()) + '.npz'
            require(row['run'] == run and row['file'] == name, 'different actual expense identity')
            events[event] += 1
            if event == 'start':
                stack.append(name)
                continue
            require(stack and stack.pop() == name and event in ('saved', 'failed'), 'unbalanced original cost stack')
            if event == 'failed':
                require(row['error'] == spec['error'] and 'units/' + name not in hashes, 'different failed unit')
                failures.append(row)
            else:
                require(name not in saved and hashes['units/' + name]['bytes'] == row['bytes'], 'missing or duplicate original')
                verify_saved(stage / 'units' / name, row, identity, run)
                saved[name] = row
    frontier = list(reversed(failures))
    require(not stack and len(saved) == 17 and set(saved) == {n[6:] for n in hashes if n.startswith('units/')} and
            [r['kind'] for r in frontier] == spec['source_failure_stack'], 'different successful or unfinished operations')
    gate = [r for r in saved.values() if r['kind'] == 'r876_r889_predicate_for_all_design_parameters_before_full_shape_work']
    require(len(gate) == 1 and gate[0]['key'] == state['material_eligibility'], 'missing actual material eligibility object')
    with np.load(stage / 'units' / gate[0]['file'], allow_pickle=False) as z:
        require(json.loads(z['meta'].tobytes())['data']['exact_family_gate'] is True, 'original gate did not pass')
    require(frontier[0]['key'][1] == aid(state['q']) and frontier[1]['key'][1] == aid(state['q']),
            'failed direction was at a different material point')
    hist = stage / 'previous-natural' / run
    require(not hist.exists(), 'occupied immutable history')
    hist.mkdir(parents=True)
    for name in ('final.json', 'continuation.json', 'input-identity.json', 'cost.jsonl', 'upload-bootstrap.json'):
        shutil.copyfile(stage / name, hist / name)
    (hist / 'actual-request135.json').write_bytes(request_raw)
    archive.replace(hist / 'original.zip')
    save_json(hist / 'all-member-hashes.json', hashes)
    report = dict(source=spec['source'], whole=transfer, identity=identity, original_request=pin(request_raw),
                  members=len(hashes), inventory=pin((hist / 'all-member-hashes.json').read_bytes()),
                  control={n:hashes[n] for n in ('final.json','continuation.json','input-identity.json','cost.jsonl')},
                  original_events=dict(events), original_paid=len(saved), original_failed=failures,
                  source_failure_stack=frontier, original_next=final['next'], q=aid(state['q']),
                  original_exclusive_science=spec['exclusive_science_seconds'], original_io=spec['archive_io_seconds'],
                  material_gate=gate[0]['file'], parent105=parent_receipt['source'], parent880=old880['source'],
                  original_parent_receipts={p:hashes[parent+p] for p in ('complete-r876-physical-parent.json','r880-complete/receipt.json')},
                  old_normalized_columns_used=0, new_scientific_evaluations=0, old_log_reads=0)
    save_json(hist / 'complete-135-transfer.json', report)
    stage.rename(args.out)
    print('R876_ORIGINAL_135_ADMINISTRATIVE_RECEIPT', plain(report), flush=True)


if __name__ == '__main__':
    main()
