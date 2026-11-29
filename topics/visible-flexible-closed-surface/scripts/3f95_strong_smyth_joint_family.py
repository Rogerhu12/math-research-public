"""Closed XYZ variations shared by the early Smyth cap and its joining annulus.

Cartesian Fourier spin and parity regularize every cap variation at its pole.
The cap perturbation's actual analytic radial two-jet defines its bridge lift.
The reference cap metric and the entire frozen bridge metric are unchanged.
"""
import importlib.util
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_ivp

ROOT=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    src=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(src)
    return src


S=module("3f95_strong_smyth_search")
D=S.donor
RAW_OP=S.operator
KEY=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
L=D.LENGTH


class Disk:
    def __init__(self):
        self.cache={}
        eps=2**-26
        self.eps=eps
        y=[-D.ETA**2*eps**2/4,-D.ETA**2*eps/2]
        self.sol=solve_ivp(D.scalar_rhs,(eps,1.001),y,method="DOP853",
                           rtol=2e-13,atol=2e-14,dense_output=True)
        if not self.sol.success:raise ArithmeticError(self.sol.message)

    def scalar(self,t):
        t=np.asarray(t)
        v,p=self.sol.sol(np.maximum(t,self.eps))
        return (np.where(t<self.eps,-D.ETA**2*t*t/4,v),
                np.where(t<self.eps,-D.ETA**2*t/2,p))

    def frame(self,t,u):
        key=np.ascontiguousarray(u,dtype=float).tobytes()
        if key not in self.cache:
            u=np.asarray(u)
            c,s=np.cos(3*u),np.sin(3*u)
            shape=(len(u),4,3)
            y0=np.broadcast_to(np.vstack((np.zeros(3),np.eye(3))),shape).copy()

            def rhs(r,vec):
                v,ang,normal=np.moveaxis(vec.reshape(shape)[:,1:],1,0)
                a=np.exp(float(self.scalar(np.asarray([r]))[0][0]))
                ell=(D.ETA*a+2*D.XI*r*c/a)[:,None];m=(-2*D.XI*r*s/a)[:,None]
                return np.stack((a*v,ell*normal,m*normal,-ell*v-m*ang),axis=1).ravel()

            o=solve_ivp(rhs,(0.,1.),y0.ravel(),method="DOP853",rtol=2e-13,atol=2e-14,dense_output=True)
            if not o.success:raise ArithmeticError(o.message)
            self.cache[key]=o.sol
        return self.cache[key](t).T.reshape(len(t),len(u),4,3)


def disk_input(disk,t,u):
    X,V,U,N=np.moveaxis(disk.frame(t,u),2,0)
    X=D.RADIUS*X
    X[:,:,2]+=D.POLE
    lm,_=disk.scalar(t)
    amp=(2*D.XI*t*np.exp(-2*lm)/D.RADIUS)[:,None]
    # Reference orthonormal frame points into the disk on its first axis.
    # The last three entries are its covariant Hessian, which yields the
    # same normal second form as coordinate partial derivatives.
    rr=D.ETA/D.RADIUS+amp*np.cos(3*u)
    mixed=-amp*np.sin(3*u)
    aa=D.ETA/D.RADIUS-amp*np.cos(3*u)
    return dict(zip(KEY,(X,-V,U,rr[:,:,None]*N,-mixed[:,:,None]*N,aa[:,:,None]*N)))


def channels(radial_degrees,modes):
    out=[]
    for j in range(radial_degrees):
        out.extend((("xy",1,1+2*j),("z",0,2+2*j)))
        for m in range(1,modes+1):
            k=3*m
            out.extend((("xy",k+1,k+1+2*j),("xy",1-k,k-1+2*j),("z",k,k+2*j)))
    return out


def angular(desc,u,b):
    horizontal=np.array([k=="xy" for k,_,_ in desc])
    spin=np.array([l for _,l,_ in desc])
    freq=spin-horizontal.astype(int)
    ph=np.asarray(u)[:,None]*freq+b*np.pi/2
    B=np.zeros((len(u),3,len(desc)))
    B[:,0,horizontal]=np.cos(ph[:,horizontal])
    B[:,1,horizontal]=np.sin(ph[:,horizontal])
    B[:,2,~horizontal]=np.cos(ph[:,~horizontal])
    return B*(spin**b)[None,None,:]


def radial_modes(desc,t):
    r=np.asarray(t)[:,None]
    n=np.array([n for _,_,n in desc])
    ell=np.array([l for _,l,_ in desc])
    # Every scalar is t^n Q, with a common nonsingular analytic denominator.
    # These modes include the D3 equivariant conformal infinitesimal
    # bendings of the comparison sphere (see the companion note).
    a=D.ETA**2/4
    Q=1/(1+a*r*r);qp=-2*a*r*Q**2;qpp=-2*a*Q**2+8*a*a*r*r*Q**3
    tn=r**n;t1=r**np.maximum(n-1,0);t2=r**np.maximum(n-2,0)
    A=tn*Q
    A1=n*t1*Q+tn*qp
    A2=n*(n-1)*t2*Q+2*n*t1*qp+tn*qpp
    return A,A1,A2,t1*Q,(1-n)*t2*Q-t1*qp,(n-ell*ell)*t2*Q+t1*qp


def cap_factors(disk,desc,t,u):
    A,V,AA,ov,cross,around=radial_modes(desc,t)
    lm,p=disk.scalar(t)
    a=(D.RADIUS*np.exp(lm))[:,None]
    p=p[:,None]
    ang,au=angular(desc,u,0),angular(desc,u,1)
    # Cartesian-spin formulae remain regular at t=0. Highly singular polar
    # terms cancel symbolically before any divide by the material radius.
    return {(0,0):(A,ang),(1,0):(-V/a,ang),(0,1):(ov/a,au),
            (2,0):((AA-p*V)/a**2,ang),(1,1):((cross+p*ov)/a**2,au),
            (0,2):((around+p*V)/a**2,ang)}


def lift_factors(b,disk,desc,t,u):
    A,V,AA,*_=radial_modes(desc,[1.])
    lm,p=disk.scalar(np.asarray([1.]))
    a=D.RADIUS*np.exp(lm[0])
    right=np.vstack((A[0],V[0]/a,(AA[0]-p[0]*V[0])/a**2))
    angs=[angular(desc,u,j) for j in range(3)]
    out={}
    ks=np.array([abs(l-(kind=="xy")) for kind,l,_ in desc])
    for j,h in KEY:
        rad=np.zeros((len(t),len(desc)))
        for k in np.unique(ks):
            mask=ks==k
            span=min(1.,max(.16,1/(.10*max(1,k))))
            raw=(t-1+span)/span
            H=b.upper.polynomials(np.clip(raw,0.,1.),j)[:,3:]
            H[raw<0]=0.
            rad[:,mask]=(H@(((-L*span)**np.arange(3))[:,None]*right[:,mask]))/(L*span)**j
        out[j,h]=(rad,angs[h])
    return out


def product(fac,x):
    r,u=fac
    return np.einsum("tv,ucv,v->tuc",r,u,x,optimize=True)


class Joint:
    def __init__(self,b,ends,disk,t,u,n,m,desc,prior,region):
        self.t=np.asarray(t);self.u=np.asarray(u)
        self.shape=len(t),len(u)
        self.nb=n*(3*m+2)
        self.nn=self.nb+len(desc)
        self.region=region
        if region=="bridge":
            old=S.model(b,ends,self.t,self.u,len(prior),(prior.shape[1]-2)//3)
            self.base={k:v.reshape(*self.shape,3) for k,v in zip(KEY,old.jets(prior.ravel(),KEY))}
            self.inner=S.model(b,ends,self.t,self.u,n,m)
            self.cap=lift_factors(b,disk,desc,self.t,self.u)
        else:
            self.base=disk_input(disk,self.t,self.u)
            self.cap=cap_factors(disk,desc,self.t,self.u)
            self.inner=None

    def jets(self,x,keys):
        v=x[self.nb:]
        out=[]
        for k in keys:
            P=self.base[k]+product(self.cap[k],v)
            if self.inner is not None:
                r,u=self.inner.factors[k]
                P+=np.einsum("ta,uca->tuc",r@x[:self.nb].reshape(r.shape[1],-1),u,optimize=True)
            out.append(P.reshape(-1,3))
        return out

    def jac(self,i,j,key,direction):
        r,u=self.cap[key]
        cap=r[i]*np.einsum("hc,hcv->hv",direction,u[j])
        bridge=(RAW_OP(self.inner,i,j,key,direction) if self.inner is not None
                else np.zeros((len(i),self.nb)))
        return np.concatenate((bridge,cap),axis=1)


class Unit:
    def evaluate(self,t):return np.ones((len(t),2))
