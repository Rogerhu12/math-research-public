"""Full positive-semidefinite and capsule-support constraints in physical material jets.

The caller supplies W=[X,a,b,H11,H12,H22] after its own fixed pointwise
change of tangent frame. Matrices use the Frobenius pairing on all four
entries. Scalars use the usual sum on sites. No spectral vectors or penalty
weights enter this kernel.
"""
import numpy as np


def dot(left, right):
    return np.einsum("...i,...i->...", left, right)


def unit(x):
    length = np.linalg.norm(x, axis=-1)
    return np.divide(x, length[..., None], out=np.zeros_like(x), where=length[..., None] > 0), length


def symmetric(x):
    return .5*(x + x.swapaxes(-1, -2))


def second_matrix(h):
    return h[:, [0, 1, 1, 2]].reshape(-1, 2, 2)


class CapsuleGeometry:
    def __init__(self, reference_six, reference_normal, *, rank_floor, support_floor, half_length=3.16):
        w = np.asarray(reference_six, dtype=float)
        n = np.asarray(reference_normal, dtype=float)
        if w.ndim != 3 or w.shape[1:] != (6, 3) or n.shape != w[:, 0].shape:
            raise ValueError("expected N physical six-jets and N reference outward normals")
        self.orientation = np.sign(dot(np.cross(w[:, 1], w[:, 2]), n))
        if np.any(self.orientation == 0):
            raise ValueError("a reference orientation is undefined")
        self.rank_floor = np.broadcast_to(np.asarray(rank_floor, dtype=float), self.orientation.shape)
        self.support_floor = np.broadcast_to(np.asarray(support_floor, dtype=float), self.orientation.shape)
        self.half_length = float(half_length)
        if self.half_length <= 0:
            raise ValueError("the vertical spine must have positive half-length")

    def linearize(self, six, diameter, *, stations=None):
        """Return physical values, one frozen JVP and its exact Euclidean VJP.

        For a subset, six contains precisely the rows identified by stations,
        in that order. Coordinate normalization stays fixed between calls.
        """
        ids = slice(None) if stations is None else np.asarray(stations, dtype=int)
        return CapsuleLinearization(six, diameter, self.orientation[ids],
                                    self.rank_floor[ids], self.support_floor[ids], self.half_length)


class CapsuleLinearization:
    def __init__(self, six, diameter, orientation, rank_floor, support_floor, half_length):
        self.W = np.asarray(six, dtype=float)
        if self.W.shape != (len(orientation), 6, 3):
            raise ValueError("six must match the retained reference stations")
        self.d = float(diameter)
        self.r = .1*self.d + .001
        self.L = half_length
        self.sign = orientation
        self.X = self.W[:, 0]
        self.A = self.W[:, 1:3]
        self.H = self.W[:, 3:6]
        tangent_cross = np.cross(self.A[:, 0], self.A[:, 1])
        raw_normal, self.area = unit(tangent_cross)
        if np.any(self.area == 0):
            raise ValueError("the normalized surface normal is undefined at a rank drop")
        self.N = self.sign[:, None]*raw_normal
        self.G = self.A @ self.A.swapaxes(1, 2)
        self.II = second_matrix(dot(self.H, self.N[:, None]))
        self.C = self.X - self.r*self.N
        self.V = self.C.copy()
        self.V[:, 1] -= np.clip(self.C[:, 1], -self.L, self.L)
        self.Xunit, self.Xlength = unit(self.X)
        self.Cunit, self.Clength = unit(self.C)
        abs_y = np.abs(self.C[:, 1])
        self.clip_slope = np.where(abs_y < self.L, 1., np.where(abs_y > self.L, 0., .5))
        self.matrices = np.stack([self.G+self.r*self.II, self.G-self.r*self.II,
                                  self.G-rank_floor[:, None, None]*np.eye(2)], axis=1)
        self.scalars = np.column_stack([2*self.Xlength-self.d, 2*self.Clength+2*self.r-self.d,
                                        support_floor-dot(self.N, self.V)])

    def _physical_variation(self, dw, dd):
        dw = np.asarray(dw, dtype=float)
        if dw.shape != self.W.shape:
            raise ValueError("the six-jet variation has a different shape")
        dr = .1*float(dd)
        da = dw[:, 1:3]
        cross = np.cross(da[:, 0], self.A[:, 1]) + np.cross(self.A[:, 0], da[:, 1])
        dn = (self.sign/self.area)[:, None]*(cross-self.N*dot(self.N,cross)[:, None])
        dc = dw[:, 0]-dr*self.N-self.r*dn
        return dw, dr, dn, dc

    def directional_choices(self, dw, dd):
        """Choose the true one-sided derivative at clip ends and zero norms.

        Pass the returned tuple unchanged to BOTH jvp and vjp for this
        direction. Without it those methods use one fixed Clarke selection:
        slope one half exactly at a spine endpoint and zero at a zero norm.
        """
        dw, _, _, dc = self._physical_variation(dw, dd)
        slope = self.clip_slope.copy()
        top = self.C[:, 1] == self.L
        bottom = self.C[:, 1] == -self.L
        slope[top] = dc[top, 1] < 0
        slope[bottom] = dc[bottom, 1] > 0
        xu, cu = self.Xunit.copy(), self.Cunit.copy()
        iz = self.Xlength == 0
        xu[iz] = unit(dw[iz, 0])[0]
        iz = self.Clength == 0
        cu[iz] = unit(dc[iz])[0]
        return slope, xu, cu

    def _choices(self, supplied):
        return (self.clip_slope, self.Xunit, self.Cunit) if supplied is None else supplied

    def jvp(self, dw, dd, *, choices=None):
        """Matrices (N,3,2,2), admissible PSD. Scalars (N,3), admissible <=0."""
        dw, dr, dn, dc = self._physical_variation(dw, dd)
        slope, xu, cu = self._choices(choices)
        v = self.A @ dw[:, 1:3].swapaxes(1, 2)
        dg = v + v.swapaxes(1, 2)
        db = second_matrix(dot(self.H, dn[:, None]) + dot(dw[:, 3:6], self.N[:, None]))
        rb = dr*self.II+self.r*db
        dmat = np.stack([dg+rb, dg-rb, dg], axis=1)
        ndc = dot(self.N, dc)-slope*self.N[:, 1]*dc[:, 1]
        dscalar = np.column_stack([2*dot(xu, dw[:, 0])-dd, 2*dot(cu, dc)+2*dr-dd,
                                   -dot(self.V, dn)-ndc])
        return dmat, dscalar

    def vjp(self, matrix_load, scalar_load, *, choices=None):
        """Return (N,6,3) physical load and one summed diameter load."""
        m = symmetric(np.asarray(matrix_load,dtype=float))
        s = np.asarray(scalar_load,dtype=float)
        if m.shape != self.matrices.shape or s.shape != self.scalars.shape:
            raise ValueError("loads must have the full matrix and scalar output shapes")
        slope, xu, cu = self._choices(choices)
        total = m.sum(axis=1)
        difference = m[:, 0]-m[:, 1]
        bh = self.r*np.column_stack([difference[:, 0, 0], 2*difference[:, 0, 1],
                                     difference[:, 1, 1]])
        bx = 2*s[:, :1]*xu
        projected_normal = self.N.copy()
        projected_normal[:, 1] *= 1-slope
        bc = 2*s[:, 1:2]*cu-s[:, 2:3]*projected_normal
        bn = np.einsum("nh,nhi->ni",bh,self.H)-s[:, 2:3]*self.V-self.r*bc
        br = (difference*self.II).sum(axis=(1,2))+2*s[:, 1]-dot(bc,self.N)
        bw = np.zeros_like(self.W)
        bw[:, 0] = bx+bc
        bw[:, 1:3] = 2*(total @ self.A)
        bw[:, 3:6] = bh[:, :, None]*self.N[:, None]
        cross_load = (self.sign/self.area)[:, None]*(bn-self.N*dot(self.N,bn)[:, None])
        bw[:, 1] += np.cross(self.A[:, 1],cross_load)
        bw[:, 2] += np.cross(cross_load,self.A[:, 0])
        bd = np.sum(.1*br-s[:, 0]-s[:, 1])
        return bw, float(bd)
