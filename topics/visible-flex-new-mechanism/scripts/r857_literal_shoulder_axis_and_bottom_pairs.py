"""Exact two-axis checks on the original R851 zero-field finite shoulder.

The caller supplies the naturally retained control-net object, its source binding
and the actual zero vector. This module never recomputes a ray, material jet,
Fourier transform, projection, or optimizer step.
"""
from fractions import Fraction as Q
import math

import numpy as np


def literal(x):
    v = float(x)
    if not math.isfinite(v):
        raise ValueError("nonfinite binary source datum")
    return Q.from_float(v)


def split(c, u):
    a = list(c)
    left = [a[0]]
    right = [a[-1]]
    while len(a) > 1:
        a = [(1-u)*v+u*w for v,w in zip(a,a[1:])]
        left.append(a[0])
        right.append(a[-1])
    return left, right[::-1]


def restrict(c, low, high):
    if not 0 <= low < high <= 1:
        raise ValueError("invalid subinterval for Bernstein restriction")
    if low:
        c = split(c, low)[1]
    if high < 1:
        c = split(c, (high-low)/(1-low))[0]
    return c


def controls(v, w, duration):
    p, dp, ddp = v
    q, dq, ddq = w
    h = duration/5
    # base_meridian precomputes T0**2 as one binary scalar before applying the basis.
    b = literal(float(duration)**2)/20
    return [p, p+h*dp, p+2*h*dp+b*ddp,
            q-2*h*dq+b*ddq, q-h*dq, q]


def phase_part(z, axis, k):
    j = axis*k % 4
    x = (z.real,-z.imag,-z.real,z.imag)[j]
    return literal(x)*(1 if k==0 else 2)


def two_axis_polynomials(net, axis):
    """Exact source at raw sigma=axis*pi/2, for axis=0 or 1."""
    if axis not in (0,1):
        raise ValueError("need the positive x or positive y material ray")
    knots = [literal(x) for x in net["points"]]
    coeff = np.asarray(net["coefficients"])
    outer = np.asarray(net["outer_material"])
    if (outer.ndim!=2 or outer.shape[0]!=1 or outer.shape[1]<4 or
            len(knots)<2 or knots[0]!=0 or knots[-1]!=literal(.82) or
            any(a>=b for a,b in zip(knots,knots[1:])) or
            coeff.shape!=(1+len(net["sample_azimuths"])//2,6,len(knots)-1,2) or
            len(net["sample_azimuths"])%2!=1 or not np.iscomplexobj(coeff)):
        raise ValueError("different R851 finite shoulder representation")
    T = Q(3,4)
    rate = literal(.60)
    end_rate = literal((1.02/.22)*(1/512)/(1-.82))
    sign = 1-2*axis
    ends = [(T-T**3/3, rate*(1-T*T), -2*T*literal(.60**2)),
            (sign*T*T, sign*literal(2*.75*.60), sign*literal(2*.60**2))]
    far = [(literal(outer[0,0]),end_rate,Q(0)), tuple(literal(x) for x in outer[0,1:4])]
    seam = [controls(a,b,knots[-1]) for a,b in zip(ends,far)]
    cells = []
    for i,(start,end) in enumerate(zip(knots,knots[1:])):
        both = []
        for component in (0,1):
            poly = restrict(seam[component],start/knots[-1],end/knots[-1])
            for j in range(6):
                poly[j] += sum(phase_part(z,axis,k) for k,z in enumerate(coeff[:,j,i,component]))
            both.append(tuple(poly))
        cells.append((start,end,*both))
    # Internal binary Bernstein pieces may have independently rounded copies of a knot.
    # A claimed attained point at a closed cell end must equal the actual right-hand value.
    for left,right in zip(cells,cells[1:]):
        if any(left[k][-1]!=right[k][0] for k in (2,3)):
            raise ValueError("noncoincident exact axial positions at a literal internal knot")
    if any(cells[-1][i+2][-1]!=far[i][0] for i in (0,1)):
        raise ValueError("ordinary left limit differs from the actual outer switch value")
    return cells


def extremum(cells, minimize, depth):
    """An attained point and an all-cell enclosing interval, in signed height."""
    sign = 1 if minimize else -1
    best = None
    leaves = []
    midpoint = Q(1,2)
    def point(t, rho, z):
        nonlocal best
        if best is None or sign*z<best[0]:
            best = (sign*z,t,rho,z)
    def visit(t0,t1,r,h,d):
        point(t0,r[0],h[0])
        point(t1,r[-1],h[-1])
        lo = min(sign*v for v in h)
        if lo >= best[0]:
            return
        if d == 0:
            leaves.append(lo)
            return
        ra,rb = split(r,midpoint)
        ha,hb = split(h,midpoint)
        tm = (t0+t1)/2
        point(tm,ra[-1],ha[-1])
        visit(t0,tm,ra,ha,d-1)
        visit(tm,t1,rb,hb,d-1)
    for start,end,r,h in cells:
        visit(start,end,r,h,depth)
    lower = min([best[0],*leaves])
    return (lower,best[0]) if minimize else (-best[0],-lower), best[1:]


def serialize(q):
    return [str(q.numerator),str(q.denominator)]


def boxes(pair):
    return [serialize(v) for v in pair]


def actual_two_rays(net, q, *, depth=10, finite_bottom_z=None):
    """For the canonical exact polynomial on the literal paid control net.

    The geometric disk has an analytic z enclosure from Cauchy--Schwarz.
    If supplied, finite_bottom_z is the single saved unmarked bottom-plane
    height of the original finite rim observer. Both probes lie in the finite
    central tensor and require no intermediate-radius outer continuation. Its literal binary datum is
    tested separately. The caller must verify that association in the donor.
    """
    q = np.asarray(q)
    if q.ndim!=1 or q.size==0 or not np.all(q==0):
        raise ValueError("the two polynomial witnesses here require a verified zero Cartesian field")
    if type(depth) is not int or not 0<=depth<=20:
        raise ValueError("invalid exact subdivision depth")
    ztop, tau, c = literal(-.61), literal(.070), literal(.003)
    tau_test = literal(.068)
    rim = literal(1.02+.001)
    # integral_0^pi sqrt(sin) <= sqrt(2*pi) < 2.507
    bottom = (ztop-2*tau-c*Q(2507,1000), ztop-2*tau)
    def single(axis):
        span,point = extremum(two_axis_polynomials(net,axis),bool(axis),depth)
        t,r,z = point
        return dict(t=serialize(t),rho=serialize(r),z=serialize(z),all_axis_height_extremum=boxes(span)),point
    high,h = single(0)
    valley,v = single(1)
    t,r,z = v
    unmarked = Q(1,4)<abs(r)<rim
    def ball(interval):
        gap = (z-interval[1],z-interval[0])
        inside = unmarked and max(abs(gap[0]),abs(gap[1]))<2*tau_test
        return dict(bottom_z=boxes(interval),vertical_gap=boxes(gap),
                    unmarked_flat_disk=unmarked,
                    positive_gap_inside_inward_ball=bool(inside and gap[0]>0),
                    two_signed_ball_violation_or_coincidence=bool(inside))
    result = dict(valley=valley,high=high,analytic_bottom=ball(bottom),tau=serialize(tau_test),
                  source="R851 canonical fixed finite Hermite/Fourier control net",
                  input="original literal zero Cartesian field",subdivision_depth=depth,
                  domain="two actual central rays and a held bottom point, independent of unseen deep radii")
    if finite_bottom_z is not None:
        p = literal(finite_bottom_z)
        result["finite_bottom"] = ball((p,p))
    return result
