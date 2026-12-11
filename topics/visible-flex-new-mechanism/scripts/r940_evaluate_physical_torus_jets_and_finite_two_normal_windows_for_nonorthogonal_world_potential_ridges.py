"""Exact physical jets and finite focal and chord rows for a sum of nonorthogonal convex potential ridges."""
from math import comb

import numpy as np
from flint import arb


WIDTH=.25
CENTERS=np.arange(-8,9)
# Each row has its own integer denominator and unit Euclidean length.
INTEGER_AXES=np.array([[1,0,0,1],[0,1,0,1],[0,0,1,1],
    [3,4,0,5],[3,-4,0,5],[3,0,4,5],[3,0,-4,5],[0,3,4,5],[0,3,-4,5],
    [1,2,2,3],[1,-2,2,3],[1,2,-2,3],[1,-2,-2,3]])
A=INTEGER_AXES[:,:3]/INTEGER_AXES[:,3,None]
M=len(A);N=len(CENTERS)
PRODUCTS=np.einsum('ai,aj->aij',A,A)


def basis(x):
    z=x[...,None]/WIDTH-CENTERS;v=abs(z)
    inside=v<1.;shoulder=np.maximum(2.-v,0.)
    W=np.where(inside,(4-6*z*z+3*v**3)/6,shoulder**3/6)
    d=np.where(inside,(-12*z+9*z*v)/6,-np.sign(z)*shoulder**2/2)/WIDTH
    return W,d


def cdf(x):
    z=np.clip(x,-2.,2.);v=np.zeros_like(z)
    for k in range(5):v+=((-1)**k*comb(4,k)/24)*np.maximum(z+2-k,0.)**4
    return np.where(x>=2.,1.,np.where(x<=-2.,0.,v))


def values(x,c):
    z=x@A.T;w,dw=basis(z)
    h=WIDTH*(cdf(z[...,None]/WIDTH-CENTERS)-cdf(-CENTERS))
    return tuple(np.einsum('...ak,ak->...a',v,c) for v in (h,w,dw))


def jets(F,c):
    h,f,df=values(F[:,0],c)
    J=np.eye(3)[None]+np.einsum('na,aij->nij',f,PRODUCTS)
    U=F.copy();U[:,0]+=h@A
    U[:,1:]=F[:,1:]@J
    v=F[:,1:3]@A.T
    b=v[:,[0,0,1]]*v[:,[0,1,1]]
    U[:,3:6]+=np.einsum('nia,na,ak->nik',b,df,A)
    return U


def directed_positive_part(x):
    return (x+abs(x))/2


def directed_cdf(x):
    if x<=-2:return arb(0)
    if x>=2:return arb(1)
    return sum(((-1)**k*comb(4,k)*directed_positive_part(x+2-k)**4 for k in range(5)),arb(0))/24


def directed_xyz(x,ticks,den):
    x=np.asarray(x,object);y=x.copy();width=arb(1)/4
    for index,row in enumerate(INTEGER_AXES):
        a=np.array([arb(int(v))/int(row[3]) for v in row[:3]],object)
        u=(a@x)/width;h=arb(0)
        for j,ci in zip(CENTERS,ticks[index]):
            if ci:h+=arb(int(ci))/den*(directed_cdf(u-int(j))-directed_cdf(arb(-int(j))))
        for i in range(3):y[i]+=width*h*a[i]
    return y


def directed_trust(ticks,den,cap):
    # Every coefficient and the three leading principal minors are exact rationals
    # before outward rounding. Sylvester's criterion proves the open SPD bound.
    S=np.array([[arb(0) for k in range(3)] for j in range(3)],object)
    for row,ci in zip(INTEGER_AXES,ticks):
        a=np.array([arb(int(v))/int(row[3]) for v in row[:3]],object)
        weight=arb(int(max(abs(ci))))/den
        for i in range(3):
            for j in range(3):S[i,j]+=weight*a[i]*a[j]
    Z=np.array([[arb(int(i==j))*cap-S[i,j] for j in range(3)] for i in range(3)],object)
    det=sum((Z[0,j]*(Z[1,(j+1)%3]*Z[2,(j+2)%3]-Z[1,(j+2)%3]*Z[2,(j+1)%3]) for j in range(3)),arb(0))
    return bool(Z[0,0]>0 and Z[0,0]*Z[1,1]-Z[0,1]**2>0 and det>0)


def slice_mean(x,y):
    lo=x@A.T;hi=y@A.T;out=np.zeros((M,N))
    div=np.sqrt(3.)
    for i,(a,b) in enumerate(zip(lo,hi)):
        if a==b:
            out[i]=basis(np.array(a))[0];continue
        knots=np.arange(np.floor(min(a,b)/WIDTH)+1,np.ceil(max(a,b)/WIDTH))*WIDTH
        points=np.r_[0.,np.sort((knots-a)/(b-a)),1.]
        for v,w in zip(points[:-1],points[1:]):
            middle=(v+w)/2;span=(w-v)/2
            for t in (middle-span/div,middle+span/div):
                out[i]+=span*basis(np.array((1-t)*a+t*b))[0]
    return out


def focal_windows(x,n,e,k,r,delta):
    w,dw=basis(x@A.T);ne=A@n;ee=(A@e)**2
    # Entries of the second returned matrix multiply upper bounds on |c_aj|.
    # Coefficient differences can supply a tighter local envelope.
    eta=r*delta/(1-delta)*abs(dw)*ee[:,None]
    aa=w*ee[:,None];bb=w*(ne*ne)[:,None]
    for sigma in (-1,1):
        for sign in (-1,1):
            yield (sigma*r*dw*(ne*ee)[:,None]+bb-(2.-sign*2*delta)*aa,
                   eta,1-sigma*r*k)


def pair_windows(x,y,n,r,delta):
    d=y-x;size=d@d
    if size==0:raise ArithmeticError('two coincident old feet')
    w,_=basis(x@A.T);wa=slice_mean(x,y)
    nd=A@n;dd=A@d
    aa=wa*(dd*dd/size)[:,None];bb=w*(nd*nd)[:,None]
    diff=wa-w
    eta=2*r*delta/(1-delta)*abs(diff)*(abs(dd)/size)[:,None]
    for sigma in (-1,1):
        for sign in (-1,1):
            yield (sigma*2*r*diff*(nd*dd/size)[:,None]+bb-(2.-sign*2*delta)*aa,
                   eta,1-sigma*2*r*(n@d)/size)
