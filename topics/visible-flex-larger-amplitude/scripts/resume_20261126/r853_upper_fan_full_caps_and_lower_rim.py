#!/usr/bin/env python3
"""R853 analytic partial field on the original R846 metric. Optional point evaluation on the named real charts."""
import argparse
import json
from functools import lru_cache
from math import acos, atan, cos, hypot, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

B, RHO, EPS = .24, .205, 1.e-6
L0 = pi * RHO / 2 + EPS
T = L0 + .006
INFLECT = sqrt((27 - sqrt(369)) / 4)
EY = np.array([0., 1., 0.])


def smooth(h):
    h = min(1., max(0., h))
    return h**3 * (10 + h * (-15 + 6*h))


def integrate(func, lo, hi, breaks=()):
    if hi < lo:
        return -integrate(func, hi, lo, breaks)
    if hi == lo:
        return 0.
    return quad(func, lo, hi, points=[x for x in breaks if lo < x < hi],
                epsabs=3.e-13, epsrel=3.e-13, limit=100)[0]


def original_f(w):
    return .7 * (1+w*w/3) * sqrt(1-w*w/9)


def original_fp(w):
    return .7*w*(5-w*w) / (9*sqrt(1-w*w/9))


@lru_cache(maxsize=2048)
def spine(w):
    v = abs(w)
    if v > INFLECT:
        h, k = spine(INFLECT)
        return h + (v-INFLECT)*k, np.copysign(k, w)
    if v >= .13:
        return original_f(w), original_fp(w)
    def slope(vv):
        return smooth((vv-.025)/.105) * original_fp(vv)
    height = original_f(.13) - integrate(slope, v, .13, (.025,))
    return height, np.copysign(slope(v), w)


def alpha(u):
    u = min(L0, max(0., u))
    h = min(u, L0-u)/EPS
    prim = (h**4 * (2.5-3*h+h*h)) if h < 1 else (h-.5)
    angle = EPS * prim / RHO
    return angle if u <= L0/2 else pi/2-angle


def axes(w, a):
    beta = atan(spine(w)[1]) / a
    tangent = np.array([cos(beta), 0., sin(beta)])
    inward = np.array([sin(beta), 0., -cos(beta)])
    return tangent, inward


@lru_cache(maxsize=4096)
def base(w, a):
    cuts = (-INFLECT, -.13, -.025, 0., .025, .13, INFLECT)
    def component(v, i):
        slope = spine(v)[1]
        theta = atan(slope)/a
        return hypot(1., slope) * (cos(theta) if i == 0 else sin(theta))
    return np.array([integrate(lambda v: component(v, 0), 0., w, cuts), 0.,
                     spine(0.)[0] + integrate(lambda v: component(v, 1), 0., w, cuts)])


@lru_cache(maxsize=4096)
def meridian(u, a):
    cuts = (EPS, L0/2, L0-EPS, L0)
    radial = integrate(lambda v: sin(alpha(v)), 0., u, cuts)
    axial = integrate(lambda v: hypot(cos(alpha(v)), sqrt(max(0., 1-a*a))*sin(alpha(v))),
                      0., u, cuts)
    return radial, axial


def material_foot(x, z):
    def normal_equation(w):
        height, slope = spine(w)
        return w + (height-z)*slope-x
    delta = 2.
    while normal_equation(x-delta) > 0 or normal_equation(x+delta) < 0:
        delta *= 2.
    w = brentq(normal_equation, x-delta, x+delta, xtol=5.e-15)
    height, slope = spine(w)
    return w, (height-z)*hypot(1., slope)


class Fan:
    def __init__(self, time):
        if not 0 <= time <= .9:
            raise ValueError("phase outside [0,.9]")
        self.time = time
        theta = acos(.75)*smooth(time/.9)
        self.a, self.b = cos(theta), sin(theta)
        self.dt, self.pt = meridian(T, self.a)
        self.y0 = B + meridian(T, 1.)[1]
        t0, j0 = axes(INFLECT, 1.)
        tt, jt = axes(INFLECT, self.a)
        fan = self.a*jt+self.b*EY
        norm = -self.b*jt+self.a*EY
        self.rotation = np.column_stack((t0, j0, EY)) @ np.column_stack((tt, fan, norm)).T
        p0 = base(INFLECT, 1.) + self.dt*j0 + self.y0*EY
        pt = base(INFLECT, self.a) + self.a*self.dt*jt + (B+self.pt)*EY
        self.shift = p0-self.rotation@pt

    def raw_cap(self, w, d, sign):
        jt = axes(w, self.a)[1]
        return (base(w, self.a) + self.a*d*jt
                + sign*(B+self.pt+self.b*(d-self.dt))*EY)

    def signed(self, p):
        return self.rotation@p+self.shift

    def cap(self, x, z, sign):
        w, d = material_foot(x, z)
        return self.signed(self.raw_cap(w, d, sign))

    def center(self, w, y):
        if abs(w) > INFLECT or abs(y) > B:
            raise ValueError("outside the paid upper central band")
        return self.signed(base(w, self.a)+y*EY)

    def roll(self, w, u, sign):
        if abs(w) > INFLECT or not 0 <= u <= T:
            raise ValueError("outside the paid upper shoulder")
        d, p = meridian(u, self.a)
        return self.signed(base(w, self.a)+self.a*d*axes(w, self.a)[1]+sign*(B+p)*EY)

    def cap_jet(self, x, z, sign):
        w, d = material_foot(x, z)
        source_t, source_j = axes(w, 1.)
        tangent, inward = axes(w, self.a)
        director = self.a*inward + sign*self.b*EY
        normal = -self.b*inward + sign*self.a*EY
        if abs(w) >= INFLECT or abs(w) <= .025:
            kappa = 0.
        else:
            slope = original_fp(w)
            v = 1-w*w/9
            second = .7*(5/9-w*w/3+2*w**4/81) / v**1.5
            if abs(w) < .13:
                h = (abs(w)-.025)/.105
                second = (smooth(h)*second + 30*h*h*(1-h)**2*abs(slope)/.105)
            kappa = -second/(1+spine(w)[1]**2)**1.5
        curvature = -kappa*self.b/(self.a*(1-d*kappa))
        differential = self.rotation@(np.outer(tangent, source_t)+np.outer(director, source_j))
        return dict(position=self.cap(x, z, sign), dx=differential[:, 0], dz=differential[:, 2],
                    normal=self.rotation@normal, dxx=curvature*source_t[0]**2*(self.rotation@normal),
                    dxz=curvature*source_t[0]*source_t[2]*(self.rotation@normal),
                    dzz=curvature*source_t[2]**2*(self.rotation@normal))

    def witnesses(self):
        w, d = INFLECT, self.dt+1.53
        positive = self.signed(self.raw_cap(w, d, 1))
        negative = self.signed(self.raw_cap(w, d, -1))
        return dict(phase=self.time, cap_pair_distance=float(np.linalg.norm(positive-negative)),
                    negative_axial_excess=float(-self.y0-negative[1]),
                    upper_bound_lower_path=2*(B+T), grip_segment=1.53)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", required=True, type=float)
    parser.add_argument("--chart", choices=("cap", "center", "roll", "witness"), default="witness")
    parser.add_argument("--first", type=float, default=0., help="cap x or upper graph abscissa")
    parser.add_argument("--second", type=float, default=0., help="cap z, central y or roll u")
    parser.add_argument("--sign", type=int, choices=(-1, 1), default=1)
    opt = parser.parse_args()
    fan = Fan(opt.phase)
    if opt.chart == "cap":
        row = fan.cap_jet(opt.first, opt.second, opt.sign)
    elif opt.chart == "center":
        row = dict(position=fan.center(opt.first, opt.second))
    elif opt.chart == "roll":
        row = dict(position=fan.roll(opt.first, opt.second, opt.sign))
    else:
        row = fan.witnesses()
    print(json.dumps(row, default=lambda x: x.tolist(), sort_keys=True))


if __name__ == "__main__":
    main()
