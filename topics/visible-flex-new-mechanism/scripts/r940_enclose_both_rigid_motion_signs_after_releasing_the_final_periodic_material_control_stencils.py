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
