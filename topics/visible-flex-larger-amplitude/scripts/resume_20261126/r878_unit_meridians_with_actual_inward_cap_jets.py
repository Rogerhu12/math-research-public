#!/usr/bin/env python3
"""Arclength-exact three-dimensional R878 meridians with the original R875 cap Cauchy data."""
import argparse
import json
import numpy as np
from scipy.integrate import quad_vec
from scipy.optimize import brentq
import r875_opposed_inward_caps_and_single_turn_closed_guide as shell


M = shell.B + shell.ROLL_LENGTH


class Meridian:
    """One original angular ruling label; use reflection sign -1 for the paired lower axial cap."""
    def __init__(self, s, phase, order=32):
        self.s = s
        self.phase = phase
        self.order = order
        self.q, _, self.j, _ = shell.section(np.asarray(s), order)
        lip_d = shell.profile(shell.ROLL_LENGTH, order)[0]
        self.rim = self.q + lip_d * self.j
        self.Y = shell.cap_dimensions(order)[1]
        self.rim_xyz = shell.cap(*self.rim, 1, phase, order)
        self.target = self.rim_xyz[1]
        self.ray_cuts = []
        if self.j[0] != 0.:
            for cut in shell.graph_cuts():
                v = (self.rim[0] - cut) / self.j[0]
                if 0. < v < M:
                    self.ray_cuts.append(float(v))
        imbalance = self.axial_imbalance(0.)
        roundoff = 64 * np.finfo(float).eps * (M + self.Y)
        if abs(imbalance) <= roundoff:
            self.delay = 0.
        else:
            if imbalance < 0. or self.axial_imbalance(shell.B) >= 0.:
                raise ArithmeticError("physical axial shooting bracket lost")
            self.delay = brentq(self.axial_imbalance, 0., shell.B,
                                xtol=2e-13, rtol=2e-14)

    def tangent(self, v, delay):
        x = self.rim[0] - v*self.j[0]
        h = shell.angle(x, self.phase)
        latitude = np.arcsin(-self.j[0] * np.sin(h))
        alpha, _ = shell.soft_turn(shell.ROLL_LENGTH - (v-delay), np.pi/2,
                                   shell.ROLL_RADIUS, shell.ROLL_SOFT)
        fraction = 1. - 2.*alpha/np.pi
        theta = latitude + (np.pi/2-latitude)*fraction
        horizontal = np.array([-self.j[0]*np.cos(h), -self.j[1]]) / np.cos(latitude)
        return np.array([np.cos(theta)*horizontal[0], -np.sin(theta),
                         np.cos(theta)*horizontal[1]])

    def integrate(self, v, delay):
        if v <= 0.:
            return np.zeros(3)
        e = shell.ROLL_SOFT
        span = shell.ROLL_LENGTH
        cuts = sorted(set(p for p in self.ray_cuts + [delay, delay+e, delay+span-e, delay+span]
                          if 0. < p < v))
        displacement, _ = quad_vec(lambda r: self.tangent(r, delay), 0., v, points=cuts,
                                   epsabs=2e-12, epsrel=2e-12)
        return displacement

    def axial_imbalance(self, delay):
        return -self.integrate(M, delay)[1] - self.target

    def position(self, v, sign):
        if not 0. <= v <= M or sign not in (-1, 1):
            raise ValueError("invalid true arclength or axial sign")
        p = self.rim_xyz + self.integrate(v, self.delay)
        if v == M:
            p[1] = 0.
        p[1] *= sign
        return p


def center(s, y, phase, order=32):
    ray = Meridian(s, phase, order)
    return ray.position(M-abs(y), 1 if y >= 0. else -1)


def shoulder(s, u, sign, phase, order=32):
    if not 0. <= u <= shell.T:
        raise ValueError("outside the original shoulder")
    if u > shell.ROLL_LENGTH:
        q, _, j, _ = shell.section(s, order)
        planar = q + shell.profile(u, order)[0]*j
        return shell.cap(*planar, sign, phase, order)
    ray = Meridian(s, phase, order)
    return ray.position(shell.ROLL_LENGTH-u, sign)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--material-s", type=float, required=True)
    parser.add_argument("--phase", type=float, default=.9)
    parser.add_argument("--order", type=int, default=32)
    opt = parser.parse_args()
    meridian = Meridian(opt.material_s, opt.phase, opt.order)
    print(json.dumps(dict(s=opt.material_s, phase=opt.phase, delay=meridian.delay,
                          measured_axial_residual=float(meridian.axial_imbalance(meridian.delay)),
                          half_material_length=M,
                          signed_radial_unit_curvature_upper=2.65,
                          remaining_gram_entries=["ss", "sv"]), sort_keys=True))


if __name__ == "__main__":
    main()
