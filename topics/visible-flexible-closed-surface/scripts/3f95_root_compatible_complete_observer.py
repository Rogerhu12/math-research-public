"""Independent complete physical observations with literal per-time parent jets."""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import resource
import numpy as np


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    for name in ('reference', 'parent', 'overlay', 'out'):
        parser.add_argument('--'+name, required=True, type=Path)
    parser.add_argument('--fields', required=True, nargs='+', type=Path)
    parser.add_argument('--radial', type=int, default=48)
    parser.add_argument('--angles', type=int, default=184)
    parser.add_argument('--phases', type=int, default=18)
    parser.add_argument('--offset', type=float, default=.317)
    args = parser.parse_args()
    D = module('3f95_root_compatible_rich_spacetime')
    C = D.module('3f95_root_complete_spacetime_curvature_contacts')
    R = C.R
    physical, _ = D.install(R, args.reference, args.parent, args.overlay)
    with np.load(args.fields[0], allow_pickle=False) as field:
        shape = tuple(int(field[name]) for name in ('spans', 'modes', 'time_degree'))
    space = R.Space(args.reference, args.parent, *shape)
    for name, value in (('material_floor', .1851), ('material_headroom', .00003),
                        ('diameter_search', 3.70), ('curvature_search', 2.701),
                        ('offset_search', 1.8)):
        setattr(space, name, value)
    sliced = module('3f95_root_complete_spacetime_time_sliced_grid')
    grid = sliced.Grid(space, args.radial, args.angles, args.phases, args.offset,
                       'independent-literal-complete-compatible')
    for filename in args.fields:
        coefficients = R.load_field(filename, space, observe=True)
        result = grid.evaluate(coefficients)
        R.emit('independent-complete-compatible-rich-spacetime-field',
               field=R.sha(coefficients), archive=digest(filename),
               observation=result, material=space.material(coefficients),
               physical_parent=physical.physical, **space.identity(),
               observer_source=digest(__file__), grid_source=digest(sliced.__file__),
               actual_parent_recomputed=isinstance(grid.base, sliced.LiteralParentFrames),
               max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
               whole_continuous_proof=False)


if __name__ == '__main__':
    main()
