"""Continue the 0.8 mm fixed-gap/free-pole branch at 75 and 80 degrees from its saved trial."""
from contextvars import ContextVar
from hashlib import sha256
import json
from pathlib import Path
from types import FunctionType
from zipfile import ZipFile

import contact_H060_soft_sync_H080_fixed_free_from_244_measured_grip_fields_4f20805d as parent


HERE = Path(__file__).resolve()
PARENT = '622cf2d0ad3c4d613032ab85d864901e90ce09849e57d02b03170c3c6a3526c4'
require = parent.require


def bind(function, **values):
    return FunctionType(function.__code__, dict(function.__globals__, **values),
                        function.__name__, function.__defaults__, function.__closure__)


def recover_prefix(a, archive, history, pointer_raw, reg, source):
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
    parent.measured_parent(archive, history, pointer_raw, reg, source)
    # The signed request used by the producing job carries the preceding archive
    # and pointer digest. Take its actual node dictionaries, including the two
    # entries added after the original twelve-node registration was written.
    need = source['accepted_count']
    require(12 <= need <= reg['accepted_count'] <= 17 and
            source['physical_model'] == history['physical_model'] == reg['physical_model'],
            'Different preceding fixed-gap history')
    previous_file = a.grid_dir / ('original_' + str(source['archive_id']) + '.zip')
    if not (previous_file.is_file() and previous_file.stat().st_size == source['archive_bytes']
            and sha256(previous_file.read_bytes()).hexdigest() == source['archive_sha256']):
        transport.archive_download(source, previous_file)
    with ZipFile(previous_file) as earlier:
        raw = earlier.read('source_path_progress.json')
    before = json.loads(raw)
    nodes = before['nodes']
    require(sha256(raw).hexdigest() == source['pointer_sha256'] and
            before['physical_model'] == history['physical_model'] and
            sorted(map(int, nodes)) == list(range(need)) and
            all(history['nodes'].get(k) == v for k, v in nodes.items()) and
            all(nodes.get(k) == v for k, v in reg['previous_nodes'].items()),
            'Changed previously accepted material fields')
    last = nodes[str(need - 1)]
    end = before['candidates'][str(need - 1) + '/' + last['selected']]
    require('path_objects/' + end['state'] == source['last_accepted_endpoint'],
            'Changed endpoint of the preceding signed archive')
    reg['previous_nodes'] = nodes
    return source


def archive_reader():
    # Build the adapter while the parent still exposes its signed restored function.
    # The parent temporarily installs our returned restore during physical execution.
    active_arguments = ContextVar('fixed_free_window_arguments')

    def at_pointer(archive, history, pointer_raw, current_reg, source):
        return recover_prefix(active_arguments.get(), archive, history, pointer_raw, current_reg, source)

    original = bind(parent.archive_reader, HERE=HERE, BATCH244=PARENT,
                    measured_parent=at_pointer)()

    def restore(a, reg):
        token = active_arguments.set(a)
        try:
            original(a, reg)
        finally:
            active_arguments.reset(token)
        a.through_index = reg['requested_window']['last_index']

    return restore


def run(a):
    require(parent.soft_sync.shared.digest(parent.__file__) == PARENT,
            'Changed original 0.8 mm physical worker')
    registration = json.loads(a.resume.read_bytes())
    model = registration['physical_model']
    request = registration['requested_window']
    require(model['fixture'] == 'H080-fixed-free' and model['shape_dimension'] == 639
            and model['allowed_shell'] == 633 and model['spring_coordinates'] == 0
            and request == dict(first_index=15, last_index=16, angles_deg=[75, 80])
            and 15 <= registration['accepted_count'] <= 17,
            'Different 0.8 mm chronological window')
    return bind(parent.run, HERE=HERE, BATCH244=PARENT, archive_reader=archive_reader)(a)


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
        parent.soft_sync.shared.save(args.out / ('failure_' + args.stage + '.json'),
                              dict(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc()[-6000:]))
        raise
