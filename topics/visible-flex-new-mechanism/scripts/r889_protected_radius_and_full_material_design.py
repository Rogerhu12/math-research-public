"""New R889 marked metric. Outward radial jets and full protected log-design directions."""
from fractions import Fraction as Q
import numpy as np
from r860_enclosed_material_metric_and_hard_traces import (
    Target, I, add, sub, mul, div, pw, bern, differentiated, midpoint, exppoint,
    qfloat, pack_interval, unpack, T0)
from r860_whole_positive_outer_collar import pack

T = Q(3, 4)
START = Q(1, 200)
WIDTH = Q(1, 200)
JOIN = Q(3, 25)
ORIGINAL = Q(7, 20)
DESIGN_WIDTH = Q(1, 10)
MATERIAL = 'R889-protected-arclength-radius-v1'


def clip_unit(value):
    return tuple(max(Q(0),min(Q(1),x)) for x in I(value))


def smooth(x):
    """Clipped quintic with two derivative enclosures, in its own argument."""
    x=I(x)
    if x[1]<=0:return I(0),I(0),I(0)
    if x[0]>=1:return I(1),I(0),I(0)
    u=clip_unit(x)
    def value(v):return v**3*(10-15*v+6*v*v)
    y=sub(1,u)
    return ((value(u[0]),value(u[1])),mul(30,mul(pw(u,2),pw(y,2))),
            mul(60,mul(mul(u,y),sub(1,mul(2,u)))))


def second_primitive(x):
    """The integral of the clipped S5 and its first two antiderivatives."""
    def values(y):
        if y<=0:return Q(0),Q(0)
        if y>=1:
            z=y-1
            return Q(1,7)+z/2+z*z/2,Q(1,2)+z
        return y**5/2-y**6/2+y**7/7,5*y**4/2-3*y**5+y**6
    a,b=I(x);lo,hi=values(a),values(b)
    return ((lo[0],hi[0]),(lo[1],hi[1]),smooth(x)[0])


def inverse_enneper(s):
    def enclose(y):
        left=T;right=T+y/(1+T*T)
        target=T+T**3/3+y
        for _ in range(120):
            mid=(left+right)/2
            if mid+mid**3/3>target:right=mid
            else:left=mid
        return left,right
    a,b=s
    if a<0:raise ArithmeticError('negative central arclength enclosure')
    return enclose(a)[0],enclose(b)[1]


def radius(target,s):
    """Radius and two arclength derivatives at the same arclength, never at a surrogate label."""
    s=I(s);x=div(s,target.length)
    old=[bern(target.cD,x),bern(differentiated(target.cD,target.length),x),
         bern(differentiated(differentiated(target.cD,target.length),target.length),x)]
    if s[0]>=ORIGINAL:return old
    r=inverse_enneper(s);h=add(1,pw(r,2))
    j,j1,j2=second_primitive(div(sub(s,START),WIDTH))
    E=sub(mul(r,h),mul(Q(2,5)*WIDTH**2,j))
    Ep=sub(div(add(1,mul(3,pw(r,2))),h),mul(Q(2,5)*WIDTH,j1))
    Epp=sub(div(mul(4,r),pw(h,3)),mul(Q(2,5),j2))
    if s[1]<=JOIN:return E,Ep,Epp
    span=ORIGINAL-JOIN
    g,gx,gxx=smooth(div(sub(s,JOIN),span))
    gp,gpp=div(gx,span),div(gxx,span*span)
    delta=sub(old[0],E);deltap=sub(old[1],Ep)
    return (add(E,mul(g,delta)),
            add(add(Ep,mul(g,deltap)),mul(gp,delta)),
            add(add(add(Epp,mul(g,sub(old[2],Epp))),mul(2,mul(gp,deltap))),mul(gpp,delta)))


def polynomial_directions(t,t0,degree):
    # This is the real source of the original Chebyshev families, differentiated
    # before any binary observation. The multiplication by the new ramp follows.
    u=t/t0;S=u**3*(10-15*u+6*u*u);Sp=30*u*u*(1-u)**2/t0
    r=t*(1-t);a=64*qfloat(.3)
    b=a*r**3*(1-S)
    bp=a*(3*r*r*(1-2*t)*(1-S)-r**3*Sp)
    z=2*t-1
    c,cp,old,oldp=Q(1),Q(0),z,-Q(2)
    for k in range(degree+1):
        yield b*c,bp*c+b*cp
        if k==0:old,oldp,c,cp=c,cp,z,Q(2)
        else:old,oldp,c,cp=c,cp,2*z*c-old,4*c+2*z*cp-oldp


def lincomb(items,values):
    x=I(0)
    for coeff,v in zip(values,items,strict=True):
        if coeff:x=add(x,mul(qfloat(coeff),v))
    return x


def material_table(target,t,degree,paid):
    out=dict(m=np.array(paid['m'],copy=True),D=np.array(paid['D'],copy=True),
             bounds_m=list(paid['bounds_m']),bounds_D=list(paid['bounds_D']),
             hard_target_traces=paid['true_hard_target_traces'],central_zero_design_length=pack(target.length),
             original_zero_design_integral=paid['true_integral_enclosure'],material=MATERIAL)
    lb=[];ld=[];jets=[];old_debits=[]
    for i,num in enumerate(t):
        tt=qfloat(num);m=unpack(paid['bounds_m'][i])
        if tt>=target.t0:
            vals=[I(0)]*(degree+1);slopes=list(vals)
            jets.append(None)
        else:
            s=bern(target.anti,tt/target.t0)
            # The exact antiderivative lies in the closed material interval by positivity.
            s=(max(Q(0),s[0]),min(target.length,s[1]))
            if s[0]>s[1]:raise ArithmeticError('inconsistent arclength enclosure')
            rv=radius(target,s)
            if rv[0][0]<=0:raise ArithmeticError('unresolved positive R889 radius')
            old=unpack(paid['bounds_D'][i])
            out['D'][i]=midpoint(rv[0])[0];out['bounds_D'][i]=pack_interval(rv[0])
            ramp,ramp1,_=smooth(div(sub(s,ORIGINAL),DESIGN_WIDTH))
            wt=div(mul(ramp1,m),DESIGN_WIDTH)
            dirs=list(polynomial_directions(tt,target.t0,degree))
            vals=[mul(ramp,b) for b,_ in dirs]
            slopes=[add(mul(wt,b),mul(ramp,bt)) for b,bt in dirs]
            md=bern(differentiated(target.cm,target.t0),tt/target.t0)
            jets.append([pack_interval(v) for v in (s,rv[0],mul(rv[1],m),
                                    add(mul(rv[2],pw(m,2)),mul(rv[1],md)))])
            old_debits.append(dict(index=i,old_D_minus_new=pack_interval(sub(old,rv[0]))))
        lb.append([pack_interval(v) for v in vals]);ld.append([pack_interval(v) for v in slopes])
    out.update(design_bounds=lb,design_derivative_bounds=ld,central_jets=jets,changed_radius_debits=old_debits,
            dt=np.array([[midpoint(unpack(v))[0] for v in row] for row in lb]),
            dlog=np.array([[midpoint(unpack(v))[0] for v in row] for row in ld]))
    return out


def design_error(t,degree,parameters,material,finite_m,finite_D):
    controls=np.asarray(parameters).reshape(2,degree+1)
    result=np.empty((2,len(t)))
    if material.get('material')!=MATERIAL or len(material['design_bounds'])!=len(t):
        raise ValueError('unregistered protected material')
    for i,row in enumerate(material['design_bounds']):
        bases=list(map(unpack,row))
        for j,(limits,values) in enumerate(((material['bounds_m'],finite_m),(material['bounds_D'],finite_D))):
            e=lincomb(bases,controls[j])
            factor=I(1) if e==I(0) else (exppoint(e[0])[0],exppoint(e[1])[1])
            lo,hi=mul(factor,unpack(limits[i]))
            if lo<=0:raise ValueError('unverified positive protected material')
            q=qfloat(values[i])
            result[j,i]=float(np.nextafter(float(max(abs(q-lo),abs(q-hi))/lo),np.inf))
    return result
