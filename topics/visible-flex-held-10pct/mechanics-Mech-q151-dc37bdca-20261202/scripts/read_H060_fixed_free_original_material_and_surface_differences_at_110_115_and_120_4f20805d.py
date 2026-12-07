"""Read three completed material and face comparisons from the registered 4131-coordinate archive."""
import argparse
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d as producer
import read_H080_soft_sync_actual_246_outgoing_and_returning_held_states_4f20805d as compact


def receive(args):
    req = compact.signed([str(args.plan), args.plan_sha256])
    worker = Path(producer.__file__)
    if sha256(worker.read_bytes()).hexdigest() != req['successor_implementations'][worker.name]:
        raise ValueError('Changed material comparison reader in the registered 125-degree entry')
    proof = compact.signed(req['measured_120'])
    args.out.mkdir(parents=True, exist_ok=True)
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.grid_dir) as tmp:
        path = Path(tmp) / 'actual.zip'
        compact.held.archive.archive_download(req['source_archive'], path)
        with ZipFile(path) as archive:
            names = archive.namelist()
            if len(set(names)) != len(names):
                raise ValueError('Duplicate member in the measured 314 archive')
            pointer = proof['raw_pointer']['member']
            if pointer != 'source_path_progress.json':
                raise ValueError('Changed measured path pointer')
            producer.pointer_120(archive.read(pointer), req, proof)
            producer.publish_observations(args, archive, req, proof)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    receive(parser.parse_args())
