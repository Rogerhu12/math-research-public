"""Actual complete R395 fixed-metric corrections with a material inequality.

The space, physical parent, and complete target metric are unchanged from
3f95_root_complete_waist_positions.py at 4e630356. Rational periodic knots and
true normalized meridian arclength define the exact field; float64 routines
are numerical evaluators, not a proof of their continuous error.

Six centered material points give the SO(3) RMS registration lower bound.
For improper rotations the seed's two unchanged circles give 2 - 2 B, where
B bounds the complete correction. Numerical SVD and field bounds below are
search quantities. A continuous directed consumer must certify a final field.
"""
import argparse
import hashlib
import importlib.util
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


B = module('3f95_root_complete_waist_positions')
END, emit, sha = B.END, B.emit, B.sha


class Space(B.Space):
    def registration(self, c, gradient=False):
        u = np.arange(6) * np.pi / 3
        x = self.points(c, 0, [0.], u, 0.)[0]
        y = self.points(c, 0, [0.], u, END)[0]
        xc, yc = x - x.mean(axis=0), y - y.mean(axis=0)
        left, singular, right = np.linalg.svd(xc.T @ yc / 6)
        rotation = left @ np.diag([1., 1., np.linalg.det(left @ right)]) @ right
        error = yc - xc @ rotation
        delta = float(np.linalg.norm(error) / np.sqrt(6))
        if not gradient:
            return delta, singular
        if delta < 1e-12:
            raise ArithmeticError('material witness has zero derivative denominator')
        # Envelope derivative: differentiation of the minimizing rigid
        # motion is unnecessary. The centered residual sums to zero.
        wy = error / (6 * delta)
        wx = -wy @ rotation.T
        radial = self.factors(0, np.array([0.]))[0][0]
        angular = B.angular(u, self.modes)
        t0, t1 = self.time([0., END])
        grad = (np.einsum('k,r,ua,uc->krac', t0, radial, angular, wx, optimize=True)
                + np.einsum('k,r,ua,uc->krac', t1, radial, angular, wy, optimize=True))
        return delta, grad

    def material(self, c):
        old = super().material(c)
        proper, singular = self.registration(c)
        bound = self.value_bound(c)
        improper = 2 - 2 * bound
        six = min(proper, improper)
        lower = max(six, old['material_lower'])
        return dict(material_lower=lower, proper_six_rms=proper,
                    improper_circle_lower=improper, triple_lower=old['material_lower'],
                    singular_values=singular.tolist(), diameter_control=old['diameter_control'],
                    ratio_conservative=lower / old['diameter_control'],
                    diameter_search=self.diameter_search, offset_search=self.offset_search,
                    ratio_search=lower / self.diameter_search,
                    material_floor=self.material_floor, C0_bound=bound, directed=False)


def solve_direction(gs, obs, c, regularization, hot, iterations):
    s = gs[0].s
    weights = [np.sqrt(1 + hot * (z[4] / z[0]['peak']) ** 4) / np.sqrt(g.npoints * len(gs))
               for g, z in zip(gs, obs, strict=True)]
    diagonal = sum(g._diagonal for g in gs) / len(gs)
    scale = 1 / np.sqrt(diagonal + regularization ** 2)
    sizes = [g.npoints * 3 for g in gs]
    cut = np.r_[0, np.cumsum(sizes)]

    def mv(x):
        direction = x.reshape(s.shape) * scale[..., None]
        parts = [(g.tangent(direction, z[2], z[3]) * w[..., None]).ravel()
                 for g, z, w in zip(gs, obs, weights, strict=True)]
        return np.r_[*parts, (regularization * direction).ravel()]

    def rmv(y):
        grad = regularization * y[cut[-1]:].reshape(s.shape)
        for i, (g, z, w) in enumerate(zip(gs, obs, weights, strict=True)):
            row = y[cut[i]:cut[i+1]].reshape((*g.point_shape, 3)) * w[..., None]
            grad += g.tangent_adjoint(row, z[2], z[3])
        return (grad * scale[..., None]).ravel()

    rhs = np.r_[*[-(z[1] * w[..., None]).ravel() for z, w in zip(obs, weights, strict=True)], np.zeros(s.size)]
    op = LinearOperator((len(rhs), s.size), matvec=mv, rmatvec=rmv, dtype=float)
    rng = np.random.default_rng(3951201)
    xx, yy = rng.normal(size=s.size), rng.normal(size=len(rhs))
    a, b = float(mv(xx) @ yy), float(xx @ rmv(yy))
    adjoint_error = abs(a - b) / max(abs(a), abs(b), 1.)
    if adjoint_error > 2e-11:
        raise ArithmeticError(('complete-six-chart-adjoint', adjoint_error))
    delta, material_grad = s.registration(c, True)
    ell = (material_grad * scale[..., None]).ravel()
    ell2 = float(ell @ ell)
    if ell2 < 1e-25:
        raise ArithmeticError('degenerate material gradient')
    # The extra 0.00015 is numerical slack for quadratic terms; acceptance
    # still evaluates the actual nonlinear witness on each trial field.
    target = s.material_floor + .00015 - delta

    def project(x):
        return x - ell * float(ell @ x) / ell2

    emit('begin-material-constrained-linear-solve', unknowns=s.size, equations=len(rhs),
         regularization=regularization, hot=hot, iterations=iterations,
         adjoint_error=adjoint_error, material_before=delta, linear_lower=target)
    out = lsmr(op, rhs, atol=2e-9, btol=2e-9, maxiter=iterations, show=False)
    x = out[0]
    raw_diagnostics = dict(stop=int(out[1]), iterations=int(out[2]),
                           predicted_material=delta + float(ell @ x))
    constrained = float(ell @ x) < target
    if constrained:
        particular = target * ell / ell2
        projected = LinearOperator(op.shape, matvec=lambda z: mv(project(z)),
                                   rmatvec=lambda y: project(rmv(y)), dtype=float)
        shifted = rhs - mv(particular)
        emit('material-inequality-active', **raw_diagnostics,
             projected_target=s.material_floor + .00015)
        out = lsmr(projected, shifted, atol=2e-9, btol=2e-9, maxiter=iterations, show=False)
        x = particular + project(out[0])
        normal_denom = max(np.linalg.norm(project(rmv(shifted))), 1e-300)
    else:
        normal_denom = max(np.linalg.norm(rmv(rhs)), 1e-300)
    residual = mv(x) - rhs
    normal = project(rmv(residual)) if constrained else rmv(residual)
    direction = x.reshape(s.shape) * scale[..., None]
    predicted = delta + float(ell @ x)
    if constrained and abs(predicted - s.material_floor - .00015) > 1e-9:
        raise ArithmeticError('projected material affine constraint not satisfied')
    emit('actual-material-constrained-direction', constrained=bool(constrained),
         stop=int(out[1]), iterations=int(out[2]),
         relative_residual=float(np.linalg.norm(residual) / np.linalg.norm(rhs)),
         projected_normal_relative=float(np.linalg.norm(normal) / normal_denom),
         condition_estimate=float(out[6]), predicted_material=predicted,
         unconstrained=raw_diagnostics, field_bound=s.value_bound(direction))
    return direction


def geometry_ok(s, rows, material):
    return (np.isfinite(material['C0_bound'])
            and material['proper_six_rms'] > s.material_floor
            and material['improper_circle_lower'] > s.material_floor
            and max(r['K'] for r in rows) < 2.69
            and min(r['support'] for r in rows) > .373
            and max(r['offset'] for r in rows) < s.offset_search
            and min(r['rho_min'] for r in rows) > .40
            and max(r['diameter_sample'] for r in rows) < s.diameter_search)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True, type=Path)
    for name, default in [('spans',24), ('modes',9), ('time-degree',3), ('radial',18),
                          ('angles',60), ('phases',7), ('steps',8), ('iterations',240)]:
        p.add_argument('--' + name, type=int, default=default)
    p.add_argument('--material-floor', type=float, default=.1855)
    p.add_argument('--diameter-search', type=float, default=3.70)
    p.add_argument('--offset-search', type=float, default=.12)
    p.add_argument('--warm', type=Path)
    p.add_argument('--observe', type=Path)
    p.add_argument('--fixture', action='store_true')
    o = p.parse_args(); o.out.mkdir(parents=True, exist_ok=True)
    if o.material_floor <= .05 * o.diameter_search:
        raise ValueError('search material floor must exceed five percent of search diameter')
    s = Space(o.spans, o.modes, o.time_degree)
    s.material_floor, s.diameter_search = o.material_floor, o.diameter_search
    if not 0 < o.offset_search < 2:
        raise ValueError('normal-offset comparison must remain below two')
    s.offset_search = o.offset_search
    c = np.zeros(s.shape)
    path = o.observe or o.warm
    if path:
        a = np.load(path, allow_pickle=False)
        if (a['c'].shape != s.shape or not np.array_equal(a['roots'], s.m.bs)
                or str(a['metric']) != 'R395-original-angular-mean'
                or str(a['parent']) != '13b7ec9a-cooriented' or float(a['phase_end']) != END):
            raise ValueError('foreign fixed-g/physical-parent field')
        c = a['c'].copy()
        emit('loaded-actual-material-constrained-parent', field=sha(c), filename=path.name)
    if o.fixture:
        rng = np.random.default_rng(417)
        c += rng.normal(size=s.shape) * .00003
        d = rng.normal(size=s.shape) * .01
        value, grad = s.registration(c, True)
        eps = 1e-5
        difference = (s.registration(c + eps*d)[0] - s.registration(c - eps*d)[0]) / (2*eps)
        analytic = float(np.sum(grad*d))
        emit('actual-material-six-point-differential', field=sha(c), value=value,
             difference=difference, analytic=analytic, error=abs(difference-analytic),
             material=s.material(c))
        if abs(difference-analytic) > 2e-8 * max(1.,abs(analytic)):
            raise ArithmeticError('six-point registration derivative')
        return
    if o.observe:
        grid = B.Grid(s, o.radial+17, o.angles+31, o.phases+6, .137, 'independent')
        emit('independent-material-constrained-field', field=sha(c), observation=grid.evaluate(c),
             material=s.material(c), whole_continuous_proof=False)
        return
    gs = [B.Grid(s, o.radial+j, o.angles+k, o.phases+l, f, label)
          for j,k,l,f,label in ((0,0,0,.5,'fit0'), (5,13,2,.231,'fit1'), (11,25,4,.137,'fit2'))]
    emit('complete-material-constrained-start', field=sha(c), free=s.size,
         grids=[g.evaluate(c) for g in gs], material=s.material(c), old_H_is_free=True,
         source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    B.save(o.out/'field-0.npz', s, c)
    accepted = 0
    for it in range(o.steps):
        obs = [g.evaluate(c, True) for g in gs]
        old = [z[0]['peak'] for z in obs]
        best = None
        rejected = []
        for reg,hot in ((.001,24.), (.02,8.), (.15,48.)):
            d = solve_direction(gs, obs, c, reg, hot, o.iterations)
            if it == 0:
                eps = 2e-5 / max(1.,s.value_bound(d))
                fd = (gs[0].evaluate(c+eps*d,True)[1]-gs[0].evaluate(c-eps*d,True)[1])/(2*eps)
                jac = gs[0].tangent(d,obs[0][2],obs[0][3])
                df = (s.registration(c+eps*d)[0]-s.registration(c-eps*d)[0])/(2*eps)
                dg = float(np.sum(s.registration(c,True)[1]*d))
                emit('actual-complete-constrained-differentials', metric_error=float(np.max(abs(fd-jac))),
                     material_error=abs(df-dg), material_signal=dg)
                if max(float(np.max(abs(fd-jac))),abs(df-dg)) > 2e-7:
                    raise ArithmeticError('actual constrained differentials')
            for alpha in (1.,.7,.45,.27,.14,.07,.035,.015):
                y = c + alpha*d
                rows = [g.evaluate(y) for g in gs]
                if any(r['peak'] >= v*(1-1e-10) for r,v in zip(rows,old)):
                    continue
                material = s.material(y)
                if not geometry_ok(s,rows,material):
                    rejected.append(dict(alpha=alpha,K=max(r['K'] for r in rows),
                        support=min(r['support'] for r in rows),offset=max(r['offset'] for r in rows),
                        D=max(r['diameter_sample'] for r in rows),material=material))
                    continue
                score = max(r['peak'] for r in rows)
                if best is None or score < best[0]:
                    best = score,y,rows,material,alpha,reg,hot
            if best is not None:
                break
        if best is None:
            emit('no-accepted-material-constrained-step', step=it+1,old=old,rejected_geometry=rejected)
            break
        _,c,rows,material,alpha,reg,hot = best
        accepted += 1
        B.save(o.out/('field-%d.npz'%accepted),s,c)
        emit('accepted-material-constrained-step',step=accepted,field=sha(c),rows=rows,
             material=material,alpha=alpha,regularization=reg,hot=hot,whole_continuous_proof=False)
    B.save(o.out/'field.npz',s,c)
    emit('material-constrained-terminal',accepted=accepted,field=sha(c),material=s.material(c),
         rows=[g.evaluate(c) for g in gs],whole_continuous_proof=False)


if __name__ == '__main__':
    main()
