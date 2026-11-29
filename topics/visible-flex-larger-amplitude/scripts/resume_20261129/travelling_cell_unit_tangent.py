"""R844 fixed common-length unit tangent, compact static cell, and true endpoint root."""
from math import comb
import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.chebyshev import chebval,chebder
import ruled_closed_core as core

H=.40
R=.145
ETA=.005
M=.003
DELTA=.012
LEND=np.hypot(H*np.sin(.60),H*np.cos(.60)-2*R)
L=2*DELTA+np.pi*R+LEND
AX,AW=leggauss(6)
AG=(1+AX)/2;AW=AW/2
Q5=np.array([0.,0.,0.,10.,-15.,6.])
POLY=np.zeros(11)
for k in range(5):
    i=2*k;f=315/256*(-1)**k*comb(4,k)
    POLY[i+2]+=f/((i+1)*(i+2));POLY[1]+=f/(i+1);POLY[0]+=f/(i+2)


def hinge(x):
    t=np.clip(x/ETA,-1.,1.)
    return np.where(x<=-ETA,0.,np.where(x>=ETA,x,ETA*np.polynomial.polynomial.polyval(t,POLY)))


def gate(v):
    z=np.clip((np.minimum(v,L-v)-.0033)/.007,0,1)
    return np.polynomial.polynomial.polyval(z,Q5)


def clock(t):
    t=np.asarray(t);d=.04
    def cum(z):return z**4*(2.5-3*z+z*z)
    y=np.where(t<d,d*cum(t/d),np.where(t>1-d,1-d-d*cum((1-t)/d),t-d/2))/(1-d)
    a=np.minimum(t,1-t)/d;f=np.polynomial.polynomial.polyval(np.clip(a,0,1),Q5)
    fp=np.where(a<1,30*a**2*(1-a)**2*np.sign(.5-t)/d,0.)
    return t+(L-1)*y,1+(L-1)*f/(1-d),(L-1)*fp/(1-d)


def rotation(z,t,inverse=False):
    c=np.cos(t);s=np.sin(t)
    if inverse:s=-s
    return np.stack((c*z[...,0]-s*z[...,1],s*z[...,0]+c*z[...,1],z[...,2]),axis=-1)


def cross_z(z):
    return np.stack((-z[...,1],z[...,0],0*z[...,0]),axis=-1)


def unit(v):return v/np.maximum(np.linalg.norm(v,axis=-1),1e-30)[...,None]


def dot(a,b):return np.sum(a*b,axis=-1)


def size(sp):return (2,sp["radial_modes"],sp["cell_modes"]+1,3)


def lift(z,spec):
    out=np.zeros(size(spec));out[:,:z.shape[1],:z.shape[2]]=z;return out


def angular(x,n,family):
    # Column zero is the common baseline word; all other columns, including
    # the local mean, have fourth-order zeros at the two static cell ends.
    t=np.clip(x,-1,1);env=np.maximum(1-x*x,0.)**4
    if family=="ray-corrected":a=t+.13*np.sin(np.pi*t)
    elif family=="curvature-conditioned":a=t-.09*np.sin(2*np.pi*t)
    else:a=t
    z=np.polynomial.chebyshev.chebvander(a,n-1)*env[:,None]
    return np.column_stack((np.ones(len(t)),z))


def radial(v,n):
    x=2*v/L-1
    return gate(v)[...,None]*np.polynomial.chebyshev.chebvander(x,n-1)


def parameters(beta,e):
    s=np.sin(beta);c=np.cos(beta);h=-e*H*s;k=H*c-2*R
    v=np.hypot(h,k);angle=np.arctan2(k,h);d=DELTA+.5*(LEND-v)
    return d,d+R*angle,d+R*angle+v,d+np.pi*R+v


def mark(v):return .001*np.clip(v/M,0.,1.)**2*np.maximum(0.,1-v/M)**4*(v>=0)


def initial_tangent(v,beta,e,br):
    a,b,c,d=br
    angle=(hinge(v-a)-hinge(v-b)+hinge(v-c)-hinge(v-d))/R+mark(v)-mark(L-v)
    u=e*np.cos(angle);w=np.sin(angle);p=np.cos(beta);z=np.sin(beta)
    return np.stack((u*p+w*z,np.zeros_like(u),u*z-w*p),axis=-1)


def projected(a,u):return u-a*dot(a,u)[...,None]


class Donor(core.Director):
    def __init__(self,divisions):
        super().__init__(divisions)
        self.center=float(self.psi_at_longitude(1.10,0.))
        self.half=float(self.psi_at_longitude(1.92,0.)-self.center)
        self.shift=1.20*core.P0/self.lam


class Beam:
    def __init__(self,world,side,q,alpha,positions,quad):
        self.w=world;self.side=side;self.q=np.asarray(q);self.nq=len(q);self.v=np.asarray(positions)
        t,tp,tpp,b,bp,bpp,P,Pp,Ppp=world.donor.values(self.q,alpha)
        self.t=t;self.tp=tp;self.b=b;self.P=P;self.Pp=Pp;self.e=(1.,-1.)[side];self.r=(2.,1.)[side]
        center=world.donor.center+world.donor.shift*alpha
        diff=np.mod(self.q-center+np.pi/2,np.pi)-np.pi/2
        self.ab=angular(diff/world.donor.half,world.sp["cell_modes"],world.family)
        br=parameters(b,self.e)
        self.upper=np.stack((self.r*np.cos(b),b*0,world.height+self.r*np.sin(b)),axis=-1)
        fixed=np.unique(np.r_[np.linspace(0,L,quad+1),0.,M,.0033,.0103,L-.0103,L-.0033,L-M,L,self.v])
        nodes=np.sort(np.vstack([np.broadcast_to(fixed[:,None],(len(fixed),len(q))),
               *[v+e*ETA for v in br for e in (-1,1)]]),axis=0)
        nodes=np.clip(nodes,0,L);length=np.diff(nodes,axis=0)
        grid=nodes[:-1,None,:]+length[:,None,:]*AG[None,:,None]
        self.weights=(length[:,None,:]*AW[None,:,None]).reshape(-1,len(q))
        self.grid=grid.reshape(-1,len(q));self.ids=np.stack([np.sum(nodes<x-1e-14,axis=0) for x in self.v])
        self.rr=radial(self.grid,world.sp["radial_modes"]);self.rt=radial(np.broadcast_to(self.v[:,None],(len(self.v),len(q))),world.sp["radial_modes"])
        self.g=gate(self.grid);self.gt=gate(self.v)[:,None]
        self.base=initial_tangent(self.grid,b,self.e,br);self.bt=initial_tangent(self.v[:,None],b,self.e,br)
        self.zshape=world.z[side].shape
        self.words(world.z[side])

    def absolute(self,a):return self.P[None,:,:]+rotation(self.upper[None,:,:]+a,self.t)
    def evaluate(self,rr,words):
        v=np.einsum("ijc,qj->qic",words,self.ab,optimize=True)
        return np.einsum("nqi,qic->nqc",rr,v,optimize=True)

    def adjoint(self,rr,f):
        return np.einsum("qic,qj->ijc",np.einsum("nqi,nqc->qic",rr,f,optimize=True),self.ab,optimize=True)

    def accumulate(self,t):
        z=(self.weights[...,None]*t).reshape(-1,len(AG),self.nq,3).sum(axis=1)
        cs=np.concatenate((np.zeros((1,self.nq,3)),np.cumsum(z,axis=0)))
        return cs[self.ids,np.arange(self.nq)[None,:]]

    def inject(self,y):
        kz=self.weights.shape[0]//len(AG);v=np.zeros((kz+1,self.nq,3))
        for i,ix in enumerate(self.ids):np.add.at(v,(ix,np.arange(self.nq)),y[i])
        rev=np.cumsum(v[::-1],axis=0)[::-1][1:]
        return self.weights[...,None]*np.repeat(rev,len(AG),axis=0)

    @staticmethod
    def channels(B,U,g,c):
        raw=B+projected(B,U+g[...,None]*c[None,:,:])
        h=np.linalg.norm(raw,axis=-1)
        return raw/h[...,None],h

    @staticmethod
    def apply(B,T,h,x):return projected(T,projected(B,x))/h[...,None]
    @staticmethod
    def transpose(B,T,h,x):return projected(B,projected(T,x))/h[...,None]

    def moment(self,T,h):
        U=self.base;I=np.eye(3)
        # Sum without allocating a node-by-angle-by-3-by-3 matrix.
        cols=[]
        for k in range(3):
            d=self.apply(U,T,h,I[k])
            cols.append(np.einsum("nq,nqc->qc",self.weights*self.g,d,optimize=True))
        return np.stack(cols,axis=-1)

    def words(self,z):
        U=self.evaluate(self.rr,z);E=self.evaluate(self.rt,z)
        c=np.zeros((self.nq,3));goal=np.array([0.,0.,-H])
        for k in range(16):
            T,h=self.channels(self.base,U,self.g,c);J=self.moment(T,h)
            er=np.einsum("nq,nqc->qc",self.weights,T,optimize=True)-goal
            if np.max(np.linalg.norm(er,axis=1))<8e-13:break
            step=np.linalg.solve(J,er[...,None])[...,0]
            old=np.linalg.norm(er,axis=1);amp=np.ones(self.nq);take=c.copy()
            for j in range(7):
                tr=c-amp[:,None]*step
                F,_=self.channels(self.base,U,self.g,tr)
                no=np.linalg.norm(np.einsum("nq,nqc->qc",self.weights,F,optimize=True)-goal,axis=1)
                good=(no<old)&(amp>0);take[good]=tr[good];amp[~good]*=.5; amp[good]=0.
                # Accepted per-angle roots stay at that accepted trial below.
                if not np.any(amp>0):break
            c=take
        self.T,self.h=self.channels(self.base,U,self.g,c)
        self.U,self.hu=self.channels(self.bt,E,self.gt,c);self.J=self.moment(self.T,self.h);self.c=c
        er=np.einsum("nq,nqc->qc",self.weights,self.T,optimize=True)-goal
        self.error=float(np.max(np.linalg.norm(er,axis=1)))
        self.minimum_singular=float(np.min(np.linalg.svd(self.J,compute_uv=False)))
        if self.error>3e-8:raise ArithmeticError("true vector endpoint root did not converge to the requested finite numerical precision")
        self.local=self.upper[None,:,:]+self.accumulate(self.T)
        self.pos=self.P[None,:,:]+rotation(self.local,self.t);self.tangent=rotation(self.U,self.t)

    def directional(self,d):
        x=self.evaluate(self.rr,d);y=self.evaluate(self.rt,d)
        t=self.apply(self.base,self.T,self.h,x)
        h=np.einsum("nq,nqc->qc",self.weights,t,optimize=True)
        dc=-np.linalg.solve(self.J,h[...,None])[...,0]
        dv=self.apply(self.base,self.T,self.h,x+self.g[...,None]*dc)
        du=self.apply(self.bt,self.U,self.hu,y+self.gt[...,None]*dc)
        return self.accumulate(dv),du

    def pull(self,position,tangent):
        y=self.inject(position)
        a=self.transpose(self.base,self.T,self.h,y)
        b=self.transpose(self.bt,self.U,self.hu,tangent)
        gc=np.sum(self.g[...,None]*a,axis=0)+np.sum(self.gt[...,None]*b,axis=0)
        dual=np.linalg.solve(self.J.swapaxes(-1,-2),gc[...,None])[...,0]
        a-=self.transpose(self.base,self.T,self.h,self.weights[...,None]*dual[None])
        return self.adjoint(self.rr,a)+self.adjoint(self.rt,b)
