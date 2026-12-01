"""Discover the initial geometry in a larger actual physical tensor space."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location('initial_release_parent', Path(__file__).with_name('3f95_root_r447_initial_release_run.py'))
parent = module_from_spec(spec)
spec.loader.exec_module(parent)

class Run(parent.Run):
    def discovery_levels(self):
        return ((24,13,3,26,129,9,6),)

    def fixed_levels(self):
        return ((24,13,3,28,157,12,6),
                (48,17,4,32,181,13,6),(96,21,5,38,223,15,4))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    job = Run(args.source,args.out)
    try:
        job.main()
    finally:
        job.stop.set()
