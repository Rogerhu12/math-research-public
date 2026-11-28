"""R796. One complete closed lever with an exact nonplanar spherical end.

The fixed metric is the pullback at phase zero of this new source. The entire
left filled cap and its .006 outer collar are explicitly isometric for all
lambda. The carrier flares and the cuff of the moving head remain charged.
Coordinates are world XYZ. The left local axial coordinate points outwards.
"""
from functools import lru_cache

import numpy as np

from r740_rolled_disk_seed import rule
from r742_tilted_disk_two_jets import J, unary, trig, gather
import r791_prebent_lever_waist_two_jets as old
import r793_prebent_transfer_and_shared_heads as lever


R = old.R
P = old.P
SHIFT = old.SHIFT
HALF_WIDTH = old.HALF_WIDTH
LEFT, RIGHT = old.LEFT, old.RIGHT
SM = old.SM
A = 10.0
COLLAR = .006
L = old.L + COLLAR
D_UPPER = 3.23
FINITE_STRETCH = 12.
SMALL_STRETCH = 1.000001
profile_marks = old.profile_marks
offset = old.offset
disk_world = old.disk_world
material_radius = old.material_radius


def axial_marks():
    return np.unique(np.r_[old.axial_marks(), LEFT+.15-SHIFT]).tolist()


@lru_cache(maxsize=64)
def end_limits(order=20):
    advance, loss = old.end_limits(order)
    return advance, loss+COLLAR


def normal_to_disk_material(e, w, order=20):
    return e, 1-w/(R-end_limits(order)[1])


def root(x):
    value = np.sqrt(x.v)
    return unary(x, value, .5/value, -.25/value**3)


def asin(x):
    den = np.sqrt(1-x.v*x.v)
    return unary(x, np.arcsin(x.v), 1/den, x.v/den**3)


def pick(mask, a, b):
    return J(*(np.where(mask, u, v) for u, v in zip(a.parts(), b.parts())))


def cylindrical_end(x, order):
    join = old.L
    pb, db = old.end_limits(order)
    mask = x.v <= join
    zero = J(np.zeros_like(x.v))
    clipped = pick(mask, x, zero+join)
    p, d = old.smooth_curve(clipped, join, old.HEAD, SM, order)
    return pick(mask, p, zero+pb), pick(mask, d, db+x-join)


def vertical_primitive(z, lam, order):
    # A*E_lambda(asin(z/A)). Differentiate the actual integral analytically.
    if lam == 1.:
        return z
    nodes, weights = rule(order)
    v = z.v[:, None]*nodes/A
    val = z.v*(np.sqrt((1-lam*lam*v*v)/(1-v*v))@weights)
    q = z.v/A
    d = np.sqrt((1-lam*lam*q*q)/(1-q*q))
    dd = d*q/A*(1/(1-q*q)-lam*lam/(1-lam*lam*q*q))
    return unary(z, val, d, dd)


def left_deformation(x, y, z, lam, order):
    # First change only y, then change X and Z at the resulting y.
    # Both transformations are globally one-to-one on the active strip.
    r2 = x*x+z*z
    sy = root(1-z*z/(A*A))
    v = asin(x/(A*sy))
    if lam == 1.:
        shift = (R*R-r2)/(root(A*A-r2)+np.sqrt(A*A-R*R))
    else:
        sh = trig(v/(2*lam))[1]
        shift = (R*R/(A+np.sqrt(A*A-R*R))
                 - lam*(z*z/(A*(1+sy))+2*A*sy*sh*sh))
    gate_y = old.step((y+.30)/.30)
    new_y = y+gate_y*shift
    if lam == 1.:
        return x, new_y, z
    gate_xz = old.step((new_y+.30)/.15)
    new_x = A*lam*sy*trig(v/lam)[1]
    new_z = vertical_primitive(z, lam, order)
    return x+gate_xz*(new_x-x), new_y, z+gate_xz*(new_z-z)


def to_world(x, outward, z, side, phase, order):
    base = LEFT if side < 0 else RIGHT
    s = J(np.full_like(x.v, base, dtype=float))
    cx, cy, cp, sp = lever.spine(s, phase, order)
    tangent = side*outward
    return gather([cx+cp*x+sp*tangent, cy-sp*x+cp*tangent, z], len(s.v))


def chart_jet(chart, u, v, phase=0., order=20, max_stretch=FINITE_STRETCH):
    if not 1. <= max_stretch <= FINITE_STRETCH:
        raise ValueError("max_stretch must lie in [1,12]")
    a, b = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float))
    theta = J(a.ravel(), s=1.)/R
    w = J(b.ravel(), a=1.)
    co, si = trig(theta)
    lam = 1+(max_stretch-1)*np.sin(float(phase))**2
    if chart == "cylinder":
        result = lever.carrier(chart,a.ravel(),b.ravel(),float(phase),order)
        mask = w.v+SHIFT < LEFT+.30
        if np.any(mask):
            x, z = R*co, R*si
            y = LEFT-(w+SHIFT)
            xp, yp, zp = left_deformation(x, y, z, lam, order)
            moved = to_world(xp, yp, zp, -1, float(phase), order)
            result[mask] = moved[mask]
        return result.reshape(a.shape+(6,3))
    if chart.startswith("end"):
        y, d = cylindrical_end(w,order)
        x, z = (R-d)*co, (R-d)*si
    elif chart.startswith("cap"):
        pb, db = end_limits(order)
        y = J(np.full_like(w.v,pb))
        if "cartesian" in chart:
            x, z = J(a.ravel(),s=1.), w
        elif "normal" in chart:
            x, z = (R-db-w)*co, (R-db-w)*si
        else:
            x, z = w*(R-db)*co, w*(R-db)*si
    else:
        raise ValueError(chart)
    side = 1 if chart.endswith("+") else -1
    if side < 0:
        x, y, z = left_deformation(x, y, z, lam, order)
    return to_world(x,y,z,side,float(phase),order).reshape(a.shape+(6,3))
