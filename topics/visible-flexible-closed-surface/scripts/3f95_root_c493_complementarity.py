"""Run a continuous elliptic-compatibility discovery on the literal c493 family.

The inherited command line and physical guards are retained.  The option
--positive-branch-mean selects this module's two-sign product objective.
"""
import importlib.util
from pathlib import Path
import sys


def load(name):
    path = Path(__file__).with_name(name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    from argparse import ArgumentParser
    parser = ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument('--continuous-grid-bridge-start', type=Path)
    options, remainder = parser.parse_known_args()
    sys.argv = [sys.argv[0], *remainder]
    entry = load('3f95_r262_corotating_registered')
    product = load('3f95_root_branch_complementarity')
    near = load('3f95_root_continuous_branch_discovery')
    near.PRODUCT = product
    mean = load('3f95_r262_positive_branch_mean')
    mean.overall, mean.constraints, mean.fd = product.overall, product.constraints, product.fd

    def probe(C, helper):
        from argparse import ArgumentParser
        parser = ArgumentParser(add_help=False, allow_abbrev=False)
        for name in ('parent', 'shoulder', 'warm', 'out'):
            parser.add_argument('--' + name, type=Path, required=True)
        for name in ('spans', 'modes', 'time-degree', 'radial', 'angles', 'phases'):
            parser.add_argument('--' + name, type=int, required=True)
        args, _ = parser.parse_known_args()
        space = C.R.Space(args.shoulder, args.parent, args.spans, args.modes, args.time_degree)
        space.diameter_search, space.curvature_search = 3.694, 2.704
        c = C.R.load_field(args.warm, space, observe=True)
        grids = [C.R.B.Grid(space, args.radial + j, args.angles + k,
                           args.phases + l, offset, 'probe-' + str(i))
                 for i, (j, k, l, offset) in enumerate(
                     ((0, 0, 0, .5), (5, 13, 2, .231), (11, 25, 4, .137)))]
        rows = [g.cone_debts(c) for g in grids]
        old = helper.objective(rows)
        data = product.overall(C, grids, c, old)
        C.R.emit('actual-continuous-elliptic-complementarity-differential',
                 field=C.R.sha(c), grid_sha=mean.grid_signature(grids),
                 original_branch_max=old[0], **product.fd(C, grids, c, data))

    mean.probe = probe
    if options.continuous_grid_bridge_start is not None:
        bridge = load('3f95_r262_material_grid_bridge')
        original_install = near.install

        def install(C, restore, pricing, physical, ceiling, *args, **kwargs):
            result = original_install(C, restore, pricing, physical, ceiling, *args, **kwargs)
            if len(args) < 3 or args[2] is None:
                raise ValueError('the four-grid bridge requires the actual retained accepted step')
            retained = args[2]
            restore.main = lambda installed: bridge.run(
                installed, mean, near, physical, ceiling, retained,
                options.continuous_grid_bridge_start)
            return result

        near.install = install
    original = entry.load

    def patched(name):
        if name == '3f95_r262_near_metric_discovery':
            return near
        if name == '3f95_r262_positive_branch_mean':
            return mean
        return original(name)

    entry.load = patched
    entry.main()


if __name__ == '__main__':
    main()
