"""Reconstruct shared material jets from an original R851/R855 Fourier control net.

The donor is a native retained object with coefficients [mode,control,cell,component].
All operations in this file are rational. Each real/imaginary mode can be booked
and resumed separately, including mismatches on both sides of every knot.
"""
from fractions import Fraction as Q
import numpy as np


def exact(x):
    return Q.from_float(float(x))


def pair(x):
    return [str(x.numerator), str(x.denominator)]


def unpair(p):
    return Q(int(p[0]), int(p[1]))


def difference(c, h, order):
    d = list(c)
    for _ in range(order):
        d = [(len(d)-1)*(b-a)/h for a,b in zip(d,d[1:])]
    return d


def controls(left, right, h):
    x,v,a = left
    y,w,b = right
    return [x,x+h*v/5,x+2*h*v/5+h*h*a/20,
            y-2*h*w/5+h*h*b/20,y-h*w/5,y]


def endpoint(c, h, right):
    i = -1 if right else 0
    return [difference(c,h,p)[i] for p in range(3)]


def shared_mode(net, k, component, imaginary):
    """Serializable result for one real Fourier coefficient on all native cells."""
    c = np.asarray(net['coefficients'])
    knots = [exact(x) for x in net['points']]
    count = len(net['sample_azimuths'])
    if (count%2!=1 or knots[0]!=0 or knots[-1]!=exact(.82) or
            c.shape!=(count//2+1,6,len(knots)-1,2) or not np.iscomplexobj(c)):
        raise ValueError('different native Fourier/Hermite layout')
    if not 0<=k<c.shape[0] or component not in (0,1) or type(imaginary) is not bool:
        raise ValueError('invalid mode key')
    part = c[k,:,:,component]
    part = part.imag if imaginary else part.real
    old = [[exact(x) for x in part[:,j]] for j in range(len(knots)-1)]
    widths = [v-u for u,v in zip(knots,knots[1:])]
    if min(widths)<=0:
        raise ValueError('unordered native knots')
    left = [endpoint(p,h,False) for p,h in zip(old,widths)]
    right = [endpoint(p,h,True) for p,h in zip(old,widths)]
    zero = [Q(0)]*3
    shared = [zero]+[[(a+b)/2 for a,b in zip(x,y)] for x,y in zip(right[:-1],left[1:])]+[zero]
    jumps = [left[0]]+[[a-b for a,b in zip(x,y)] for x,y in zip(right[:-1],left[1:])]+[right[-1]]
    new = [controls(l,r,h) for l,r,h in zip(shared,shared[1:],widths)]
    bounds = []
    for original, replacement, h in zip(old,new,widths):
        delta = [a-b for a,b in zip(replacement,original)]
        bounds.append([max(map(abs,difference(delta,h,p))) for p in range(3)])
    return dict(mode=k,component=component,imaginary=imaginary,knots=[pair(x) for x in knots],
                coefficients=[[pair(x) for x in a] for a in new],
                two_sided_knot_differences=[[pair(x) for x in a] for a in jumps],
                one_sided_perturbation=[[pair(x) for x in a] for a in bounds],
                exact_shared_input=not any(any(a) for a in jumps))


def validate_modes(net, records):
    count = len(net['sample_azimuths'])//2+1
    keys = {(k,c,i) for k in range(count) for c in range(2) for i in (False,True)}
    obtained = [(r['mode'],r['component'],r['imaginary']) for r in records]
    if set(obtained)!=keys or len(obtained)!=len(keys):
        raise ValueError('incomplete or duplicate Fourier journal')
    knots = [pair(exact(t)) for t in net['points']]
    if any(row['knots']!=knots for row in records):
        raise ValueError('knot identity changed')


def change_budget(net, records):
    """Componentwise central cylindrical bounds for every order (t,sigma) with sum<=2."""
    validate_modes(net,records)
    n = len(net['points'])-1
    orders = [(a,b) for a in range(3) for b in range(3-a)]+[(2,1)]
    total = [[[Q(0) for _ in orders] for _ in range(n)] for _ in range(2)]
    for r in records:
        k = r['mode']
        if k==0 and r['imaginary']:
            continue
        w = 1 if k==0 else 2
        for j,levels in enumerate(r['one_sided_perturbation']):
            for i,(a,b) in enumerate(orders):
                total[r['component']][j][i] += w*k**b*unpair(levels[a])
    return dict(orders=orders,cells=[[[pair(x) for x in row] for row in c] for c in total],
                original_residual_net_C2_and_flat_at_both_seams=all(
                    r['exact_shared_input'] for r in records if r['mode'] or not r['imaginary']))
