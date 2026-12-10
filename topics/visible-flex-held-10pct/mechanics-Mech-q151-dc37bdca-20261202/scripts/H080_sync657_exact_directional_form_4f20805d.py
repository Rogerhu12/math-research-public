"""Check a 652-vector candidate against the stored binary64 quadratic model.

No new material field, acceptance decision or modification of the previous
directions.  All terms below are exact dyadics until the final display.
"""
from fractions import Fraction
import math
import numpy as np


def dyadic_vector(v):
    """Return a vector of integer numerators and one power of two denominator."""
    pairs=[float(x).as_integer_ratio() for x in v]
    d=max(y for _,y in pairs)
    return [a*(d//b) for a,b in pairs],d


def exact_model(H,g,delta):
    if (H.shape!=(652,652) or g.shape!=delta.shape or g.shape!=(652,) or
        any(x.dtype!=np.float64 or not np.isfinite(x).all() for x in (H,g,delta))):
        raise ValueError('Require finite, original 652 dimensional double precision inputs')
    gi,gd=dyadic_vector(g)
    di,dd=dyadic_vector(delta)
    norm2=Fraction(sum(a*a for a in di),dd*dd)
    sl=Fraction(sum(a*b for a,b in zip(gi,di)),gd*dd)
    curv=Fraction(0)
    highest=Fraction(0)
    peak_at=0
    for i,row in enumerate(H):
        ri,rd=dyadic_vector(row)
        hv=Fraction(sum(a*b for a,b in zip(ri,di)),rd*dd)
        curv+=hv*Fraction(di[i],dd)
        term=hv+Fraction(gi[i],gd)
        if abs(term)>highest:
            highest=abs(term)
            peak_at=i
    drop=-sl-curv/2
    return norm2,sl,curv,drop,highest,peak_at


def reference_check(H,g,v,radius,reported_drop):
    """Do not infer the measured work from the predicted drop."""
    if not (math.isfinite(radius) and radius>0 and
            math.isfinite(reported_drop) and reported_drop>0):
        raise ValueError('Expected a finite positive trust radius and predicted decrease')
    n2,s,c,d,peak,j=exact_model(H,g,v)
    r=Fraction.from_float(float(radius))
    proposal=Fraction.from_float(float(reported_drop))
    return dict(norm=math.sqrt(float(n2)),slope_Nmm=float(s),curvature_Nmm=float(c),
                drop_Nmm=float(d),peak=float(peak),zero_based_index=j,
                within_closed_ball=(0<n2<=r*r),descent=(s<0 and d>0),
                discrepancy_over_model_drop=float(abs(d-proposal)/proposal),
                measured_work_Nmm=None)
