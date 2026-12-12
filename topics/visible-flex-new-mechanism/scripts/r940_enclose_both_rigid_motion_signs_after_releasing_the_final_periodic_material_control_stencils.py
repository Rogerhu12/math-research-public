"""Directed finite weighted movements after composing arbitrary dyadic periodic material shears."""
from fractions import Fraction
import numpy as np
from direct_accepted_dyadic_world_and_protected_controls import cert
import actual_rational_signed_end_witnesses as macros

R=Fraction
Q=2**52


def axis(z,n):
    s=z*n;k=s.numerator//s.denominator;u=s-k;v=1-u
    return [(k+j)%n for j in (-1,0,1,2)],(v**3/6,(3*u**3-6*u*u+4)/6,(-3*u**3+3*u*u+3*u+1)/6,u**3/6)


def shear(q,c,den,dim):
    n,m=c.shape;iu,a=axis(q[0],n);iv,b=axis(q[1],m)
    off=sum(x*y*int(c[i,j]) for i,x in zip(iu,a) for j,y in zip(iv,b))/den
    z=q[dim]+off;k=(2*Q*z.numerator+z.denominator)//(2*z.denominator)
    qp=list(q);qp[dim]=R(k%Q,Q)
    return qp,abs(R(k,Q)-z)


def lipschitz(c,den):
    return sum(R(n*int(np.max(np.abs(np.roll(c,-1,axis=j)-c))),den) for j,n in enumerate(c.shape))


def enclosed_labels(q,layers,den):
    x=[[R(float(v)) for v in y] for y in q];errors=[R(0)]*len(x)
    for layer in layers:
        for dim,c in enumerate(layer[-1]):
            L=1+lipschitz(c,den)
            for i,z in enumerate(x):
                x[i],rho=shear(z,c,den,dim);errors[i]=L*errors[i]+rho
    return [[float(v) for v in z] for z in x],errors


def world_lip(K,den):
    total=R(0)
    for j,n in enumerate(K.shape[:2]):
        diff=np.roll(K,-1,axis=j)-K
        total+=R(n*int(np.max(np.sum(np.abs(diff),axis=2))),den)
    return total


def end_prices(K,den,chart_layers,chart_den,guards,cap):
    cert.DEN=den;out=[];L=world_lip(K[-1],den)
    for item in guards:
        q=item['q'];w=np.asarray(item['weights'],dtype=np.int64)
        landed,err=enclosed_labels(q,chart_layers,chart_den)
        a=[cert.exact_point(K[0],v) for v in q]
        b=[cert.exact_point(K[-1],v) for v in landed]
        lower=macros.rigorous(a,b,w,item['sign'])
        # Centering is an orthogonal projection in the weighted point space.
        loss=L*max(err,default=R(0))
        value=max(R(0),lower-loss);ratio=value/cap
        out.append(dict(sign=item['sign'],absolute=[value.numerator,value.denominator],
                        ratio=[ratio.numerator,ratio.denominator],max_position_loss=float(loss)))
    return out

def time_span(t,nodes):
    j=min(max(np.searchsorted(nodes,t,side='right')-1,0),len(nodes)-2)
    t,a,b=map(lambda z:R(float(z)),(t,nodes[j],nodes[j+1]))
    u=(t-a)/(b-a)
    if not 0<=u<=1:raise ValueError('material time outside its true edge')
    return j,u


def scalar_jet(q,c,den):
    n,m=c.shape
    def data(z,k):
        ix,b=axis(z,k);v=k*z;u=v-(v.numerator//v.denominator)
        db=[k*y for y in (-(1-u)**2/2,3*u*u/2-2*u,-3*u*u/2+u+R(1,2),u*u/2)]
        return ix,b,db
    ix,x,dx=data(q[0],n);iy,y,dy=data(q[1],m)
    def value(a,b):return sum(v*w*int(c[i,j]) for v,i in zip(a,ix) for w,j in zip(b,iy))/den
    return np.array([value(x,y),value(dx,y),value(x,dy)],dtype=object)


def derivative_bounds(c,den):
    scalar=c.ndim==2
    def bound(k):
        v=np.abs(k) if scalar else np.sum(np.abs(k),axis=-1)
        return R(int(np.max(v)),den)
    ds=[np.roll(c,-1,axis=i)-c for i in (0,1)];n=c.shape[:2]
    first=sum(n[i]*bound(d) for i,d in enumerate(ds))
    second=sum(n[i]*n[j]*bound(np.roll(ds[i],-1,axis=j)-ds[i]) for i in (0,1) for j in (0,1))
    return np.array([first,second],dtype=object)


def round_near(z,unit):
    k=(2*unit*z.numerator+z.denominator)//(2*z.denominator)
    x=R(k,unit)
    return x,abs(x-z)


def true_tangent_interval(K,world_times,den,layers,chart_times,chart_den,t,q,v):
    unit=2**112
    q=list(map(lambda z:R(float(z)),q));v=list(map(R,v));sx=R(0);sv=R(0)
    j,w=time_span(t,chart_times)
    for c in layers:
        for dim in range(2):
            a,b=c[j,dim],c[j+1,dim]
            jet=(1-w)*scalar_jet(q,a,chart_den)+w*scalar_jet(q,b,chart_den)
            lip,hess=(1-w)*derivative_bounds(a,chart_den)+w*derivative_bounds(b,chart_den)
            y,er=round_near(v[dim]+sum(d*z for d,z in zip(jet[1:],v)),unit)
            x,ex=round_near(q[dim]+jet[0],unit)
            sv=(1+lip)*sv+hess*sx*max(map(abs,v))+er
            sx=(1+lip)*sx+ex
            q[dim]=x%1;v[dim]=y
    i,u=time_span(t,world_times)
    def vector(c):
        du=cert.marks.exact_at(c,q,1,0);dv=cert.marks.exact_at(c,q,0,1)
        return [(v[0]*x+v[1]*y)/den for x,y in zip(du,dv)]
    cert.marks.N,cert.marks.M=K.shape[1:3]
    v0,v1=vector(K[i]),vector(K[i+1])
    z=[(1-u)*a+u*b for a,b in zip(v0,v1)]
    L,H=(1-u)*derivative_bounds(K[i],den)+u*derivative_bounds(K[i+1],den)
    return z,L*sv+H*sx*max(map(abs,v))


def sqrt_bounds(a,unit=2**100):
    from math import isqrt
    k=isqrt(a.numerator*unit**2//a.denominator)
    return R(k,unit),R(k+1,unit)


def exact_registered_lower(K,tk,den,layers,nodes,chart_den,which,side,v):
    t,*q=which
    # A rational nonzero material direction is sufficient for a rigorous lower witness.
    v=np.asarray(v,float);v/=np.linalg.norm(v)
    seq=[R(int(k),2**30) for k in np.rint(v*2**30)]
    if not any(seq):raise ArithmeticError('empty material direction')
    z,error=true_tangent_interval(K,tk,den,layers,nodes,chart_den,t,q,seq)
    at0,zero=true_tangent_interval(K,tk,den,[],nodes,chart_den,0.,q,seq)
    if zero!=0:raise ArithmeticError('physical reference location error')
    bot=sum(x*x for x in at0)
    if not bot>0:raise ArithmeticError('singular reference tangent')
    lo,hi=sqrt_bounds(sum(x*x for x in z))
    low=max(R(0),lo-error)**2/bot;high=(hi+error)**2/bot
    if side==0:
        own=max(R(0),1-high);free=own/(2-own)
    else:
        own=max(R(0),low-1);free=own/(2+own)
    unit=10**12
    return dict(t=float(t),q=q,direction=[int(x*2**30) for x in seq],side=side,
                initial_metric_error_lower=own.numerator*unit//own.denominator,
                arbitrary_static_tensor_error_lower=free.numerator*unit//free.denominator,
                decimal_denominator=unit,absolute_tangent_rounding_bound=float(error))
