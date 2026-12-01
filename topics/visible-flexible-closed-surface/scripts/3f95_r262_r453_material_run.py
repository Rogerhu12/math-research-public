"""Regenerate R453 and optimize material registration at its frozen initial metric."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


def original_driver():
    path = Path(__file__).with_name('3f95_r262_6c751_frozen_gram_run.py')
    spec = spec_from_file_location('r453_replay', path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Run


class Run(original_driver()):
    def after_replay(self, fields, exterior, reference, factory, discovery, run):
        run('R453-registration-invariant-area', '3f95_r262_r453_material_area.py',
            '--factory', factory, '--exterior', exterior, '--reference', reference,
            '--discovery', discovery)
        run('R453-material-coordinate-optimization', '3f95_r262_r453_material_registration.py',
            '--factory', factory, '--exterior', exterior, '--reference', reference,
            '--discovery', discovery, '--out', fields / 'material-controls',
            '--spans', 8, '--modes', 7, '--degree', 3, '--steps', 4,
            '--rad', 15, '--angles', 63, '--phases', 7)
        run('R453-area-and-fixed-seam-enclosure', '3f95_r262_r453_registered_area_cover.py',
            '--factory', factory, '--exterior', exterior, '--reference', reference,
            '--discovery', discovery, '--phase', '1', '--radial', 512, '--angles', 2048,
            '--arc', 16000)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    job = Run(args.source, args.out)
    try:
        job.main()
    finally:
        job.stop.set()
