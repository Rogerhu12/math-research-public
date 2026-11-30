"""A macroscopic sphere with a .95 true exterior parallel of a moving wavy core.

evaluate(chart,a,u,t) returns Cartesian position and its five true material
derivatives. The same material core normal is used to mark every parallel.
The zero-state target retains this complete position and all three Gram rows.
"""
import numpy as np
import r1148_curvature_reserve_capped_mount as elementary

SIDE = 3.13
HALF = 3.06
LIP = .010
PADDING = .20
OFFSET = .95
WAVE_HEIGHT = .016
WAVE_LENGTH = 2.04
TURN_START = -3.06
TURN_LENGTH = 4.50
RAMP = .50
CLOCK_WIDTH = TURN_LENGTH - RAMP
COMPENSATION = 1.20
MAX_SINE = .55
JET = ('p', 'a', 'u', 'aa', 'au', 'uu')

# Coefficients of the ascending w, w' and their two exact primitives on x in [0,1].
# w' as a z derivative is smootherstep(x)/CLOCK_WIDTH.
_STEP = np.array([0., 0., 0., 10., -15., 6.])
_RISING = RAMP / CLOCK_WIDTH * np.polynomial.polynomial.polyint(_STEP)
_PRIM_ONE = RAMP * np.polynomial.polynomial.polyint(_RISING)
_PRIM_TWO = RAMP * np.polynomial.polynomial.polyint(
    np.polynomial.polynomial.polymul(_RISING, _RISING))
_EDGE = RAMP / (2. * CLOCK_WIDTH)
_J_ONE = np.polynomial.polynomial.polyval(1., _PRIM_ONE)
_J_TWO = np.polynomial.polynomial.polyval(1., _PRIM_TWO)
_TOTAL_TWO = (2. * _J_TWO + RAMP - 2. * _J_ONE +
              CLOCK_WIDTH * ((1. - _EDGE)**3 - _EDGE**3) / 3.)


def clock(z):
    g = elementary
    stop = TURN_START + TURN_LENGTH
    left = g.clamp01((z - TURN_START) / RAMP)
    right = g.clamp01((stop - z) / RAMP)
    low = z.v < TURN_START + RAMP
    high = z.v > stop - RAMP
    middle = (z - TURN_START - RAMP / 2.) / CLOCK_WIDTH
    w = g.select(low, g.poly(left, _RISING),
                 g.select(high, 1. - g.poly(right, _RISING), middle))
    dw = g.select(low, g.poly(left, _STEP),
                  g.select(high, g.poly(right, _STEP), 1.)) / CLOCK_WIDTH
    i1 = g.select(low, g.poly(left, _PRIM_ONE),
                  g.select(high, TURN_LENGTH / 2. - RAMP * right + g.poly(right, _PRIM_ONE),
                           _J_ONE + CLOCK_WIDTH * (middle * middle - _EDGE**2) / 2.))
    i2 = g.select(low, g.poly(left, _PRIM_TWO),
                  g.select(high, _TOTAL_TWO - RAMP * right +
                           2. * g.poly(right, _PRIM_ONE) - g.poly(right, _PRIM_TWO),
                           _J_TWO + CLOCK_WIDTH * (middle * middle * middle - _EDGE**3) / 3.))
    i1 = g.select(z.v >= stop, TURN_LENGTH / 2. + z - stop, i1)
    i2 = g.select(z.v >= stop, _TOTAL_TWO + z - stop, i2)
    return w, dw, i1, i2


def moving_axis(z, t):
    g = elementary
    w, dw, i1, i2 = clock(z)
    sine_last = MAX_SINE * t * t
    deficit = sine_last**2 / (1. + np.sqrt(1. - sine_last**2))
    ell = np.sqrt(1. - deficit**2 / 4.)
    w2 = w * w
    length = g.root(1. - deficit**2 * w2 * (1. - w2))
    uy = sine_last * w / length
    uz = (1. - deficit * w2) / length
    raw_turn = sine_last * (1. + deficit * w2) * dw
    angular_speed = raw_turn / (length * length)
    speed = length * (1. - COMPENSATION * raw_turn / ell**3)
    gy = sine_last * i1 - COMPENSATION * sine_last**2 / ell**3 * (
        w2 / 2. + deficit * w2 * w2 / 4.)
    gz = z - deficit * i2 - COMPENSATION * sine_last / ell**3 * (
        w - deficit**2 * w * w2 * w2 / 5.)
    return gy, gz, uy, uz, speed, angular_speed


def wave(z):
    g = elementary
    arg = (np.pi / WAVE_LENGTH) * (z + HALF)
    sn, cs = g.sine(arg), g.cosine(arg)
    sn2 = sn * sn
    sn4 = sn2 * sn2
    active = np.abs(z.v) < HALF
    return (g.select(active, WAVE_HEIGHT * sn4 * sn2, 0.),
            g.select(active, (6. * WAVE_HEIGHT * np.pi / WAVE_LENGTH) * sn4 * sn * cs, 0.))


def section(angle, padding=PADDING + OFFSET):
    return elementary.section(angle, padding)


def raw(chart, a, u, t):
    g = elementary
    if chart == 'wall':
        e, p = wave(u)
        x, y, nx, ny = g.horizontal(a, PADDING + e)
        gy, gz, uy, uz, m, k = moving_axis(u, t)
        metric_speed = m - k * y
        norm = g.root(metric_speed * metric_speed + p * p)
        horizontal_normal = metric_speed / norm
        axial_normal = -p / norm
        return [x + OFFSET * horizontal_normal * nx,
                gy + y * uz + OFFSET * (horizontal_normal * ny * uz + axial_normal * uy),
                gz - y * uy + OFFSET * (-horizontal_normal * ny * uy + axial_normal * uz)]
    face, separator, piece = chart.partition('_')
    if not separator or face not in ('upper', 'lower'):
        raise ValueError('unknown material chart: ' + str(chart))
    sign = 1 if face == 'upper' else -1
    if piece == 'lip':
        q = u / LIP
        slope = g.step(q)
        inward = LIP * g.int_step(q)
        norm = g.root(slope * slope + (1. - slope) * (1. - slope))
        x, y, _, _ = g.horizontal(a, PADDING - inward + OFFSET * (1. - slope) / norm)
        z = sign * (SIDE + u - inward + OFFSET * slope / norm)
    else:
        if piece == 'face':
            x, y = a, u
        elif piece == 'polar':
            ex, ey, _, _ = g.horizontal(a, PADDING - LIP / 2.)
            x, y = u * ex, u * ey
        else:
            raise ValueError('unknown material chart: ' + str(chart))
        z = g.as_jet(sign * (SIDE + LIP / 2. + OFFSET))
    gy, gz, uy, uz, _, _ = moving_axis(z, t)
    return [x, gy + y * uz, gz - y * uy]


def grip_mask(original):
    g = elementary
    x, y, z = original
    face_height = -(SIDE + LIP / 2. + OFFSET)
    return 1. - (g.band(x, -1., 1., .035) * g.band(y, -.03, .03, .015) *
                 g.band(z, face_height - .003, face_height + .003, .025))


def evaluate(chart, a, u, t):
    if not 0. <= t <= 1.:
        raise ValueError('phase outside [0,1]')
    av, uv = np.broadcast_arrays(np.asarray(a, dtype=float), np.asarray(u, dtype=float))
    aa = elementary.Jet(av, a=1.)
    uu = elementary.Jet(uv, u=1.)
    xyz = raw(chart, aa, uu, float(t))
    return {name: np.stack([np.broadcast_to(value.parts()[i], av.shape)
                            for value in xyz], axis=-1)
            for i, name in enumerate(JET)}


def target(chart, a, u):
    data = evaluate(chart, a, u, 0.)
    a1, u1 = data['a'], data['u']
    gram = np.stack([(a1 * a1).sum(axis=-1), (a1 * u1).sum(axis=-1),
                     (u1 * u1).sum(axis=-1)], axis=-1)
    return data, gram
