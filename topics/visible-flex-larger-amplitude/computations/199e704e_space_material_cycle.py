"""Actual alternating Cartesian/material steps on the R1328 shoulder.

The combined checkpoint contains both the physical displacement and the full
material coefficients. Every acceptance uses the actual common target on two
independent full grids. Grid guards are not continuum certificates.
"""
import argparse
import hashlib
import importlib
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

area = importlib.import_module('199e704e_spatial_area')
mat, flat, v = area.mat, area.flat, area.v
KIND = 'space_material_alternation_v1'


class SpatialSeed:
    def __init__(self, base, basis, z):
        self.seed, self.basis, self.z = base.seed, basis, z
        self.f, self.g = self.seed.f, self.seed.g

    def rows(self, t, u):
        x, w, p = self.seed.rows(t, u)
        return x + self.basis.jets(t, u, self.z), w, p


class SampleBank:
    """Build changed-body Gram data in recoverable, bounded-memory blocks."""
    def __init__(self, directory, seed, space, t, u):
        self.seed, self.space, self.t, self.u = seed, space, t, u
        h = hashlib.sha256(seed.seed.physical_identity.encode() + mat.MAP.encode())
        for a in (t, u, seed.z, seed.basis.spline.t, seed.basis.harmonics):
            x = np.ascontiguousarray(a)
            h.update(str(x.shape).encode())
            h.update(str(x.dtype).encode())
            h.update(x.tobytes())
        for module in (area, mat, flat, v):
            h.update(Path(module.__file__).read_bytes())
        self.binding = h.hexdigest()
        self.directory = directory / self.binding
        self.directory.mkdir(parents=True, exist_ok=True)

    def score(self, c):
        result = dict(peak=0., min_jacobian=float('inf'), native=None)
        for start in range(0, len(self.t), 24):
            ti = self.t[start:start + 24]
            path = self.directory / ('%04d.npz' % start)
            if path.exists():
                sample = object.__new__(mat.Sample)
                sample.seed, sample.space = self.seed, self.space
                sample.t, sample.u = ti, self.u
                sample.tables = self.space.tables(ti, self.u)
                with np.load(path, allow_pickle=False) as saved:
                    assert str(saved['binding']) == self.binding
                    assert np.array_equal(saved['t'], ti)
                    sample.I = saved['I'].copy()
                    sample.v = saved['v'].copy()
                    sample.dp = saved['dp'].copy()
            else:
                sample = mat.Sample(self.seed, self.space, ti, self.u)
                flat.save_state(path, binding=self.binding, t=ti,
                                I=sample.I, v=sample.v, dp=sample.dp)
                area.emit('saved_material_data_block', binding=self.binding,
                          completed=start + len(ti), total=len(self.t))
            row = sample.score(c)
            if row['peak'] > result['peak']:
                result.update(peak=row['peak'], native=row['native'])
            result['min_jacobian'] = min(result['min_jacobian'], row['min_jacobian'])
        return result


def load_state(args, base, basis):
    path = args.resume or args.physical_start
    with np.load(path, allow_pickle=False) as state:
        if args.resume:
            assert str(state['kind']) == KIND
            assert str(state['metric']) == mat.DESIGN
            assert str(state['original_map']) == mat.MAP
            assert str(state['physical_base']) == base.seed.physical_identity
            assert str(state['material_base']) == base.material_sha
            assert np.array_equal(state['material_knots'], base.space.bs.t)
            assert int(state['parameter_modes']) == base.space.m
            base.c = state['material_coefficients'].ravel().copy()
        else:
            assert str(state['metric']) == mat.DESIGN
            assert str(state['material']) == base.material_sha
            assert str(state['physical']) == base.seed.physical_identity
        assert np.array_equal(state['knots'], basis.spline.t)
        assert np.array_equal(state['harmonics'], basis.harmonics)
        z = state['coordinates'].copy()
        assert z.shape == (basis.size,)
    return z, mat.sha(path)


def grids(base, basis, stations):
    t0, u0 = v.mesh(base.model.g)
    gt = np.unique(np.r_[t0, t0[:-1] + .213 * np.diff(t0)])
    gu = np.unique(np.r_[u0, u0[:-1] + .213 * np.diff(u0)])
    st = np.array(stations or [[0., 0.]])
    t = np.unique(np.r_[t0[::3], basis.cuts, mat.CUTS,
                        (basis.cuts[:-1] + basis.cuts[1:]) / 2,
                        base.model.g.base.ends, base.model.g.sp.t,
                        base.model.g.conformal_breaks, st[:, 0]])
    u = np.unique(np.r_[np.linspace(0, np.pi / 2, 93), u0[::2], st[:, 1]])
    return (t, u), (t0, u0), (gt, gu)


def checkpoint(args, base, basis, z, parent, **receipt):
    out = args.output / 'joint.npz'
    flat.save_state(out, kind=KIND, metric=mat.DESIGN, original_map=mat.MAP,
                    physical_base=base.seed.physical_identity,
                    material_base=base.material_sha, parent_state=parent,
                    coordinates=z, knots=basis.spline.t,
                    harmonics=basis.harmonics,
                    material_coefficients=base.c.reshape(2, base.space.n, base.space.m),
                    material_knots=base.space.bs.t,
                    parameter_modes=base.space.m,
                    operation=args.operation)
    area.emit('actual_combined_checkpoint', state_sha256=mat.sha(out),
              operation=args.operation, parent=parent, metric=mat.DESIGN,
              continuous_certificate=False, **receipt)


def material_step(args, base, basis, z, parent, grid):
    (t, u), (t0, u0), (gt, gu) = grid
    seed = SpatialSeed(base, basis, z)
    work = mat.Sample(seed, base.space, t[t <= mat.END], u)
    area.emit('material_work_loaded', grid=[len(work.t), len(work.u)])
    held = SampleBank(args.output.parent / 'area-material-cache', seed, base.space,
                      gt[gt <= mat.END], gu)
    initial = base.c.copy()
    before, guard = work.score(initial), held.score(initial)
    area.emit('material_on_changed_body', physical_state=mat.sha(args.physical_start),
              joint_parent=parent, work=before, guard=guard,
              columns=base.space.size)
    # Check that the reused material derivative sees this changed physical body.
    pt = np.array([.035, .135, .254, .392, .538, .86])
    pu = np.array([.08, .191, .445, 1.068])
    probe = mat.Sample(seed, base.space, pt, pu)
    e, sensitivity, _ = probe.evaluate(initial, True)
    x, w = base(pt, pu)
    x += basis.jets(pt, pu, z)
    observed = v.Frame.values(x, w)[0]
    difference = np.max(abs(np.sort(observed, axis=0).transpose(1, 2, 0)
                            - np.linalg.eigvalsh(e)))
    test = np.cos(np.arange(base.space.size) * .7253)
    test /= np.linalg.norm(test)
    predicted = np.einsum('ijkab,kij->ijab', sensitivity,
                          base.space.fields(test, probe.tables))
    h = 2e-7
    measured = (probe.evaluate(initial + h * test)[0]
                - probe.evaluate(initial - h * test)[0]) / (2 * h)
    derivative = float(abs(measured - predicted).max())
    if difference > 1e-10 or derivative > 1e-7:
        raise ArithmeticError(('actual material differential', difference, derivative))
    area.emit('changed_body_tensor_check', tensor_difference=float(difference),
              derivative_error=derivative)
    d = mat.direction(work, initial, args.mu, args.material_trust,
                      args.waves, args.field_penalty)
    flat.save_state(args.output / 'material-proposal.npz', direction=d,
                    parent_state=parent, metric=mat.DESIGN)
    candidates = []
    for fraction in (1., .5, .25, .1, .04, .012, .004):
        trial = initial + fraction * d
        try:
            a, b = work.score(trial), held.score(trial)
        except ArithmeticError:
            continue
        area.emit('material_true_trial', fraction=fraction, work=a, guard=b)
        if a['peak'] < before['peak'] - 1e-9 and b['peak'] < guard['peak'] - 1e-9:
            candidates.append((max(a['peak'], b['peak']), fraction, trial))
    if not candidates:
        area.emit('no_material_step', parent=parent)
        return
    original = [v.audit(base, basis, tt, uu, [z])[0]
                for tt, uu in ((t0, u0), (gt, gu))]
    for _, fraction, trial in sorted(candidates, key=lambda a: a[0])[:3]:
        base.c = trial
        actual = [v.audit(base, basis, tt, uu, [z])[0]
                  for tt, uu in ((t0, u0), (gt, gu))]
        if all(v.guard(a, b) for a, b in zip(actual, original)):
            checkpoint(args, base, basis, z, parent, fraction=fraction,
                       before=original, after=actual,
                       physical_image_changed=False)
            return
    base.c = initial
    area.emit('no_material_step_on_full_grids', parent=parent)


def space_step(args, base, basis, z, parent, grid):
    (t, u), (t0, u0), (gt, gu) = grid
    edges = [float(Fraction(x)) for x in json.loads(args.partition.read_text())]
    edges += list(np.linspace(.993, 1., 24))
    target = area.target_area(base.model)
    old_area, row = area.area_row(base, basis, z, edges, 7, 128)
    area.emit('combined_area_differential', parent=parent, area=old_area,
              target=target, ppm=1e6 * (old_area / target - 1))
    x, w = v.fetch(base, t, u)
    x += basis.jets(t, u, z)
    direction = area.solver_with_area(row, target - old_area)(
        t, u, x, w, basis, args.space_trust, 5., args.waves)
    flat.save_state(args.output / 'space-proposal.npz', direction=direction,
                    parent_state=parent, first_variation=float(row @ direction))
    fractions = (0., 1., .5, .25, .125, .0625, .025, .01)
    states = [z + f * direction for f in fractions]
    original = v.audit(base, basis, t0, u0, states)
    guard = v.audit(base, basis, gt, gu, states)
    valid = [i for i in range(1, len(states))
             if v.guard(original[i], original[0]) and v.guard(guard[i], guard[0])]
    for i in sorted(valid, key=lambda i: max(original[i]['peak'], guard[i]['peak'])):
        new_area, _ = area.area_row(base, basis, states[i], edges, 9, 256)
        if abs(new_area - target) < abs(old_area - target):
            checkpoint(args, base, basis, states[i], parent, fraction=fractions[i],
                       before=[original[0], guard[0]], after=[original[i], guard[i]],
                       area=new_area, target=target,
                       ppm=1e6 * (new_area / target - 1), physical_image_changed=True)
            return
    area.emit('no_combined_space_step', parent=parent)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('inputs', 'first', 'spatial', 'material', 'physical_start', 'partition', 'output'):
        p.add_argument(name, type=Path)
    p.add_argument('--operation', choices=('material', 'space'), required=True)
    p.add_argument('--resume', type=Path)
    p.add_argument('--modes', type=int, default=8)
    p.add_argument('--mu', type=float, default=.4)
    p.add_argument('--field-penalty', type=float, default=100.)
    p.add_argument('--material-trust', type=float, default=.002)
    p.add_argument('--space-trust', type=float, default=.0001)
    p.add_argument('--waves', type=int, default=9)
    p.add_argument('--station', type=float, nargs=2, action='append')
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    base = area.FixedMaterial(args.inputs, args.first, args.spatial, args.material)
    basis = flat.ShoulderBasis(2 * np.arange(args.modes), broad=True)
    z, parent = load_state(args, base, basis)
    (material_step if args.operation == 'material' else space_step)(
        args, base, basis, z, parent, grids(base, basis, args.station))


if __name__ == '__main__':
    main()
