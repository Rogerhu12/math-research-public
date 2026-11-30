"""Reconstruct R1186 on the unchanged marked R1176 sphere.

evaluate(chart, a, u, phase, panels=2) returns the Cartesian position, the
two first and three second spatial derivatives of ONE finite quadrature
field. The cap scale .01 and terminal displacement 1.92 are fixed. Refining
panels resolves only the two one-dimensional graph primitives. The proof
bounds the continuous primitive field. No mesh or run output is imported.
"""
from functools import lru_cache

import numpy as np

import r1176_finite_three_lobe_waist as waist

base = waist.base
jet = base.jet


def clock(z):
    """Cumulative compressed-density mass, normalized to one at the top."""
    absolute = z * np.sign(z.v)
    u = jet.select(absolute.v <= 2.30, 0.,
                   jet.select(absolute.v >= 2.80, 1., (absolute - 2.30) / .50))
    u2 = u * u
    iq = u2 * u2 * (2.5 + u * (-3. + u))
    outer = .5 + np.sign(z.v) * (2.30 + .50 * (u - iq)) / 5.10
    return jet.select(absolute.v <= 2.30, .5 + z / 5.10, outer)


@lru_cache(maxsize=10)
def samples(panels):
    nodes, weights = np.polynomial.legendre.leggauss(8)
    return tuple(((index + .5 * (1. + point)) / panels,
                  .5 * weight / panels)
                 for index in range(panels)
                 for point, weight in zip(nodes, weights))


def increment(start, width, coefficient, panels):
    """Quadrature with a moving endpoint, differentiated as a single field."""
    result = jet.Jet(0.)
    for position, weight in samples(panels):
        material = start + position * width
        _, speed, curvature, third = base.primitive(material.v)
        derivative = material.chain(speed, curvature, third)
        squared_change = coefficient * derivative * derivative
        # Rationalization preserves tiny changes where the cap is nearly flat.
        change = squared_change / (1. + jet.root(1. + squared_change))
        result = result + weight * change
    return result * width


def graph_coordinate(v, edge, coefficient, panels):
    sign = np.sign(v.v)
    d = jet.select(np.abs(v.v) > edge, sign * v - edge, 0.)
    lower_width = jet.select(d.v < base.E, d, base.E)
    upper_width = jet.select(d.v > base.E, d - base.E, 0.)
    correction = (increment(0., lower_width, coefficient, panels)
                  + increment(base.E, upper_width, coefficient, panels))
    return v + sign * correction


def evaluate(chart, a, u, phase, *, panels=2):
    if not 0. <= phase <= 1. or not isinstance(panels, (int, np.integer)) or panels < 1:
        raise ValueError('phase must be in [0,1] and panels must be a positive integer')
    av, uv = np.broadcast_arrays(np.asarray(a, dtype=float), np.asarray(u, dtype=float))
    x, y, z = waist.fixed_labels(chart, jet.Jet(av, a=1.), jet.Jet(uv, u=1.))
    if phase == 0.:
        coordinates = x, y, z
    else:
        tau = phase * phase
        sign = np.sign(z.v)
        chi = base.smooth_jet((sign * z - .10) / 2.10)
        lam = 1. + .01 * tau * chi
        inv = 1. / lam
        xx = graph_coordinate(x, base.A, 1. - lam * lam, panels)
        yy = graph_coordinate(y, base.B, 1. - inv * inv, panels)
        g = base.potential(x, base.A)[0]
        j = base.potential(y, base.B)[0]
        zz = z - 1.92 * tau * clock(z) - sign * ((lam - 1.) * g + (inv - 1.) * j)
        coordinates = xx, yy, zz
    return {name: np.stack([np.broadcast_to(v.parts()[i], av.shape)
                             for v in coordinates], axis=-1)
            for i, name in enumerate(base.KEYS)}


def initial_metric(chart, a, u):
    return waist.initial_metric(chart, a, u)
