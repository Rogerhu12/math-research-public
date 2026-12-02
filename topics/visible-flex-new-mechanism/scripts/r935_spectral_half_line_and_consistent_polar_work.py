"""DCT-IV half-line continuation of the actual returned four-mode metrics.

The symmetric kinetic operator, all differentiated fields, and the zero-mode
primitive use one spectral pair.  This is a numerical diagnostic, not a polar
or interval certificate.  The original finite-difference sources stay intact.
"""
import numpy as np
from scipy.fft import dct, dst
from scipy.linalg import eigh, lu_factor, lu_solve

from r935_four_even_height_spectral_coordinates_near_the_double_octic import Grid
from r935_actual_horizontal_mean_in_the_four_mode_work import ActualMeanWorks


class SpectralGrid(Grid):
    def __init__(self, old, cfg, count, length):
        super().__init__(old, cfg, count, length)
        self.frequency = np.pi * (np.arange(count) + .5) / length
        basis = dct(np.eye(count), type=4, axis=0, norm="ortho")
        self.K = (basis * self.frequency[None, :]**2) @ basis.T
        self.K = (self.K + self.K.T) / 2

    def set(self, c):
        super().set(c)
        self._matrices, self._pairs, self._factors = {}, {}, {}

    def matrix(self, j):
        if j not in self._matrices:
            A = self.K.copy()
            A[np.diag_indices(self.n)] += j*j-(j*j-1)*self.potential
            self._matrices[j] = A
        return self._matrices[j]

    def closest(self, j):
        vals = eigh(self.matrix(j), subset_by_index=(0, min(j+12, self.n-2)),
                    eigvals_only=True, check_finite=False, driver="evr")
        return int(np.argmin(np.abs(vals)))

    def mode(self, j, index):
        key = j, index
        if key not in self._pairs:
            vals, vectors = eigh(self.matrix(j), subset_by_index=(index, index),
                                 check_finite=False, driver="evr")
            y = vectors[:, 0]
            if y[0] < 0:
                y = -y
            self._pairs[key] = float(vals[0]), y
        value, y = self._pairs[key]
        return value, y/np.sqrt(self.dx), -(self.dp @ (y*y))

    def solve_regular(self, j, rhs):
        if j not in self._factors:
            self._factors[j] = lu_factor(self.matrix(j), check_finite=False)
        return lu_solve(self._factors[j], rhs, check_finite=False)

    def derivative(self, v, parity):
        if parity == 1:
            return -dst(self.frequency*dct(v, type=4, norm="ortho"),
                        type=4, norm="ortho")
        if parity == -1:
            return dct(self.frequency*dst(v, type=4, norm="ortho"),
                       type=4, norm="ortho")
        raise ValueError("parity must be plus or minus one")

    def odd_primitive(self, v):
        return dst(dct(v, type=4, norm="ortho")/self.frequency,
                   type=4, norm="ortho")


class SpectralWorks(ActualMeanWorks):
    def der(self, v, parity):
        return self.g.derivative(v, parity)

    def second(self, T):
        g = self.g
        field = np.zeros_like(self.first[3])
        for j in self.even:
            E, J, G = self.h(T, j)
            if j == 0:
                a = -G/(2*g.rho)
                b = np.zeros_like(a)
                cx = (-E/2-g.rhox*self.der(a, 1))/(g.u**2)
                c = g.odd_primitive(cx)
            else:
                rhs = (j*(E+(g.potential-1)*G)/2+self.der(J, -1)+2*g.z*J)/(g.V*g.u**2)
                b = g.u*g.solve_regular(j, rhs)
                a = -G/(2*g.rho)-j*b
                c = (g.rho*self.der(b, 1)-g.rhox*(j*a+b)+J)/(j*g.u**2)
            field += self.wave(j, (a, b, c))
        return field

    def linear_diagnostic(self):
        g = self.g
        Xx = np.stack((g.rhox[:, None]*self.cp,
                       g.rhox[:, None]*self.sp,
                       np.broadcast_to(g.u[:, None]**2, (g.n, len(self.p)))), axis=-1)
        Xp = np.stack((-g.rho[:, None]*self.sp,
                        g.rho[:, None]*self.cp,
                        np.zeros((g.n, len(self.p)))), axis=-1)
        ref = np.stack((Xx, Xp))
        E0 = g.rhox*g.rhox+g.u**4
        G0 = g.rho*g.rho
        result = {}
        for j in (3, 13):
            T = self.strain(ref, self.first[j], np.ones(3))
            ratio = np.maximum.reduce((np.abs(T[0])/E0[:, None],
                                       np.abs(T[1])/np.sqrt(E0*G0)[:, None],
                                       np.abs(T[2])/G0[:, None]))
            result[str(j)] = dict(
                whole_truncated_grid=float(np.max(ratio)),
                compact_x_le_4=float(np.max(ratio[g.x <= 4])),
                explanation="linear Gram residual; neither subset is a whole-pole certificate")
        return result
