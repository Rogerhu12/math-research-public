"""The two actual R607 label lifts on material-time and Möbius-angle rectangles."""
import hashlib
import json
import numpy as np
from r508_material_scalar import Ball, ballstack, dot_matrix, root_table

NORM_PI = Ball(np.pi, 5e-16)
ALPHA = (Ball(3.).sqrt()*3-1114)/1693
PHASE_SHIFT = -NORM_PI*ALPHA
LENGTH = PHASE_SHIFT/3
FLOOR = .7369748
CEILING = 1.216867


def lower(a):
    return np.nextafter(a.c-a.r,-np.inf)


def upper(a):
    return np.nextafter(a.c+a.r,np.inf)


def clip(a,l,h):
    l=np.maximum(lower(a),l); h=np.minimum(upper(a),h)
    if np.any(l>h):
        raise ValueError("empty interval intersection")
    return Ball.endpoints(l,h)


def add_symmetric(a,d):
    return a+Ball(0.,d)


def trig_projection(coeff, co, si):
    # Unnormalized inverse real Fourier series, including its actual mean.
    rr=Ball(coeff.c.real,coeff.r); ii=Ball(coeff.c.imag,coeff.r)
    return dot_matrix(rr,co)-dot_matrix(ii,si)


def acos_grid(n):
    # y is the stored R497 Möbius angle. X=y-2arg(1+.43e^{iy}).
    c,s=root_table(n)
    a=Ball(.43,1e-16)
    t=a*s/(1+a*c); tm=np.max(t.mag())
    if tm>.48:
        raise ValueError("inverse Möbius atan interval")
    x=t*t; h=Ball(0.)
    for k in range(24,-1,-1):
        h=x*h+Ball(float((-1)**k))/(2*k+1)
    at=add_symmetric(t*h,.48**51/51*1.0000001)
    y=NORM_PI*(2*np.arange(n)/n)
    X=y-2*at
    rad=(NORM_PI/n)*((1-a*a)/(1+a*a+2*a*add_symmetric(c,(NORM_PI/n).mag())) )
    return X,rad.mag()


class LabelRectangles:
    def __init__(self,archive,n,label):
        if hashlib.sha256(archive.read_bytes()).hexdigest()!="d3cd50b4da1bb4b886fbec59c02adcc21055b4b4b2ddcee01c73602ec1407186":
            raise ValueError("different graded northern characteristic")
        with np.load(archive,allow_pickle=False) as f:
            self.knots,self.p,self.l,self.r=[f[k] for k in ("nodes","p","l","r")]
        X,rad=acos_grid(n)
        self.n=n
        self.big=4096
        k=np.rint(X.c*self.big/(2*np.pi)).astype(int)
        self.Xsample=NORM_PI*(2*k/self.big)
        self.dX=(X-self.Xsample).mag()+rad
        self.dX=np.nextafter(self.dX*(1+2e-13)+1e-15,np.inf)
        self.flip=(-np.arange(n))%n
        self.period_shift=NORM_PI*(2*(np.arange(n)!=0))
        C,S=root_table(self.big)
        freq=np.arange(257)
        it=(freq[:,None]*k[None,:])%self.big
        scale=np.where(freq==0,1.,2.)[:,None]
        self.C=Ball(C.c[it],C.r[it])*scale; self.S=Ball(S.c[it],S.r[it])*scale
        self.freq=freq
        h=np.asarray(label)
        hfreq=np.arange(1,len(h)+1)
        ix=hfreq[:,None]*np.arange(self.big)[None,:]%self.big
        self.hcorr=dot_matrix(Ball(3*h,abs(h)*1e-14+1e-100),Ball(S.c[ix],S.r[ix]))
        self.hp=1+dot_matrix(Ball(3*h*hfreq,abs(h*hfreq)*2e-14+1e-100),Ball(C.c[ix],C.r[ix]))
        self.i=None

    def _control(self,i):
        if i==self.i:
            return
        h=Ball(self.knots[i+1])-self.knots[i]
        l,r=self.p[i],self.p[i+1]
        lc=h*Ball(self.l[i])/3; rc=h*Ball(self.r[i])/3
        bz=ballstack([Ball(l),Ball(l)+lc,Ball(r)-rc,Ball(r)])
        self.val=trig_projection(bz,self.C,self.S)+self.Xsample
        self.der=1+trig_projection(bz*(1j*self.freq),self.C,self.S)
        self.i=i

    def _cubic(self,T,l,r):
        # A cubic restricted to [l,r] has four blossom controls, with i of
        # the arguments equal to r. Both endpoints are directed here.
        bounds=[]
        for j in range(4):
            z=T
            for w in [l]*(3-j)+[r]*j:
                z=(1-w)*z.at(slice(None,-1))+w*z.at(slice(1,None))
            bounds.append(z.at(0))
        return Ball.endpoints(np.minimum.reduce([lower(a) for a in bounds]),
                              np.maximum.reduce([upper(a) for a in bounds]))

    def get(self,t0,t1):
        l=max(t0,self.knots[0]);r=min(t1,self.knots[-1])
        if t1<=self.knots[0]: l=r=self.knots[0]
        if t0>=self.knots[-1]: l=r=self.knots[-1]
        i=int(np.clip(np.searchsorted(self.knots,l,side="right")-1,0,len(self.knots)-2))
        if r>self.knots[i+1]: raise ValueError("chart knot omitted")
        self._control(i)
        h=Ball(self.knots[i+1])-self.knots[i]
        a=(Ball(l)-self.knots[i])/h;b=(Ball(r)-self.knots[i])/h
        G=add_symmetric(self._cubic(self.val,a,b),5.254634*self.dX*(1+1e-12))
        Gp=clip(add_symmetric(self._cubic(self.der,a,b),35.591*self.dX*(1+1e-12)),.542227,5.254634)
        k=np.rint(G.c*self.big/(2*np.pi)).astype(int)
        t=NORM_PI*(2*k/self.big); dx=(G-t).mag()
        h0=add_symmetric(t+self.hcorr.at(k%self.big),1.138*dx*(1+1e-12))
        hp=clip(add_symmetric(self.hp.at(k%self.big),.184295*dx*(1+1e-12)),.86290,1.138)
        # R613 (both feet) and the uniform displacement proof in the
        # R617 true gauge. The affine shift is the same on both sides.
        plus=add_symmetric(h0+PHASE_SHIFT,.000090134011)
        jac=hp*Gp*Ball.endpoints(.98285,1.01687)
        minus=self.period_shift-plus.at(self.flip)
        return plus,minus,jac,jac.at(self.flip)
