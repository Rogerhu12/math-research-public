"""Actual sparse metric and principal-curvature contact steps on complete spacetime.

The original six charts, complete fixed metric and all time unknowns are kept.
Each curvature row is the derivative of a signed normal Rayleigh quotient
on the actual current surface. Trial eigenvectors choose new contact rows;
every proposed direction is then checked by the original nonlinear grids.
No finite observation in this numerical solver is a continuous certificate.
"""
import gc
import importlib.util
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


S = module('3f95_root_rolled_streamed_spacetime')
R, B = S.R, S.R.B


def actual_six(g, c, at):
    h, x, u = at
    answer = g.base[h, x, u].copy()
    for k, (a, b) in enumerate(B.JET):
        answer[k] += np.einsum('t,r,f,trfc->c',
            g.T[h], g.R[a][x], g.U[b][u], c, optimize=True)
    return answer


def coefficient_row(g, at, covectors):
    h, x, u = at
    out = np.zeros(g.s.shape)
    for k, v in covectors:
        a, b = B.JET[k]
        out += np.einsum('t,r,f,c->trfc',
                         g.T[h], g.R[a][x], g.U[b][u], v, optimize=True)
    return csr_matrix(out.reshape(1, -1))


def first(six):
    _, V, U, A, C, D = six
    cross = np.cross(V, U)
    area = float(np.linalg.norm(cross))
    if not area > 1e-12:
        raise ArithmeticError('singular actual tangent plane')
    n = -cross/area
    E, F, G = float(V@V), float(V@U), float(U@U)
    return V, U, A, C, D, n, E, F, G, area*area


def principal(six):
    V, U, A, C, D, n, E, F, G, det = first(six)
    p = 1/np.sqrt(E)
    q = -F*p/np.sqrt(det)
    r = 1/(np.sqrt(det)*p)
    change = np.array([[p, q], [0., r]])
    second = np.array([[n@A, n@C], [n@C, n@D]])
    values, vectors = np.linalg.eigh(change.T@second@change)
    return values, change@vectors


def reference_metric(six, g, at):
    _, x, u = at
    v = g.l[x, u]*six[1]
    w = g.b[x, u]*six[1]+g.m[x, u]*six[2]
    return np.array([[v@v-1., v@w], [v@w, w@w-1.]]), v, w


def curvature_functional(six, pq, sign):
    V, U, A, C, D, n, E, F, G, det = first(six)
    p, q = pq
    t = p*V+q*U
    H = p*p*A+2*p*q*C+q*q*D
    return float(sign*(n@H)/(t@t))


def curvature_covectors(six, pq, sign):
    V, U, A, C, D, n, E, F, G, det = first(six)
    p, q = pq/np.sqrt(E*pq[0]**2+2*F*pq[0]*pq[1]+G*pq[1]**2)
    t = p*V+q*U
    H = p*p*A+2*p*q*C+q*q*D
    k = float(n@H)
    av, au = float(V@H), float(U@H)
    alpha, beta = (G*av-F*au)/det, (E*au-F*av)/det
    cov = [(1, sign*(-alpha*n-2*k*p*t)),
           (2, sign*(-beta*n-2*k*q*t)),
           (3, sign*p*p*n), (4, sign*2*p*q*n), (5, sign*q*q*n)]
    return cov, float(sign*k), np.array([p, q])


def metric_covectors(six, g, at, direction, sign):
    _, x, u = at
    A, v, w = reference_metric(six, g, at)
    p, q = direction
    z = p*v+q*w
    cv = 2*sign*(p*g.l[x, u]+q*g.b[x, u])*z
    cu = 2*sign*q*g.m[x, u]*z
    return [(1, cv), (2, cu)], float(sign*(direction@A@direction))


def scores(g, c):
    # This is the same finite geometry as Grid.evaluate. All six jets enter
    # the curvature selection; the final nonlinear check remains authoritative.
    V, U, A, C, D = [g.base[..., k, :]+g.apply(c, k) for k in (1, 2, 3, 4, 5)]
    v = g.l[None, ..., None]*V
    w = g.b[None, ..., None]*V+g.m[None, ..., None]*U
    aa, bb, dd = B.dot(v, v)-1, B.dot(v, w), B.dot(w, w)-1
    metric = .5*(abs(aa+dd)+np.hypot(aa-dd, 2*bb))
    cross = np.cross(V, U)
    area = np.linalg.norm(cross, axis=-1)
    n = -cross/area[..., None]
    E, F = B.dot(V, V), B.dot(V, U)
    p = 1/np.sqrt(E); q = -F*p/area; r = 1/(area*p)
    l, m, k = B.dot(n, A), B.dot(n, C), B.dot(n, D)
    aa, bb, dd = p*p*l, p*(q*l+r*m), q*q*l+2*q*r*m+r*r*k
    curvature = .5*(abs(aa+dd)+np.hypot(aa-dd, 2*bb))
    return metric, curvature


def sites(g, values, threshold, per_chart=2):
    labels = np.asarray([j for j, x in g.labels])
    found = set()
    for h in range(len(g.h)):
        for j in range(6):
            xx = np.flatnonzero(labels == j)
            part = values[h, xx]
            count = min(per_chart, part.size)
            ids = np.argpartition(part.ravel(), part.size-count)[-count:]
            for i in ids:
                x, u = np.unravel_index(int(i), part.shape)
                if part[x, u] > threshold:
                    found.add((h, int(xx[x]), int(u)))
    return sorted(found)


class Contacts:
    def __init__(self, gs, c, cap):
        self.gs, self.c, self.cap = gs, c, cap
        self.metric, self.walls = {}, {}
        self.fixture_done = False

    def check(self, g, at, row, function):
        rng = np.random.default_rng(4271201)
        d = rng.normal(size=g.s.shape)*.0001
        y = actual_six(g, self.c, at)
        dy = actual_six(g, self.c+d, at)-y
        step = 2e-6/max(1., float(np.max(abs(dy))))
        finite = (function(y+step*dy)-function(y-step*dy))/(2*step)
        exact = float((row@d.ravel())[0])
        error = abs(finite-exact)/max(1., abs(finite), abs(exact))
        if error > 2e-6:
            raise ArithmeticError(('actual sparse contact derivative', finite, exact, error))
        return error

    def add(self, candidate):
        checks = []
        counts = [len(self.metric), len(self.walls)]
        for ig, g in enumerate(self.gs):
            metric_score, curvature_score = scores(g, candidate)
            for at in sites(g, metric_score, .55*float(metric_score.max())):
                current, trial = actual_six(g, self.c, at), actual_six(g, candidate, at)
                A = reference_metric(trial, g, at)[0]
                vals, dirs = np.linalg.eigh(A)
                active = np.flatnonzero(abs(vals) >= np.max(abs(vals))-1e-10)
                for k in active:
                    sign = 1. if vals[k] >= 0 else -1.
                    w = dirs[:, k]
                    cov, bias = metric_covectors(current, g, at, w, sign)
                    key = (ig, *at, sign, *np.round(np.outer(w, w).ravel(), 10))
                    row = coefficient_row(g, at, cov)
                    self.metric[key] = (row, bias)
                    if not self.fixture_done and len(checks) < 2:
                        f = lambda six: sign*float(w@reference_metric(six, g, at)[0]@w)
                        checks.append(self.check(g, at, row, f))
            for at in sites(g, curvature_score, self.cap-.04):
                current, trial = actual_six(g, self.c, at), actual_six(g, candidate, at)
                vals, dirs = principal(trial)
                active = np.flatnonzero(abs(vals) >= np.max(abs(vals))-1e-10)
                for k in active:
                    sign = 1. if vals[k] >= 0 else -1.
                    cov, value, pq = curvature_covectors(current, dirs[:, k], sign)
                    key = (ig, *at, sign, *np.round(np.outer(pq, pq).ravel(), 9))
                    row = coefficient_row(g, at, cov)
                    self.walls[key] = (row, value-self.cap)
                    if not self.fixture_done and len(checks) < 5:
                        checks.append(self.check(g, at, row,
                            lambda six: curvature_functional(six, pq, sign)))
            del metric_score, curvature_score
            gc.collect()
        if not self.fixture_done:
            if not checks:
                raise ArithmeticError('no actual contact derivative was checked')
            R.emit('actual-complete-contact-differentials', errors=checks,
                   whole_continuous_proof=False)
            self.fixture_done = True
        R.emit('actual-complete-contact-set', metric_rows=len(self.metric),
               curvature_rows=len(self.walls), added_metric=len(self.metric)-counts[0],
               added_curvature=len(self.walls)-counts[1], curvature_cap=self.cap)

    def price(self, newton, scale, material, gradient, peak):
        entries = list(self.metric.values())+list(self.walls.values())
        nmetric = len(self.metric)
        entries.append((csr_matrix(-gradient.reshape(1, -1)),
                        self.gs[0].s.material_floor+
                        getattr(self.gs[0].s,'material_headroom',.00015)-material))
        jac = vstack([x[0] for x in entries], format='csr')
        bias = np.asarray([x[1] for x in entries])
        n = len(bias)
        diagonal = np.broadcast_to(scale[..., None], self.c.shape).ravel()
        context = getattr(S.solve_direction, 'contact_riesz', None)
        if context is None:
            whitened = jac.multiply(diagonal)
            gram = (whitened@whitened.T).toarray()
            combine = lambda weights: diagonal**2*np.asarray(jac.T@weights).ravel()
            riesz_method = 'original-scalar-diagonal'
        else:
            gram, combine = context.contact_map(jac, self.c, scale)
            riesz_method = getattr(context,'method','actual-complete-normal-meridian-blocks')
        error = np.max(abs(gram-gram.T))/max(1., np.max(abs(gram)))
        if error > 3e-11:
            raise ArithmeticError(('actual Riesz Gram symmetry', error))
        norm = np.sqrt(np.maximum(np.diag(gram), 1e-22))
        normalizer = peak/np.median(norm[:nmetric])/norm
        green = gram*normalizer[None, :]
        newton_values = np.asarray(jac@newton.ravel()).ravel()
        marker = np.r_[np.ones(nmetric), np.zeros(n-nmetric)]
        A = np.column_stack((green, -green, newton_values, -marker))/peak
        A = np.vstack((A, np.r_[np.ones(2*n), 0., 0.]))
        objective = np.r_[np.full(2*n, 1e-5), 0., 1.]
        bounds = [(0., None)]*(2*n)+[(-1., 1.), (0., None)]
        R.emit('actual-complete-contact-pricing', rows=n, metric_rows=nmetric,
               unknowns=self.c.size, gram_symmetry=error, riesz_method=riesz_method)

        def propose(radius):
            out = linprog(objective, A_ub=A, b_ub=np.r_[-bias/peak, radius],
                          bounds=bounds, method='highs')
            if not out.success:
                R.emit('no-contact-lp-direction', radius=radius, status=int(out.status),
                       message=str(out.message))
                return None
            z = out.x
            weights = (z[:n]-z[n:2*n])*normalizer
            correction = combine(weights).reshape(self.c.shape)
            correction += float(z[-2])*newton
            return correction, float(z[-1]), float(z[-2])
        return propose


def solve_direction(gs, obs, c, regularization, hot, iterations):
    s = gs[0].s
    newton = S.solve_direction(gs, obs, c, regularization, hot, iterations)
    old = [z[0]['peak'] for z in obs]
    peak = max(old)
    diagonal = sum(g._diagonal for g in gs)/len(gs)
    scale = 1/np.sqrt(diagonal+regularization**2)
    material, gradient = getattr(s,'optimization_material',s.registration)(c, True)
    contacts = Contacts(gs, c, s.curvature_search-.006)
    contacts.add(c)
    best = None
    for exchange in range(3):
        price = contacts.price(newton, scale, material, gradient, peak)
        rejected = []
        for radius in (2., 12., 48.):
            proposal = price(radius)
            if proposal is None:
                continue
            direction, predicted, newton_weight = proposal
            for alpha in (1., .5, .25):
                candidate = c+alpha*direction
                rows = [g.evaluate(candidate) for g in gs]
                mm = s.material(candidate)
                accept = (all(row['peak'] < value*(1-1e-10)
                              for row, value in zip(rows, old, strict=True))
                          and R.geometry_ok(s, rows, mm))
                R.emit('actual-complete-contact-trial', exchange=exchange,
                       radius=radius, alpha=alpha, predicted=predicted,
                       newton_weight=newton_weight, peaks=[row['peak'] for row in rows],
                       curvature=max(row['K'] for row in rows),
                       material=mm['material_lower'],
                       weighted_all_O3_rms=mm['weighted_all_O3_rms'],
                       triple_lower=mm['triple_lower'], accepted_search=bool(accept),
                       whole_continuous_proof=False)
                score = max(row['peak'] for row in rows)
                if accept and (best is None or score < best[0]):
                    best = score, alpha*direction
                if alpha == 1.:
                    rejected.append((score, candidate))
        if best is not None:
            R.emit('selected-actual-complete-contact-direction', peak=best[0],
                   exchanges=exchange+1, field_bound=s.value_bound(best[1]))
            return best[1]
        if not rejected:
            break
        for _, candidate in sorted(rejected, key=lambda x:x[0])[:2]:
            contacts.add(candidate)
    R.emit('no-accepted-contact-direction-returning-actual-newton',
           metric_rows=len(contacts.metric), curvature_rows=len(contacts.walls))
    return newton


def fixture():
    """Check the new differential on actual nonzero fields in every chart."""
    s = B.Space(12, 5, 2)
    g = S.OriginalGrid(s, 9, 27, 4, .31, 'physical-differential-fixture')
    rng = np.random.default_rng(4271202)
    c = rng.normal(size=s.shape)*.00002
    contacts = Contacts([g], c, 2.695)
    metric_errors, curvature_errors = [], []
    for j in range(6):
        ids = [(abs(x-.37), k) for k, (jj, x) in enumerate(g.labels) if jj == j]
        ix = min(ids)[1]
        for ih in (0, len(g.h)-1):
            at = (ih, ix, (5*j+3*ih) % len(g.u))
            six = actual_six(g, c, at)
            values, directions = principal(six)
            for k in range(2):
                sign = 1. if values[k] >= 0 else -1.
                cov, value, pq = curvature_covectors(six, directions[:, k], sign)
                row = coefficient_row(g, at, cov)
                curvature_errors.append(contacts.check(g, at, row,
                    lambda q: curvature_functional(q, pq, sign)))
            A = reference_metric(six, g, at)[0]
            values, directions = np.linalg.eigh(A)
            for k in range(2):
                sign = 1. if values[k] >= 0 else -1.
                w = directions[:, k]
                cov, value = metric_covectors(six, g, at, w, sign)
                row = coefficient_row(g, at, cov)
                metric_errors.append(contacts.check(g, at, row,
                    lambda q: sign*float(w@reference_metric(q, g, at)[0]@w)))
    R.emit('actual-six-chart-contact-fixture', charts=6, phases=2,
           metric_functionals=len(metric_errors),
           curvature_functionals=len(curvature_errors),
           maximum_metric_error=max(metric_errors),
           maximum_curvature_error=max(curvature_errors),
           parent='original-complete-cooriented-13b',
           whole_continuous_proof=False)


if __name__ == '__main__':
    import sys
    if '--fixture' not in sys.argv:
        raise ValueError('Use the complete parent-selecting driver, or --fixture --out PATH.')
    fixture()
