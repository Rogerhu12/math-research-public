"""Refine a whole-time two-pole chart proof by exact spline restriction.

No coordinate equation or physical field is solved here. The same finite
time spline, compact radial B-splines and exact harmonic ends are bounded
on smaller boxes. Every spline transform is rational; trigonometric
enclosures and determinant products retain the original integer scale.
"""
from functools import lru_cache
from fractions import Fraction as F

import numpy as np
from flint import arb, ctx

import r939_certify_every_time_and_both_poles_of_the_complete_spherical_material_chart_from_its_finite_spline_controls as coarse

S = coarse.S


def split_half(a, axis):
    z = np.moveaxis(np.asarray(a, dtype=object), axis, 0)
    left, right = [z[0].copy()], [z[-1].copy()]
    for _ in range(len(z)-1):
        z = (z[:-1]+z[1:])*F(1,2)
        left.append(z[0].copy())
        right.append(z[-1].copy())
    return (np.moveaxis(np.stack(left), 0, axis),
            np.moveaxis(np.stack(right[::-1]), 0, axis))


def pieces(a, axis, depth):
    rows = [a]
    for _ in range(depth):
        rows = [half for row in rows for half in split_half(row, axis)]
    return rows


@lru_cache(None)
def extraction(count):
    """Exact cubic Bernstein controls on every unit knot interval."""
    n = count-3
    knots = tuple([0]*4+list(range(1,n))+[n]*4)

    @lru_cache(None)
    def value(i, degree, x):
        if degree == 0:
            return F(int(knots[i] <= x < knots[i+1]))
        total = F(0)
        den = knots[i+degree]-knots[i]
        if den:
            total += (x-knots[i])/den*value(i,degree-1,x)
        den = knots[i+degree+1]-knots[i+1]
        if den:
            total += (knots[i+degree+1]-x)/den*value(i+1,degree-1,x)
        return total

    inverse = np.array([[1,0,0,0],[-F(5,6),3,-F(3,2),F(1,3)],
                         [F(1,3),-F(3,2),3,-F(5,6)],[0,0,0,1]], dtype=object)
    transforms = []
    for j in range(n):
        samples = np.empty((4,4), dtype=object)
        for row in range(4):
            x = F(j)+F(row,3)
            for col in range(4):
                samples[row,col] = (F(int(j+col==count-1)) if x==n
                                    else value(j+col,3,x))
        transform = inverse @ samples
        if any(sum(transform[row]) != 1 for row in range(4)):
            raise ArithmeticError("The exact radial extraction lost constants")
        transforms.append(transform)
    return tuple(transforms)


def determinant(pieces, trig, sector):
    low, high = [[0,0],[0,0]], [[0,0],[0,0]]
    for k, kind, values, derivatives in pieces:
        cosine = trig[sector,k,kind]
        sine = trig[sector,k,1-kind]
        for a in range(2):
            l,u = coarse.mul(cosine, derivatives[a])
            low[a][0] += l; high[a][0] += u
            l,u = coarse.mul(sine, values[a])
            factor = k if kind else -k
            l,u = sorted((factor*l,factor*u))
            low[a][1] += l; high[a][1] += u
    Z = S*S
    aa = (Z+low[0][0], Z+high[0][0])
    dd = (Z+low[1][1], Z+high[1][1])
    return (coarse.mul(aa,dd)[0]
            - coarse.mul((low[0][1],high[0][1]),
                         (low[1][0],high[1][0]))[1])


def certify(charts, basis, angle_boxes=48, radial_depth=1,
            time_depth=1, end_subintervals=4):
    values = np.stack([ch.coeff for ch in charts])
    nt, size, _ = values.shape
    exact = np.array([coarse.rational(v) for v in values.ravel()],
                     dtype=object).reshape(nt,-1)
    simple = (coarse.times(nt).reshape(-1,nt) @ exact).reshape(nt-1,4,size,2)
    count = len(basis.edges)+2
    n = count-3
    step = 2*coarse.rational(basis.cut)/n
    transforms = extraction(count)
    waves, offset = [], 0
    for k in range(basis.degree+1):
        ks = k*step
        end = np.array([F(1),1+ks/3,1+ks+ks*ks/3],dtype=object)
        first = 1 if k else 0
        nf = count-5+first
        for kind in range(1 if not k else 2):
            data = simple[:,:,offset:offset+nf]; offset += nf
            raw = np.zeros((nt-1,4,count,2),dtype=object)
            if k:
                raw[:,:,:3] = data[:,:,0,None,:]*end[None,None,:,None]
            raw[:,:,3:-3] = data[:,:,first:-1]
            raw[:,:,-3:] = data[:,:,-1,None,:]*end[::-1][None,None,:,None]
            waves.append((k,kind,raw))
    if offset != size:
        raise ValueError(("coefficient ordering",offset,size))

    ctx.prec = 100
    trig = {}
    for j in range(angle_boxes):
        for k in range(basis.degree+1):
            center = arb.pi()*(2*j+1)*k/angle_boxes
            width = coarse.interval(arb.pi()*k/angle_boxes)[1]
            for kind, v in ((0,center.cos()),(1,center.sin())):
                l,u = coarse.interval(v)
                trig[j,k,kind] = max(-S,l-width),min(S,u+width)
    minimum, argmin, boxes = None, None, 0

    def accumulate(parts, identifier):
        nonlocal minimum, argmin, boxes
        for ja in range(angle_boxes):
            det = determinant(parts,trig,ja)
            if minimum is None or det < minimum:
                minimum, argmin = det, identifier+[ja]
            boxes += 1

    for it in range(nt-1):
        for radial in range(n):
            restricted = []
            for k,kind,raw in waves:
                # The four active B-spline controls are first extracted,
                # then restricted in the independent time and radial axes.
                a = raw[it,:,radial:radial+4].transpose(1,0,2).reshape(4,-1)
                bez = (transforms[radial] @ a).reshape(4,4,2).transpose(1,0,2)
                derivative = 3*(bez[:,1:]-bez[:,:-1])/step
                block = []
                for tval,tder in zip(pieces(bez,0,time_depth),
                                     pieces(derivative,0,time_depth)):
                    block.append([(v,d) for v,d in zip(
                        pieces(tval,1,radial_depth), pieces(tder,1,radial_depth))])
                restricted.append((k,kind,block))
            for subtime in range(2**time_depth):
                for subradial in range(2**radial_depth):
                    part = []
                    for k,kind,block in restricted:
                        v,d = block[subtime][subradial]
                        part.append((k,kind,
                            [coarse.enc(v[...,a]) for a in range(2)],
                            [coarse.enc(d[...,a]) for a in range(2)]))
                    accumulate(part,[it,radial,subtime,subradial])

        for sign in (-1,1):
            end = 0 if sign<0 else -1
            blocks = [(k,kind,pieces(raw[it,:,end],0,time_depth))
                      for k,kind,raw in waves]
            for subtime in range(2**time_depth):
                for iq in range(end_subintervals):
                    q0,q1 = F(iq,end_subintervals),F(iq+1,end_subintervals)
                    part = []
                    for k,kind,block in blocks:
                        v = block[subtime]
                        bb,dd = [],[]
                        for a in range(2):
                            lo,hi = min(v[:,a]),max(v[:,a])
                            bounds = np.asarray([lo*q0**k,lo*q1**k,
                                                 hi*q0**k,hi*q1**k],dtype=object)
                            bb.append(coarse.enc(bounds))
                            dd.append(coarse.enc((-sign*k)*bounds))
                        part.append((k,kind,bb,dd))
                    accumulate(part,[it,"left" if sign<0 else "right",subtime,iq])
    return dict(
        determinant_lower_numerator=str(minimum),denominator=str(S**4),
        minimum_lower=float(F(minimum,S**4)),
        regular_everywhere=bool(minimum>0),all_boxes=boxes,argmin=argmin,
        time_pieces=nt-1,compact_radial_pieces=n,exact_harmonic_ends=2,
        angular_sectors=angle_boxes,time_halvings=time_depth,
        radial_halvings=radial_depth,end_q_subintervals=end_subintervals,
        exact_radial_bernstein_extraction=True,
        exact_rational_de_casteljau_restriction=True,
        unchanged_time_spline_and_coordinate_map=True,
        no_coordinate_or_physical_solve=True)
