"""Actual R930 signed-area primitive, finite branch word, canonical cap-jet shear and transported frame."""
from functools import lru_cache
import numpy as np
from numpy.polynomial.chebyshev import chebvander
from r930_s_section_and_true_caps import L, START, angular, phase, pulse, rotated, radial_angle, radial_complement, step

W=np.pi/2
YENDS=np.array([0.,.30,.40,.30,0.,-.72,0.,0.])
GX,GW=np.polynomial.legendre.leggauss(8)


def derivative_step(x):
    z=np.clip(x,0.,1.)
    return 30*z*z*(1-z)**2


def primitives(w):
    # Differences at the top are built from the complementary argument.
    v=W-w
    delta=.0015
    def initial(x):
        z=np.clip(x/delta,0.,1.)
        return delta*z*(1-z**3*(2.5-3*z+z*z))
    core=step((w-.44)/.62)
    corr=delta/2*derivative_step((w-.44)/.62)/.62
    a=initial(w)-delta/2*core
    b=delta/2*(1-core)-initial(v)
    av=1-step(w/delta)-corr
    bv=1-step(v/delta)-corr
    return a,b,av,bv


def temporal(t,count):
    tau=phase(t)
    row=[tau]
    for j in range(1,count):
        k=(j+1)//2
        row.append(tau*(np.sin(k*np.pi*t) if j%2 else np.cos(k*np.pi*t)))
    return np.asarray(row)


def qbasis(x,n):
    z=np.clip(x,0.,1.); a=4*z*(1-z)
    freq=np.arange(1,n+1)
    c=np.cos(np.pi*z[...,None]*freq)
    y=a[...,None]**4*c
    dy=(16*(1-2*z)*a**3)[...,None]*c-a[...,None]**4*(np.pi*freq)*np.sin(np.pi*z[...,None]*freq)
    return y,dy


def wbasis(w,n):
    z=w/W
    a=np.sin(2*w); freq=np.arange(n)
    c=np.cos(np.pi*z[...,None]*freq)
    y=a[...,None]**4*c
    dy=(8*a**3*np.cos(2*w))[...,None]*c-a[...,None]**4*(np.pi*freq/W)*np.sin(np.pi*z[...,None]*freq)
    return y,dy


class Generator:
    def __init__(self,geo,word,t):
        self.g=geo; self.t=float(t); self.tau=phase(t)
        self.c=np.tensordot(word,temporal(t,word.shape[-1]),axes=(-1,0))
        self.nq,self.nw=self.c.shape[-2:]

    def branch(self,s):
        s=np.asarray(s); shape=s.shape;ss,ix=np.unique(s.ravel(),return_inverse=True)
        v=self.g.native(abs(ss));seg=np.clip(np.searchsorted(START[1:],v,side='right'),0,6)
        q,dq,dx,ds,main=angular(v);sg=np.where(ss<0.,-1.,1.)
        return tuple(z[ix].reshape(shape) for z in (sg*q,dq/ds,seg,sg,main))

    def canonical(self,s,q,k,seg,u):
        # The type-two function S=qY+h(q)G(Y) gives y=Y+h'G,
        # q'=q+hG'. It is supported strictly within the last original easing.
        r=L-u
        z=2*np.sin(radial_complement(u)/2)**2
        active=(r>=0)&(r<2.e-7*self.tau)&(seg<6)
        ansq=q.copy(); deficit=z.copy(); offset=np.zeros_like(q)
        if not np.any(active):return ansq,deficit,offset
        idx=np.flatnonzero(active)
        ss=s[idx]; rr=r[idx]; kk=k[idx]; qq=q[idx]; si=seg[idx]
        cut=2.e-7*self.tau
        def hfield(st):
            qt,kt,stseg,sg,main=self.branch(st)
            lim=np.where(main,.26,.65); hi=np.where(main,.29,.70)
            cutq=1-step((np.abs(qt)-lim)/(hi-lim))
            return kt*np.tan(qt)/(1+self.g.de*kt)*cutq
        h=hfield(ss)
        hs=2.e-6
        hq=np.divide(hfield(ss+hs)-hfield(ss-hs),2*hs*kk,
                     out=np.zeros_like(kk),where=abs(kk)>1.e-12)
        def primitive(rc):
            ar=radial_complement(L-rc)
            zz=2*np.sin(ar/2)**2
            loc=rc[...,None]*(GX+1)/2
            sub=2*np.sin(radial_complement(L-loc)/2)**2
            raw=rc*(zz-np.sum(sub*GW,axis=-1)/2)
            ch=1-step((rc/cut-.40)/.60)
            dc=-derivative_step((rc/cut-.40)/.60)/(.60*cut)
            # True z'(r) from the analytic stopped clock on this final easing.
            zeta=np.clip(rc/1.e-6,0.,1.)
            a1=.008*derivative_step(rc/L)/L+(1-2*.008/np.pi)*step(zeta)/1.02
            dz=np.sin(ar)*a1
            gp=-ch*rc-np.divide(dc*raw,dz,out=np.zeros_like(rc),where=dz>0)
            return ch*raw,gp,zz
        lo=np.zeros_like(rr);hi=lo+cut
        for _ in range(39):
            mid=(lo+hi)/2
            g0,g1,zc=primitive(mid)
            flag=zc-hq*g0<z[idx]
            lo=np.where(flag,mid,lo);hi=np.where(flag,hi,mid)
        rc=np.where(rr==0,0.,(lo+hi)/2)
        gg,gp,Z=primitive(rc)
        if np.any(1+hq*gp<=0):raise ValueError('cap generating shear is nonmonotone')
        ansq[idx]=qq+h*gp; deficit[idx]=Z
        offset[idx]=h*(gg-(1-Z)*gp)
        return ansq,deficit,offset

    def prepared(self,q,seg,sg):
        main=seg<4; tau=self.tau
        p,pp=pulse(q,main);ct=np.cos(q); st=np.sin(q); qt=rotated(q,p,tau)
        den=np.sin(qt)
        xmd=np.cos(qt)*np.divide(st*np.cos(tau*p)+tau*ct*np.sin(tau*p)*pp,den,
                                out=np.ones_like(q),where=abs(den)>1.e-12)
        lo=sg*YENDS[seg]; hi=sg*YENDS[np.minimum(7,seg+1)];span=hi-lo
        x=np.divide(q-lo,span,out=np.zeros_like(q),where=span!=0)
        a0,a1=qbasis(x,self.nq)
        a1=np.divide(a1,span[...,None],out=np.zeros_like(a1),where=span[...,None]!=0)
        which=(sg<0).astype(int)*6+np.minimum(5,seg); C=self.c[which]
        return (ct,st,xmd-ct,np.sin(qt)-st,np.sin(tau*p),tau*pp*np.cos(tau*p),
                np.einsum('...i,...ij->...j',a0,C),np.einsum('...i,...ij->...j',a1,C))

    def terms(self,q,seg,sg,w,ready=None):
        ct,st,dc,dm,xc,cd,left,ld=self.prepared(q,seg,sg) if ready is None else ready
        a,b,av,bv=primitives(w);sw=np.sin(w);cw=np.sin(W-w)
        h=np.sqrt(1-(st*sw)**2)
        g=np.arcsin(st*sw)+dm*a+xc*b; X=st*cw/h+dm*av+xc*bv
        D=ct*cw/h**3+dc*av+cd*bv
        deficit=cw*cw/(h*(h+ct*sw))-dc*a-cd*b
        b0,b1=wbasis(w,self.nw)
        def dot(a,b):return np.einsum('...j,...j->...',a,b)
        return g+dot(left,b0),X+dot(left,b1),deficit-dot(ld,b0),D+dot(ld,b1)

    def original(self,s,u):
        q,k,seg,sg,main=self.branch(s);a=radial_angle(u)
        ca=np.cos(a);sa=np.sin(a)
        return np.stack((-np.sin(q)*ca,sa,np.cos(q)*ca),axis=-1),np.stack(
                 (np.sin(q)*sa,ca,-np.cos(q)*sa),axis=-1)

    def frames(self,s,u):
        s,u=np.broadcast_arrays(s,u);shape=s.shape
        ss=s.ravel();uu=u.ravel(); q,k,seg,sg,_=self.branch(ss)
        if self.tau==0.:
            n,t=self.original(ss,uu)
            return n.reshape(shape+(3,)),t.reshape(shape+(3,)),dict(min_density=None,min_cos_p=None)
        qp,deficit,offset=self.canonical(ss,q,k,seg,uu)
        lo=np.zeros_like(ss);hi=lo+W
        ready=self.prepared(qp,seg,sg)
        # One original word on each branch; a genuine sign failure stays visible.
        for _ in range(39):
            w=(hi+lo)/2
            _,_,d,D=self.terms(qp,seg,sg,w,ready)
            go=d>deficit
            lo=np.where(go,w,lo);hi=np.where(go,hi,w)
        w=(hi+lo)/2
        w=np.where(uu==0.,0.,np.where(uu==L,W,w))
        Q,X,found,D=self.terms(qp,seg,sg,w,ready)
        bad=(uu>0)&(uu<L)&(D<=0.)
        if np.any(bad) or np.max(abs(X))>=1.: raise ValueError('nonpositive normal-chart density or spherical margin')
        Q=Q+offset
        Y=np.sqrt(1-X*X); sw=np.sin(w); cw=np.sin(W-w)
        n=np.stack((-X,Y*sw,Y*cw),axis=-1)
        U0=np.stack((Y,X*sw,X*cw),axis=-1);V=np.stack((np.zeros_like(w),cw,-sw),axis=-1)
        T=np.cos(Q)[:,None]*V+np.sin(Q)[:,None]*U0
        return n.reshape(shape+(3,)),T.reshape(shape+(3,)),dict(
            min_density=float(np.min(D)),min_cos_p=float(np.min(Y)),
            max_area_primitive_error=float(np.max(abs(found-deficit))))
