"""Full Cartesian spacetime corrections of a literal rolled R395 closed parent.

The original complete target metric is unchanged.  Both shoulder boundaries,
the old inner wall, and neighborhoods of the material marks are free.  The
physical parent is identified separately from the periodic correction, so a
zero coefficient vector cannot be confused with a different physical seed.
All observations and SVD values here are numerical search quantities.
"""
import argparse
import hashlib
import importlib.util
from pathlib import Path

import numpy as np


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


C = module('3f95_root_complete_waist_material_constrained')
B = C.B
R = module('3f95_strong_waist_complete_two_band_parent')
P = module('3f95_root_periodic_waist_refine')
END, emit, sha = B.END, B.emit, B.sha
TARGET = 'R395-original-angular-mean'
PARENT = 'complete-rolled-two-band-world-Cartesian'


class Space(B.Space):
    def __init__(self, shoulder, parent, spans, modes, time_degree):
        super().__init__(spans, modes, time_degree)
        self.parent = R.Outer(shoulder, parent)
        self.shoulder_archive = hashlib.sha256(Path(shoulder).read_bytes()).hexdigest()
        self.parent_archive = self.parent.field_archive
        self.parent_coefficients = self.parent.field_sha
        self.groups = ((0, 0., np.arange(6)*np.pi/3),
                       (1, 1., np.arange(3)*2*np.pi/3),
                       (4, 0., np.arange(3)*2*np.pi/3))
        self.weights = np.r_[np.full(6, 49/300), np.full(6, 1/300)]
        self.weights /= self.weights.sum()

    def identity(self):
        return dict(parent_kind=PARENT, parent_archive=self.parent_archive,
                    parent_coefficients=self.parent_coefficients,
                    shoulder_archive=self.shoulder_archive, metric=TARGET)

    def registration(self, c, gradient=False):
        x, y = [np.concatenate([self.points(c, j, [v], u, h)[0]
                                for j, v, u in self.groups]) for h in (0., END)]
        w = self.weights
        xc, yc = x - w@x, y - w@y
        left, singular, right = np.linalg.svd(xc.T @ (w[:, None]*yc))
        rotation = left @ right
        # All O(3), including reflections.  There is deliberately no
        # determinant correction and no static-circle assumption.
        error = yc - xc @ rotation
        delta = float(np.sqrt(np.sum(w[:, None]*error*error)))
        if not gradient:
            return delta, singular, float(np.linalg.det(rotation))
        if delta < 1e-12 or singular[-1] < 1e-10*singular[0]:
            raise ArithmeticError('degenerate all-isometry material derivative')
        wy = w[:, None]*error/delta
        wx = -wy @ rotation.T
        t0, t1 = self.time([0., END])
        grad = np.zeros(self.shape)
        start = 0
        for j, v, u in self.groups:
            stop = start + len(u)
            radial = self.factors(j, np.array([v]))[0][0]
            angular = B.angular(u, self.modes)
            grad += np.einsum('k,r,ua,uc->krac', t0, radial, angular, wx[start:stop], optimize=True)
            grad += np.einsum('k,r,ua,uc->krac', t1, radial, angular, wy[start:stop], optimize=True)
            start = stop
        return delta, grad

    def material(self, c):
        distance, singular, determinant = self.registration(c)
        u = np.arange(3)*2*np.pi/3
        x, y = [self.points(c, 0, [0.], u, h)[0] for h in (0., END)]
        radii = [float(np.sqrt(np.mean(np.sum((q-q.mean(axis=0))**2, axis=1)))) for q in (x, y)]
        triple = abs(radii[0]-radii[1])
        lower = max(distance, triple)
        return dict(material_lower=lower, weighted_all_O3_rms=distance,
                    triple_lower=triple, singular_values=singular.tolist(),
                    optimal_orthogonal_determinant=determinant,
                    material_floor=self.material_floor, diameter_search=self.diameter_search,
                    material_headroom=getattr(self,'material_headroom',.00015),
                    ratio_search=lower/self.diameter_search, C0_bound=self.value_bound(c),
                    exact_weights='six times 49/300 and six times 1/300', directed=False)


def save(path, s, c):
    np.savez(path, c=c, spans=s.spans, modes=s.modes, time_degree=s.time_degree,
             roots=s.m.bs, phase_end=END, periodic=True, **s.identity())
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_field(path, s, observe=False):
    with np.load(path, allow_pickle=False) as z:
        for name, value in s.identity().items():
            if str(z[name]) != value:
                raise ValueError(('foreign fixed physical problem', name))
        if not bool(z['periodic']) or float(z['phase_end']) != END or not np.array_equal(z['roots'], s.m.bs):
            raise ValueError('foreign domain or reference roots')
        c = z['c'].copy()
    old = sha(c)
    if c.shape != s.shape:
        if observe:
            raise ValueError('observer must use the literal saved dimensions')
        c, report = P.prolong(c, s.spans, s.modes, s.time_degree)
        emit('actual-rolled-periodic-refinement', parent_correction=old,
             field=sha(c), **s.identity(), **report)
    return c


def geometry_ok(s, rows, material):
    return (np.isfinite(material['C0_bound'])
            and material['material_lower'] > s.material_floor
            and max(r['K'] for r in rows) < s.curvature_search
            and min(r['support'] for r in rows) > .373
            and max(r['offset'] for r in rows) < s.offset_search
            and min(r['rho_min'] for r in rows) > .40
            and max(r['diameter_sample'] for r in rows) < s.diameter_search)


def differential(s, c, direction, grid=None, observation=None):
    eps = 2e-5/max(1., s.value_bound(direction))
    material = getattr(s,'optimization_material',s.registration)
    a, grad = material(c, True)
    fd = (material(c+eps*direction)[0]-material(c-eps*direction)[0])/(2*eps)
    analytic = float(np.sum(grad*direction))
    error = abs(fd-analytic)
    metric_error = None
    if grid is not None:
        plus = grid.evaluate(c+eps*direction, True)[1]
        minus = grid.evaluate(c-eps*direction, True)[1]
        exact = grid.tangent(direction, observation[2], observation[3])
        metric_error = float(np.max(abs((plus-minus)/(2*eps)-exact)))
    emit('actual-rolled-spacetime-differential', field=sha(c), material=a,
         material_witness=getattr(s,'material_witness','weighted-all-O3-rms'),
         material_signal=analytic, material_error=error, metric_error=metric_error,
         **s.identity())
    if error > 3e-7 or (metric_error is not None and metric_error > 3e-7):
        raise ArithmeticError('actual all-isometry or complete metric differential')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--shoulder', required=True, type=Path)
    p.add_argument('--parent', required=True, type=Path)
    p.add_argument('--out', required=True, type=Path)
    for name, default in [('spans', 48), ('modes', 13), ('time-degree', 5),
                          ('radial', 26), ('angles', 84), ('phases', 9),
                          ('steps', 3), ('iterations', 180)]:
        p.add_argument('--'+name, type=int, default=default)
    p.add_argument('--material-floor', type=float, default=.1855)
    p.add_argument('--material-headroom', type=float, default=.00015)
    p.add_argument('--diameter-search', type=float, default=3.70)
    p.add_argument('--curvature-search', type=float, default=2.701)
    p.add_argument('--offset-search', type=float, default=1.8)
    p.add_argument('--warm', type=Path)
    p.add_argument('--observe', type=Path)
    p.add_argument('--inspect', action='store_true')
    p.add_argument('--include-independent-fit', action='store_true',
                   help='Also fit the former complete independent grid; future observers must use different nodes.')
    p.add_argument('--exchange-radial', type=int, default=43)
    p.add_argument('--exchange-angles', type=int, default=115)
    p.add_argument('--exchange-phases', type=int, default=15)
    o = p.parse_args()
    if not (o.material_floor > .05*o.diameter_search and o.material_headroom >= 0
            and np.isfinite(o.material_headroom) and 0 < o.offset_search < 2
            and 0 < o.curvature_search < 1/(.1*o.diameter_search)):
        raise ValueError('search guards must retain the current geometric goals')
    o.out.mkdir(parents=True, exist_ok=True)
    s = Space(o.shoulder, o.parent, o.spans, o.modes, o.time_degree)
    for name in ('material_floor','material_headroom','diameter_search','curvature_search','offset_search'):
        setattr(s, name, getattr(o, name))
    c = np.zeros(s.shape)
    if o.observe or o.warm:
        c = load_field(o.observe or o.warm, s, bool(o.observe))
    archive = save(o.out/'field-0.npz', s, c)
    emit('loaded-literal-rolled-spacetime-problem', field=sha(c), archive=archive,
         unknowns=s.size, shape=list(s.shape), material=s.material(c), **s.identity())
    if o.inspect:
        rng = np.random.default_rng(4211201)
        differential(s, c, rng.normal(size=s.shape)*.001)
        return
    if o.observe:
        g = B.Grid(s, o.radial+17, o.angles+31, o.phases+6, .137, 'independent')
        emit('independent-complete-rolled-spacetime-field', field=sha(c),
             observation=g.evaluate(c), material=s.material(c), **s.identity(),
             whole_continuous_proof=False)
        return
    gs = [B.Grid(s, o.radial+j, o.angles+k, o.phases+l, off, label)
          for j, k, l, off, label in ((0, 0, 0, .5, 'fit0'),
                                     (5, 13, 2, .231, 'fit1'),
                                     (11, 25, 4, .137, 'fit2'))]
    if o.include_independent_fit:
        gs.append(B.Grid(s, o.exchange_radial, o.exchange_angles, o.exchange_phases, .137,
                         'exchange-former-independent'))
        emit('former-independent-grid-added-to-complete-fit',
             radial=o.exchange_radial,angles=o.exchange_angles,phases=o.exchange_phases,
             actual_points=gs[-1].npoints,original_training_grids_removed=False,
             now_training_not_independent=True,whole_continuous_proof=False)
    emit('complete-rolled-spacetime-start', field=sha(c), unknowns=s.size,
         rows=[g.evaluate(c) for g in gs], material=s.material(c), **s.identity(),
         source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         shoulder_and_mark_neighborhoods_free=True, whole_continuous_proof=False)
    accepted = 0
    for iteration in range(o.steps):
        obs = [g.evaluate(c, True) for g in gs]
        old = [z[0]['peak'] for z in obs]
        best, rejected = None, []
        for reg, hot in ((.001, 24.), (.02, 8.), (.15, 48.)):
            direction = C.solve_direction(gs, obs, c, reg, hot, o.iterations)
            if iteration == 0:
                differential(s, c, direction, gs[0], obs[0])
            for alpha in (1., .7, .45, .27, .14, .07, .035, .015):
                y = c+alpha*direction
                rows = [g.evaluate(y) for g in gs]
                if any(r['peak'] >= v*(1-1e-10) for r, v in zip(rows, old, strict=True)):
                    continue
                material = s.material(y)
                if not geometry_ok(s, rows, material):
                    rejected.append(dict(alpha=alpha, peaks=[r['peak'] for r in rows],
                        K=max(r['K'] for r in rows), support=min(r['support'] for r in rows),
                        offset=max(r['offset'] for r in rows), material=material))
                    continue
                score = max(r['peak'] for r in rows)
                if best is None or score < best[0]:
                    best = score, y, rows, material, alpha, reg, hot
            if best is not None:
                break
        if best is None:
            emit('no-accepted-complete-rolled-spacetime-step', step=iteration+1,
                 old=old, rejected_geometry=rejected, **s.identity())
            break
        _, c, rows, material, alpha, reg, hot = best
        accepted += 1
        archive = save(o.out/('field-%d.npz'%accepted), s, c)
        save(o.out/'field.npz', s, c)
        emit('accepted-complete-rolled-spacetime-step', step=accepted, field=sha(c),
             archive=archive, rows=rows, material=material, alpha=alpha,
             regularization=reg, hot=hot, **s.identity(), whole_continuous_proof=False)
    archive = save(o.out/'field.npz', s, c)
    emit('complete-rolled-spacetime-terminal', accepted=accepted, field=sha(c),
         archive=archive, rows=[g.evaluate(c) for g in gs], material=s.material(c),
         **s.identity(), whole_continuous_proof=False)


if __name__ == '__main__':
    main()
