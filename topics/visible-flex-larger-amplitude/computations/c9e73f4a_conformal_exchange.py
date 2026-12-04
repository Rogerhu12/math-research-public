"""Minimize the true closed isothermal angular oscillation with moving curvature directions."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.linalg import lstsq
from scipy.optimize import linprog

from bbc97128_conformal_radial import Graph, geom_rows, residual, summary
from bbc97128_federer_radial import evaluate, samples, screen, select_pairs
from bbc97128_polar_conformal import Polar
from bbc97128_radial_extrema import refine_extrema
from bbc97128_weak_cylindrical import CurvedRaw, SLOTS

BASE_SHA = '2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d'
WARM_SHA = '2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b'


def emit(stage, **fields):
    def encode(value):
        if isinstance(value, np.generic):
            return value.item()
        if isinstance(value, np.ndarray):
            return value.tolist()
        raise TypeError(f'cannot encode {type(value).__name__}')
    print(json.dumps(dict(stage=stage, **fields), default=encode), flush=True)


def geometry(g):
    report = geom_rows(g, True)
    report.update(refine_extrema(g, report))
    return report


def forms(g, t, u):
    """I, II and their changes in the source orthonormal basis, kept fixed in the variation."""
    X, S, V, SS, SV, VV = g.world_jets(t, u)
    X0, S0, V0, SS0, SV0, VV0 = [g.base.at(t, u, *s) for s in SLOTS]
    f, ft, fu, ftt, ftu, fuu = [g.design(t, u, *s) for s in SLOTS]
    dot = lambda v, w: np.sum(v*w, axis=0)
    ext = lambda x: x[..., None]
    E, F, G = dot(S, S), dot(S, V), dot(V, V)
    N = np.cross(V, S, axis=0)
    area = np.linalg.norm(N, axis=0)
    N /= area
    a, b, c = 1/np.sqrt(E), -F/(np.sqrt(E)*area), np.sqrt(E)/area
    def frame(l, m, n):
        l, m, n = [q.reshape(len(t), len(u), -1) for q in (l, m, n)]
        return np.stack([ext(a*a)*l, ext(a*b)*l + ext(a*c)*m,
                         ext(b*b)*l + ext(2*b*c)*m + ext(c*c)*n], axis=2).reshape(-1, 3, l.shape[-1])
    de = 2*(ext(dot(S, S0))*f + ext(dot(S, X0))*ft)
    df = ext(dot(V, S0) + dot(S, V0))*f + ext(dot(V, X0))*ft + ext(dot(S, X0))*fu
    dg = 2*(ext(dot(V, V0))*f + ext(dot(V, X0))*fu)
    ns = ext(dot(N, S0))*f + ext(dot(N, X0))*ft
    nv = ext(dot(N, V0))*f + ext(dot(N, X0))*fu
    dn_s = (ext(F)*nv - ext(G)*ns)/ext(area**2)
    dn_v = (ext(F)*ns - ext(E)*nv)/ext(area**2)
    dn = lambda q: ext(dot(S, q))*dn_s + ext(dot(V, q))*dn_v
    dl = dn(SS) + ext(dot(N, SS0))*f + 2*ext(dot(N, S0))*ft + ext(dot(N, X0))*ftt
    dm = dn(SV) + ext(dot(N, SV0))*f + ext(dot(N, S0))*fu + ext(dot(N, V0))*ft + ext(dot(N, X0))*ftu
    dn2 = dn(VV) + ext(dot(N, VV0))*f + 2*ext(dot(N, V0))*fu + ext(dot(N, X0))*fuu
    radius = np.linalg.norm(X, axis=0)
    dr = (ext(dot(X, X0)/radius)*f).reshape(-1, g.dim)
    return (radius.ravel(), dr, frame(dot(N, SS), dot(N, SV), dot(N, VV))[..., 0],
            frame(de, df, dg), frame(dl, dm, dn2))


def grid_bank(g):
    # Every world-source and graph knot is present (the source's physical curvature is C0).
    t = np.unique(np.r_[np.linspace(0, 1, 79), np.arange(g.j+1)/g.j, g.conformal_breaks,
                         np.linspace(0, .24, 35), 1-g.endcap.width/g.l, 1-g.endcap.width/(4*g.l)])
    u = np.linspace(0, np.pi/2, 49)
    grids = [(t[i:i+4], u) for i in range(0, len(t), 4)]
    for location in np.unique(g.active_extrema[:, 0]):
        grids.append((np.array([location]), g.active_extrema[g.active_extrema[:, 0] == location, 1]))
    stations = sum(len(tt)*len(uu) for tt, uu in grids)
    bank, start = None, 0
    for tt, uu in grids:
        chunk = forms(g, tt, uu)
        if bank is None:
            bank = [np.empty((stations,)+a.shape[1:]) for a in chunk]
        stop = start + len(chunk[0])
        for full, part in zip(bank, chunk):
            full[start:stop] = part
        start = stop
    return bank


def top_direction(q):
    ang = .5*np.arctan2(2*q[:, 1], q[:, 0] - q[:, 2])
    a, b = np.cos(ang), np.sin(ang)
    weights = np.column_stack((a*a, 2*a*b, b*b))
    return np.einsum('ij,ij->i', weights, q), weights


def transfer(source, warm, resume_sha=None):
    expected = resume_sha or WARM_SHA
    if hashlib.sha256(source.read_bytes()).hexdigest() != BASE_SHA or hashlib.sha256(warm.read_bytes()).hexdigest() != expected:
        raise ValueError('wrong actual starting geometry')
    data = json.loads(warm.read_text())
    if data['source_sha256'] != BASE_SHA or bool(data.get('free_cardinal', False)) != bool(resume_sha):
        raise ValueError('wrong graph metadata')
    base = CurvedRaw(source)
    k, knots = data['modes'], data['meridian_internal_knots']
    make = lambda v: Graph(base, k, v, knots, True)
    if resume_sha:
        new = make(np.asarray(data['coefficients']))
        emit('resume_actual_geometry', source=BASE_SHA, shape=expected, coefficients=new.dim)
        return make, new
    old = Graph(base, k, data['coefficients'], knots)
    new = make(np.r_[old.z, 0., 0.])
    t, u = np.linspace(0, 1, 21), np.linspace(0, np.pi/2, 25)
    change = [float(abs(old.at(t, u, *s)-new.at(t, u, *s)).max()) for s in SLOTS]
    if max(change) > 1e-11:
        raise ArithmeticError('waist extension changed the warm geometry')
    emit('warm_transfer', source=BASE_SHA, shape=WARM_SHA, six_jets=change)
    return make, new


class Model:
    def __init__(self, g, r, J, geo, trust, target):
        self.g, self.r, self.J, self.geo = g, r, J, geo
        self.trust, self.target, self.D = trust, target, geo['D_sample']
        self.n = g.dim
        self.groups = np.minimum(11, np.arange(len(r))*12//len(r))
        self.size = self.n+14   # shape, diameter, 12 band epigraphs, global epigraph
        self.rows, self.rhs = [], []
        self.radius, self.dr, self.B, self.dG, self.dB = grid_bank(g)
        data = samples(g)
        ids, _ = select_pairs(data, .1015*self.D, self.D)
        self.phi, self.dphi, _, _ = evaluate(data, ids, .1*self.D, jac=True)
        _, cap, _ = geom_rows(g, grid=(np.array([1.]), np.array([0.])))
        gap, dgap = g.material_pair()
        self.add(-dgap, .200004, gap-.200004*self.D)
        self.add(np.zeros(self.n), -1, self.D-2*cap[0])
        self.add(np.zeros(self.n), float(cap[2]), target-self.D*cap[2])
        for group in range(12):
            row = np.zeros(self.size)
            row[self.n+1+group] = 1.
            row[-1] = -1.
            self.rows.append(row)
            self.rhs.append(0.)
        self.seen = set()
        self.direction_cuts = 0

    def add(self, shape, diameter, rhs):
        self.rows.append(np.r_[shape, diameter, np.zeros(13)])
        self.rhs.append(float(rhs))

    def separate(self, x):
        z, dd = x[:self.n], x[self.n]
        n0 = len(self.rows)
        # Add the exact worst tangent direction for both symmetric matrix pencils.
        # Principal directions of the source alone omit rotated trial eigenvectors.
        db, dg = self.dB@z, self.dG@z
        for sign in (-1, 1):
            lhs = sign*(self.D*(self.B+db) + dd*self.B) - self.target*dg
            peak, weights = top_direction(lhs)
            for i in np.argsort(peak)[-30:]:
                if peak[i] <= self.target + 1e-7:
                    continue
                w = weights[i]
                match = ('matrix', sign, int(i), *np.round(w, 8))
                if match in self.seen:
                    continue
                self.seen.add(match)
                B0 = w@self.B[i]
                self.add(w@(sign*self.D*self.dB[i]-self.target*self.dG[i]),
                         sign*B0, self.target-sign*self.D*B0)
                self.direction_cuts += 1
        # Bound physical curvature change even where the two source eigenvalues are close.
        # d(g^{-1/2} II g^{-1/2}) = dII - (dI II + II dI)/2 in this fixed frame.
        def anticommutator(G, B):
            return np.column_stack((G[:, 0]*B[:, 0] + G[:, 1]*B[:, 1],
                                    .5*((G[:, 0]+G[:, 2])*B[:, 1] + (B[:, 0]+B[:, 2])*G[:, 1]),
                                    G[:, 2]*B[:, 2] + G[:, 1]*B[:, 1]))
        delta_op = self.D*(db - anticommutator(dg, self.B)) + dd*self.B
        for sign in (-1, 1):
            peak, weights = top_direction(sign*delta_op)
            for i in np.argsort(peak)[-20:]:
                if peak[i] < 1.6+1e-7:
                    continue
                w = weights[i]
                key = ('bending', sign, int(i), *np.round(w, 8))
                if key in self.seen:
                    continue
                self.seen.add(key)
                B = self.B[i:i+1]
                coupling = anticommutator(self.dG[i].T, B).T
                self.add(sign*self.D*(w@(self.dB[i]-coupling)), sign*w@B[0], 1.6)
        radial = 2*(self.radius+self.dr@z) - (self.D+dd)
        # Normal-chord denominator stays fixed at the baseline during differentiation.
        phi = self.phi + self.dphi@z - (1-self.phi)*dd/self.D
        for name, values in [('radius', radial), ('chord', -phi)]:
            for i in np.argsort(values)[-25:]:
                key = (name, int(i))
                if values[i] < 4e-8 or key in self.seen:
                    continue
                self.seen.add(key)
                if name == 'radius':
                    self.add(2*self.dr[i], -1, self.D-2*self.radius[i])
                else:
                    self.add(-self.dphi[i], (1-self.phi[i])/self.D, self.phi[i])
        pred = self.r + self.J@z
        hi, lo = pred.argmax(axis=1), pred.argmin(axis=1)
        osc = np.ptp(pred, axis=1) - x[self.n+1+self.groups]
        for i in np.argsort(osc)[-55:]:
            key = ('metric', int(i), int(hi[i]), int(lo[i]))
            if osc[i] < 3e-9 or key in self.seen:
                continue
            self.seen.add(key)
            self.add(self.J[i, hi[i]]-self.J[i, lo[i]], 0, self.r[i, lo[i]]-self.r[i, hi[i]])
            self.rows[-1][self.n+1+self.groups[i]] = -1.
        return len(self.rows)-n0

    def solve(self):
        scale = self.trust
        factors = np.r_[np.full(self.n, scale), .015*self.D, np.full(13, .01)]
        obj = np.r_[np.zeros(self.n+1), np.full(12, .35/12), .65]
        bnds = [(-1., 1.)]*(self.n+1) + [(0., None)]*13
        self.separate(np.zeros(self.size))
        for iteration in range(32):
            A = np.asarray(self.rows)*factors
            b = np.asarray(self.rhs)
            norm = np.maximum(abs(A).max(axis=1), 1e-8)
            ans = linprog(obj, A_ub=sparse.csr_matrix(A/norm[:, None]), b_ub=b/norm,
                          bounds=bnds, method='highs', options={'primal_feasibility_tolerance': 2e-8,
                                                               'dual_feasibility_tolerance': 2e-8})
            if not ans.success:
                return None, dict(message=ans.message, rows=len(b), separation=iteration)
            x = ans.x*factors
            count = self.separate(x)
            if not count or iteration == 31:
                z, dd = x[:self.n], x[self.n]
                db, dg = self.dB@z, self.dG@z
                pencil = max(float(top_direction(sign*(self.D*(self.B+db)+dd*self.B)
                                                  - self.target*dg)[0].max()-self.target) for sign in (-1, 1))
                proposed = self.r+self.J@z
                # A finite separation budget can leave the trial predictor unfinished.
                # Its actual geometry and chart must still pass the same nonlinear merit.
                return x, dict(rows=len(b), separation=iteration, direction_cuts=self.direction_cuts,
                               pending_cuts=count, sampled_linear_matrix_excess=pencil,
                               model_osc=float(np.ptp(proposed, axis=1).max()), dD=float(dd),
                               model_fraction=float(np.ptp(proposed, axis=1).max()/np.ptp(self.r, axis=1).max()))

    def exchange(self, trial, state, delta):
        # Linearize at the actual violating trial, carrying its eigenvector, budget and station
        # back into the current subproblem. Retain a feasible source when its curvature permits.
        actual_D = state['D_sample']
        increment_D = actual_D-self.D
        added = 0
        for sign, (t, u, _) in zip((-1, 1), state['adaptive_maxima'][1:]):
            _, _, B, dG, dB = forms(trial, np.array([t]), np.array([u]))
            curv, weights = top_direction(sign*B)
            k = curv[0]
            if actual_D*k < self.target-.035:
                continue
            w = weights[0]
            row = w@(sign*actual_D*dB[0] - actual_D*k*dG[0])
            bound = self.target - actual_D*k + row@delta + k*increment_D
            if self.geo['kD'] <= self.target:
                bound = max(0., bound)
            self.add(row, k, bound)
            added += 1
        return added


def diagnostics(r, J):
    A = J.reshape(-1, J.shape[-1])
    b = -r.ravel()
    scales = np.maximum(np.linalg.norm(A, axis=0), 1e-12)
    coef, _, rank, sv = lstsq(A/scales, b, cond=1e-9)
    rem = r + J@(coef/scales)
    emit('free_tangent_range', rank=int(rank), columns=A.shape[1],
         min_relative_sv=float(sv[-1]/sv[0]), metric=summary(r), remainder=summary(rem),
         unbounded_maximum_coefficient=float(abs(coef/scales).max()))


def save(out, g, step):
    data = dict(reader='Graph', source_sha256=BASE_SHA, modes=g.modes, coefficients=g.z.tolist(),
                meridian_internal_knots=g.conformal_breaks.tolist(), free_cardinal=True)
    file = out/f'shape{step}.json'
    file.write_text(json.dumps(data, sort_keys=True)+'\n')
    return hashlib.sha256(file.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('warm', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--steps', type=int, default=12)
    parser.add_argument('--harmonics', type=int, default=32)
    parser.add_argument('--factor', type=int, default=3)
    parser.add_argument('--trust', type=float, default=.0018)
    parser.add_argument('--resume-sha', default=None)
    parser.add_argument('--start-step', type=int, default=0)
    parser.add_argument('--check-only', action='store_true')
    args = parser.parse_args()
    if not 0 <= args.start_step < args.steps:
        parser.error('start-step must lie in the original total-step schedule')
    if bool(args.resume_sha) != bool(args.start_step):
        parser.error('resuming requires both a nonzero start-step and an exact saved shape SHA')
    make, g = transfer(args.source, args.warm, args.resume_sha)
    if args.check_only:
        check_derivative(make, g)
        return
    args.out.mkdir(parents=True, exist_ok=True)
    geo = geometry(g)
    geo.update(screen(g, geo['D_sample'], True))
    check_derivative(make, g)
    best = None
    for count in range(args.start_step, args.steps):
        _, _, r, J = residual(g, args.harmonics, args.factor, True)
        met = summary(r)
        if count == args.start_step:
            diagnostics(r, J)
            initial_sha = save(args.out, g, count)
            if geo['kD'] <= 10 and geo['delta_over_D'] >= .2 and geo['phi_normalized_min'] >= 0.:
                best = (met['conformal_peak'], count, initial_sha)
        # The design iterates do not index the eventual physical time family. Allow
        # a temporary .09 curvature excess and restore it during the final third.
        phase = min(1., max(0., 3.*count/max(1, args.steps-1)-1.))
        target = max(9.982 + .09*(1.-phase), geo['kD']-.075)
        merit = lambda m, h: (m['conformal_peak']+.25*m['angular_RMS']
                              + .024*max(0., h['kD']-target)
                              + .16*max(0., .200004-h['delta_over_D'])
                              + .03*max(0., -h.get('phi_normalized_min', 0.)))
        initial = merit(met, geo)
        trust = args.trust
        selected = None
        emit('source', iteration=count, target=target, metric=met, geometry=geo)
        model = Model(g, r, J, geo, trust, target)
        for attempt in range(4):
            model.trust = trust
            x, status = model.solve()
            emit('curvature_matrix_program', attempt=attempt, trust=trust, **status)
            if x is None:
                # Smaller coefficient boxes cannot repair linear primal infeasibility.
                # Permit the current curvature, then enforce a genuine restoration later.
                if target < geo['kD']:
                    target = geo['kD']+.002
                    model = Model(g, r, J, geo, trust, target)
                    continue
                break
            trials = []
            for alpha in (1., .5, .25, .125, .0625, .03125):
                displacement = alpha*x[:g.dim]
                obj = make(g.z+displacement)
                h = geometry(obj)
                # A real violation supplies a corrected trial-tangent cut even if
                # the preceding source SPD pencil has no positive eigenvalue.
                inserted = model.exchange(obj, h, displacement) if h['kD'] > target+.003 else 0
                if h['kD'] > max(target+.09, geo['kD']+.03) or h['delta_over_D'] < .19995:
                    trials.append(dict(alpha=alpha, kD=h['kD'], new_cuts=inserted))
                    continue
                mr = summary(residual(obj, args.harmonics, args.factor, False)[2])
                if merit(mr, h) < initial-1e-8:
                    h.update(screen(obj, h['D_sample'], True))
                    value = merit(mr, h)
                    if value < initial-1e-8 and h['phi_normalized_min'] >= -.002:
                        if selected is None or value < selected[0]:
                            selected = value, obj, h, mr
                trials.append(dict(alpha=alpha, kD=h['kD'], new_cuts=inserted, **mr))
                if selected is not None and alpha <= .5:
                    break
            emit('actual_trials', attempt=attempt, data=trials)
            if selected is not None:
                break
            trust *= .55
        del model
        if selected is None:
            emit('physical_step_stalled', iteration=count)
            break
        _, g, geo, met = selected
        sha = save(args.out, g, count+1)
        feasible = bool(geo['kD'] <= 10 and geo['delta_over_D'] >= .2 and geo['phi_normalized_min'] >= 0.)
        if feasible and (best is None or met['conformal_peak'] < best[0]):
            best = (met['conformal_peak'], count+1, sha)
        emit('accepted', iteration=count+1, sha=sha, sampled_feasible=feasible, metric=met, geometry=geo)
    for label, obj in [('last', g)] + ([] if best is None else [('best_sampled_feasible', make(np.array(json.loads(
            (args.out/f'shape{best[1]}.json').read_text())['coefficients']))) ]):
        p = Polar(obj, max(42, args.harmonics+6), max(5, args.factor+1))
        p.solve()
        h = geometry(obj)
        h.update(screen(obj, h['D_sample'], True))
        emit('independent', state=label, best=best, chart=p.audit(), geometry=h)


def check_derivative(make, g):
    # Compare directional curvature using a fixed native tangent vector at all three shapes.
    t, u, eps = np.array([.085714285714, .41]), np.array([.221, .899]), 1e-7
    rng = np.random.default_rng(26564)
    z = rng.normal(size=g.dim)
    z /= abs(z).max()
    _, _, B, dG, dB = forms(g, t, u)
    S, V = g.at(t, u, 1, 0), g.at(t, u, 0, 1)
    E, F = np.sum(S*S, axis=0), np.sum(S*V, axis=0)
    area = np.linalg.norm(np.cross(V, S, axis=0), axis=0)
    y = .6/np.sqrt(E) - .8*F/(np.sqrt(E)*area)
    v = .8*np.sqrt(E)/area
    w = np.array([.36, .96, .64])
    k = B@w
    def normal_curv(obj):
        _, S, V, SS, SV, VV = obj.world_jets(t, u)
        N = np.cross(V, S, axis=0)
        N /= np.linalg.norm(N, axis=0)
        return (np.sum(N*(SS*y*y+2*SV*y*v+VV*v*v), axis=0)
                /np.sum((S*y+V*v)**2, axis=0)).ravel()
    fd = (normal_curv(make(g.z+eps*z))-normal_curv(make(g.z-eps*z)))/(2*eps)
    prediction = (dB@z)@w - k*((dG@z)@w)
    err = float(np.max(abs(fd-prediction))/max(1., np.max(abs(fd))))
    emit('full_normal_curvature_derivative', relative=err)
    if err > 1e-6:
        raise ArithmeticError('off-eigenvector curvature derivative failed')


if __name__ == '__main__':
    main()
