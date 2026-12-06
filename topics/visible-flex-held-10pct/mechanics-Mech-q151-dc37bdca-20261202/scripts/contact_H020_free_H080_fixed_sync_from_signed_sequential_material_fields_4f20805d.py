"""Continue thin free-yaw or fixed synchronous grips from the last actual held fields."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from unittest.mock import patch

import contact_H020_free_H080_fixed_sync_saved_material_first_return_4f20805d as history
import contact_H040_fixed_free_H080_soft_sync_from_both_actual_232_sources_4f20805d as paired
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport


ROOT = Path(__file__).resolve().parents[1]
HISTORY = 'eccccc3b9bf08cddf8c328f3b68ea98a4de5fad5c36d1b808a126fdb3cb4b20e'
POINTER_READER = '29d2c663aac84880089b598d26b88f4c1d2bd697cdda09578d37347fef13b18a'
TRANSPORT = '593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491'
FIXTURES = {
    (.2, 'fixed', 'free'): (633, 0, HISTORY, 47591750880, '92e6a5a6dbdebaf05e113211e99bacd4cbbcf8ff'),
    (.2, 'compliant', 'free'): (633, 2, 'a8a043bcabe7beb20ba5a2f53119769e9086cbbe35b9ff12efd5af83822ffce9',
        47591750880, '92e6a5a6dbdebaf05e113211e99bacd4cbbcf8ff'),
    (.8, 'fixed', 'sync'): (632, 0, 'a8a043bcabe7beb20ba5a2f53119769e9086cbbe35b9ff12efd5af83822ffce9',
        47594197931, 'f92aa5cd85ea4058dee74a857f81dab0d9406493'),
}
check = history.old.check


def digest(data):
    return sha256(data).hexdigest()


def run(a):
    raw = a.resume.read_bytes()
    check(digest(raw) == a.resume_sha256 and digest(Path(history.__file__).read_bytes()) == HISTORY and
          digest(Path(paired.__file__).read_bytes()) == POINTER_READER and
          digest(Path(transport.__file__).read_bytes()) == TRANSPORT, 'Different original receiver or archive request')
    reg = json.loads(raw)
    fixture = tuple(reg['physical_model']['fixture'])
    allowed, springs, initial_producer, run_id, commit = FIXTURES[fixture]
    producer_path, producer_sha = reg['producer_entry']
    worker = ROOT / producer_path
    is_current = worker.resolve() == Path(__file__).resolve()
    check(digest(worker.read_bytes()) == producer_sha and
          (is_current or (reg['run_id'] == run_id and reg['source_commit'] == commit and producer_sha == initial_producer)) and
          (reg['allowed_shell'], reg['spring_coordinates'], reg['physical_model']['source_rule']) ==
          (allowed, springs, 'g5t512') and reg['archive_bytes'] == reg['zip_bytes'],
          'Different held numerical producer, material space, or archive size')
    request, signature = reg['producer_request']
    inherited_bytes = (ROOT / request).read_bytes()
    check(digest(inherited_bytes) == signature, 'Different producer request')
    inherited = json.loads(inherited_bytes)
    check(inherited['physical_model'] == reg['physical_model'] and
          inherited['source_registration_sha256'] == reg['source_registration_sha256'],
          'Different physical chart or original control history')
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    parent, parent_pointer_sha, _ = paired.pointer(a, inherited)
    current, pointer_sha, total = paired.pointer(a, reg)
    earlier, nodes = parent['nodes'], current['nodes']
    check(0 < len(earlier) <= len(nodes) < 145 and
          all(earlier.get(k) == item for k, item in inherited.get('previous_nodes', {}).items()) and
          all(nodes.get(k) == item for k, item in earlier.items()),
          'A signed previously accepted chronological state changed')
    reg.update(accepted_count=len(nodes), pointer_sha256=pointer_sha, previous_nodes=earlier,
               physical_model=current['physical_model'], producer_output_bytes=total,
               original_archive_request_sha256=a.resume_sha256,
               previous_actual_pointer_sha256=parent_pointer_sha)
    a.out.mkdir(parents=True, exist_ok=True)
    path = a.out / 'resolved_original_held_registration.json'
    path.write_text(json.dumps(reg, indent=2, allow_nan=False) + '\n')
    a.resume, a.resume_sha256 = path, digest(path.read_bytes())

    # Resolve a signed-only count from the actual previous archive before replaying every state and force.
    bind = history.old.changed
    statement = "    source = json.loads((BASE/reg['producer_request'][0]).read_bytes())"
    def replace(function, edits, **scope):
        if function is history.old.previous.restore_archive:
            edits = [*edits, (statement, statement +
                "\n    if 'accepted_count' not in source:\n        source['accepted_count'] = parent_count")]
            scope['parent_count'] = len(earlier)
        return bind(function, edits, **scope)
    argv = list(sys.argv)
    argv[argv.index('--resume')+1] = str(path)
    argv[argv.index('--resume-sha256')+1] = a.resume_sha256
    with patch.object(history, 'HERE', worker), patch.object(history.old, 'changed', replace), patch.object(sys, 'argv', argv):
        return history.run(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('registration','resume','cache','grid-dir','out'):
        parser.add_argument('--'+field, type=Path, required=True)
    for field in ('registration','resume'):
        parser.add_argument('--'+field+'-sha256', required=True)
    parser.add_argument('--through-index', type=int, choices=range(145), default=144)
    parser.add_argument('--kernel-cache-mib', type=float, default=-1.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--minutes', type=float, default=270.)
    raise SystemExit(run(parser.parse_args()))
