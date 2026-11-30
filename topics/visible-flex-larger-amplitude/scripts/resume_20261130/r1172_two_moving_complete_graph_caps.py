"""R1172. A single marked closed sphere with two complete moving graph caps.

evaluate(chart, a, u, phase, epsilon=..., eta=..., cells=...) returns all six
Cartesian jets of one finite field. In 'belt' the coordinates are (polar angle,
original Z), |Z| <= 3.55. In 'top'/'bottom' they are the horizontal (X,Y)
of the corresponding regular height graph, original |Z| >= 3.35. The charts
have actual overlap. initial_metric uses the same field at phase zero.
epsilon and eta are fixed inputs: the analytic theorem covers sufficiently
small positive values and does not certify every allowed numerical input.
Only scalar one-dimensional primitive integrals are tabulated. In every chart
all returned derivatives differentiate the same finite Cartesian positions.
"""
from functools import lru_cache

import numpy as np
from scipy.interpolate import BPoly

import r1148_curvature_reserve_capped_mount as jet


E = .01
A = 1.04
B = .08
C = 2.90
R2 = .98
BEND = 2.88
RAMP = .06
MASS = 5.70
NEUTRAL = 1.51
KEYS = ('F', 'Fa', 'Fu', 'Faa', 'Fau', 'Fuu')


def smooth(v):
    x = np.clip(v, 0., 1.)
    return x**3 * (10. + x*(-15. + 6.*x))


def smooth_jet(v):
    x = np.clip(v.v, 0., 1.)
    return v.chain(smooth(x), 30.*x*x*(1.-x)**2,
                   60.*x*(1.-x)*(1.-2.*x))


def primitive(d):
    """Value, first, second and third derivatives of the one-sided L."""
    x = np.clip(d/E, 0., 1.)
    hi = np.maximum(d-E, 0.)
    value = E**2*x**5*(.5 + x*(-.5+x/7.)) + hi*(E+hi)/2.
    first = E*x**4*(2.5+x*(-3.+x)) + hi
    second = smooth(x)
    third = 30.*x*x*(1.-x)**2/E
    return value, first, second, third


def horizontal(v, edge):
    value, first, second, third = primitive(np.abs(v)-edge)
    sign = np.sign(v)
    return value, sign*first, second, sign*third


def potential(v, edge):
    value, first, second, third = horizontal(v.v, edge)
    return v.chain(value, first, second), v.chain(first, second, third)


def vertical(s):
    """M=L(s)-L(s-1); the two easing intervals have disjoint interiors."""
    left, right = primitive(s), primitive(s-1.)
    return tuple(a-b for a, b in zip(left, right))


def sine(v):
    sn, cs = np.sin(v.v), np.cos(v.v)
    return v.chain(sn, cs, -sn)


def cosine(v):
    sn, cs = np.sin(v.v), np.cos(v.v)
    return v.chain(cs, -sn, -cs)


def angle_at(z, theta):
    left = np.clip((z+BEND)/RAMP, 0., 1.)
    right = np.clip((BEND-z)/RAMP, 0., 1.)
    def edge_mass(x):
        return RAMP*x**4*(2.5+x*(-3.+x))
    cum = np.where(z < -BEND+RAMP, edge_mass(left),
                   np.where(z > BEND-RAMP, MASS-edge_mass(right),
                            z+BEND-.5*RAMP))
    speed = smooth(left)*smooth(right)
    speed_prime = (30.*left**2*(1.-left)**2*smooth(right)
                   - 30.*right**2*(1.-right)**2*smooth(left))/RAMP
    return theta*cum/MASS, theta*speed/MASS, theta*speed_prime/MASS


def primitive_table(knots, origin, fun):
    """Piecewise quintic with common position, first and second jets at knots."""
    nodes, weights = np.polynomial.legendre.leggauss(12)
    mid = .5*(knots[:-1]+knots[1:])
    width = .5*np.diff(knots)
    samples = mid[:, None]+width[:, None]*nodes
    increments = width*(fun(samples)[0] @ weights)
    prefix = np.r_[0., np.cumsum(increments)]
    offset = np.flatnonzero(knots == origin).item()
    first, second = fun(knots)
    return BPoly.from_derivatives(knots, np.stack(
        (prefix-prefix[offset], first, second), axis=-1))


@lru_cache(maxsize=12)
def tables(t, eta, cells):
    theta = .83*t*t
    lam = 1.+eta*t*t
    def knots(lo, hi, extra):
        return np.unique(np.r_[np.linspace(lo, hi, cells+1), extra, 0.])
    sides = knots(-5., 5., [-BEND, -BEND+RAMP, BEND-RAMP, BEND])
    def axis_fun(z, is_y):
        phi, k, _ = angle_at(z, theta)
        sn, cs = np.sin(phi), np.cos(phi)
        return (sn, k*cs) if is_y else (cs, -k*sn)
    ay = primitive_table(sides, -BEND, lambda z: axis_fun(z, True))
    az = primitive_table(sides, -BEND, lambda z: axis_fun(z, False))
    def graph_primitive(edge, coef):
        xs = knots(-4., 4., [-edge-E, -edge, edge, edge+E])
        def speed(x):
            _, p, pp, _ = horizontal(x, edge)
            square = 1.+coef*p*p
            if np.any(square <= 0.):
                raise ValueError('cap primitive loses positive radicand')
            v = np.sqrt(square)
            return v, coef*p*pp/v
        return primitive_table(xs, 0., speed)
    return ay, az, graph_primitive(A, 1.-lam**2), graph_primitive(B, 1.-lam**-2)


def apply_table(v, table):
    return v.chain(table(v.v), table(v.v, 1), table(v.v, 2))


def fixed_labels(chart, a, u, epsilon):
    if chart in ('top', 'bottom'):
        x, y = a, u
        level = R2-potential(x, A)[0]-potential(y, B)[0]
        if np.any(level.v < vertical(np.asarray(.45))[0]-1.e-12):
            raise ValueError('outside regular height chart')
        lo, hi = np.zeros_like(level.v), np.full_like(level.v, 1.51)
        for _ in range(55):
            mid = .5*(lo+hi)
            lower = vertical(mid)[0] < level.v
            lo, hi = np.where(lower, mid, lo), np.where(lower, hi, mid)
        s = .5*(lo+hi)
        _, dp, dd, _ = vertical(s)
        z = C+level.chain(s, 1./dp, -dd/dp**3)
        return x, y, z if chart == 'top' else -z
    if chart != 'belt' or np.any(np.abs(u.v)>3.55+1.e-12):
        raise ValueError('unknown chart or outside belt')
    z = u
    hs = np.maximum(np.abs(z.v)-C, 0.)
    h, p, pp, _ = vertical(hs)
    level = R2-z.chain(h, np.sign(z.v)*p, pp)
    cs, sn = cosine(a), sine(a)
    lo, hi = np.zeros_like(a.v), np.full_like(a.v, 4.)
    for _ in range(55):
        mid = .5*(lo+hi)
        lower = (horizontal(mid*cs.v, A)[0]+horizontal(mid*sn.v, B)[0]
                 < level.v)
        lo, hi = np.where(lower, mid, lo), np.where(lower, hi, mid)
    # Two jet-Newton steps at the scalar root supply first then second implicit jets.
    rad = jet.Jet(.5*(lo+hi))
    for _ in range(3):
        gx, px = potential(rad*cs, A)
        jy, py = potential(rad*sn, B)
        rad = rad-(gx+jy-level)/(px*cs+py*sn)
    x, y = rad*cs, rad*sn
    nx, ny = potential(x, A)[1], potential(y, B)[1]
    norm = jet.root(nx*nx+ny*ny)
    w = sine((np.pi/1.80)*(z+2.70))
    w2 = w*w
    wave = jet.select(np.abs(z.v)<2.70, epsilon*w2*w2*w2, 0.)
    return x+wave*nx/norm, y+wave*ny/norm, z


def evaluate(chart, a, u, phase, *, epsilon, eta, cells=256):
    if not 0. <= phase <= 1. or epsilon < 0. or eta < 0. or cells < 8:
        raise ValueError('invalid time, amplitude or primitive resolution')
    av, uv = np.broadcast_arrays(np.asarray(a, dtype=float), np.asarray(u, dtype=float))
    x, y, z = fixed_labels(chart, jet.Jet(av, a=1.), jet.Jet(uv, u=1.), epsilon)
    if phase == 0.:
        fields = x, y, z
    else:
        ay, az, xp, yp = tables(float(phase), float(eta), int(cells))
        theta, k, kp = angle_at(z.v, .83*phase**2)
        phi = z.chain(theta, k, kp)
        cs, sn = cosine(phi), sine(phi)
        lam = 1.+eta*phase**2
        delta = -(2.*smooth_jet((z+1.)*.5)-1.)*(
            (lam-1.)*potential(x, A)[0]+(1./lam-1.)*potential(y, B)[0])
        yy = apply_table(y, yp)+NEUTRAL
        fields = (apply_table(x, xp),
                  apply_table(z, ay)+yy*cs-NEUTRAL+delta*sn,
                  apply_table(z, az)-BEND-yy*sn+delta*cs)
    return {name:np.stack([np.broadcast_to(v.parts()[i], av.shape) for v in fields], axis=-1)
            for i, name in enumerate(KEYS)}


def initial_metric(chart, a, u, *, epsilon):
    q = evaluate(chart, a, u, 0., epsilon=epsilon, eta=0.)
    fa, fu = q['Fa'], q['Fu']
    return np.stack((np.sum(fa*fa, axis=-1), np.sum(fa*fu, axis=-1),
                     np.sum(fu*fu, axis=-1)), axis=-1)
