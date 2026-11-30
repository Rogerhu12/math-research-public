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


Choice = module('3f95_strong_waist_spacetime_parent_choice')


def parse_parent_kind(arguments):
    # The downstream solver owns --parent; abbreviations must never consume it.
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument('--parent-kind', choices=Choice.KINDS, required=True)
    parser.add_argument('--linear-solver', choices=('streamed', 'exact-blocks'), default='streamed')
    parser.add_argument('--time-sliced', action='store_true')
    return parser.parse_known_args(arguments)


def parser_fixture():
    import json
    cases = 0
    downstream = ['--shoulder', '/actual/shoulder.npz', '--parent',
                  '/actual/rolled128.npz', '--out', '/actual/corrected',
                  '--spans', '48', '--modes', '13', '--time-degree', '5']
    for kind in Choice.KINDS:
        for at in (0, 2, len(downstream)):
            for solver in ('streamed', 'exact-blocks'):
                for sliced in (False,True):
                    arguments = downstream[:at] + ['--parent-kind', kind, '--linear-solver', solver] + (['--time-sliced'] if sliced else []) + downstream[at:]
                    options, remaining = parse_parent_kind(arguments)
                    assert options.parent_kind == kind and options.linear_solver == solver
                    assert options.time_sliced == sliced
                    assert remaining == downstream, (arguments, remaining)
                    cases += 1
    print(json.dumps(dict(stage='actual-parent-option-parser-fixture',
                          cases=cases, retained_downstream_arguments=downstream)),
          flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--parser-fixture']:
        parser_fixture()
        raise SystemExit(0)
    options, remaining = parse_parent_kind(sys.argv[1:])
    sys.argv = [sys.argv[0], *remaining]
    C = module('3f95_root_complete_spacetime_curvature_contacts')
    R, S = C.R, C.S
    block_source = None
    if options.linear_solver == 'exact-blocks':
        Blocks = module('3f95_root_complete_spacetime_block_preconditioner')
        C.S.solve_direction = Blocks.solve_direction
        block_source = hashlib.sha256(Path(Blocks.__file__).read_bytes()).hexdigest()
    R.Space = Choice.make_space(options.parent_kind, R)
    sliced_source = None
    if options.time_sliced:
        Sliced = module('3f95_root_complete_spacetime_time_sliced_grid')
        R.B.Grid = Sliced.Grid
        C.S.mapped = Sliced.existing_cache_or_map
        if options.linear_solver == 'exact-blocks':
            Blocks.S.mapped = Sliced.existing_cache_or_map
        original_scores = C.scores
        C.scores = lambda g,c: g.contact_scores(c,original_scores)
        sliced_source = hashlib.sha256(Path(Sliced.__file__).read_bytes()).hexdigest()
    elif '--observe' in remaining:
        Observer = module('3f95_root_rolled_streamed_observer')
        R.B.Grid = Observer.TimeSliceGrid
    else:
        R.B.Grid = S.DiskGrid
    R.C.solve_direction = C.solve_direction
    R.emit('actual-complete-contact-parent-choice', parent_choice=options.parent_kind,
           linear_solver=options.linear_solver, block_source=block_source,
           time_sliced=options.time_sliced,time_sliced_source=sliced_source,
           driver_source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           contact_source=hashlib.sha256(Path(C.__file__).read_bytes()).hexdigest(),
           parent_selector_source=hashlib.sha256(Path(Choice.__file__).read_bytes()).hexdigest())
    R.main()
