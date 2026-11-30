"""Actual all-six-chart Cartesian spacetime corrections of a closed R395 torus.

The original R395 complete metric is fixed independently of the physical seed.
The old held region is not constrained. Every time coefficient and Cartesian
component is free on a periodic quintic meridian spline and a full angular
Fourier space. All accepted fields are ordinary finite functions of position.
Finite observations below do not establish a continuous metric or reach bound.
"""
import argparse
import hashlib
import importlib.util
import json
from math import comb
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import legvander
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


W = module('3f95_short_waist_complete_metric_jets')
S0 = module('3f95_strong_waist_cooriented_full_seed')
JET = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
END = np.pi / 3


def emit(stage, **kw):
    print(json.dumps(dict(stage=stage, **kw)), flush=True)


def sha(c):
    return hashlib.sha256(np.asarray(c, dtype='<f8').tobytes()).hexdigest()


def dot(x, y):
    return np.sum(x * y, axis=-1)


def angular(u, modes, derivative=0):
    k = np.arange(1, modes + 1)
    p = np.asarray(u)[:, None] * k + derivative * np.pi / 2
    return np.column_stack((np.full(len(u), float(derivative == 0)),
                            np.cos(p) * k ** derivative, np.sin(p) * k ** derivative))


class Space:
    def __init__(self, spans, modes, time_degree):
        self.reference = W.Waist()
        self.parent = S0.Outer()
        self.m = self.reference.m
        self.arc = W.A.J.M.Arc(self.m)
        self.L = float(self.arc.edges[-1])
        self.spans, self.modes, self.time_degree = spans, modes, time_degree
        # The five overlapping controls are literal periodic copies, so all
        # meridian derivatives through order four agree at the wrap.
        knots = np.arange(-5, spans + 6, dtype=float) / spans
        self.bs = BSpline(knots, np.eye(spans)[np.arange(spans + 5) % spans], 5,
                          extrapolate='periodic')
        self.shape = (time_degree + 1, spans, 2 * modes + 1, 3)
        self.size = int(np.prod(self.shape))
        # Exact algebraic conversion in real arithmetic, evaluated here in
        # float64 for the numerical search. Four time subintervals retain
        # cancellations between Legendre coefficients before taking bounds.
        self.time_bernstein = np.zeros((time_degree + 1, time_degree + 1))
        for k in range(time_degree + 1):
            leg = np.zeros(time_degree + 1); leg[k] = 1
            poly = np.polynomial.Polynomial(np.polynomial.legendre.leg2poly(leg))
            power = poly(np.polynomial.Polynomial([-1., 2.])).coef
            for i in range(time_degree + 1):
                self.time_bernstein[i, k] = sum(power[j] * comb(i, j) / comb(time_degree, j)
                                                 for j in range(min(i + 1, len(power))))
        self.bound_angles = max(128, 16 * modes)
        self.bound_angular = angular(2 * np.pi * np.arange(self.bound_angles) / self.bound_angles, modes)

    def time(self, h):
        # New independent approximation space on exactly the original time
        # interval, not a reinterpretation of an earlier Fourier coefficient.
        return legvander(2 * np.asarray(h) / END - 1, self.time_degree)

    def factors(self, j, x):
        x = np.asarray(x)
        data = self.reference._data(j, x)
        rt, zt, rtt, ztt = data[4], data[5], data[8], data[9]
        speed = np.hypot(rt, zt)
        speed_prime = (rt * rtt + zt * ztt) / speed
        q = self.arc.length(j, x) / self.L
        b0, b1, b2 = [self.bs(q, d) for d in range(3)]
        return (b0, b1 * (speed / self.L)[:, None],
                b2 * (speed / self.L)[:, None] ** 2 + b1 * (speed_prime / self.L)[:, None])

    def value_bound(self, c):
        if not np.any(c):
            return 0.
        # Every meridian and time value is a convex combination of the
        # control-vector trigonometric polynomials below. At a maximum of
        # ||F(u)||, fix the maximizing unit vector. Its scalar Fourier
        # polynomial has derivative zero, and Bernstein's second derivative
        # inequality bounds the gap to the nearest angular node.
        control = np.tensordot(self.time_bernstein, c, axes=(1, 0))
        def halves(v):
            d = len(v) - 1; a = np.empty_like(v); b = np.empty_like(v)
            a[0], b[d] = v[0], v[-1]
            for j in range(1, d + 1):
                v = (v[:-1] + v[1:]) * .5
                a[j], b[d-j] = v[0], v[-1]
            return a, b
        pieces = [control]
        for _ in range(2):
            pieces = [h for p in pieces for h in halves(p)]
        controls = np.concatenate(pieces)
        values = np.einsum('brac,ua->bruc', controls, self.bound_angular, optimize=True)
        factor = 1 - .5 * (np.pi * self.modes / self.bound_angles) ** 2
        # The pad is a floating search guard, not an outward-rounded proof.
        return float(np.max(np.linalg.norm(values, axis=-1)) / factor + 1e-13)

    def points(self, c, j, x, u, h):
        r = self.factors(j, np.asarray(x))[0]
        a = angular(np.asarray(u), self.modes)
        tt = self.time([h])[0]
        delta = np.einsum('k,xr,ua,kraC->xuC', tt, r, a, c, optimize=True)
        return self.parent.six(j, x, u, h)[0] + delta

    def material(self, c):
        # The radius of the centered material triple is invariant under all
        # orthogonal transformations, including reflections. Its difference
        # is a lower bound for the maximum pointwise registration error.
        u = 2 * np.pi * np.arange(3) / 3
        x = self.points(c, 0, [0.], u, 0.)[0]
        y = self.points(c, 0, [0.], u, END)[0]
        xc, yc = x - x.mean(axis=0), y - y.mean(axis=0)
        rx, ry = np.sqrt(np.mean(dot(xc, xc))), np.sqrt(np.mean(dot(yc, yc)))
        delta = float(abs(rx - ry))
        # This diameter enclosure uses the original R395 diameter, plus the
        # full explicit seed change and the correction. The constant below
        # is a conservative seed estimate for numerical selection only;
        # a directed proof is required before making a final geometry claim.
        diameter_control = 3.72 + 2 * self.value_bound(c)
        return dict(triple_radii=[float(rx), float(ry)], material_lower=delta,
                    diameter_control=diameter_control, ratio=delta / diameter_control,
                    directed=False)


def radial_points(model, j, n, offset):
    t = (np.arange(n) + offset) / n
    extra = [0., 1., model.width, 1 - model.width]
    if j in (0, 5):
        v = np.r_[.21, .706, .806, .906, np.linspace(.76, .85, 7)]
        extra.extend(v if j == 5 else 1 - v)
    if j in (1, 4):
        r = np.r_[1.007, 1.01, 1.013, 1.02, np.linspace(1.025, 1.075, 13), 1.0965, 1.12]
        extra.extend((model.rf - r) / model.flat if j == 1 else (r - 1) / model.flat)
    return np.unique(np.clip(np.r_[t, extra], 0, 1))


class Grid:
    def __init__(self, s, radial, angles, phases, offset, label):
        self.s, self.label = s, label
        u = 2 * np.pi * (np.arange(angles) + offset) / angles
        marker_u = np.concatenate([a + np.array([-.003, -.0015, 0, .0015, .003])
                                   for a in 2 * np.pi * np.arange(3) / 3])
        self.u = np.unique(np.mod(np.r_[u, marker_u], 2 * np.pi))
        if offset == .5:
            self.h = np.linspace(0, END, phases)
        else:
            self.h = np.unique(np.r_[0., END, END * (np.arange(phases - 1) + offset) / (phases - 1)])
        self.T = s.time(self.h)
        self.U = [angular(self.u, s.modes, d) for d in range(3)]
        rad, base, metric, gamma, kg, labels = [], [], [], [], [], []
        self.blocks = []
        for j in range(6):
            x = radial_points(s.m, j, radial, offset)
            self.blocks.append((j, x))
            rad.append(s.factors(j, x))
            base.append(np.stack([np.stack(s.parent.six(j, x, self.u, h), axis=-2) for h in self.h]))
            gg, ga, kk = s.reference.geometry(j, x, self.u)
            metric.append(gg); gamma.append(ga); kg.append(kk)
            labels.extend((j, float(v)) for v in x)
        self.R = [np.concatenate(q) for q in zip(*rad, strict=True)]
        self.base = np.concatenate(base, axis=1)
        self.metric = np.concatenate(metric)
        self.gamma, self.kg = np.concatenate(gamma), np.concatenate(kg)
        self.labels = labels
        E, F, G = self.metric[..., 0, 0], self.metric[..., 0, 1], self.metric[..., 1, 1]
        self.l = 1 / np.sqrt(E)
        self.m = 1 / np.sqrt(G - F * F / E)
        self.b = -self.m * F / E
        self.npoints = int(np.prod(self.base.shape[:3]))
        self.point_shape = self.base.shape[:3]
        self._diagonal = self.sobolev_diagonal()
        emit('prepared-complete-six-chart-grid', label=label, axes=list(self.point_shape),
             points=self.npoints, metric='R395-original-angular-mean-with-exact-static-marks',
             gaussian_range=[float(self.kg.min()), float(self.kg.max())])

    def apply(self, c, i):
        a, b = JET[i]
        z = np.tensordot(self.T, c, axes=(1, 0))
        z = np.einsum('xr,hrac->hxac', self.R[a], z, optimize=True)
        return np.einsum('ua,hxac->hxuc', self.U[b], z, optimize=True)

    def adjoint(self, y, i):
        a, b = JET[i]
        z = np.einsum('ua,hxuc->hxac', self.U[b], y, optimize=True)
        z = np.einsum('xr,hxac->hrac', self.R[a], z, optimize=True)
        return np.einsum('hk,hrac->krac', self.T, z, optimize=True)

    def sobolev_diagonal(self):
        r, rs = self.R[:2]
        a, au = self.U[:2]
        diag = np.einsum('xr,ua,xu->ra', rs ** 2, a ** 2, self.l ** 2 + self.b ** 2, optimize=True)
        diag += np.einsum('xr,ua,xu->ra', r ** 2, au ** 2, self.m ** 2, optimize=True)
        diag += 2 * np.einsum('xr,ua,xu->ra', rs * r, a * au, self.b * self.m, optimize=True)
        return np.maximum(np.sum(self.T ** 2, axis=0)[:, None, None] * diag[None] / self.npoints, 1e-16)

    def site(self, arr):
        ih, ix, iu = np.unravel_index(int(np.argmax(arr)), arr.shape)
        j, x = self.labels[ix]
        return [j, x, float(self.u[iu]), float(self.h[ih])]

    def evaluate(self, c, details=False):
        P, V, U, A, B, D = [self.base[..., i, :] + self.apply(c, i) for i in range(6)]
        v = self.l[None, ..., None] * V
        u = self.b[None, ..., None] * V + self.m[None, ..., None] * U
        e, f, d = (dot(v, v) - 1) / 2, dot(v, u) / np.sqrt(2), (dot(u, u) - 1) / 2
        peak = abs(e + d) + np.hypot(e - d, np.sqrt(2) * f)
        res = np.stack((e, f, d), axis=-1)
        cross = np.cross(V, U)
        sn = np.linalg.norm(cross, axis=-1)
        N = -cross / sn[..., None]
        E, F = dot(V, V), dot(V, U)
        p = 1 / np.sqrt(E); q = -F * p / sn; r = 1 / (sn * p)
        h0, h1, h2 = dot(N, A), dot(N, B), dot(N, D)
        aa, bb, dd = p * p * h0, p * (q * h0 + r * h1), q * q * h0 + 2 * q * r * h1 + r * r * h2
        K = (abs(aa + dd) + np.hypot(aa - dd, 2 * bb)) / 2
        rho = np.linalg.norm(P[..., :2], axis=-1)
        R0, tau = 69 / 80, .370
        Wv = P.copy(); Wv[..., :2] *= (1 - R0 / rho)[..., None]
        support = dot(Wv, N)
        turn = P[..., 0] * N[..., 1] - P[..., 1] * N[..., 0]
        offset = R0 * turn ** 2 / np.maximum(rho - tau, 1e-12) ** 3
        out = dict(peak=float(peak.max()), at=self.site(peak), K=float(K.max()), K_at=self.site(K),
                   support=float(support.min()), offset=float(offset.max()), rho_min=float(rho.min()),
                   diameter_sample=float(2 * np.linalg.norm(P, axis=-1).max()),
                   minimum_area=float(sn.min()), grid=self.label)
        if not np.isfinite(np.asarray(list(out[k] for k in ('peak','K','support','offset','rho_min')))).all():
            raise ArithmeticError('nonfinite actual surface')
        if details:
            return out, res, v, u, peak
        return out

    def tangent(self, c, v, u):
        ds, dt = self.apply(c, 1), self.apply(c, 2)
        dv = self.l[None, ..., None] * ds
        du = self.b[None, ..., None] * ds + self.m[None, ..., None] * dt
        return np.stack((dot(dv, v), (dot(dv, u) + dot(du, v)) / np.sqrt(2), dot(du, u)), axis=-1)

    def tangent_adjoint(self, y, v, u):
        a, b, c = np.moveaxis(y, -1, 0)
        dv = a[..., None] * v + (b / np.sqrt(2))[..., None] * u
        du = (b / np.sqrt(2))[..., None] * v + c[..., None] * u
        return (self.adjoint(self.l[None, ..., None] * dv + self.b[None, ..., None] * du, 1)
                + self.adjoint(self.m[None, ..., None] * du, 2))


def solve_direction(gs, obs, regularization, hot, iterations):
    s = gs[0].s
    weights = [np.sqrt(1 + hot * (z[4] / z[0]['peak']) ** 4) / np.sqrt(g.npoints * len(gs))
               for g, z in zip(gs, obs, strict=True)]
    diagonal = sum(g._diagonal for g in gs) / len(gs)
    scale = 1 / np.sqrt(diagonal + regularization ** 2)
    sizes = [g.npoints * 3 for g in gs]
    cut = np.r_[0, np.cumsum(sizes)]
    def mv(x):
        c = x.reshape(s.shape) * scale[..., None]
        parts = [(g.tangent(c, z[2], z[3]) * w[..., None]).ravel()
                 for g, z, w in zip(gs, obs, weights, strict=True)]
        return np.r_[*parts, (regularization * c).ravel()]
    def rmv(y):
        grad = regularization * y[cut[-1]:].reshape(s.shape)
        for i, (g, z, w) in enumerate(zip(gs, obs, weights, strict=True)):
            row = y[cut[i]:cut[i+1]].reshape((*g.point_shape, 3)) * w[..., None]
            grad += g.tangent_adjoint(row, z[2], z[3])
        return (grad * scale[..., None]).ravel()
    op = LinearOperator((int(cut[-1]) + s.size, s.size), matvec=mv, rmatvec=rmv, dtype=float)
    rhs = np.r_[*[-(z[1] * w[..., None]).ravel() for z, w in zip(obs, weights, strict=True)], np.zeros(s.size)]
    rng = np.random.default_rng(3951201)
    xx, yy = rng.normal(size=s.size), rng.normal(size=len(rhs))
    a, b = float(mv(xx) @ yy), float(xx @ rmv(yy))
    err = abs(a - b) / max(abs(a), abs(b), 1.)
    if err > 2e-11:
        raise ArithmeticError(('complete-six-chart-adjoint', err))
    emit('begin-complete-six-chart-linear-solve', unknowns=s.size, equations=len(rhs),
         regularization=regularization, hot=hot, iterations=iterations, adjoint_error=err)
    out = lsmr(op, rhs, atol=2e-9, btol=2e-9, maxiter=iterations, show=False)
    raw = out[0].reshape(s.shape) * scale[..., None]
    relative = float(np.linalg.norm(mv(out[0]) - rhs) / np.linalg.norm(rhs))
    normal = float(np.linalg.norm(rmv(mv(out[0]) - rhs)) / max(np.linalg.norm(rmv(rhs)), 1e-300))
    emit('actual-complete-six-chart-linear-direction', stop=int(out[1]), iterations=int(out[2]),
         relative_residual=relative, normal_relative_residual=normal,
         condition_estimate=float(out[6]), field_bound=s.value_bound(raw))
    return raw


def geometry_ok(rows, material, bound):
    return (np.isfinite(bound) and material['ratio'] > .0505
            and max(r['K'] for r in rows) < 2.69
            and min(r['support'] for r in rows) > .373
            and max(r['offset'] for r in rows) < .12
            and min(r['rho_min'] for r in rows) > .40
            and max(r['diameter_sample'] for r in rows) < 3.70)


def save(path, s, c):
    np.savez(path, c=c, spans=s.spans, modes=s.modes, time_degree=s.time_degree,
             roots=s.m.bs, metric='R395-original-angular-mean', parent='13b7ec9a-cooriented',
             phase_end=END, periodic=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True, type=Path)
    p.add_argument('--spans', type=int, default=24)
    p.add_argument('--modes', type=int, default=9)
    p.add_argument('--time-degree', type=int, default=3)
    p.add_argument('--radial', type=int, default=18)
    p.add_argument('--angles', type=int, default=60)
    p.add_argument('--phases', type=int, default=7)
    p.add_argument('--steps', type=int, default=3)
    p.add_argument('--iterations', type=int, default=120)
    p.add_argument('--observe', type=Path)
    p.add_argument('--warm', type=Path)
    o = p.parse_args(); o.out.mkdir(parents=True, exist_ok=True)
    s = Space(o.spans, o.modes, o.time_degree)
    c = np.zeros(s.shape)
    if o.warm:
        a = np.load(o.warm, allow_pickle=False)
        if (a['c'].shape != s.shape or not np.array_equal(a['roots'], s.m.bs)
                or str(a['metric']) != 'R395-original-angular-mean' or float(a['phase_end']) != END):
            raise ValueError('foreign fixed-g complete-waist warm start')
        c = a['c'].copy()
        emit('loaded-actual-complete-six-chart-parent', field=sha(c), path=o.warm.name)
    if o.observe:
        a = np.load(o.observe, allow_pickle=False)
        if a['c'].shape != s.shape or not np.array_equal(a['roots'], s.m.bs):
            raise ValueError('foreign complete-waist field')
        c = a['c']
        obs = Grid(s, o.radial + 17, o.angles + 31, o.phases + 6, .137, 'independent')
        emit('independent-complete-six-chart-field', field=sha(c), observation=obs.evaluate(c),
             material=s.material(c), C0_bound=s.value_bound(c), whole_continuous_proof=False)
        return
    gs = [Grid(s, o.radial + j, o.angles + k, o.phases + l, f, label)
          for j, k, l, f, label in ((0, 0, 0, .5, 'fit0'), (5, 13, 2, .231, 'fit1'),
                                   (11, 25, 4, .137, 'fit2'))]
    seam = max(float(np.max(abs(s.bs([0.], d) - s.bs([1.], d)))) for d in range(5))
    if seam > 1e-9:
        raise ArithmeticError(('periodic coefficient seam', seam))
    emit('complete-six-chart-start', field=sha(c), free=s.size, periodic_seam=seam,
         grids=[g.evaluate(c) for g in gs], material=s.material(c), old_H_is_free=True,
         source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    save(o.out / 'field-0.npz', s, c)
    accepted = 0
    for it in range(o.steps):
        obs = [g.evaluate(c, True) for g in gs]
        old = [z[0]['peak'] for z in obs]
        best = None; rejection = dict(metric=0, geometry=0)
        rejected_geometry = []
        for reg, hot in ((.001, 24.), (.02, 8.), (.15, 48.)):
            d = solve_direction(gs, obs, reg, hot, o.iterations)
            # A derivative fixture compares the complete metric Jacobian to
            # the actual perturbed positions on the same material grid.
            eps = 2e-5 / max(1., s.value_bound(d))
            if it == 0:
                plus = gs[0].evaluate(c + eps * d, True)[1]
                minus = gs[0].evaluate(c - eps * d, True)[1]
                analytic = gs[0].tangent(d, obs[0][2], obs[0][3])
                error = float(np.max(abs((plus - minus) / (2 * eps) - analytic)))
                emit('actual-six-chart-metric-differential', error=error,
                     signal=float(np.max(abs(analytic))))
                if error > 2e-7:
                    raise ArithmeticError('full metric differential')
            for alpha in (1., .7, .45, .27, .14, .07, .035, .015):
                y = c + alpha * d
                rows = [g.evaluate(y) for g in gs]
                if any(r['peak'] >= v * (1 - 1e-10) for r, v in zip(rows, old)):
                    rejection['metric'] += 1
                    continue
                material = s.material(y); bound = s.value_bound(y)
                if not geometry_ok(rows, material, bound):
                    rejection['geometry'] += 1
                    rejected_geometry.append(dict(alpha=alpha, C0_bound=bound,
                        K=max(r['K'] for r in rows), support=min(r['support'] for r in rows),
                        offset=max(r['offset'] for r in rows), rho=min(r['rho_min'] for r in rows),
                        D=max(r['diameter_sample'] for r in rows), material=material['ratio']))
                    continue
                score = max(r['peak'] for r in rows)
                if best is None or score < best[0]:
                    best = score, y, rows, material, bound, alpha, reg, hot
            if best is not None:
                break
        if best is None:
            emit('no-accepted-complete-six-chart-step', step=it + 1, old=old, rejections=rejection,
                 actual_rejected_geometry=rejected_geometry)
            break
        _, c, rows, material, bound, alpha, reg, hot = best
        accepted += 1
        save(o.out / ('field-%d.npz' % accepted), s, c)
        emit('accepted-complete-six-chart-step', step=accepted, field=sha(c), rows=rows,
             material=material, C0_bound=bound, alpha=alpha, regularization=reg, hot=hot,
             whole_continuous_proof=False)
    save(o.out / 'field.npz', s, c)
    emit('complete-six-chart-terminal', accepted=accepted, field=sha(c), material=s.material(c),
         rows=[g.evaluate(c) for g in gs], C0_bound=s.value_bound(c), whole_continuous_proof=False)


if __name__ == '__main__':
    main()
