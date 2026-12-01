"""Outward bounds and attained dyadic times for both relative Gram extrema of a marked actual rational trajectory."""
from fractions import Fraction as Q
from math import isqrt
import heapq
import numpy as np
from r938_exact_gram_curvature_and_ordered_ball_time_polynomials_after_material_clock_registration import (
    bcoeff,vdot,polynomial_power)
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import half


def root_bounds(d,bits=52):
    d=Q(d)
    if d<0:raise ArithmeticError('a real generalized symmetric eigensystem must have nonnegative discriminant')
    scale=1<<bits
    n=isqrt((d.numerator*scale*scale)//d.denominator);lo=Q(n,scale)
    return lo,lo if lo*lo==d else Q(n+1,scale)


def controls(data,metric):
    _,H,A,_=data
    g00,g01,g11=(Q(x) for x in (metric[0][0],metric[0][1],metric[1][1]))
    determinant=g00*g11-g01*g01
    if g00<=0 or determinant<=0:raise ValueError('the frozen reference metric must be positive definite')
    terms=[bcoeff(vdot(A[i],A[j]),60) for i,j in ((0,0),(0,1),(1,1))]
    terms.append(bcoeff(polynomial_power(H,6),60))
    table=np.stack(terms,axis=1)
    if min(table[:,3])<=0:raise ValueError('the positive Bernstein denominator was lost')
    return table,(g00,g01,g11,determinant)


def defects(row,g):
    a,b,c,w=row;x,y,z,detg=g
    s=(a*z+c*x-2*b*y)/(w*detg)
    p=(a*c-b*b)/(w*w*detg)
    l,h=root_bounds(s*s-4*p)
    return (((s+l)/2-1,(s+h)/2-1),(1-(s-l)/2,1-(s-h)/2))


def extrema(table,g,tolerance,visits):
    tolerance=Q(tolerance)
    if tolerance<0 or visits<0:raise ValueError('nonnegative time-enclosure budget required')
    result=[]
    for side in range(2):
        seq=0
        l0=defects(table[0],g)[side][0];l1=defects(table[-1],g)[side][0]
        best=max(l0,l1);witness=Q(int(l1>l0));q=[]
        def offer(rows,left,right):
            nonlocal seq
            upper=max(defects(row,g)[side][1] for row in rows)
            if upper>best:
                seq+=1;heapq.heappush(q,(-upper,seq,left,right,rows))
        offer(table,Q(0),Q(1));used=0
        while q and -q[0][0]>best+tolerance and used<visits:
            _,_,left,right,rows=heapq.heappop(q);used+=1;middle=(left+right)/2
            first,last=half(rows)
            actual=defects(first[-1],g)[side][0]
            if actual>best:best=actual;witness=middle
            offer(first,left,middle);offer(last,middle,right)
        upper=max(best,-q[0][0]) if q else best
        live=[str(q[0][2]),str(q[0][3])] if q and -q[0][0]>best else None
        result.append(dict(side='upper_stretch' if side==0 else 'lower_spectrum_loss',
                 actual_time=str(witness),actual_lower=str(best),complete_time_upper=str(upper),
                 largest_remaining_interval=live,split_count=used,queued=len(q),target_width_met=upper-best<=tolerance))
    return result
