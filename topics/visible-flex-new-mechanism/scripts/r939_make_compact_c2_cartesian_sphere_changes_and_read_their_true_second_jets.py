"""Actual C2 Cartesian changes with compact support in the original polar cylinder.

Each scalar basis is a cubic B-spline, with the first and last three
controls removed, times a real periodic Fourier mode. Its value and
first two radial derivatives vanish at both exact cap interfaces.
The three Cartesian axes are fixed in space, so the construction never
differentiates a merely C1 normal field of a C2 surface.
"""
import numpy as np
from scipy.interpolate import BSpline


ORDERS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


class CartesianBasis:
    def __init__(self, cut, pieces=9, harmonics=3):
        self.cut = float(cut)
        self.pieces = int(pieces)
        self.harmonics = int(harmonics)
        if self.cut <= 0 or self.pieces < 5 or self.harmonics < 0:
            raise ValueError("Invalid compact Cartesian basis")
        self.edges = np.linspace(-self.cut, self.cut, self.pieces + 1)
        self.knots = np.r_[[-self.cut] * 3, self.edges, [self.cut] * 3]
        n = len(self.knots) - 4
        self.controls = np.eye(n)[:, 3:-3]
        self.spline = BSpline(self.knots, self.controls, 3, extrapolate=False)
        self.radial_count = self.controls.shape[1]
        self.modes = [(0, 0)]
        for k in range(1, self.harmonics + 1):
            self.modes += [(k, 0), (k, 1)]
        self.scalar_count = self.radial_count * len(self.modes)
        self.count = 3 * self.scalar_count * 3

    @staticmethod
    def time_basis(t):
        t = float(t)
        return np.array([1., 2 * t - 1, 6 * t * t - 6 * t + 1])

    def scalar(self, x, u, dx=0, du=0):
        x, u = np.broadcast_arrays(x, u)
        shape = x.shape
        xf, uf = x.ravel(), u.ravel()
        xs, ix = np.unique(np.clip(xf, -self.cut, self.cut), return_inverse=True)
        rad = self.spline(xs, dx)[ix]
        out = []
        for k, kind in self.modes:
            angle = k * uf + du * np.pi / 2
            osc = (np.cos(angle) if kind == 0 else np.sin(angle)) * k ** du
            out.append(rad * osc[:, None])
        B = np.hstack(out)
        B[abs(xf) >= self.cut] = 0.
        return B.reshape(shape + (self.scalar_count,))

    def six_scalars(self, x, u):
        return np.stack([self.scalar(x, u, a, b).reshape(-1, self.scalar_count)
                         for a, b in ORDERS])

    def jets(self, coeff, t, x=None, u=None, scalars=None):
        if scalars is None:
            scalars = self.six_scalars(x, u)
        coeff = np.asarray(coeff, dtype=float).reshape(3, self.scalar_count, 3)
        c = np.einsum("t,tbc->bc", self.time_basis(t), coeff)
        return np.einsum("vnb,bc->vnc", scalars, c, optimize=True)

    def column(self, index, t, indices, scalars):
        time_index, remaining = divmod(int(index), 3 * self.scalar_count)
        scalar_index, axis = divmod(remaining, 3)
        if not (0 <= time_index < 3 and 0 <= scalar_index < self.scalar_count):
            raise IndexError(index)
        value = np.zeros((6, len(indices), 3))
        value[:, :, axis] = (self.time_basis(t)[time_index]
                             * scalars[:, indices, scalar_index])
        return value

    def project(self, stress, t, weights, scalars):
        stress = np.asarray(stress)
        weights = np.asarray(weights)
        g = (scalars[1].T @ (weights[:, None] * stress[:, :, 0])
             + scalars[2].T @ (weights[:, None] * stress[:, :, 1]))
        return np.einsum("t,bc->tbc", self.time_basis(t), g).ravel()

    def scalar_riesz(self, bending, weights, scalars, length=1.):
        """A physical mass/gradient/covariant-Hessian Gram, not normal smoothing."""
        v, vx, vu, vxx, vxu, vuu = scalars
        gradient = np.stack([vx, vu], axis=1)
        second = np.stack([vxx, vxu, vxu, vuu], axis=1).reshape(
            len(weights), 2, 2, self.scalar_count)
        connection = np.einsum("nijk,nkb->nijb", bending.gamma, gradient)
        covariant = second - connection
        gwhite = np.einsum("nik,nkb->nib", bending.white, gradient)
        hwhite = np.einsum("nai,nijc,nbj->nabc",
                          bending.white, covariant, bending.white)
        area_weights = np.asarray(weights) * np.sqrt(np.linalg.det(bending.G))
        result = (v.T @ (area_weights[:, None] * v)) / length ** 4
        result += np.einsum("n,nib,nic->bc", area_weights, gwhite, gwhite) / length ** 2
        result += np.einsum("n,nijb,nijc->bc", area_weights, hwhite, hwhite)
        return .5 * (result + result.T)

    def time_riesz(self, scalar_matrix, t):
        f = self.time_basis(t)
        return np.einsum("i,j,ab->iajb", f, f, scalar_matrix).reshape(
            3 * self.scalar_count, 3 * self.scalar_count)


def packed_world(X, P, second):
    """Original cylindrical two-jets to the common six-array convention."""
    X = np.asarray(X).reshape(-1, 3)
    P = np.asarray(P).reshape(-1, 3, 2)
    second = np.asarray(second).reshape(-1, 3, 2, 2)
    return np.stack([X, P[:, :, 0], P[:, :, 1],
                     second[:, :, 0, 0], second[:, :, 0, 1], second[:, :, 1, 1]])


def surface_read(W):
    W = np.asarray(W, dtype=float)
    P = np.moveaxis(W[1:3], 0, -1)
    G = P.swapaxes(1, 2) @ P
    cross = np.cross(W[1], W[2])
    area = np.linalg.norm(cross, axis=1)
    N = cross / area[:, None]
    second = np.stack([W[3], W[4], W[4], W[5]], axis=1).reshape(-1, 2, 2, 3)
    II = np.einsum("nijc,nc->nij", second, N)
    white = np.linalg.inv(np.linalg.cholesky(G))
    k = np.linalg.eigvalsh(white @ II @ white.swapaxes(1, 2))
    return dict(maximum_sampled_absolute_curvature=float(np.max(abs(k))),
                minimum_metric_eigenvalue=float(np.linalg.eigvalsh(G)[:, 0].min()),
                minimum_area_element=float(area.min()),
                finite_points_only=True), N, k


def ordered_ball_read(W, radius, block=256):
    """Both signs, every ordered pair of the supplied full-world cloud."""
    W = np.asarray(W, dtype=float)
    geometry, N, k = surface_read(W)
    X = W[0]
    plus = minus = -np.inf
    plus_pair = minus_pair = None
    diameter2 = 0.
    diameter_pair = None
    for lo in range(0, len(X), block):
        hi = min(len(X), lo + block)
        d = X[None, :, :] - X[lo:hi, None, :]
        d2 = np.einsum("ijc,ijc->ij", d, d)
        dot = np.einsum("ic,ijc->ij", N[lo:hi], d)
        a, b = 2 * radius * dot - d2, -2 * radius * dot - d2
        ii = np.arange(hi - lo)
        a[ii, lo + ii] = -np.inf
        b[ii, lo + ii] = -np.inf
        ia, ib = np.unravel_index(np.argmax(a), a.shape), np.unravel_index(np.argmax(b), b.shape)
        if a[ia] > plus:
            plus = float(a[ia]); plus_pair = (int(lo + ia[0]), int(ia[1]))
        if b[ib] > minus:
            minus = float(b[ib]); minus_pair = (int(lo + ib[0]), int(ib[1]))
        idd = np.unravel_index(np.argmax(d2), d2.shape)
        if d2[idd] > diameter2:
            diameter2 = float(d2[idd]); diameter_pair = (int(lo + idd[0]), int(idd[1]))
    geometry.update(radius=float(radius), maximum_plus_ball_residual=plus,
                    maximum_minus_ball_residual=minus, plus_pair=plus_pair,
                    minus_pair=minus_pair, sampled_diameter=float(np.sqrt(diameter2)),
                    diameter_pair=diameter_pair, points=len(X),
                    all_ordered_sampled_pairs=True, continuous_reach_not_certified=True)
    return geometry
