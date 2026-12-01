"""Regenerate the literal R453 field and enclose its normalized family for all phases."""
from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


def replay_class():
    path = Path(__file__).with_name('3f95_r262_6c751_frozen_gram_run.py')
    spec = spec_from_file_location('r453_replay', path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Run


class Run(replay_class()):
    def after_replay(self, fields, exterior, reference, factory, discovery, run):
        run('whole-time-area-normalized-physical-family', '3f95_r262_r453_common_area_positions.py',
            '--factory', factory, '--exterior', exterior, '--reference', reference,
            '--discovery', discovery, '--radial', 512, '--angles', 2048, '--arc', 16000)


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    job = Run(args.source, args.out)
    try:
        job.main()
    finally:
        job.stop.set()
