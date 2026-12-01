"""Full time/angle/XYZ solve of a hash-bound actual complete physical family."""
import argparse
import errno
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import sys
import time
import numpy as np


def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def module(name):
    return load(Path(__file__).with_name(name+'.py'))


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install(R, reference, parent, factory, inputs, physical, witness_kind='triangle'):
    names = {'triangle': '3f95_root_material_triangle_witness',
             'opposite-chord': '3f95_root_material_opposite_chord_witness'}
    if witness_kind not in names:
        raise ValueError('unregistered material witness')
    material = module(names[witness_kind])
    identity = dict(parent_kind='complete-registered-world-family-Cartesian-time',
        parent_archive=digest(parent), metric_archive=digest(reference),
        metric=physical.original.metric_id, parent_physical=physical.physical,
        parent_factory=digest(factory),
        parent_inputs=json.dumps([digest(path) for path in inputs], separators=(',', ':')),
        parent_identity=json.dumps(physical.identity, sort_keys=True, separators=(',', ':')))
    if witness_kind != 'triangle':
        identity.update(material_witness_kind=witness_kind,
                        material_witness_source=digest(material.__file__))

    class Space(R.Space):
        def __init__(self, reference_arg, parent_arg, spans, modes, degree):
            if Path(reference_arg).resolve() != reference.resolve() or Path(parent_arg).resolve() != parent.resolve():
                raise ValueError('foreign physical inputs')
            R.B.Space.__init__(self, spans, modes, degree)
            if not np.array_equal(self.m.bs, physical.m.bs):
                raise ValueError('different native meridian seam coordinates')
            self.reference, self.parent = physical.original, physical
            self.groups = ((0, 0., np.arange(6)*np.pi/3),
                           (1, 1., np.arange(3)*2*np.pi/3),
                           (4, 0., np.arange(3)*2*np.pi/3))
            self.weights = np.r_[np.full(6, 49/300), np.full(6, 1/300)]
            self.weights /= self.weights.sum()
            self.time_endpoint = R.END
            self.material_witness = dict(kind='literal-outer-equator-'+witness_kind,
                                         source=digest(material.__file__))

        def material_angular_basis(self, u):
            return R.B.angular(u, self.modes)

        def optimization_material(self, coefficients, gradient=False):
            return material.witness(self, coefficients, gradient)

        def material(self, coefficients):
            result = super().material(coefficients)
            if witness_kind != 'triangle':
                lower, witness = material.witness(self, coefficients)
                result.update(opposite_chord_lower=lower, opposite_chord_witness=witness)
                result['material_lower'] = max(result['material_lower'], lower)
                result['ratio_search'] = result['material_lower']/self.diameter_search
            return result

        def identity(self):
            return dict(identity)

    R.Space = Space

    def save(path, space, coefficients):
        # Serialize first. An interrupted/full-disk write cannot truncate the
        # previously accepted field, and the actual new tensor stays in memory.
        buffer = io.BytesIO()
        np.savez(buffer, c=coefficients, spans=space.spans, modes=space.modes,
                 time_degree=space.time_degree, roots=space.m.bs,
                 phase_end=R.END, periodic=True, **space.identity())
        data = buffer.getvalue()
        archive = hashlib.sha256(data).hexdigest()
        path = Path(path)
        pending = path.with_name(path.name+'.pending')
        retries = 0
        while True:
            try:
                with pending.open('wb') as handle:
                    handle.write(data)
                    handle.flush()
                    os.fsync(handle.fileno())
                pending.replace(path)
                return archive
            except OSError as error:
                if error.errno != errno.ENOSPC:
                    raise
                pending.unlink(missing_ok=True)
                if retries % 30 == 0:
                    R.emit('actual-field-awaiting-durable-space', field=R.sha(coefficients),
                           archive=archive, bytes=len(data), previous_archive_preserved=True)
                retries += 1
                time.sleep(1)

    R.save = save
    return identity


def main():
    parser = argparse.ArgumentParser(add_help=False)
    for name in ('reference', 'parent', 'family-factory'):
        parser.add_argument('--'+name, required=True, type=Path)
    parser.add_argument('--family-inputs', required=True, nargs='+', type=Path)
    parser.add_argument('--coorientation', action='store_true')
    parser.add_argument('--component-coorientation', action='store_true')
    parser.add_argument('--normal-pose', action='store_true')
    parser.add_argument('--feasibility-restoration', action='store_true')
    parser.add_argument('--material-witness', choices=('triangle','opposite-chord'), default='triangle')
    parser.add_argument('--physical-fixture', action='store_true')
    args, rest = parser.parse_known_args()
    if args.reference.resolve() not in [p.resolve() for p in args.family_inputs] or args.parent.resolve() not in [p.resolve() for p in args.family_inputs]:
        raise ValueError('reference and native parent must be literal registered inputs')
    sys.argv = [sys.argv[0], '--shoulder', str(args.reference), '--parent', str(args.parent), *rest]
    factory = load(args.family_factory)
    physical = factory.load_family(*args.family_inputs)
    C = module('3f95_root_complete_spacetime_curvature_contacts')
    R = C.R
    identity = install(R, args.reference, args.parent, args.family_factory, args.family_inputs, physical,
                       witness_kind=args.material_witness)
    normal = module('3f95_root_complete_spacetime_banded_normal')
    sliced = module('3f95_root_complete_spacetime_time_sliced_grid')
    R.B.Grid = sliced.Grid
    coorientation_source = None
    if args.coorientation or args.component_coorientation:
        cones = module('3f95_root_complete_coorientation_contacts')
        grid_class = cones.install(C, sliced)
        coorientation_source = digest(cones.__file__)
    else:
        grid_class = sliced.Grid
    component_source = None
    pose_source = None
    if args.component_coorientation:
        branch = module('3f95_root_connected_coorientation')
        grid_class = branch.install(C, grid_class, cones, sliced)
        component_source = digest(branch.__file__)
    if args.normal_pose:
        pose = module('3f95_root_complete_moving_normal_pose')
        grid_class = pose.install(C, grid_class, sliced)
        pose_source = digest(pose.__file__)
    C.S.mapped = normal.S.mapped = sliced.existing_cache_or_map
    C.S.solve_direction = normal.solve_direction
    original_scores = C.scores
    C.scores = lambda grid, coefficients: grid.contact_scores(coefficients, original_scores)
    R.C.solve_direction = C.solve_direction
    original_emit = R.emit
    R.emit = lambda stage, **kw: original_emit(stage.replace('rolled-spacetime', 'registered-family-spacetime'), **kw)
    restore = module('3f95_root_full_feasibility_restoration') if args.feasibility_restoration else None
    R.emit('literal-registered-complete-family-source', **identity,
           feasibility_restoration=args.feasibility_restoration,
           restoration_source=digest(restore.__file__) if restore is not None else None,
           driver_source=digest(__file__), full_normal_source=digest(normal.__file__),
           coorientation_guard=args.coorientation or args.component_coorientation,
           coorientation_source=coorientation_source,
           connected_coorientation_source=component_source, normal_pose_source=pose_source,
           all_six_charts_free=True,
           independent_time_coefficients=True, whole_continuous_proof=False)
    if args.physical_fixture:
        space = R.Space(args.reference, args.parent, 12, 3, 2)
        goals = argparse.ArgumentParser(add_help=False)
        for key, value in (('material_floor', .1851), ('material_headroom', .00003),
                           ('diameter_search', 3.70), ('curvature_search', 2.701),
                           ('offset_search', 1.8)):
            goals.add_argument('--'+key.replace('_','-'), type=float, default=value)
        selected_goals, _ = goals.parse_known_args(sys.argv[1:])
        for key, value in vars(selected_goals).items():
            setattr(space, key, value)
        rng = np.random.default_rng(1201260419)
        coefficients = rng.normal(size=space.shape)*1e-6
        grid = grid_class(space, 11, 29, 5, .317, 'registered-physical-fixture')
        R.emit('actual-registered-family-zero-complete-fixture',
               observation=grid.evaluate(np.zeros(space.shape)),
               parent=physical.physical, whole_continuous_proof=False)
        contacts = C.Contacts([grid], coefficients, space.curvature_search-.006)
        errors = []
        for chart in range(6):
            available = [i for i, label in enumerate(grid.labels) if label[0] == chart]
            at = (chart % len(grid.h), available[len(available)//2], (7*chart+1) % len(grid.u))
            six = C.actual_six(grid, coefficients, at)
            _, directions = C.principal(six)
            for k in (0, 1):
                for sign in (-1., 1.):
                    covectors, _, pq = C.curvature_covectors(six, directions[:, k], sign)
                    row = C.coefficient_row(grid, at, covectors)
                    errors.append(contacts.check(grid, at, row,
                        lambda value, v=pq, sig=sign: C.curvature_functional(value, v, sig)))
        if args.normal_pose:
            R.emit('actual-moving-normal-pose-differentials', **pose.fixture(C, grid, coefficients))
        R.differential(space, coefficients, rng.normal(size=space.shape)*.001)
        R.emit('actual-registered-family-full-physical-fixture', field=R.sha(coefficients),
               unknowns=space.size, actual_points=grid.npoints,
               curvature_differential_count=len(errors), maximum_curvature_differential_error=max(errors),
               observation=grid.evaluate(coefficients), parent=physical.physical,
               metric=physical.original.metric_id, whole_continuous_proof=False)
        return
    if restore is not None:
        restore.main(C)
    else:
        R.main()


if __name__ == '__main__':
    main()
