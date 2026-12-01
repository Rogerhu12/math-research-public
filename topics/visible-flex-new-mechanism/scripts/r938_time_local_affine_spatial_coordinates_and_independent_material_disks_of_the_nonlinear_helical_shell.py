"""Cartesian shape changes in the current physical helical coordinates and in the original material charts."""
import numpy as np
from scipy.optimize import linprog
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import (
    Moments, columns, frames)
from r938_shared_cartesian_jets_at_the_three_attained_times_of_the_nonlinear_helical_shell import WholePath, time_weights


def weights(t, windows):
    normalized = (float(t) - windows[:, 0]) / windows[:, 1]
    return np.maximum(0., 1. - normalized*normalized)**4


class SpatialPath(WholePath):
    def install_spatial(self, coefficients, labels, radius, windows):
        self.previous_coefficients = coefficients
        self.previous_material = self.B
        self.previous_short = self.Bshort
        self.temporal_supports = np.asarray(windows, dtype=float)
        if np.any(weights(0., self.temporal_supports)) or np.any(weights(1., self.temporal_supports)):
            raise ValueError('the full two physical endpoint fields must be unchanged')
        disks = frames(labels)
        # The current XYZ coordinates supply three global columns. Retain the material
        # coordinate columns and disk functions separately, but omit rigid translation.
        def local(material):
            return columns(material, disks, radius)[:, :, 1:]
        self.local = local(self.mesh.material)
        self.local_short = [base.reduce(local(base.raw)) for base, _ in self.short]
        self.width = 3 + self.local.shape[2]

    def current(self, e, h):
        t, phys, y, short = self.at(e, h)
        w = time_weights(phys, self.windows)
        z = np.einsum('i,ijk->jk', w, self.previous_coefficients)
        return t, phys, y + self.previous_material @ z, [
            p + b @ z for p, b in zip(short, self.previous_short, strict=True)]

    def observe(self, e, h, controls, derivatives=False):
        t, phys, y, short = self.current(e, h)
        weights_now = weights(phys, self.temporal_supports)
        moving = np.any(weights_now)
        if moving:
            d = np.einsum('i,ijk->jk', weights_now, controls)
            a, b = d[:3], d[3:]
            actual = y + y @ a + self.local @ b
            measured = [p + p @ a + c @ b for p, c in zip(short, self.local_short, strict=True)]
        else:
            actual, measured = y, short
        m = self.mesh
        previous = m.short.tables
        try:
            m.phase = t
            m.fields = {(t, m.seed): actual}
            m.primitives = {t: actual}
            m.cache = m.actual_key = m.derivative_key = m.frenet_key = m.registration_key = None
            m.short.tables = [Moments(x) for x in measured]
            record, packet = m.sample(self.zero, 1., self.radius_for_observation)
            row = dict(record, time=phys, geometric_time=t, physical_time=phys, edge=int(e), fraction=float(h))
            if t == 1.:
                row['both_parities'] = m.parity(packet)
            cuts = []
            if moving and derivatives:
                self.B = np.concatenate((y, self.local), axis=2)
                self.Bshort = [np.concatenate((p, c), axis=2) for p, c in zip(short, self.local_short, strict=True)]
                cuts = [(family, value, gradient, weights_now) for family, value, gradient
                        in self.cuts(packet, row, measured, 1.) if family < 3]
            return row, cuts
        finally:
            m.short.tables = previous
            m.phase = m.cache = m.actual_key = m.derivative_key = m.frenet_key = m.registration_key = None


def choose_direction(cuts, peaks, trust, family, limit):
    if not cuts:
        return None, dict(status='no active shape rows')
    n_window = len(cuts[0][3])
    n_scalar = cuts[0][2].shape[0]
    dim = n_scalar*3
    # Select columns by their largest normalized derivative at genuinely active
    # rows. All nine entries of every active ambient matrix remain available.
    influence = np.zeros((n_window, dim))
    for k, value, gradient, w in cuts:
        np.maximum(influence, w[:, None]*np.abs(gradient.ravel())[None, :]/peaks[k]
                   * (value/peaks[k])**4, out=influence)
    selected = set(np.argsort(-influence.ravel())[:limit])
    for j in range(n_window):
        selected.update(j*dim+i for i in range(9) if influence[j, i] > 0)
    indices = np.array(sorted(i for i in selected if influence.ravel()[i] > 0), dtype=int)
    if not len(indices):
        return None, dict(status='all physical directional derivatives zero')
    ids, coords = np.divmod(indices, dim)
    rows = np.zeros((len(cuts), len(indices)+3))
    rhs = np.empty(len(cuts))
    for i, (k, value, gradient, w) in enumerate(cuts):
        rows[i, :-3] = w[ids]*gradient.ravel()[coords]/peaks[k]
        rows[i, len(indices)+k] = -1.
        rhs[i] = -value/peaks[k]
    scale = np.maximum(1., np.max(abs(rows[:, :-3]), axis=0))
    rows[:, :-3] /= scale
    costs = np.ones(3)
    costs[family] = 2.5
    solver = linprog(np.r_[np.zeros(len(indices)), costs], A_ub=rows, b_ub=rhs,
                     bounds=[(-trust, trust)]*len(indices) + [(0.,1.001)]*3, method='highs')
    info = dict(status=int(solver.status), message=solver.message, active_columns=len(indices), rows=len(cuts))
    if not solver.success:
        return None, info
    out = np.zeros(n_window*dim)
    out[indices] = solver.x[:-3]/scale
    info.update(predicted=(solver.x[-3:]*peaks).tolist(), maximum=float(abs(out).max()))
    return out.reshape(n_window, n_scalar, 3), info
