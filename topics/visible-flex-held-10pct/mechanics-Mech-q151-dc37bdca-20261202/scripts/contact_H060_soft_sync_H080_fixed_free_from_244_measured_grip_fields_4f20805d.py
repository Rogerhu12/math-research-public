"""Resume the two measured grip histories from their batch 244 fields and pending trials."""
from hashlib import sha256
import inspect
import json
from pathlib import Path
from unittest.mock import patch

import contact_H060_soft_sync_H080_fixed_free_archive_early_G5_4f20805d as soft_sync
import contact_H080_fixed_free_from_measured_G5_candidate_second_search_block_4f20805d as fixed_free


HERE = Path(__file__).resolve()
BATCH244 = '841639793200889098e5d607aa151df17f71ccfce973c18e911c7498f615f9ac'
WORKERS = {
    'H060-compliant-sync': (soft_sync, '975f8088eadb1aa0e25821f5fe2a61f307624967a91f4d57934b24c28831d16e'),
    'H080-fixed-free': (fixed_free, '146e661c6bad2962d5815cab049b1c82c1b35b89bd90b237376aaecf3da542be'),
}
require = soft_sync.check


def measured_parent(archive, history, pointer_raw, reg, source):
    nodes = history['nodes']
    count = reg['accepted_count']
    require(sha256(pointer_raw).hexdigest() == reg['pointer_sha256'] and
            sorted(map(int, nodes)) == list(range(count)), 'Changed measured chronological history')
    last = nodes[str(count - 1)]
    endpoint = history['candidates'][str(count - 1) + '/' + last['selected']]
    pending = {k: v for k, v in history['candidates'].items() if v['index'] == count}
    require('path_objects/' + endpoint['state'] == reg['last_accepted_endpoint'] and
            set(pending) == set(reg['unfinished_candidates']) and
            all(all(pending[k].get(field) == value for field, value in expected.items())
                for k, expected in reg['unfinished_candidates'].items()),
            'Changed last accepted field or current same-control candidate')
    if reg['producer_entry'][1] != BATCH244:
        return source
    member = reg['measured_incoming']
    require(member['member'] == 'resolved_229_original_archive.json', 'Different predecessor registration')
    raw = archive.read(member['member'])
    require(len(raw) == member['bytes'] and sha256(raw).hexdigest() == member['sha256'],
            'Different measured input registration in the original archive')
    parent = json.loads(raw)
    n = parent['accepted_count']
    old = source['previous_nodes']
    require(parent['original_archive_request_sha256'] == reg['producer_request'][1] and
            parent['archive_id'] == source['archive_id'] and parent['archive_sha256'] == source['archive_sha256'] and
            parent['physical_model'] == source['physical_model'] == history['physical_model'] and
            parent['previous_nodes'] == reg['previous_nodes'] == old and
            sorted(map(int, old)) == list(range(len(old))) and all(nodes[k] == v for k, v in old.items()) and
            len(old) <= n == reg['received_input_controls'] <= count,
            'Different previously accepted prefix in the two original archives')
    # The signed incoming registration fixes its count. Its full prefix is present in
    # this exact chronological pointer and every state and predecessor is read below.
    reg['previous_nodes'] = {str(i): nodes[str(i)] for i in range(n)}
    return dict(source, accepted_count=n)


def with_measured_input(text):
    anchor = '        h=json.loads(pointer_raw)\n'
    require(text.count(anchor) == 1, 'Different original archive pointer reader')
    return text.replace(anchor, anchor + '        source=measured_parent(z,h,pointer_raw,reg,source)\n')


def archive_reader():
    original = soft_sync.restored
    source = inspect.getsource(original)
    changes = (
        ('(EXPECTED[Path(previous.__file__).name],shared.digest(HERE))', '(BATCH244,shared.digest(HERE))'),
        ('body=inspect.getsource(parent)', 'body=with_measured_input(inspect.getsource(parent))'),
        ('env=dict(parent.__globals__,expected_spring=', 'env=dict(parent.__globals__,measured_parent=measured_parent,expected_spring='),
    )
    for before, after in changes:
        require(source.count(before) == 1, 'Different original grip archive adapter')
        source = source.replace(before, after)
    environment = dict(original.__globals__, HERE=HERE, BATCH244=BATCH244,
                       with_measured_input=with_measured_input, measured_parent=measured_parent)
    exec(compile(source, str(HERE) + '::original_archive', 'exec'), environment)
    return environment['restored']


def run(a):
    raw = a.resume.read_bytes()
    require(sha256(raw).hexdigest() == a.resume_sha256, 'Different signed grip registration')
    reg = json.loads(raw)
    worker, expected = WORKERS[reg['physical_model']['fixture']]
    require(soft_sync.shared.digest(worker.__file__) == expected and
            reg['producer_entry'][1] in (BATCH244, soft_sync.shared.digest(HERE)),
            'Different original grip continuation')
    reader = archive_reader()
    # The selector launches this same entry for both the profile probe and execution.
    with patch.object(soft_sync, 'restored', reader), patch.object(soft_sync, 'HERE', HERE), patch.object(fixed_free, 'HERE', HERE):
        return worker.run(a)


if __name__ == '__main__':
    import argparse
    import traceback
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('registration','cache','grid-dir','out','resume'):
        parser.add_argument('--' + name, type=Path, required=True)
    for name in ('registration','resume'):
        parser.add_argument('--' + name + '-sha256', required=True)
    parser.add_argument('--through-index', type=int, default=144, choices=range(145))
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--kernel-cache-mib', type=float, default=-1.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--stage', choices=('select','probe','execute'), default='select')
    parser.add_argument('--profile', default='selection')
    args = parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        soft_sync.shared.save(args.out / ('failure_' + args.stage + '.json'),
                              dict(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc()[-6000:]))
        raise
