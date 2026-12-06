"""Continue the two 232 grip histories from the measured chronological fields in their own archives."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_fixed_free_H080_soft_sync_selected_material_from_221_4f20805d as history
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport


ROOT = Path(__file__).resolve().parents[1]
HISTORY = '6ffc8bbf9d217406ee3c35d52e9e873b77e78289b394f9fa5137719099678be8'
TRANSPORT = '593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491'
FIXTURES = {
    'H040-fixed-free': (633, 0, HISTORY),
    'H080-compliant-sync': (632, 2, '182883195bc8b0f253806d7f289dc46174755fb9a50a42f586f31900bd84190f'),
}
check = history.old.check


def digest(data):
    return sha256(data).hexdigest()


def pointer(a, reg):
    destination = a.grid_dir / ('original_' + str(reg['archive_id']) + '.zip')
    if (not destination.is_file() or destination.stat().st_size != reg['archive_bytes']
            or digest(destination.read_bytes()) != reg['archive_sha256']):
        transport.archive_download(reg, destination)
    check(destination.stat().st_size == reg['archive_bytes'] and
          digest(destination.read_bytes()) == reg['archive_sha256'], 'Different original held archive')
    with ZipFile(destination) as z:
        check(len(set(z.namelist())) == len(z.namelist()), 'Duplicate member in the held archive')
        raw = z.read('source_path_progress.json')
        total = sum(m.file_size for m in z.infolist())
    h = json.loads(raw)
    check(h['schema'] == 'q151-held-source-path-progress-v1' and
          h['request_sha256'] == a.registration_sha256 == reg['source_registration_sha256'] and
          h['physical_model'] == reg['physical_model'] and
          sorted(map(int, h['nodes'])) == list(range(len(h['nodes']))),
          'Different original source, physical model, or noncontiguous accepted sequence')
    if 'pointer_sha256' in reg:
        check(digest(raw) == reg['pointer_sha256'] and len(h['nodes']) == reg['accepted_count'],
              'Different previously registered chronological pointer')
    return h, digest(raw), total


def run(a):
    raw = a.resume.read_bytes()
    check(digest(raw) == a.resume_sha256 and digest(Path(history.__file__).read_bytes()) == HISTORY and
          digest(Path(transport.__file__).read_bytes()) == TRANSPORT, 'Different original receiver or archive request')
    reg = json.loads(raw)
    fixture = reg['physical_model']['fixture']
    allowed, springs, initial_producer = FIXTURES[fixture]
    producer_path, producer_sha = reg['producer_entry']
    worker = ROOT / producer_path
    is_current = worker.resolve() == Path(__file__).resolve()
    check(digest(worker.read_bytes()) == producer_sha and
          (is_current or (reg['run_id'] == 47589855947 and reg['source_commit'] ==
           'c9370b385086e7d737774efbeed88ab73cb0da73' and producer_sha == initial_producer)) and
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
    parent, parent_pointer_sha, _ = pointer(a, inherited)
    current, pointer_sha, total = pointer(a, reg)
    earlier, nodes = parent['nodes'], current['nodes']
    check(0 < len(earlier) <= len(nodes) < 145 and
          all(earlier.get(k) == item for k, item in inherited['previous_nodes'].items()) and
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

    # The original signed-only request has no serialized count. Its original ZIP above supplies the actual count.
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
