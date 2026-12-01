"""Pull back metric, curvature and ordered-contact derivatives through the same chord and area root."""
from types import SimpleNamespace
import numpy as np
from scipy.optimize import linprog

from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import weights
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bracket
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import TerminalArc


def time_weights(nodes, t):
    e, h = bracket(nodes, t)
    w = np.zeros(3 * len(nodes) - 2)
    w[3*e:3*e+4] = weights(h)
    return w


def profiles(nodes, active):
    # Pivot at the terminal frame and the other attained peaks. These are
    # independent changes of physical cubic controls, with a common initial zero.
    span = []
    for t in [1., *active]:
        if t <= 0:
            continue
        v = time_weights(nodes, float(t))
        v[0] = 0.
        for old in span:
            v -= (v @ old) * old
        length = np.linalg.norm(v)
        if length > 2.e-5:
            span.append(v / length)
    return np.stack(span)


class RootDifferential:
    def __init__(self, op, time, pair):
        root_shell = op.shell
        mesh = root_shell.mesh
        pos = {tuple(label): i for i, label in enumerate(mesh.labels)}
        i, j = [pos[tuple(label)] for label in pair]
        self.chord_row = (root_shell.B[j, 0] - root_shell.B[i, 0]) / np.linalg.norm(op.chord)
        self.e = op.e
        self.perp = op.perp
        self.gain = op.gain
        self.lam, rec = op.at(time)
        self.linear = np.eye(3) + (self.lam - 1.) * self.perp
        self.inverse = np.eye(3) + (1./self.lam - 1.) * self.perp
        root = rec['root']
        edge, h = bracket(root_shell.nodes, time)
        T = np.einsum('a,anij->nij', weights(h), op.cubic[edge], optimize=True)
        N = np.cross(T[:, 0], T[:, 1])
        c = N @ self.e
        s = np.sqrt(np.sum(np.cross(N, self.e)**2, axis=1) + (root*c)**2 + op.epsilon**2)
        w = op.rule.w
        derivative = float(w @ (s + (root*c)**2/s))
        if not derivative > 0:
            raise ArithmeticError('singular positive area derivative')
        fac = -root*w/(derivative*s)
        dN = fac[:, None] * (N + ((root**2-1.)*c)[:, None]*self.e)
        dc = (fac*(root**2-1.)*c) @ N
        B = root_shell.B[op.rule.ids, 1:3]
        self.root_local = B[:, 0].T @ np.cross(T[:, 1], dN) + B[:, 1].T @ np.cross(dN, T[:, 0])
        self.root_end = np.outer(self.chord_row, self.perp @ dc)

    def pull(self, J):
        loc = J[:-3] @ self.linear
        A = self.inverse @ J[-3:]
        scalar = self.gain * np.sum(A*self.perp)
        direct_axis = (1.-self.lam)*self.perp @ ((A+A.T) @ self.e)
        end = np.outer(self.chord_row, direct_axis) + scalar*self.root_end
        return loc + scalar*self.root_local, end


def physical_rows(sh, op, time, pull):
    m = sh.mesh
    m.select(time)
    c = op.coefficients(sh, time)
    record, pack = m.sample(np.stack((c, np.zeros_like(c))), 1., sh.tau)
    record = dict(record, geometric_time=time)
    moment = [np.stack(tab.moments(time, m.seed, c[-6:].ravel(), c[:-6]), axis=1)
              for tab in m.short.tables]
    # Flattening this augmented dictionary gives three raw position coordinates
    # of the CURRENT transformed observer. Its last 3x3 coefficient block
    # differentiates any common linear map. All three measured residuals are
    # invariant under translations, so its choice of origin drops out here.
    basis = np.concatenate((sh.B, pack[0]), axis=2)
    bsmall = [np.concatenate((b, y), axis=2) for b, y in zip(sh.small, moment, strict=True)]
    info = SimpleNamespace(mesh=m, B=basis, Bshort=bsmall, radius_for_observation=sh.tau)
    quantities = [(k, v, J) for k, v, J in TerminalArc.cuts(info, pack, record, moment, 1.) if k in (0, 1, 2)]
    # TerminalArc uses the last integral table for a close pair. Present each
    # other physical quadrature rule in that slot to retain its own two orders.
    for j in range(len(moment)-1):
        one = SimpleNamespace(mesh=m, B=basis, Bshort=[bsmall[j]], radius_for_observation=sh.tau)
        quantities.extend((k, v, J) for k, v, J in TerminalArc.cuts(one, pack, record, [moment[j]], 1.) if k == 2)
    tangents = m.W @ pack[0][:, 1:3]
    eigen, vec = np.linalg.eigh(tangents @ tangents.transpose(0, 2, 1))
    for i in np.argsort(eigen[:, 0])[:5]:
        a = vec[i, :, 0] @ m.W[i]
        J = -2.*np.outer(a @ basis[i, 1:3], a @ pack[0][i, 1:3])
        quantities.append((3, float(1.-eigen[i, 0]), J))
    for k, value, J in quantities:
        local, end = pull.pull(J)
        yield k, value, local, end


def direction(shells, op, pair, active, current, trust, round_id):
    active = sorted(set(float(t) for t in active if t > 0.))
    P = profiles(shells[0].nodes, active)
    P_end = P[:, -1, None, None]
    rows, tags, values, times = [], [], [], []
    for t in active:
        pull = RootDifferential(op, t, pair)
        local = (P @ time_weights(shells[0].nodes, t))[:, None, None]
        for sh in shells:
            for k, v, J, M in physical_rows(sh, op, t, pull):
                rows.append((local*J + P_end*M).ravel())
                values.append(v)
                tags.append(k)
                times.append(t)
    mat = np.asarray(rows)
    tags, values = np.asarray(tags), np.asarray(values)
    scale = np.maximum(current, 1.e-6)
    slopes = mat / scale[tags, None]
    levels = values / scale[tags]
    # Include different times and both physical grids in the descent space.
    chosen = []
    for k in range(4):
        ids = np.flatnonzero(tags == k)
        for j in ids[np.argsort(-levels[ids])[:9]]:
            chosen.append(j)
        for t in active:
            sub = ids[np.array(times)[ids] == t]
            if len(sub):
                chosen.append(sub[np.argmax(levels[sub])])
    # Each generator is a single genuine Cartesian perturbation. Column scaling
    # tempers the large Hessians of small patches before selecting directions.
    sensitivity = np.maximum(1., np.max(np.abs(slopes), axis=0))
    bank = []
    for j in dict.fromkeys(chosen):
        v = -slopes[j] / sensitivity**2
        vnorm = np.max(np.abs(v))
        if vnorm > 1.e-16:
            bank.append(v/vnorm)
    if not bank:
        return None, dict(rows=len(tags), reason='zero true physical differential')
    bank = np.stack(bank)
    D = slopes @ bank.T
    m = len(bank)
    A = np.zeros((len(tags)+1, 2*m+4))
    A[:-1, :m] = D
    A[:-1, m:2*m] = -D
    A[np.arange(len(tags)), 2*m+tags] = -1.
    A[-1, :2*m] = 1.
    cost = np.r_[np.full(2*m, 1.e-7), [1., .045, .075, .035]]
    # e[0] is always the worst fixed-g operator error. Geometry and the lower
    # eigenvalue have separate budgets so one clipped quantity cannot vanish.
    cap = [1.00001, 1.003, 1.003, 1.0015]
    solution = linprog(cost, A_ub=A, b_ub=np.r_[-levels, trust],
                       bounds=[(0., trust)]*(2*m)+[(0., u) for u in cap], method='highs')
    meta = dict(rows=len(tags), directions=m, frame_count=len(P),
                times=active, status=int(solution.status), message=solution.message,
                source='implicit area and chord of the same position and both short-moment rules')
    if not solution.success:
        return None, meta
    small = ((solution.x[:m]-solution.x[m:2*m]) @ bank).reshape(len(P), *op.q.shape[1:])
    step = np.einsum('pf,pkd->fkd', P, small, optimize=True)
    meta.update(max_control=float(np.max(np.abs(step))),
                predicted=(solution.x[2*m:]*scale).tolist())
    return step, meta
