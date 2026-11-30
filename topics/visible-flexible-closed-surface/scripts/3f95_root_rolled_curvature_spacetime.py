"""Explicit physical-parent choice for the actual full-spacetime contact solver."""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import sys


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


C = module('3f95_root_complete_spacetime_curvature_contacts')
R, S = C.R, C.S
Choice = module('3f95_strong_waist_spacetime_parent_choice')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--parent-kind', choices=Choice.KINDS, required=True)
    options, remaining = parser.parse_known_args()
    sys.argv = [sys.argv[0], *remaining]
    R.Space = Choice.make_space(options.parent_kind, R)
    if '--observe' in remaining:
        Observer = module('3f95_root_rolled_streamed_observer')
        R.B.Grid = Observer.TimeSliceGrid
    else:
        R.B.Grid = S.DiskGrid
    R.C.solve_direction = C.solve_direction
    R.emit('actual-complete-contact-parent-choice', parent_choice=options.parent_kind,
           driver_source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           contact_source=hashlib.sha256(Path(C.__file__).read_bytes()).hexdigest(),
           parent_selector_source=hashlib.sha256(Path(Choice.__file__).read_bytes()).hexdigest())
    R.main()
