"""R862 fixed-material central Cartesian seed with literal two-sided hard jets."""
from fractions import Fraction as Q
from functools import lru_cache

import numpy as np

from r860_actual_cap_clocks_and_full_Cartesian_tensor import RATE, T0
from r860_shared_exact_hard_seam import OUT, RIM
from r860_whole_positive_outer_collar import CUT, SIM, ZTOP, pack


def binary(value):
    return Q.from_float(float(value))


def signed_endpoint_integrals(r, h):
    """The definite integrals of chi and u*chi, plus the actual first two derivatives of chi."""
    if r >= h:
        return h / 2, h * h / 7, Q(0), Q(0), Q(0)
    y = r / h
    chi = 1 - y**3 * (10 - 15*y + 6*y*y)
    first = -30*y*y*(1-y)**2 / h
    second = -60*y*(1-y)*(1-2*y) / h**2
    mass = h*y*(1 - y**3*(Q(5, 2) - 3*y + y*y))
    moment = h*h*y*y*(Q(1, 2) - y**3*(2 - Q(5, 2)*y + Q(6, 7)*y*y))
    return mass, moment, chi, first, second


class ChordSeed:
    """One exact central surface on 0 <= t <= T0. The caller joins the original R860 outer collar.

    The four real channels multiply e^(i phi), e^(-3i phi), cos(2 phi), and 1.
    The first two channels form the horizontal complex coordinate. The last two give height.
    Only the numerical trigonometric observation is floating point; the radial source is rational.
    """
    def __init__(self, mother, collar, *, width=Q(1, 4096)):
        if len(mother) != 9:
            raise ValueError('Expected the original nine material cut values.')
        self.v, self.v1, self.mass = map(binary, mother[-3:])
        if (self.v, self.v1, self.mass) != (collar.v, collar.v1, collar.M):
            raise ValueError('The height seed and true collar have different material endpoints.')
        if not (0 < self.v < Q(1, 10**10) and 0 < SIM*self.mass < Q(21, 10**9)
                and abs(self.v1 / SIM) < Q(1, 10**8)):
            raise ValueError('Mother cut outside the proved all-angle input.')
        self.t0 = binary(T0)
        self.width = Q(width)
        if not 0 < self.width <= Q(1, 3):
            raise ValueError('Endpoint collars require 0 < h <= 1/3.')
        u = self.t0*binary(RATE)
        T = Q(3, 4)
        b = T**3/3
        v = self.t0*OUT
        re = RIM - SIM*CUT
        self.P = ((T, -b, T*T, Q(0)), (re, Q(0), Q(0), ZTOP - SIM*self.mass))
        self.A = ((u, -u*T*T, 2*T*u, Q(0)), (v, Q(0), Q(0), v*self.v))
        self.B = ((Q(0), -2*T*u*u, 2*u*u, Q(0)), (Q(0), Q(0), Q(0), -v*v*self.v1/SIM))
        h = self.width
        self.C = tuple((self.P[1][k]-self.P[0][k] - h*(self.A[0][k]+self.A[1][k])/2
                        -h*h*(self.B[0][k]-self.B[1][k])/7)/(1-h) for k in range(4))
        self.true_material_breaks = tuple(self.t0*x for x in (Q(0), h, 1-h, Q(1)))

    @lru_cache(maxsize=8192)
    def radial(self, t):
        """Fourier channel amplitudes for the value and three ordinary material derivatives."""
        t = Q(t)
        if not 0 <= t <= self.t0:
            raise ValueError('Use the true outer collar for t > T0.')
        x = t / self.t0
        side = int(2*x > 1)
        sign = 1 - 2*side
        r = 1-x if side else x
        mass, moment, chi, dchi, ddchi = signed_endpoint_integrals(r, self.width)
        result = [[], [], [], []]
        for p, a, b, c in zip(self.P[side], self.A[side], self.B[side], self.C, strict=True):
            delta = a-c
            result[0].append(p + sign*(r*c + mass*delta) + moment*b)
            result[1].append((c + chi*delta + sign*r*chi*b) / self.t0)
            result[2].append((sign*dchi*delta + (chi + r*dchi)*b) / self.t0**2)
            result[3].append((ddchi*delta + sign*(2*dchi + r*ddchi)*b) / self.t0**3)
        return tuple(tuple(row) for row in result)

    def jet(self, t, phi, orders=None):
        """Dictionary indexed by (radial,angular), with broadcast material shapes followed by xyz."""
        if orders is None:
            orders = tuple((i, j) for i in range(3) for j in range(3))
        orders = tuple(orders)
        if any(i not in range(4) or j not in range(6) for i, j in orders):
            raise ValueError('Unsupported Cartesian derivative.')
        t, phi = np.broadcast_arrays(np.asarray(t, float), np.asarray(phi, float))
        if not np.isfinite(t).all() or not np.isfinite(phi).all():
            raise ValueError('Material labels must be finite.')
        labels, inverse = np.unique(t.reshape(-1), return_inverse=True)
        radial = np.array([self.radial(binary(x)) for x in labels], dtype=float).reshape(-1, 4, 4)
        angle = phi.reshape(-1)
        waves = np.exp(1j*angle), np.exp(-3j*angle), np.exp(2j*angle)
        fields = {}
        for i, j in orders:
            u, v, w, z = radial[inverse, i, :].T
            xy = u * (1j)**j * waves[0] + v * (-3j)**j * waves[1]
            height = w * ((2j)**j * waves[2]).real
            if not j:
                height = height + z
            fields[i, j] = np.stack((xy.real, xy.imag, height), axis=-1).reshape((*t.shape, 3))
        return fields

    def source_receipt(self):
        """Exact endpoint traces and the horizontal bounds for these particular four modes."""
        h = self.width
        c0, c3 = self.C[:2]
        a0, a3 = self.A[0][:2]
        b3 = self.B[0][1]
        a1 = self.A[1][0]
        radial_lower = min(c0-c3, c0+c3, a0-abs(a3)-h*abs(b3), a1)
        three_lower = self.P[0][0] + 3*(self.P[0][1]-h*abs(a3)/2-h*h*abs(b3)/7)
        # The -3 amplitude is nonpositive: it stays below -b+h*C3 in the
        # first collar and is nondecreasing toward its zero outer value elsewhere.
        if not (c3 > 0 and self.P[0][1]+h*c3 < 0 and radial_lower > 0 and three_lower > 0):
            raise ArithmeticError('Positive all-angle projection not proved for this material input.')
        ends = []
        for k, t in enumerate((Q(0), self.t0)):
            literal = self.radial(t)
            expect = (self.P[k], tuple(a/self.t0 for a in self.A[k]),
                      tuple(b/self.t0**2 for b in self.B[k]))
            if literal[:3] != expect:
                raise ArithmeticError('Unshared exact endpoint jets.')
            ends.append([[pack(c) for c in row] for row in expect])
        return dict(width=pack(h), real_breaks=[pack(r) for r in self.true_material_breaks],
                    true_end_modal_jets=ends, endpoint_labels='fixed R860 t, phi',
                    positive_det_x_phi_lower=pack(radial_lower*three_lower),
                    length_upper=pack(Q(1102,1000)+Q(815,1000)*h+Q(1221,1000)*h*h/7),
                    formal_tangent_rows=('radial Gram from synchronized length', 'mixed and angular still required'),
                    thin_seed_radius_qualified=False, whole_shell_certificate=False)
