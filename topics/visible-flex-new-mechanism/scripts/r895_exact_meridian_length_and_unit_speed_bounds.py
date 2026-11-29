"""Exact rational chord, polygon and speed certificates for one binary R895 curve.

Each entry concerns one literal sampled material angle. The keys contain the
full Cartesian control net and positive registration-speed vector.
"""
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from r851_native_paid_book import aid


SCALE=1<<72


def sqnorm(z):return sum(v*v for v in z)


def normbounds(z):
    v=sqnorm(z);k=isqrt((v.numerator*SCALE**2)//v.denominator)
    return Q(k,SCALE),Q(k+(k*k*v.denominator!=v.numerator*SCALE**2),SCALE)


def split(p,x):
    l=[p[0]];r=[p[-1]]
    while len(p)>1:
        p=[tuple((1-x)*a+x*b for a,b in zip(v,w,strict=True)) for v,w in zip(p,p[1:])]
        l.append(p[0]);r.append(p[-1])
    return l,r[::-1]


def restrict(p,a,b):
    if a:p=split(p,a)[1]
    if b<1:p=split(p,(b-a)/(1-a))[0]
    return p


def subtract(a,b):return tuple(v-w for v,w in zip(a,b,strict=True))


def dot(a,b):return sum(v*w for v,w in zip(a,b,strict=True))


def cell(curve,density,physical_span):
    chord=subtract(curve[-1],curve[0]);lower,chord_hi=normbounds(chord)
    edges=[subtract(b,a) for a,b in zip(curve,curve[1:])]
    upper=sum(normbounds(e)[1] for e in edges)
    velocity=[tuple(6*v/physical_span for v in e) for e in edges]
    direction=chord
    lowv=max(0,min(dot(z,direction) for z in velocity))/chord_hi if chord_hi else Q(0)
    highv=max(normbounds(z)[1] for z in velocity)
    p=min(z[0] for z in density);q=max(z[0] for z in density)
    if p<=0:raise ArithmeticError('nonpositive canonical registration speed')
    error=max(abs(lowv/q-1),abs(highv/p-1))
    return lower,upper,lowv,error


def rational_certificate(positions,speeds,tolerance,depth):
    if positions.shape!=(7,3) or speeds.ndim!=1 or len(speeds)<2 or depth<0:
        raise ValueError('different binary curve dimensions or depth')
    c=[tuple(Q.from_float(float(x)) for x in row) for row in positions]
    v=list(map(lambda x:Q.from_float(float(x)),speeds));n=len(v)-1
    stop=Q(tolerance);low=Q(0);high=Q(0);floor=None;bad=Q(0);leaves=0;blocked=[]
    if stop<=0:raise ValueError('positive relative-speed target required')
    for i,(j,k) in enumerate(zip(v,v[1:])):
        a,b=Q(i,n),Q(i+1,n)
        # 10x^3-15x^4+6x^5 has Bernstein controls (0,0,0,1,1,1).
        density=[(x,) for x in (j,j,j,k,k,k)]
        stack=[(a,b,restrict(c,a,b),density,0)]
        while stack:
            a0,b0,p,m,d=stack.pop()
            l,u,base,err=cell(p,m,b0-a0)
            if (not base or err>stop) and d<depth:
                pp,qp=split(p,Q(1,2));pm,qm=split(m,Q(1,2));h=(a0+b0)/2
                stack.extend(((h,b0,qp,qm,d+1),(a0,h,pp,pm,d+1)));continue
            if not base or err>stop:blocked.append([str(a0),str(b0),str(base),str(err)])
            low+=l;high+=u;floor=base if floor is None else min(floor,base);bad=max(bad,err);leaves+=1
    true_clock=sum((a+b)/(2*n) for a,b in zip(v,v[1:]))
    return dict(total_Cartesian_polynomial_length=[str(low),str(high)],exact_binary_clock_length=str(true_clock),
         physical_speed_lower=str(floor),relative_unit_speed_error_upper=str(bad),
         number_of_cells=leaves,unresolved_cells=blocked,all_cells_regular=bool(floor>0),
         physical_angle_scope='one full meridian at the given exact binary angular control net')


def certify(book,shoulder,token,tolerance='0.001',depth=4):
    pos=np.asarray([[np.broadcast_to(z.value,np.shape(shoulder.speed[0].value)).ravel() for z in row]
                     for row in shoulder.poly]).transpose(2,0,1)
    speed=np.asarray([z.value for z in shoulder.speed]).reshape(len(shoulder.speed),-1).T
    if len(pos)!=len(speed):raise ValueError('mismatched full angular length rule')
    result=[]
    for i,(p,v) in enumerate(zip(pos,speed,strict=True)):
        key=[token,i,aid(p),aid(v),tolerance,depth]
        result.append(book.unit('R895_exact_binary_entire_polynomial_meridian_length_and_regularity',key,
                                lambda p=p,v=v:rational_certificate(p,v,tolerance,depth)))
    return result
