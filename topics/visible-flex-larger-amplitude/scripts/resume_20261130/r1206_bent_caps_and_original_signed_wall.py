"""R1206. The physical marked sphere and its Cartesian two-jet.

Material angle is in radians. ``side_jet(u, phi, t)`` uses baseline
arclength increasing from the lower to the upper cap. On a disk
``cap_jet(x, y, upper, t)`` uses its material Cartesian disk coordinates.
Each returns (P, P_1, P_2, P_11, P_12, P_22). The fixed first form
comes from time t=0, for which q=-0.30. No meshes or fit parameters
enter these formulas. SciPy scalar quadrature evaluates the primitives.
"""

from functools import lru_cache
from math import cos, hypot, isfinite, pi, sin

import numpy as np
from scipy.integrate import quad


R = 0.55
C = 0.01
END = 0.0003
TURN = R * pi / 2 + END
SIDE_LENGTH = 2 * TURN + 2 * C
X_PLUS = 0.95
WIDTH = 0.98
X_MINUS = X_PLUS - WIDTH
EASE = 0.01
ANGLE = 0.30


def step(s):
    if s <= 0:
        return 0.0
    if s >= 1:
        return 1.0
    return s**3 * (10 + s * (-15 + 6 * s))


def step_primitive(s):
    if s <= 0:
        return 0.0
    if s >= 1:
        return s - 0.5
    return s**4 * (2.5 + s * (-3 + s))


def window_mass(v, length, ease):
    if v <= 0:
        return 0.0
    if v >= length:
        return length - ease
    if v <= ease:
        return ease * step_primitive(v / ease)
    if v >= length - ease:
        return length - ease - ease * step_primitive((length - v) / ease)
    return v - ease / 2


def integrate(func, start, end, knots):
    if end < start:
        return -integrate(func, end, start, knots)
    if end == start:
        return 0.0
    cuts = sorted(k for k in knots if start < k < end)
    return quad(func, start, end, points=cuts, epsabs=2e-14,
                epsrel=2e-14, limit=160)[0]


def angle_time(t):
    if not isfinite(t) or not 0 <= t <= 1:
        raise ValueError("Time must belong to [0, 1]")
    return ANGLE * (2 * t**2 - 1)


def turning(v):
    return window_mass(v, TURN, END) / R


@lru_cache(maxsize=16384)
def quarter(v):
    knots = (END, TURN - END)
    r = 1 - integrate(lambda w: sin(turning(w)), 0, v, knots)
    z = C + integrate(lambda w: cos(turning(w)), 0, v, knots)
    p = turning(v)
    k = step(v / END) * step((TURN - v) / END) / R
    return r, z, -sin(p), cos(p), -k * cos(p), -k * sin(p)


def initial_disk_dimensions():
    """Return planar material radius and absolute baseline cap height."""
    return quarter(TURN)[:2]


def side_profile(u):
    if not isfinite(u) or not 0 <= u <= SIDE_LENGTH:
        raise ValueError("Meridional coordinate is outside the side")
    if u < TURN:
        r, z, rv, zv, rvv, zvv = quarter(TURN - u)
        return r, -z, -rv, zv, rvv, -zvv
    if u <= TURN + 2 * C:
        return 1.0, u - TURN - C, 0.0, 1.0, 0.0, 0.0
    return quarter(min(TURN, u - TURN - 2 * C))


def fraction(x):
    return window_mass(X_PLUS - x, WIDTH, EASE) / (WIDTH - EASE)


def fraction_d(x):
    v = X_PLUS - x
    return -step(v / EASE) * step((WIDTH - v) / EASE) / (WIDTH - EASE)


@lru_cache(maxsize=16384)
def rail(x, q):
    knots = (X_MINUS, X_MINUS + EASE, X_PLUS - EASE, X_PLUS)
    xx = X_PLUS + integrate(lambda h: cos(q * fraction(h)), X_PLUS, x, knots)
    zz = -integrate(lambda h: sin(q * fraction(h)), X_PLUS, x, knots)
    theta = q * fraction(x)
    dtheta = q * fraction_d(x)
    return xx, zz, cos(theta), -sin(theta), -sin(theta) * dtheta, -cos(theta) * dtheta


def push_jet(jet, q):
    p, d1, d2, d11, d12, d22 = jet
    x, y, z = p
    xx, zz, ux, vx, uxx, vxx = rail(float(x), float(q))

    def dif(w):
        return np.array((ux * w[0], w[1], vx * w[0] + w[2]))

    hessian = np.array((uxx, 0.0, vxx))
    return (np.array((xx, y, z + zz)), dif(d1), dif(d2),
            dif(d11) + hessian * d1[0]**2,
            dif(d12) + hessian * d1[0] * d2[0],
            dif(d22) + hessian * d2[0]**2)


def side_jet(u, phi, t):
    r, z, du_r, du_z, duu_r, duu_z = side_profile(float(u))
    n = np.array((cos(phi), sin(phi), 0.0))
    tangent = np.array((-sin(phi), cos(phi), 0.0))
    ez = np.array((0.0, 0.0, 1.0))
    jet = (r * n + z * ez, du_r * n + du_z * ez, r * tangent,
           duu_r * n + duu_z * ez, du_r * tangent, -r * n)
    return push_jet(jet, angle_time(t))


def cap_jet(x, y, upper, t):
    radius, height = initial_disk_dimensions()
    if not isfinite(x) or not isfinite(y) or hypot(x, y) > radius + 1e-14:
        raise ValueError("Cartesian material label lies outside the disk")
    p = np.array((x, y, height if upper else -height))
    zero = np.zeros(3)
    jet = (p, np.array((1.0, 0.0, 0.0)), np.array((0.0, 1.0, 0.0)),
           zero, zero, zero)
    return push_jet(jet, angle_time(t))


def fundamental_forms(jet):
    _, p1, p2, p11, p12, p22 = jet
    matrix = np.stack((p1, p2))
    normal = np.cross(p1, p2)
    normal /= np.linalg.norm(normal)
    b11, b12, b22 = (np.dot(normal, w) for w in (p11, p12, p22))
    return matrix @ matrix.T, np.array(((b11, b12), (b12, b22))), normal
