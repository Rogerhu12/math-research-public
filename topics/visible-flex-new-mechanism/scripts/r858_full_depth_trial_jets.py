"""Full-depth radial and angular trial jets on the native R851/R855 spatial vector."""
from decimal import Context, Decimal
from fractions import Fraction as Q
from math import factorial
import numpy as np

from r857_complete_finite_shoulder_position_bounds import R, rng, rational, square
from r858_continuous_ordered_normal_ball_blocks import (
    add, chain, constants, hull, interval, mul, polynomial, power, scale, smooth, sub)


def lit(x):
    return Q.from_float(float(x))


def atan_inverse(m):
    # Integer-rational alternating bounds in the Machin formula.
    terms=[Q((-1)**k,(2*k+1)*m**(2*k+1)) for k in range(52)]
    a=sum(terms,Q(0))
    return (a,a+Q(1,105*m**105))


p0,p1=atan_inverse(5)
q0,q1=atan_inverse(239)
PI=(16*p0-4*q1,16*p1-4*q0)


def sine_cosine(v):
    a,b=lit(v.lo),lit(v.hi)
    if b-a>=2:return R(-1,1),R(-1,1)
    x=(a+b)/2
    pm=sum(PI)/2
    k=round(2*x/pm)
    y=x-k*pm/2
    error=(b-a)/2+abs(k)*(PI[1]-PI[0])/4
    if abs(y)>1:return R(-1,1),R(-1,1)
    sn=sum(((-1)**j*y**(2*j+1)/factorial(2*j+1) for j in range(15)),Q(0))
    cs=sum(((-1)**j*y**(2*j)/factorial(2*j) for j in range(16)),Q(0))
    error+=abs(y)**30/factorial(30)
    s,c=((sn,cs),(cs,-sn),(-sn,-cs),(-cs,sn))[k%4]
    return tuple(interval(max(Q(-1),z-error),min(Q(1),z+error)) for z in (s,c))


def log_range(v):
    if v.lo<=0:raise ValueError('logarithm crosses zero')
    ctx=Context(prec=64)
    a=ctx.next_minus(ctx.ln(Decimal.from_float(float(v.lo))))
    b=ctx.next_plus(ctx.ln(Decimal.from_float(float(v.hi))))
    return interval(Q(a),Q(b))


def linear_time(a,b):
    return (interval(a,b),rng(1.))+(rng(0.),)*5


def angular(cs,ss,k):
    return (cs[k],rng(0.),-k*ss[k],rng(0.),rng(0.),-k*k*cs[k],rng(0.))


def chebyshev(x,n):
    y=sub(scale(x,2.),constants(1.))
    p=constants(1.)
    if n==0:return p
    w=y
    for _ in range(1,n):
        p,w=w,sub(scale(mul(y,w),2.),p)
    return w


def switch(x,a,b):
    return smooth(scale(sub(x,constants(rational(a))),rational(1/(b-a))))


def local_cell(y,k,j):
    x=scale(sub(y,constants(k)),rational(1/lit(1.3)))
    if x[0].hi<=-1 or x[0].lo>=1:return constants(0.)
    v=R(max(-1.,float(x[0].lo)),min(1.,float(x[0].hi)))
    p=(v,*x[1:])
    field=mul(power(sub(constants(1.),power(p,2)),3),power(p,j))
    if x[0].lo < -1 or x[0].hi > 1:
        field=tuple(hull((z,rng(0.))) for z in field)
    return field


def radial_keys(degree):
    k,j,n=degree
    return ([('center',a,0) for a in range(k+1)]+[('wave',a,0) for a in (1,2)]
            +[('cell',a,l) for a in range(n+1) for l in range(1+k//3)])


def radial_terms(a,b,degree):
    t0=lit(.82);x=linear_time(a,b)
    d=scale(sub(constants(1.),x),1.)
    if a>=t0:
        # The true factorization applies all the way to the endpoint.
        cut=scale(mul(power(x,3),power(d,10)),rational(64/(1-t0)**7))
    else:
        if b>t0:raise ValueError('split at the genuine tail seam')
        cut=scale(mul(power(x,3),power(d,3)),64.)
        taper=switch(x,lit(.74),t0)
        cut=mul(cut,add(constants(1.),mul(taper,sub(power(scale(d,rational(1/(1-t0))),7),constants(1.)))))
    out=[]
    if b==1 and 1-a>=(1-t0)/2**(degree[2]+2):
        raise ValueError('split before the all-remaining-depth terminal enclosure')
    if b!=1 and b>lit(.63):
        v=d[0]
        # Use exact endpoints in the logarithm and its derivatives; a rounded
        # subtraction 1-t need not retain positivity at the final binary point.
        v=interval(1-b,1-a)
        inv=rng(1.)/v
        l2=log_range(rng(2.))
        y=(None,inv/l2,rng(0.),square(inv)/l2,rng(0.),rng(0.),rng(0.))
        y=(-log_range(v*rational(1/(1-t0)))/l2,*y[1:])
        f=scale(y,interval(*[2*z for z in PI]))
        sine,cosine=sine_cosine(f[0])
        oscillations={1:chain(f,cosine,-sine,-cosine,sine),2:chain(f,sine,cosine,-sine,-cosine)}
    for kind,k,j in radial_keys(degree):
        if kind=='center':
            out.append(mul(cut,chebyshev(x,k)));continue
        if b<=lit(.63):out.append(constants(0.));continue
        if b==1:
            if kind=='cell':out.append(constants(0.));continue
            D=1-a;C=64/(1-t0)**7
            v0=C*D**10;v1=C*(3*D**10+20*D**9)
            v2=C*(6*D**10+120*D**9+390*D**8)
            out.append((interval(-v0,v0),interval(-v1,v1),rng(0.),interval(-v2,v2),rng(0.),rng(0.),rng(0.)))
            continue
        val=oscillations[k] if kind=='wave' else local_cell(y,k,j)
        out.append(mul(mul(cut,switch(x,lit(.63),lit(.78))),val))
    return out


def spatial_field(a,b,cs,ss,degree,q,design_degree):
    rad=radial_terms(a,b,degree)
    n=len(rad);m=degree[1]+1
    q=np.asarray(q)
    if q.shape!=(2*n*m+2*(design_degree+1),) or not np.isfinite(q).all():
        raise ValueError('invalid full native spatial and design vector')
    coeff=q[:2*n*m].reshape(2,n,m)
    modes=[angular(cs,ss,2*j) for j in range(m)]
    fields=[]
    for block in coeff:
        total=constants(0.)
        for row,r in zip(block,rad,strict=True):
            f=constants(0.)
            for w,mode in zip(row,modes,strict=True):
                if w: f=add(f,scale(mode,rng(float(w))))
            total=add(total,mul(r,f))
        fields.append(scale(total,rng(.10)))
    return fields
