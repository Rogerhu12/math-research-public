"""R1202 closed shell with translating rotational bulge and fixed unequal caps.

All length variables are meridian arclengths. The reference is always t=0.
side_jet returns F, F_theta, F_s, F_thetatheta, F_thetas, F_ss.
disk_jet uses ordinary Cartesian disk coordinates. Quadrature approximates
the defining smooth integrals; it is not an interval or reach certificate.
"""
from functools import lru_cache
from math import cos, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


A0, R, E, STRAIGHT = pi / 2 - .01, 1.03, .003, .20
BASE, LOWER, UPPER, STROKE = 1.13, .04, 3.15, 3.05
END_RADIUS = {-1: 1.02, 1: 1.04}
TURN = R * A0 + E
HALF = 2 * TURN + STRAIGHT
BULGE = 2 * HALF
MIDDLE = LOWER + BULGE + UPPER


def ease(x):
    if x <= 0:
        return 0.
    if x >= 1:
        return 1.
    return x ** 3 * (10 + x * (-15 + 6 * x))


def ease_derivative(x):
    return 30 * x ** 2 * (1 - x) ** 2 if 0 < x < 1 else 0.


def ease_primitive(x):
    if x <= 0:
        return 0.
    if x >= 1:
        return x - .5
    return x ** 4 * (2.5 + x * (-3 + x))


def turn_angle(u, radius, angle):
    length = radius * angle + E
    if u <= E:
        return E * ease_primitive(u / E) / radius
    if u >= length - E:
        return angle - E * ease_primitive((length - u) / E) / radius
    return (u - E / 2) / radius


def integrate(fun, lo, hi, knots=()):
    if hi == lo:
        return 0.
    if hi < lo:
        return -integrate(fun, hi, lo, knots)
    return quad(fun, lo, hi, points=sorted({k for k in knots if lo < k < hi}),
                epsabs=3e-13, epsrel=3e-13, limit=160)[0]


@lru_cache(maxsize=4096)
def turn(u, radius, angle):
    length = radius * angle + E
    knots = (E, length - E)
    ang = turn_angle(u, radius, angle)
    speed = ease(u / E) * ease((length - u) / E) / radius
    dr = integrate(lambda x: sin(turn_angle(x, radius, angle)), 0, u, knots)
    dz = integrate(lambda x: cos(turn_angle(x, radius, angle)), 0, u, knots)
    return dr, dz, ang, speed


def half_bulge(u):
    if u <= TURN:
        dr, z, ang, speed = turn(u, R, A0)
        return BASE + dr, z, ang, speed
    dr, dz, _, _ = turn(TURN, R, A0)
    if u <= TURN + STRAIGHT:
        v = u - TURN
        return BASE + dr + v * sin(A0), dz + v * cos(A0), A0, 0.
    dr_back, dz_back, ang, speed = turn(HALF - u, R, A0)
    return (BASE + 2 * dr + STRAIGHT * sin(A0) - dr_back,
            2 * dz + STRAIGHT * cos(A0) - dz_back, ang, -speed)


PEAK, HEIGHT, _, _ = half_bulge(HALF)


def phase_shift(t):
    if not 0 <= t <= 1:
        raise ValueError("phase outside [0,1]")
    return STROKE * t * t


def profile(x, t):
    """radius, axial height, signed inclination and inclination derivative."""
    start = LOWER + phase_shift(t)
    if x < 0 or x > MIDDLE:
        sign = -1 if x < 0 else 1
        u = -x if sign < 0 else x - MIDDLE
        rad = END_RADIUS[sign]
        if u > rad * pi / 2 + E + 1e-12:
            raise ValueError("arclength outside side and end rounds")
        dr, dz, ang, speed = turn(min(u, rad * pi / 2 + E), rad, pi / 2)
        rim_z = 0. if sign < 0 else MIDDLE - BULGE + 2 * HEIGHT
        return BASE - dr, rim_z + sign * dz, -sign * ang, -speed
    u = x - start
    if u <= 0:
        return BASE, x, 0., 0.
    if u >= BULGE:
        return BASE, x - BULGE + 2 * HEIGHT, 0., 0.
    if u <= HALF:
        r, z, ang, speed = half_bulge(u)
        return r, start + z, ang, speed
    r, z, ang, speed = half_bulge(BULGE - u)
    return r, start + 2 * HEIGHT - z, -ang, speed


def profile_knots(t):
    start = LOWER + phase_shift(t)
    arm = (0., E, TURN - E, TURN, TURN + STRAIGHT, TURN + STRAIGHT + E,
           HALF - E, HALF)
    return sorted({0., MIDDLE, *(start + x for x in arm),
                   *(start + BULGE - x for x in arm)})


def cumulative(x, t):
    return integrate(lambda u: profile(u, t)[0], 0., x, profile_knots(t))


def pulse(x, lo, hi, width):
    """Normalized bump, its derivative, and its cumulative mass."""
    if x <= lo:
        return 0., 0., 0.
    if x >= hi:
        return 0., 0., 1.
    mass = hi - lo - width
    if x <= lo + width:
        y = (x - lo) / width
        return (ease(y) / mass, ease_derivative(y) / (width * mass),
                width * ease_primitive(y) / mass)
    if x >= hi - width:
        y = (hi - x) / width
        return (ease(y) / mass, -ease_derivative(y) / (width * mass),
                1 - width * ease_primitive(y) / mass)
    return 1 / mass, 0., (x - lo - width / 2) / mass


def marked_arclength(s, t, marking="arclength"):
    if marking not in ("arclength", "rigid_bulge", "area"):
        raise ValueError("unknown marking")
    p = phase_shift(t)
    if s <= 0 or s >= MIDDLE or p == 0 or marking == "arclength":
        return s, 1., 0.
    if marking == "rigid_bulge":
        l, dl, il = pulse(s, .005, .035, .005)
        h, dh, ih = pulse(s, LOWER + BULGE + .01, MIDDLE - .01, .02)
        return s + p * (il - ih), 1 + p * (l - h), p * (dl - dh)
    if s <= LOWER or s >= MIDDLE - (UPPER - STROKE):
        return s, 1., 0.
    source = cumulative(s, 0.)
    x = brentq(lambda v: cumulative(v, t) - source, 0., MIDDLE,
               xtol=5e-14, rtol=2e-14)
    r0, _, ang0, _ = profile(s, 0.)
    r, _, ang, _ = profile(x, t)
    dx = r0 / r
    return x, dx, sin(ang0) / r - r0 * sin(ang) * dx / r ** 2


def side_jet(theta, s, t, marking="arclength"):
    x, dx, ddx = marked_arclength(s, t, marking)
    r, z, ang, speed = profile(x, t)
    er = np.array([cos(theta), sin(theta), 0.])
    et = np.array([-sin(theta), cos(theta), 0.])
    ez = np.array([0., 0., 1.])
    tangent = sin(ang) * er + cos(ang) * ez
    acceleration = speed * (cos(ang) * er - sin(ang) * ez)
    return np.asarray([r * er + z * ez, r * et, dx * tangent, -r * er,
                       dx * sin(ang) * et, dx * dx * acceleration + ddx * tangent])


def disk_jet(x, y, sign, t):
    rad = END_RADIUS[sign]
    end = rad * pi / 2 + E
    s = -end if sign == -1 else MIDDLE + end
    r, z, _, _ = profile(s, t)
    if x * x + y * y > (r + 2e-13) ** 2:
        raise ValueError("point outside the marked polar disk")
    return np.asarray([[x, y, z], [1., 0., 0.], [0., 1., 0.],
                       [0., 0., 0.], [0., 0., 0.], [0., 0., 0.]])


def scattering(momentum, t):
    if abs(momentum) >= BASE:
        raise ValueError("through momentum must have magnitude below the rim radius")
    def values(u):
        r = profile(u, t)[0]
        c = sqrt(1 - (momentum / r) ** 2)
        return 1 / c, momentum / (r * r * c), c
    knots = profile_knots(t)
    return tuple(integrate(lambda u: values(u)[i], 0., MIDDLE, knots)
                 for i in range(3))
