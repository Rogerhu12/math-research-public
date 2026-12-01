"""Outward coherent strip spines at a geometric time or a whole interval of times.

The degree-245 quadrature residual is taken from the original 246 signed
Bernstein moments of the stored Gauss nodes. No new quadrature rule is assumed.
"""
from functools import lru_cache
from fractions import Fraction as Q
import numpy as np
from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import dyad,step,partition
from r938_whole_position_boxes_for_the_registered_47_change_strong_sphere import mild,long,data
from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import INNER,OUTER,INTEGRAL,dimensions,perimeter
from r938_outward_binary_intervals_for_the_actual_registered_strip import (
    Box,sm,primitive_smooth,exact_monotone,sincos,total,up)
from r938_source_level_cofactor_strain_and_all_principal_directions_on_the_coherent_material import hull

def addq(x):return hull(x,x)
def times(tlo,thi):
    lo=dyad(tlo);hi=dyad(thi)
    if not 0<=lo<=hi<=1:raise ValueError('geometric time range exceeds the actual path')
    return step(lo),step(hi)

@lru_cache(maxsize=96)
def parameters(tlo,thi):
    lo,hi=times(tlo,thi);a=dyad(mild.START)*dyad(np.pi);b=dyad(long.ANGLE)
    w0=a+lo*(b-a);w1=a+hi*(b-a)
    if not 0<a<b or w0<=0:raise ArithmeticError('time dependent phase normalization is not positive')
    original0=data('mild')[2];original1=data('long')[2];P=[]
    for weight0,weight1 in zip(original0,original1,strict=True):
        P.append((weight0,weight1))
    coeff=[[],[]];absolute=Q(0)
    for j,(z,z1) in enumerate(P):
        for k,(v,other) in enumerate(((z.real,z1.real),(z.imag,z1.imag))):
            u=dyad(v);advance=dyad(other)-u*(b/a)**j
            first=(u*(w0/a)**j,u*(w1/a)**j);second=(advance*lo,advance*hi)
            low=min(first)+min(second);high=max(first)+max(second)
            coeff[k].append(hull(low,high));absolute+=max(abs(low),abs(high))
    p0=dyad(perimeter());l=dyad(mild.L);I=dyad(INTEGRAL);W=dyad(mild.W);c=dyad(.9)
    def width(m):
        return (p0*c*I*m+2*W*(p0+2*l))/(2*(p0+2*(l-c*I*m)))
    drift=dyad(dimensions(1.)[2])-width(Q(1));ds=[lo*drift,hi*drift]
    lateral=hull(width(lo)+min(ds),width(hi)+max(ds))
    return (hull(w0,w1),hull(lo*b/w0,hi*b/w1),coeff,addq(absolute),hull(c*lo,c*hi),lateral)

def derivative_s(z):
    a=z.clip(0.,1.);return 30*a.sq()*(1.-a).sq()

def single_phase(x,R,w,omega):
    r=dyad(R);width=dyad(w);o=dyad(omega);edge=(r*o+width)/2
    def z(y):
        a=(y+addq(edge))/addq(width);b=(y-addq(edge-width))/addq(width)
        return (primitive_smooth(a)-primitive_smooth(b))*addq(width/(r*o))
    normalized=exact_monotone(z,x).clip(0.,1.)
    va=(x+addq(edge))/w;vb=(x-addq(edge-width))/w
    d=((sm(va)-sm(vb))*addq(1/(r*o))).clip(0.,float(addq(1/(r*o)).hi))
    dd=(derivative_s(va)-derivative_s(vb))*addq(1/(r*o*width))
    return normalized,d,dd

def phases(x,tlo,thi):
    _,b,_,_,_,_=parameters(tlo,thi)
    z0=single_phase(x,mild.TURN,mild.RAMP,np.pi);z1=single_phase(x,long.TURN,long.RAMP,long.ANGLE)
    values=[(1.-b)*a+b*c for a,c in zip(z0,z1,strict=True)]
    values[0]=values[0].clip(0.,1.)
    return values

def poly(z,c):
    v=c[-1]
    for a in c[-2::-1]:v=v*z+a
    return v

def axial_weight(x):
    z=(x.abs()-INNER)/(Box(OUTER)-INNER)
    m=1.-sm(z)
    sign=Box(np.where(x.lo>=0,1.,-1.),np.where(x.hi<=0,-1.,1.))
    # At x=0 the clipped weight is constant; only the nonzero derivative support matters.
    sign=Box(np.minimum(sign.lo,sign.hi),np.maximum(sign.lo,sign.hi))
    return m,-derivative_s(z)*sign/(Box(OUTER)-INNER)

def velocity(x,tlo,thi,axial):
    _,_,P,_,_,_=parameters(tlo,thi);z,d,_=phases(x,tlo,thi)
    m,dm=axial_weight(x) if axial else (Box(1.),Box(0.))
    result=[]
    for c in P:
        v=poly(z,c)
        result.append((m*v,dm*v+m*poly(z,[j*c[j] for j in range(1,len(c))])*d))
    return result

@lru_cache(maxsize=2)
def nodes():
    s,w=mild.rule();return (Box(s)+1)/2,Box(w)/2

def panel(a,width,tlo,thi,err,axial):
    n,w=nodes();vs=velocity(addq(a)+width*n,tlo,thi,axial);ab=parameters(tlo,thi)[3]
    loss=width*addq(err)*ab
    return [width*total(v*w,0)+Box(-loss.hi,loss.hi) for v,d in vs]

@lru_cache(maxsize=512)
def full(a,b,tlo,thi,err,axial):
    return panel(a,addq(b-a),tlo,thi,err,axial)

def primitive(x,tlo,thi,err,axial=False):
    """x is one material-coordinate interval; partial widths share their true endpoints."""
    zero=Box(0.);d=dyad(mild.L)/2
    raw=parameters(tlo,thi)[2]
    left=(x+addq(d)).clip(-np.inf,0.);right=(x-addq(d)).clip(0.,np.inf)
    out=[zero,zero] if axial else [left*c[0]+right*poly(Box(1.),c) for c in raw]
    lo=dyad(x.lo);hi=dyad(x.hi)
    for a,b,*rest in partition():
        if lo>=b:part=full(a,b,tlo,thi,err,axial)
        elif hi>a:
            wid=hull(max(Q(0),lo-a),min(b-a,hi-a));part=panel(a,wid,tlo,thi,err,axial)
        else:continue
        out=[v+w for v,w in zip(out,part,strict=True)]
    V=velocity(x,tlo,thi,axial)
    return [(out[i],*V[i]) for i in range(2)]

def director(x,tlo,thi):
    w=parameters(tlo,thi)[0];z,zd,zdd=phases(x,tlo,thi);d=w*zd;dd=w*zdd
    c,s=sincos(w*z)
    return ((s,c*d,c*dd-s*d.sq()),(c,-s*d,-s*dd-c*d.sq()))
