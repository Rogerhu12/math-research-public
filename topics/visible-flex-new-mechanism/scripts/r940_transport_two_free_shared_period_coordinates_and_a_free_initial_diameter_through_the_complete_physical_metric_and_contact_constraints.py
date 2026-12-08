"""Derivatives for a common moving marked conformal class and the original initial diameter scale."""
import numpy as np
from scipy.sparse import csr_matrix, hstack
import covector_rows as geometry
from coupled_quotient import physical
from return_jets import invariants
from shared_periods import SharedShapeReturn
from scaled_waves import physical_weights


class ReleasedStation:
    """Coefficient order is the old entire world/material block, the two shared period entries, and initial scale."""
    def __init__(self, station, absolute_invariants):
        self.source = station
        self.shared = SharedShapeReturn(station, absolute_invariants)
        self.t = station.t
        self.b = station.b
        self.nt = station.nt

    def columns(self, z):
        W, V = self.source.columns(z)
        return W, np.concatenate([V, self.shared.common_columns(z)], axis=2)

    def local_world(self, J, diameter=None):
        J = np.atleast_2d(J)
        if diameter is None:
            diameter = np.zeros(len(J))
        return hstack([physical(J[:, :-2], self.t, self.nt, self.b.size), csr_matrix(J[:, -2:]),
                       csr_matrix(np.asarray(diameter).reshape(-1, 1))], format='csr')

    def contacts(self, sites, cap, endpoint):
        # The contact kernel can evaluate the real combined columns only at its retained support sites.
        previous = geometry.world_columns
        try:
            geometry.world_columns = lambda st, z, base: self.columns(z)
            value, J = geometry.geometric_rows(self.source, sites, self.b, cap, endpoint)
        finally:
            geometry.world_columns = previous
        # At scale=1 the ratio r/r0 multiplies each unshifted curvature or normal-chord residual.
        # The base source uses 60 eigenvalues, 60 ordered pairs for each of the two normal signs.
        length = 180 if not endpoint else 220 if endpoint < 0 else 181
        if len(value) != length:
            raise ValueError('unexpected active curvature, contact, or diameter constraint count')
        d = np.zeros(len(value))
        d[:180] = value[:180] + .9988
        if endpoint < 0:
            d[180:] = -.99997
        elif endpoint > 0:
            d[180:] = 1.025
        return value, self.local_world(J, d)

    def ray_rows(self, z, w):
        return hstack([self.source.ray_rows(z, w), csr_matrix(self.shared.world_ray(z, w)),
                       csr_matrix((len(z), 1))], format='csr')

    def directional_gram(self, z, C, beta):
        q, J = self.source.chart(z)
        spatial = np.einsum('pabj,j->pab', self.shared.metric_columns(q), beta)
        return self.source.directional_gram(z, C) + J.swapaxes(1, 2) @ spatial @ J

    def moment_load(self, frequencies, cotangent):
        st = self.source
        L = physical_weights(st.harm, frequencies, cotangent).reshape(-1, 2, 2)
        U = np.concatenate([st.integrated_metric_columns(), self.shared.metric_columns(st.mesh)], axis=-1)
        return self.local_world(np.einsum('pab,pabj->j', L, U))

    def returned(self, C, beta, step):
        return self.shared.returned(C, beta, step)


def signed_witness(first, last, marks, witness, cap, required_ratio):
    """Gradient of required_ratio*lambda - the signed physical RMS divided by the old cap."""
    ids = np.asarray(witness['labels'], dtype=int)
    wt = np.asarray(witness['weights'], dtype=float)
    wt /= wt.sum()
    positions, variations = [], []
    for st in (first, last):
        q, _ = st.source.chart(marks[ids])
        W, V = st.columns(q)
        positions.append(W[:, 0] - wt @ W[:, 0])
        variations.append(V[:, 0])
    x, y = positions
    U, _, Vt = np.linalg.svd((x.T * wt) @ y)
    flip = witness['sign'] * np.linalg.det(U @ Vt)
    Q = (U * np.array([1., 1., flip])) @ Vt
    residual = y - x @ Q
    rms = np.sqrt(wt @ np.sum(residual**2, axis=1))
    if rms == 0:
        raise ValueError('zero motion witness cannot be differentiated')
    c = wt[:, None] * residual / (cap * rms)
    jl = np.einsum('pi,pji->j', -c @ Q.T, variations[0])
    jr = np.einsum('pi,pji->j', c, variations[1])
    return rms/cap, -first.local_world(jl) - last.local_world(jr, [-required_ratio])


def check_physical_return(st, C, beta, z, v, chart_increment, h=1e-4):
    """Check both the free common period response and the full material Gram under its nonlinear return."""
    sample = []
    shape = []
    for step in (-h, h):
        at, info = st.returned(C, beta, step)
        q, J = chart_increment(z, step)
        T = J.swapaxes(1, 2) @ at(q)[:, 1:3]
        sample.append(np.einsum('pa,pab,pb->p', v, T @ T.swapaxes(1, 2), v))
        shape.append(invariants(at(st.source.mesh), st.source.sh)[0])
    exact = np.r_[C.ravel(), beta, 0.]
    gram = st.ray_rows(z, v) @ exact
    return (np.max(np.abs((sample[1]-sample[0])/(2*h)-gram)),
            np.max(np.abs((shape[1]-shape[0])/(2*h)-np.r_[beta,0.])))
