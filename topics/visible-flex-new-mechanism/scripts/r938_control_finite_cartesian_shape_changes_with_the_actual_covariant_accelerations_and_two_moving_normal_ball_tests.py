"""Finite convex curvature and ordered-chord cuts about the actual spatial immersion."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix


def inner(v, w):
    return np.einsum('...i,...i->...', v, w)


def surface(W):
    C = np.stack((W[1], W[2]), axis=-1)
    gram = C.swapaxes(1, 2) @ C
    inverse = np.linalg.inv(gram)
    left = inverse @ C.swapaxes(1, 2)
    normal = np.cross(W[2], W[1])
    normal /= np.linalg.norm(normal, axis=-1)[:, None]
    ii = np.stack((inner(normal, W[3]), inner(normal, W[4]), inner(normal, W[5])), axis=-1)
    ii = ii[:, [0, 1, 1, 2]].reshape(-1, 2, 2)
    white = np.linalg.inv(np.linalg.cholesky(gram))
    curv, orthogonal = np.linalg.eigh(white @ ii @ white.swapaxes(1, 2))
    return left, normal, curv, white.swapaxes(1, 2) @ orthogonal


class Bends:
    """Each chosen material ray has base metric norm one. The finite ray condition is an SOC."""
    def __init__(self, W, radius, angles):
        dual, self.normal, curv, vectors = surface(W)
        self.radius = radius
        self.station = np.repeat(np.arange(W.shape[1]), len(angles))
        unit = np.stack((np.cos(angles), np.sin(angles)))
        rays = (vectors @ unit).swapaxes(1, 2).reshape(-1, 2)
        self.a, self.b = rays.T
        V, H = self.direction(W)
        self.tangent = V
        self.gamma = np.einsum('nij,nj->ni', dual[self.station], H)
        self.base = self.radius * self.acceleration(W)

    def direction(self, W):
        W = W[:, self.station]
        a, b = self.a[:, None], self.b[:, None]
        return a*W[1]+b*W[2], a*a*W[3]+2*a*b*W[4]+b*b*W[5]

    def acceleration(self, W):
        _, H = self.direction(W)
        j = self.station
        return H-self.gamma[:, :1]*W[1, j]-self.gamma[:, 1:]*W[2, j]

    def column(self, dW):
        dV, _ = self.direction(dW)
        return self.radius*self.acceleration(dW), 2*inner(self.tangent, dV)


class Chords:
    """Fixed tangent coefficients leave both physical ends of every chord free to move."""
    def __init__(self, W, pairs, signs, radius):
        # W contains every distinct material label used by a selected chord, hard labels included.
        # signs carries the two independent spatial reflections of its endpoints.
        self.i, self.j = np.asarray(pairs).T
        self.si, self.sj = signs[:, 0], signs[:, 1]
        self.radius = radius
        dual = surface(W[:, self.i])[0]
        d = self.sj*W[0, self.j]-self.si*W[0, self.i]
        self.d = d
        self.eta = np.einsum('nij,nj->ni', dual, self.si*d)
        lens = inner(d, d)
        if np.any(lens <= 0):
            raise ValueError('Ordered chords must be nonzero')
        self.inv = 1/lens
        self.base = 2*radius*self.inv[:, None]*self.residual(W)

    def residual(self, W):
        return (self.sj*W[0, self.j]-self.si*(W[0, self.i]+
                self.eta[:, :1]*W[1, self.i]+self.eta[:, 1:]*W[2, self.i]))

    def column(self, dW):
        dD = self.sj*dW[0, self.j]-self.si*dW[0, self.i]
        return 2*self.radius*self.inv[:, None]*self.residual(dW), 2*self.inv*inner(self.d, dD)


def exchange(blocks, linear, groups, weights, cap, passes):
    """blocks contain A0, dA, dL for |A0+dA x| <= 1+dL x+epigraph."""
    n = len(groups)
    ne = len(weights)
    objective = np.r_[np.full(n, .00012), np.asarray(weights)]
    matrix = []
    rhs = []
    def add(j, value, jac, offset=0.):
        row = np.zeros((len(value), n+ne))
        row[:, :n] = jac
        row[:, n+j] = -1.
        matrix.append(row)
        rhs.extend(offset-value)
    for j, y, dy in linear:
        add(j, y, dy)
    for g in sorted(set(groups)):
        row = np.zeros((1, n+ne))
        row[0, :n] = np.asarray(groups) == g
        matrix.append(row)
        rhs.append(cap)
    def support(j, base, deriv, dL, values, idx):
        v = values[idx]
        v = v/np.maximum(np.linalg.norm(v, axis=1), 1.e-15)[:, None]
        add(j, inner(v, base[idx]), np.einsum('ni,nic->nc', v, deriv[idx])-dL[idx], 1.)
    for j, (base, deriv, dL) in enumerate(blocks):
        support(j, base, deriv, dL, base, np.arange(len(base)))
    results = []
    for it in range(passes):
        ans = linprog(objective, A_ub=csr_matrix(np.vstack(matrix)), b_ub=rhs,
                      bounds=[(0., cap)]*n+[(0., None)]*ne, method='highs')
        if not ans.success:
            raise ValueError(ans.message)
        x = np.maximum(ans.x[:n], 0)
        gaps = []
        for j, (base, deriv, dL) in enumerate(blocks):
            current = base+deriv@x
            failed = np.linalg.norm(current, axis=1)-1.-dL@x-ans.x[n+j]
            gaps.append(float(failed.max()))
            idx = np.flatnonzero(failed>2.e-6)
            if len(idx):
                idx = idx[np.argsort(-failed[idx])[:160]]
                support(j, base, deriv, dL, current, idx)
        results.append(dict(rows=len(rhs), cone_excess=gaps, epigraphs=ans.x[n:].tolist()))
        if max(gaps)<=2.e-6:
            break
    return x, results
