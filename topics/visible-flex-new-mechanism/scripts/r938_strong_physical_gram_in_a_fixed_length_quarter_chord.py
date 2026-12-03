"""Strong physical Gram in a chord graph with exactly one latitude-length constraint.

The continuum map and its bounds are in R938-exact-circumferential-Gram-and-
both-physical-mirror-axes-from-one-scalar-per-material-circle.md. This module
evaluates its quadrature discretization. A directed integral enclosure and
independent quadrature refinement are separate from a floating root residual.
"""

from __future__ import annotations

import numpy as np
from numpy.polynomial.legendre import Legendre, leggauss, legvander
from scipy.optimize import brentq


Q = np.pi / 2
# Values, ordinary partials at fixed q or t. (2,1) is needed for the
# second radial derivative of the implicit length root.
ORDERS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1))
I, T, V, TT, TV, VV, TTV = range(len(ORDERS))


def dot(a, b):
    return np.einsum("...i,...i->...", a, b)


def norm(a):
    return np.linalg.norm(a, axis=-1)


def times(scalar, vector):
    return np.asarray(scalar)[..., None] * vector


class QuarterPanels:
    """Positive Gaussian totals and spectral partial integrals on fixed panels.

    Axis 0 is material latitude, axis 1 the chord coordinate. The first and
    last angular nodes are actual endpoints, with zero integration weight.
    """
    def __init__(self, edges, order):
        edges = np.asarray(edges, float)
        if (edges.ndim != 1 or len(edges) < 2 or edges[0] != 0 or edges[-1] != 1
                or not np.all(np.isfinite(edges)) or not np.all(np.diff(edges) > 0)):
            raise ValueError("Require increasing full-quarter chord panel endpoints")
        if not isinstance(order, (int, np.integer)) or not 4 <= order <= 64:
            raise ValueError("Unsupported local Gaussian order")
        z, w = leggauss(order)
        self.order = int(order)
        self.half = np.diff(edges) / 2
        self.z = np.r_[0., ((edges[:-1, None] + self.half[:, None]) +
                            self.half[:, None] * z).ravel(), 1.]
        self.weights = np.r_[0., (self.half[:, None] * w).ravel(), 0.]
        self.local_weights = w
        # If f is sampled at the Gaussian nodes, (P f)_i is its interpolating
        # Legendre polynomial integrated from -1 to node i.
        primitive = np.column_stack([Legendre.basis(k).integ(lbnd=-1)(z) for k in range(order)])
        self.P = np.linalg.solve(legvander(z, order - 1).T, primitive.T).T

    def total(self, f):
        return np.einsum("q,tq...->t...", self.weights, f)

    def prefix(self, f):
        f = np.asarray(f)
        nt, nq = f.shape[:2]
        if nq != len(self.z):
            raise ValueError("Partial integral on a different angular grid")
        F = f[:, 1:-1].reshape(nt, len(self.half), self.order, -1)
        panel = np.einsum("j,tcjd,c->tcd", self.local_weights, F, self.half)
        prior = np.cumsum(panel, axis=1) - panel
        partial = np.einsum("ij,tcjd,c->tcid", self.P, F, self.half) + prior[:, :, None]
        out = np.empty((nt, nq, F.shape[-1]), dtype=np.result_type(f, float))
        out[:, 0] = 0
        out[:, -1] = panel.sum(axis=1)
        out[:, 1:-1] = partial.reshape(nt, nq - 2, -1)
        return out.reshape(f.shape)

    def prefix_transpose(self, dual):
        dual = np.asarray(dual)
        nt, nq = dual.shape[:2]
        if nq != len(self.z):
            raise ValueError("Transpose on a different angular grid")
        D = dual[:, 1:-1].reshape(nt, len(self.half), self.order, -1)
        acc = D.sum(axis=2)
        later = np.cumsum(acc[:, ::-1], axis=1)[:, ::-1] - acc
        later += dual[:, -1].reshape(nt, 1, -1)
        v = (np.einsum("ij,tcid->tcjd", self.P, D) +
             later[:, :, None] * self.local_weights[None, None, :, None])
        out = np.zeros((nt, nq, D.shape[-1]), dtype=np.result_type(dual, float))
        out[:, 1:-1] = (v * self.half[None, :, None, None]).reshape(nt, nq - 2, -1)
        return out.reshape(dual.shape)


def short_reference(mesh, A, d, end_first, end_second, width):
    """Chord plus a fixed C2 end cutoff. Arrays carry t-jets 0,1,2.

    A,d have shape (nt,3,3). end_first and end_second are the *transverse*
    q derivatives U_j,V_j at j=0,1, shape (nt,2,3,3). All these jets are
    physical t derivatives; a non-unit computational clock must be converted.
    """
    A = np.asarray(A, float)
    d = np.asarray(d, float)
    one = np.asarray(end_first, float)
    two = np.asarray(end_second, float)
    if (A.ndim != 3 or A.shape[1:] != (3, 3) or d.shape != A.shape
            or one.shape != (len(A), 2, 3, 3) or two.shape != one.shape
            or not 0 < width < .5):
        raise ValueError("Invalid physical end jets or fixed cutoff width")
    q = mesh.z
    out = np.empty((len(A), len(q), len(ORDERS), 3))
    poly = np.polynomial.Polynomial([1., 0., 0., -10., 15., -6.])
    for i, (j, k) in enumerate(ORDERS):
        if k == 0:
            value = A[:, j, None] + q[None, :, None] * d[:, j, None]
        elif k == 1:
            value = np.broadcast_to(d[:, j, None], (len(A), len(q), 3)).copy()
        else:
            value = np.zeros((len(A), len(q), 3))
        for end, sign in ((0, 1.), (1, -1.)):
            v = q - end
            s = sign * v / width
            take = s < 1
            a, b = one[:, end, j, None], two[:, end, j, None]
            y = v[None, :, None]
            z = [y * a + .5 * y**2 * b, a + y * b,
                 np.broadcast_to(b, value.shape)]
            for l in range(k + 1):
                factor = 2 if k == 2 and l == 1 else 1
                cutoff = np.where(take, poly.deriv(l)(np.minimum(s, 1.)), 0.) * (sign / width)**l
                value += factor * cutoff[None, :, None] * z[k - l]
        out[:, :, i] = value
    return out


class LatitudeMap:
    """Implicit scalar solve, six true position jets, and strong-row transpose.

    comparison and delta are (nt,nq,7,3); the former contains the full short
    chord graph, the latter the trial minus the comparison. Delta and its first
    two q-jets vanish at the mirrors. Its value and q derivative are transverse
    to the chord. A true waist/outer end must be supplied using its real
    two-jet in t at fixed chord q. No polar-point extrapolation is performed.
    """
    def __init__(self, mesh, pjet, comparison, delta, axis_tolerance=5e-9):
        pjet = np.asarray(pjet, float)
        base = np.asarray(comparison, float)
        M = np.asarray(delta, float)
        if (pjet.ndim != 2 or pjet.shape[1] != 3 or base.shape != M.shape
                or base.shape != (len(pjet), len(mesh.z), len(ORDERS), 3)
                or not np.all(np.isfinite(base)) or not np.all(np.isfinite(M))
                or not np.all(np.isfinite(pjet)) or np.min(pjet[:, 0]) <= 0):
            raise ValueError("Invalid physical material or Cartesian quarter jets")
        if not 0 < axis_tolerance <= 1e-5:
            raise ValueError("Invalid end-jet tolerance")
        self.mesh = mesh
        self.p, self.pt, self.ptt = (x[:, None] for x in pjet.T)
        self.M = M
        d = base[:, -1, I] - base[:, 0, I]
        diameter = norm(d)
        if np.any(diameter <= 0):
            raise ValueError("Use a regular polar chart at a collapsed latitude")
        h = d / diameter[:, None]
        self.endpoint_delta = float(np.max(abs(M[:, [0, -1]])))
        trans = np.max(abs(dot(M[:, :, V], h[:, None])))
        axspeed = dot(base[:, :, V], h[:, None])
        self.chord_projection_defect = float(max(trans, np.max(abs(axspeed - diameter[:, None]))))
        if max(self.endpoint_delta, self.chord_projection_defect) > axis_tolerance:
            raise ValueError("Trial changes the physical mirror two-jets or chord coordinate")
        goal = Q * pjet[:, 0]
        self.short_length_gap = goal - mesh.total(norm(base[:, :, V]))
        length_delta = mesh.total(norm(M[:, :, V]))
        if np.min(self.short_length_gap) <= 0 or np.min(length_delta) <= 0:
            raise ArithmeticError("Physical short-curve or nonzero-span condition failed")
        # This triangle-inequality bracket does not depend on L being monotone
        # near zero; strict convexity and the positive length gap select its
        # unique positive crossing. The doubled bracket has strict slack.
        bound = 2 * (goal + mesh.total(norm(base[:, :, V]))) / length_delta + 1.
        roots = []
        for j, hi in enumerate(bound):
            def mismatch(lam):
                return mesh.weights @ norm(base[j, :, V] + lam * M[j, :, V]) - goal[j]
            roots.append(brentq(mismatch, 0., hi, xtol=4e-15, rtol=8e-15))
        lam = np.asarray(roots)[:, None]
        self.lam = lam
        S = base + lam[:, :, None, None] * M
        a = norm(S[:, :, V])
        if np.any(a <= 0):
            raise ArithmeticError("Chord coordinate lost angular rank")
        tau = S[:, :, V] / a[:, :, None]
        Llam = mesh.total(dot(tau, M[:, :, V]))[:, None]
        if np.any(Llam <= 0):
            raise ArithmeticError("The selected length root is not transverse")
        self.root_slope = Llam
        self.length_residual = mesh.total(a) - goal
        if np.min(lam) <= 0 or np.any(abs(self.length_residual) > 2e-12 * np.maximum(1., goal)):
            raise ArithmeticError("Floating root does not resolve the positive quarter-length constraint")
        lt = (Q * self.pt - mesh.total(dot(tau, S[:, :, TV]))[:, None]) / Llam
        self.lt = lt
        ctq = S[:, :, TV] + times(lt, M[:, :, V])
        at = dot(tau, ctq)
        tau_t = (ctq - times(at, tau)) / a[:, :, None]
        cttq0 = S[:, :, TTV] + 2 * times(lt, M[:, :, TV])
        att0 = dot(tau_t, ctq) + dot(tau, cttq0)
        ltt = (Q * self.ptt - mesh.total(att0)[:, None]) / Llam
        self.ltt = ltt
        att = att0 + ltt * dot(tau, M[:, :, V])
        ct = S[:, :, T] + times(lt, M[:, :, I])
        ctt = S[:, :, TT] + 2 * times(lt, M[:, :, T]) + times(ltt, M[:, :, I])
        cv, cvv = S[:, :, V], S[:, :, VV]
        aq = dot(tau, cvv)
        self.tau, self.tau_t, self.a, self.ct = tau, tau_t, a, ct
        self.cqq = cvv
        self.curve_k = (cvv - times(aq, tau)) / a[:, :, None]**2
        self.local_geometric = self.p * dot(ct, self.curve_k) + self.pt
        s = mesh.prefix(a); st = mesh.prefix(at); stt = mesh.prefix(att)
        u = s / self.p
        speed = self.pt * u - st
        qt = speed / a
        qu = self.p / a
        qtt = (self.ptt * u - stt - 2 * at * qt - aq * qt**2) / a
        qtu = (self.pt - (at + aq * qt) * qu) / a
        quu = -aq * qu**2 / a
        self.physical_u = u
        if np.any(np.diff(u, axis=1) <= 0):
            raise ArithmeticError("Quadrature prefix breaks material ordering; subdivide the fixed panels")
        self.X = S[:, :, I]
        self.Yt = ct + times(speed, tau)
        self.Yu = times(self.p, tau)
        self.Ytt = ctt + 2 * times(qt, ctq) + times(qt**2, cvv) + times(qtt, cv)
        self.Ytu = times(qu, ctq + times(qt, cvv)) + times(qtu, cv)
        self.Yuu = times(qu**2, cvv) + times(quu, cv)
        self.tangent = dot(ct, tau)
        self.perp = ct - times(self.tangent, tau)
        self.strong_cross = self.tangent + speed
        self.strong_rank = dot(self.perp, self.perp) - 1

    def readings(self):
        E = dot(self.Yt, self.Yt)
        F = dot(self.Yt, self.Yu) / self.p
        G = dot(self.Yu, self.Yu) / self.p**2
        normal = np.cross(self.Yt, self.Yu / self.p[:, :, None])
        area = norm(normal)
        good = area > 1e-12
        radius = None
        principal = None
        support = None
        if np.any(good):
            unit = np.zeros_like(normal)
            unit[good] = normal[good] / area[good, None]
            e = dot(unit, self.Ytt)
            f = dot(unit, self.Ytu) / self.p
            g = dot(unit, self.Yuu) / self.p**2
            hh = ((E*g - 2*F*f + G*e)[good]) / (2*area[good]**2)
            kk = ((e*g - f*f)[good]) / area[good]**2
            principal = float(np.max(abs(hh) + np.sqrt(np.maximum(0., hh*hh - kk))))
            radius = 1 / principal if principal > 0 else None
            support = float(np.min(-dot(self.X, unit)[good]))
        strong_tt = self.strong_rank + self.strong_cross**2
        strong_op = (abs(strong_tt) + np.hypot(strong_tt, 2 * self.strong_cross)) / 2
        return dict(
            maximum_relative_Gram_operator_norm=float(np.max(strong_op)),
            minimum_relative_Gram_determinant=float(np.min(dot(self.perp, self.perp))),
            physical_determinant_identity_error=float(np.max(abs(area**2-dot(self.perp, self.perp)))),
            true_position_relative_Gram_max=[float(np.max(abs(v))) for v in (E-1, F, G-1)],
            local_curvature_velocity_max=float(np.max(abs(self.local_geometric))),
            quarter_cross_bound_from_sampled_local_field=float(Q * np.max(abs(self.local_geometric))),
            local_bound_is_continuous=False,
            two_strong_rows_max=[float(np.max(abs(v))) for v in (self.strong_cross, self.strong_rank)],
            independent_Gram_identities_max=[float(np.max(abs(E-1-self.strong_rank-self.strong_cross**2))),
                                            float(np.max(abs(F-self.strong_cross)))],
            least_sampled_relative_area=float(np.min(area)), observed_rank_defects=int(np.sum(~good)),
            maximum_sampled_principal=principal, sampled_principal_radius=radius,
            least_signed_star_support=support, minimum_quadrature_short_length_slack=float(self.short_length_gap.min()),
            positive_length_root_range=[float(self.lam.min()), float(self.lam.max())],
            least_length_root_derivative=float(self.root_slope.min()),
            maximum_quadrature_arclength_error=float(np.max(abs(self.length_residual))),
            chord_projection_defect=self.chord_projection_defect, mirror_zero_jet_defect=self.endpoint_delta,
            maximum_root_t_derivatives=[float(np.max(abs(self.lt))), float(np.max(abs(self.ltt)))],
            directed_whole_Gram=False, closed_embedding=False, whole_reach=False)

    def forward(self, variation):
        """Return derivatives of B, |C_t^perp|^2-1 from D,D_t,D_q,D_tq."""
        D, Dt, Dq, Dtq = variation
        mesh, M, tau = self.mesh, self.M, self.tau
        dl = -self.lam * mesh.total(dot(tau, Dq))[:, None] / self.root_slope
        dcq = times(self.lam, Dq) + times(dl, M[:, :, V])
        dctq0 = times(self.lt, Dq) + times(self.lam, Dtq) + times(dl, M[:, :, TV])
        dlt = -mesh.total(dot(self.tau_t, dcq) + dot(tau, dctq0))[:, None] / self.root_slope
        dctq = dctq0 + times(dlt, M[:, :, V])
        dct = times(self.lam, Dt) + times(self.lt, D) + times(dl, M[:, :, T]) + times(dlt, M[:, :, I])
        dtau = (dcq - times(dot(dcq, tau), tau)) / self.a[:, :, None]
        ds = mesh.prefix(dot(tau, dcq))
        dst = mesh.prefix(dot(self.tau_t, dcq) + dot(tau, dctq))
        dB = dot(dct, tau) + dot(self.ct, dtau) + (self.pt / self.p) * ds - dst
        dR = 2 * dot(self.perp, dct) - 2 * self.tangent * dot(self.ct, dtau)
        return np.stack((dB, dR), axis=-1)

    def transpose(self, dual):
        """Exact transpose of the fixed-node two-row linearization above."""
        b, r = np.moveaxis(dual, -1, 0)
        mesh, M, tau = self.mesh, self.M, self.tau
        ct = times(b, tau) + 2 * times(r, self.perp)
        dtau = times(b - 2 * r * self.tangent, self.ct)
        ps = mesh.prefix_transpose(self.pt / self.p * b)
        pst = mesh.prefix_transpose(-b)
        cq = (times(ps, tau) + times(pst, self.tau_t) +
              (dtau - times(dot(tau, dtau), tau)) / self.a[:, :, None])
        ctq = times(pst, tau)
        dl = np.sum(dot(ct, M[:, :, T]) + dot(cq, M[:, :, V]) + dot(ctq, M[:, :, TV]), axis=1)[:, None]
        dlt = np.sum(dot(ct, M[:, :, I]) + dot(ctq, M[:, :, V]), axis=1)[:, None]
        multiplier = -dlt / self.root_slope
        dl += multiplier * mesh.total(dot(self.tau_t, M[:, :, V]) + dot(tau, M[:, :, TV]))[:, None]
        w = mesh.weights[None, :]
        D = times(self.lt, ct)
        Dt = times(self.lam, ct)
        Dq = (times(self.lam, cq) + times(self.lt, ctq) +
              times(multiplier * w, times(self.lam, self.tau_t) + times(self.lt, tau)) -
              times(dl * self.lam * w / self.root_slope, tau))
        Dtq = times(self.lam, ctq) + times(multiplier * self.lam * w, tau)
        return D, Dt, Dq, Dtq


    def geometric_forward(self, variation):
        """Pointwise two-row variations H=p C_t.k+p_t, J=|C_t^perp|^2-1.

        Order of trial jets: D,D_t,D_q,D_tq,D_qq. The common length
        constraint still contributes its two whole-latitude scalar moments.
        No indefinite angular integral or phi inversion enters these rows.
        """
        D, Dt, Dq, Dtq, Dqq = variation
        mesh, M, tau = self.mesh, self.M, self.tau
        dl = -self.lam * mesh.total(dot(tau, Dq))[:, None] / self.root_slope
        dcq = times(self.lam, Dq) + times(dl, M[:, :, V])
        dctq0 = times(self.lt, Dq) + times(self.lam, Dtq) + times(dl, M[:, :, TV])
        dlt = -mesh.total(dot(self.tau_t, dcq) + dot(tau, dctq0))[:, None] / self.root_slope
        dct = times(self.lam, Dt) + times(self.lt, D) + times(dl, M[:, :, T]) + times(dlt, M[:, :, I])
        dcqq = times(self.lam, Dqq) + times(dl, M[:, :, VV])
        da = dot(dcq, tau)
        dtau = (dcq - times(da, tau)) / self.a[:, :, None]
        # k = (I-tau tau^T) C_qq / a^2.
        dpk = (dcqq - times(dot(tau, dcqq), tau) - times(dot(tau, self.cqq), dtau) -
               times(dot(dtau, self.cqq), tau))
        dk = dpk / self.a[:, :, None]**2 - times(2*da/self.a, self.curve_k)
        dH = self.p * (dot(dct, self.curve_k) + dot(self.ct, dk))
        dJ = 2 * dot(self.perp, dct) - 2 * self.tangent * dot(self.ct, dtau)
        return np.stack((dH, dJ), axis=-1)

    def geometric_transpose(self, dual):
        h, r = np.moveaxis(dual, -1, 0)
        mesh, M, tau = self.mesh, self.M, self.tau
        h = self.p * h
        ct = times(h, self.curve_k) + 2 * times(r, self.perp)
        cqq = times(h/self.a**2, self.perp)
        dtau = (-times(h/self.a**2, times(dot(tau,self.cqq), self.ct) + times(self.tangent, self.cqq)) -
                2 * times(r * self.tangent, self.ct))
        da = -2 * h * dot(self.ct, self.curve_k) / self.a
        cq = times(da, tau) + (dtau - times(dot(tau,dtau),tau)) / self.a[:, :, None]
        dl = np.sum(dot(ct,M[:, :, T]) + dot(cq,M[:, :, V]) + dot(cqq,M[:, :, VV]), axis=1)[:, None]
        dlt = np.sum(dot(ct,M[:, :, I]), axis=1)[:, None]
        multiplier = -dlt / self.root_slope
        dl += multiplier * mesh.total(dot(self.tau_t,M[:, :, V]) + dot(tau,M[:, :, TV]))[:, None]
        w = mesh.weights[None, :]
        D = times(self.lt, ct)
        Dt = times(self.lam, ct)
        Dq = (times(self.lam, cq) + times(multiplier*w, times(self.lam,self.tau_t) + times(self.lt,tau)) -
              times(dl*self.lam*w/self.root_slope, tau))
        Dtq = times(multiplier*self.lam*w,tau)
        Dqq = times(self.lam,cqq)
        return D, Dt, Dq, Dtq, Dqq
