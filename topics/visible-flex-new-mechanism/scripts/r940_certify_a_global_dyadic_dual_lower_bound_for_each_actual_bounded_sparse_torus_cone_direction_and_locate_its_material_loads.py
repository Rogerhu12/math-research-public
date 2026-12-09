"""An exact dyadic lower bound on the scalar objective of one finite sparse cone model."""
from fractions import Fraction
from hashlib import sha256
from math import isqrt

import numpy as np


SCALE = 2**42
DYADIC = 2**1074


def integer_float(x):
    n,d = float(x).as_integer_ratio()
    return n << (1074 - (d.bit_length()-1))


def feasible_multipliers(dual, linear):
    items = np.asarray(dual, dtype=float).reshape(-1)
    if not np.all(np.isfinite(items)) or (len(items)-linear)%3:
        raise ValueError("expected a finite nonnegative block and full Lorentz triples")
    out = [max(0,round(float(x)*SCALE)) for x in items[:linear]]
    for a,b,c in items[linear:].reshape(-1,3):
        b,c = round(float(b)*SCALE),round(float(c)*SCALE)
        sq = b*b+c*c
        r = isqrt(sq)
        out.extend([max(round(float(a)*SCALE),r+(r*r<sq)), b,c])
    return out


def digest(A,b,q,lower,upper):
    h = sha256()
    for item in (A.indptr,A.indices,A.data,b,q,lower,upper):
        x = np.ascontiguousarray(item)
        h.update(str(x.shape).encode())
        h.update(x.dtype.str.encode())
        h.update(memoryview(x).cast("B"))
    return h.hexdigest()


def objective_bound(matrix, rhs, objective, lower, upper, dual, linear, labels, cone_labels):
    """For b-Ax in K, q.x >= -b.z + min_[lower,upper] (q+A^T z).x.

    Rounding the angular components of z and rounding each cone height
    outward gives a point of the exact self-dual product cone. The bound
    includes every primal coefficient, even for a nonstationary multiplier.
    The quadratic regularization used by the solver is absent from q.x.
    """
    A = matrix.tocsr(copy=True)
    A.sum_duplicates()
    A.sort_indices()
    rhs,objective,lower,upper = map(np.asarray,(rhs,objective,lower,upper))
    if A.shape != (len(rhs),len(objective)) or len(labels)!=linear or linear+3*len(cone_labels)!=len(rhs):
        raise ValueError("row labels and the full cone matrix must agree")
    if not np.all(np.isfinite(lower)) or not np.all(np.isfinite(upper)) or np.any(lower>upper):
        raise ValueError("the exact residual support function needs finite ordered physical trust bounds")
    weights = feasible_multipliers(dual,linear)
    if len(weights)!=len(rhs):
        raise ValueError("the solver returned another multiplier dimension")
    d = [integer_float(x)*SCALE for x in objective]
    constant = 0
    for i,w in enumerate(weights):
        if w:
            constant -= w*integer_float(rhs[i])
            for index in range(A.indptr[i], A.indptr[i+1]):
                d[A.indices[index]] += w*integer_float(A.data[index])
    bound_numerator = constant*DYADIC
    for value,lo,hi in zip(d,lower,upper):
        bound_numerator += value*integer_float(lo if value>=0 else hi)
    bound = Fraction(bound_numerator,SCALE*DYADIC*DYADIC)
    mass = [(w,labels[i]) for i,w in enumerate(weights[:linear]) if w>0 and labels[i][0] not in ("upper","lower")]
    for k,name in enumerate(cone_labels):
        w = weights[linear+3*k]
        if w>0:
            mass.append((w,name))
    peak = sorted(mass,key=lambda item:-item[0])[:32]
    return dict(lower=str(bound),display=float(bound),matrix_sha256=digest(A,rhs,objective,lower,upper),
                scale=SCALE,nonzero_multipliers=[[i,str(v)] for i,v in enumerate(weights) if v],
                labels_of_largest_physical_multipliers=[[list(i),v/SCALE] for v,i in peak],
                linear_rows=linear,lorentz_blocks=len(cone_labels),variables=len(d))
