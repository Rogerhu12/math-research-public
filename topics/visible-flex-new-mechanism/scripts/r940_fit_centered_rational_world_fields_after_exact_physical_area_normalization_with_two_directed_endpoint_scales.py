"""Finite world jets and signed witnesses for an exactly equiareal physical deformation."""
from fractions import Fraction
import numpy as np
from flint import arb
from signed_directed_quaternion_support import quadratic


def rational(x):
    f=Fraction(x);return arb(f.numerator)/f.denominator


def select_planes(samples):
    X,U,E=samples
    bank=[]
    for a in ((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1),(1,1,1),(1,-1,1),(1,1,-1)):
        v=np.array(a);p=X@v;d=U@v
        for center in np.unique(np.rint(8*np.quantile(p,[.15,.35,.5,.65,.85])).astype(int)):
            z=p-center/8
            # Sum of the squared derivatives of z/(1+z²) and z²/(1+z²) is exactly 1/(1+z²)².
            response=d*d/(1+z*z)**2/np.maximum((U*U).sum(1),1.e-12)
            bank.append((a,int(center),response))
    out=[];total=np.zeros(len(X));weight=.1+(E/max(1.e-10,float(E.max())))**4
    for _ in range(6):
        indices=[j for j,(a,b,r) in enumerate(bank) if a not in [v for v,w in out]]
        def score(j):
            response=np.sqrt(total+bank[j][2]);return float(np.quantile(response,.10))+.27*float(np.average(response,weights=weight))
        j=max(indices,key=score);a,b,r=bank[j];out.append((a,b));total+=r
    return np.array([v for v,z in out],int),np.array([z for v,z in out],int)


class Fields:
    def __init__(self,axes,centers):
        self.axes=np.asarray(axes,int);self.centers=np.asarray(centers,int)

    def features(self,F):
        z=F@self.axes.T;x=z[...,0,:]-self.centers/8;h=1+x*x
        v=np.concatenate((x/h,x*x/h),axis=-1)
        d=np.concatenate(((1-x*x)/h**2,2*x/h**2),axis=-1)
        e=np.concatenate((2*x*(x*x-3)/h**3,2*(1-3*x*x)/h**3),axis=-1)
        dx=np.concatenate((z,z),axis=-1);P=d[...,None,:]*dx
        P[...,0,:]=v
        if F.shape[-2]==6:
            for j,a,b in ((3,1,1),(4,1,2),(5,2,2)):P[...,j,:]+=e*dx[...,a,:]*dx[...,b,:]
        elif F.shape[-2]!=3:raise ArithmeticError('incomplete spatial jets')
        return P

    def points(self,X,c):
        x=X@self.axes.T-np.array([arb(int(i))/8 for i in self.centers],object)
        h=1+x*x
        return X+np.concatenate((x/h,x*x/h),axis=-1)@c

    def lipschitz_numerator(self,c):
        a=abs(np.asarray(c,np.int64)).sum(axis=-1)
        return (a*np.tile(abs(self.axes).sum(axis=-1),2)).sum(axis=-1)


def directed_endpoints(bank,field,den,oldbank,oldfields,base,endpoint,areas,sref):
    # areas are directed integrals of unscaled XYZ on the retained physical body.
    # The new shared area equals sref² times that prior initial integral.
    dy=lambda c:np.array([arb(int(i))/den for i in c.ravel()],object).reshape(c.shape)
    a0,a1=areas
    loss=bank.lipschitz_numerator(field);l0,l1=[arb(int(loss[i]))/den for i in (0,-1)]
    if max(loss)>=den or not a0>0 or not a1>0:return dict(valid=False)
    prior0,prior1=[dy(oldfields[i]) for i in (0,-1)]
    now0,now1=[dy(field[i]) for i in (0,-1)]
    oscb=lambda a:sum(((v@v).sqrt() for v in a),arb(0))
    cap=base['raw_cap']+oscb(prior0)+oscb(now0)
    ratio=(a0/a1).sqrt()
    lo=(ratio*(1-l0)/(1+l1)).lower();hi=(ratio*(1+l0)/(1-l1)).upper()
    if not lo>0:return dict(valid=False)
    X=[bank.points(oldbank.points(z,oc),nc) for z,oc,nc in zip(base['marks'],[prior0,prior1],[now0,now1])]
    signs=[]
    for sign,rec in zip((1,-1),endpoint['signed']):
        ix=[base['labels'].index(int(j)) for j in rec['labels']]
        a,b,c=quadratic(X[0][ix].tolist(),X[1][ix].tolist(),dict(labels=list(range(len(ix))),weights=rec['weights'],sign=sign))
        if not b>0:return dict(valid=False)
        # Evaluate at the interval-clamped maximising-correlation scale; ambiguous rounding uses the global unconstrained minimum.
        if c/b<lo:v=a+b*lo**2-2*c*lo
        elif c/b>hi:v=a+b*hi**2-2*c*hi
        else:v=a-c*c/b
        signs.append((v.sqrt()/cap).lower() if v>0 else arb(0))
    T=bank.points(oldbank.points(base['chord'],prior1),now1);delta=T[0]-T[1]
    image=(rational(sref)/(1+l0)*(lo*(delta@delta).sqrt()-cap)/2).lower()
    D=(rational(sref)*cap/(1-l0)).upper()
    return dict(valid=bool(min(signs)>arb(3)/10 and image>0),D=str(D),sigma1_over_sigma0=[str(lo),str(hi)],
        signed=list(map(str,signs)),image=str(image),derivative_numerator=int(max(loss)),denominator=den)


def normalized_derivatives(metric,contact,log_area):
    normalized=[]
    for s,(a,b) in zip((-1,1),metric):normalized.append((a-(b+s)[:,None]*log_area,b))
    balls=[(a+.5*(b+1)[:,None]*log_area,b) for a,b in contact]
    return normalized,balls
