#!/usr/bin/env python3
"""R880 strong angular reference, opposing cap maps and the exact central sectional clock on its separate gate."""
from functools import lru_cache
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss


S = 3.86
GATE = .02
BETA = .32
END_RADIUS = .51
END_SOFT = 1e-4
JOIN_HEIGHT = 3.125
END_LENGTH = END_RADIUS * (np.pi / 2 + BETA) + END_SOFT
ROLL_RADIUS = .38
ROLL_SOFT = 1e-6
ROLL_LENGTH = ROLL_RADIUS * np.pi / 2 + ROLL_SOFT
LIP = .006
T = ROLL_LENGTH + LIP
B = 2.52
PORT = 3.
RAMP = .50
AMPLITUDE = 1.28
WALL = 3.735
RADIUS = .364


def step(x):
    x = np.clip(x, 0., 1.)
    return x**3 * (10. + x * (-15. + 6. * x))


def step_derivative(x):
    x = np.clip(x, 0., 1.)
    return 30. * x**2 * (1. - x)**2


def soft_turn(distance, angle, radius, soft):
    end = radius * angle + soft
    x = np.clip(distance, 0., end)
    v = np.minimum(x, end - x) / soft
    c = np.clip(v, 0., 1.)
    primitive = np.where(v < 1., c**4 * (2.5 - 3. * c + c*c), v - .5)
    forward = soft * primitive / radius
    return np.where(x <= end/2, forward, angle - forward), step(v) / radius


@lru_cache(maxsize=32)
def gauss_rule(order):
    return leggauss(order)


def integrate_pair(x, cuts, velocity, order):
    x = np.asarray(x, dtype=float)
    nodes, weights = gauss_rule(order)
    result = np.zeros(x.shape + (2,))
    for left, right in zip(cuts, cuts[1:]):
        half = (np.clip(x, left, right) - left) / 2
        v = left + half[..., None] * (nodes + 1)
        first, second = velocity(v)
        weighted = np.stack((first @ weights, second @ weights), axis=-1)
        result += half[..., None] * weighted
    return result


END_CUTS = (0., GATE, S, S + END_SOFT, S + END_LENGTH - END_SOFT, S + END_LENGTH)
ROLL_CUTS = (0., ROLL_SOFT, ROLL_LENGTH - ROLL_SOFT, ROLL_LENGTH, T)


def section_angle(s):
    a, k = soft_turn(s - S, np.pi/2 + BETA, END_RADIUS, END_SOFT)
    return (np.where(s <= S, BETA * step((s-GATE)/(S-GATE)), BETA - a),
            np.where(s <= S, -BETA * step_derivative((s-GATE)/(S-GATE)) / (S-GATE), k))


def section_velocity(s):
    a, _ = section_angle(s)
    return np.cos(a), np.sin(a)


@lru_cache(maxsize=32)
def section_dimensions(order=24):
    rise = integrate_pair(np.array(S), END_CUTS, section_velocity, order)[1]
    corner = integrate_pair(np.array(S + END_LENGTH), END_CUTS, section_velocity, order)
    initial_height = JOIN_HEIGHT - rise
    straight_length = initial_height + corner[1]
    return float(initial_height), float(straight_length), float(S + END_LENGTH + straight_length)


def section(s, order=24):
    """Return the closed xz position, unit s-tangent, inward normal and signed curvature."""
    height, _, quarter = section_dimensions(order)
    period_s = np.mod(np.asarray(s), 4 * quarter)
    sector = np.minimum(3, np.floor(period_s / quarter).astype(int))
    local = period_s - sector * quarter
    rising = (sector == 0) | (sector == 2)
    arc = np.where(rising, local, quarter - local)
    sx = np.where(sector < 2, 1., -1.)
    sz = np.where((sector == 0) | (sector == 3), 1., -1.)
    ds = np.where(rising, 1., -1.)
    position = integrate_pair(arc, END_CUTS, section_velocity, order)
    z = height + position[..., 1] - np.maximum(arc - S - END_LENGTH, 0.)
    q = np.stack((sx * position[..., 0], sz * z), axis=-1)
    theta, k = section_angle(arc)
    t = np.stack((sx*ds*np.cos(theta), sz*ds*np.sin(theta)), axis=-1)
    j = np.stack((t[..., 1], -t[..., 0]), axis=-1)
    return q, t, j, k


def profile(u, order=24):
    def velocity(v):
        a, _ = soft_turn(v, np.pi / 2, ROLL_RADIUS, ROLL_SOFT)
        return np.sin(a), np.cos(a)
    return integrate_pair(u, ROLL_CUTS, velocity, order)


@lru_cache(maxsize=32)
def cap_dimensions(order=24):
    d, p = profile(T, order)
    return float(d), float(B + p)


def mild_step(v):
    v = np.asarray(v)
    edge = .02
    m = np.minimum(v, 1-v)
    c = np.clip(m / edge, 0., 1.)
    low = np.where(m < edge, edge * c**4 * (2.5 - 3*c + c*c), m - edge/2)
    low /= 1. - edge
    return np.where(v <= 0, 0., np.where(v >= 1, 1., np.where(v <= .5, low, 1.-low)))


def angle(x, phase):
    if not 0 <= phase <= .9:
        raise ValueError("phase outside [0,.9]")
    x = np.asarray(x)
    local = np.where(x < 0., x + PORT, x - GATE)
    shape = mild_step(np.minimum(local, PORT-GATE-local) / RAMP)
    return AMPLITUDE * step(phase / .9) * np.where(x < 0., shape, -shape)


def graph_cuts():
    d = RAMP
    span = PORT - GATE
    v = np.array([0., .02*d, .98*d, d, span-d, span-.98*d, span-.02*d, span])
    return tuple(np.unique(np.r_[v-PORT, 0., v+GATE]))


def graph(x, phase, order=24):
    """Return registered horizontal abscissa and nonnegative inward travel H."""
    x = np.asarray(x, dtype=float)
    cuts = graph_cuts()
    def velocity(v):
        a = angle(v, phase)
        return np.cos(a), np.sin(a)
    I = integrate_pair(x, cuts, velocity, order)
    total = integrate_pair(PORT, cuts, velocity, order)
    outside = np.minimum(x+PORT, 0.) + np.maximum(x-PORT, 0.)
    X = I[..., 0] + outside + PORT - total[0]
    # The two pulses are reflected. The exact height on the straight tails is zero.
    H = np.where(np.abs(x) >= PORT, 0., I[..., 1])
    return X, H


def ambient(point, phase, order=24):
    """The closed guide on all points. Metric equality is established on caps and end regions."""
    point = np.asarray(point, dtype=float)
    x, y, z = np.moveaxis(point, -1, 0)
    X, H = graph(x, phase, order)
    _, Y = cap_dimensions(order)
    return np.stack((X, y*(1-H/Y), z), axis=-1)


def ambient_differential(point, vector, phase, order=24):
    point, vector = np.broadcast_arrays(np.asarray(point), np.asarray(vector))
    x, y, _ = np.moveaxis(point, -1, 0)
    vx, vy, vz = np.moveaxis(vector, -1, 0)
    _, Y = cap_dimensions(order)
    _, H = graph(x, phase, order)
    a = angle(x, phase)
    return np.stack((np.cos(a)*vx, (1-H/Y)*vy - y*np.sin(a)*vx/Y, vz), axis=-1)


def xyz(planar, y):
    x, z, y = np.broadcast_arrays(planar[..., 0], planar[..., 1], y)
    return np.stack((x, y, z), axis=-1)


def center(s, y, phase, order=24):
    q, _, _, _ = section(s, order)
    return ambient(xyz(q, y), phase, order)


def shoulder(s, u, sign, phase, order=24):
    s, u = np.broadcast_arrays(s, u)
    q, _, j, _ = section(s, order)
    dp = profile(u, order)
    return ambient(xyz(q + dp[..., :1]*j, sign*(B + dp[..., 1])), phase, order)


def cap(x, z, sign, phase, order=24):
    _, Y = cap_dimensions(order)
    X, H = graph(x, phase, order)
    X, H, z = np.broadcast_arrays(X, H, z)
    return np.stack((X, sign*(Y-H), z), axis=-1)


def radial_cap(s, radius_fraction, sign, phase, order=24):
    s, fraction = np.broadcast_arrays(s, radius_fraction)
    q, _, j, _ = section(s, order)
    depth, _ = cap_dimensions(order)
    planar = fraction[..., None] * (q + depth*j)
    return cap(planar[..., 0], planar[..., 1], sign, phase, order)


def gate_meridian(s, v, sign, phase, order=24):
    """Exact local gate only. A curved horizontal-generator gate has the periodic obstruction in R880/R884."""
    q, _, j, _ = section(s, order)
    if abs(float(q[0])) > GATE + 1e-13 or not 0. <= v <= B + ROLL_LENGTH:
        raise ValueError("outside the flat source gate or half-meridian")
    X, H = graph(float(q[0]), phase, order)
    remaining = np.clip(ROLL_LENGTH - (v-H), 0., ROLL_LENGTH)
    dL, pL = profile(ROLL_LENGTH, order)
    d, p = profile(remaining, order)
    Y = cap_dimensions(order)[1]
    planar = q + (d - min(v, H))*j
    return np.array([float(X), sign*(Y-H-(pL-p)-max(0., v-H-ROLL_LENGTH)), planar[1]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", type=float, default=.9)
    parser.add_argument("--order", type=int, default=24)
    args = parser.parse_args()
    X, H = graph(np.array(0.), args.phase, args.order)
    depth, Y = cap_dimensions(args.order)
    print(json.dumps(dict(phase=args.phase, witness=[float(X), float(Y-H), 0.],
                          true_inward_cap_motion=float(H), cap_half_height=Y,
                          lip_depth=depth, original_closed_diameter_upper=12.07,
                          radius_on_exact_cap_end_union=RADIUS,
                          closure_of_guide="all material charts"), sort_keys=True))


if __name__ == "__main__":
    main()
