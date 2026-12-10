"""Fixed mirror sphere with a quadrature-defined global regular m=2 kernel.
Each job first screens axial stretches by the free-Neumann cubic projection.
The selected physical metric is then frozen for all finite-amplitude stages.
"""
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.linalg import lstsq
from scipy.optimize import least_squares, brentq

M=2
PI=np.pi

def meridian(n,H):
    u=np.linspace(0.,PI/2,n)
    x=np.sin(u); y=x*x; t=np.cos(u)
    d=np.sqrt((3*M-M*y-(M+1)*y*y)/(M-1))
    B=x/M*((M+1)+((M+1)*y+2*M+1)/((M-1)*(1+d)))
    G=M*(M+1)*x-(M*M-1)*B
    R=np.exp(cumulative_simpson(B*t,x=u,initial=0.))
    J=np.exp(cumulative_simpson(G*t,x=u,initial=0.))
    r=R*t; z=H*x
    h=R*J*t**M*(t*t+(M+1)*x**4/M)
    ru=R*(-x+t*t*B);zu=H*t
    return tuple(CubicSpline(u,a,bc_type=((1,b[0]),(1,b[-1]))) for a,b in
                 [(r,ru),(z,zu),(h,np.zeros_like(h))])

def geom(curves,u):
    r,z=(k(u) for k in curves[:2])
    ru,zu=(k(u,1) for k in curves[:2])
    ruu,zuu=(k(u,2) for k in curves[:2])
    v=np.hypot(ru,zu);vu=(ru*ruu+zu*zuu)/v
    p=ru/v;c=zu/v;k=(ru*zuu-zu*ruu)/v**3
    support=r*c-z*p
    return r,z,v,vu,p,c,k,support,(r*p+z*c)

def radial(u,k,j):
    t=np.cos(u);x=np.sin(u); angle=2*j*u
    f=t**k;df=-k*x*t**max(0,k-1)
    ddf=k*(k-1)*x*x*t**max(0,k-2)-k*t**k
    a=np.cos(angle);b=-2*j*np.sin(angle);d=-4*j*j*a
    return f*a,df*a+f*b,ddf*a+2*df*b+f*d

class Grid:
    def __init__(self,curve,nr,nq,kmax,degree,shift):
        self.u=(np.arange(nr)+shift)*PI/(2*nr)
        self.q=(np.arange(nq)+shift/3)*2*PI/nq
        self.shape=(nr,nq)
        r,z,v,vu,p,c,km,sup,hd=geom(curve,self.u)
        self.rad=r;self.z=z;self.v=v;self.sup=sup;self.hd=hd
        self.K=(km*c/r)[:,None]
        self.mer=(sup*km)[:,None];self.lat=(sup*c/r)[:,None]
        self.weight=1+abs(self.mer)+abs(self.lat)+abs(self.K)*sup[:,None]**2
        self.columns=[];self.ids=[]
        def make(k,raw):
            f,df,ddf=raw; fs=df/v
            fss=(ddf-fs*vu)/v**2
            co=np.cos(k*self.q)[None,:];si=np.sin(k*self.q)[None,:]
            return np.stack((f[:,None]*co,fs[:,None]*co,
                    (-k*f/r)[:,None]*si,fss[:,None]*co,
                    (-k*k*f/r**2+p*fs/r)[:,None]*co,
                    (-k*(fs-p*f/r)/r)[:,None]*si))
        for k in range(0,kmax+1,2):
            for j in range(degree+1):
                raw=radial(self.u,k,j)
                if k==M:
                    u=self.u;x=np.sin(u);t=np.cos(u)
                    f,df,ddf=raw
                    raw=(f*x*x,df*x*x+2*x*t*f,
                         ddf*x*x+4*x*t*df+2*(t*t-x*x)*f)
                self.columns.append(make(k,raw))
                self.ids.append((k,j))
        self.A=np.stack(self.columns,axis=-1)
        h=curve[2]
        self.h=make(M,(h(self.u),h(self.u,1),h(self.u,2)))
        self.linA=np.moveaxis(np.array([self.linear(j) for j in self.columns]),0,-1)
        self.linh=self.linear(self.h)
        self.mask=np.array([k in (0,4) for k,j in self.ids])
    def linear(self,X):
        h,hs,hb,aa,bb,ab=X
        return -self.lat*aa-self.mer*bb+2*self.K*(self.hd[:,None]*hs-h)
    def quad(self,A,B):
        return (A[3]*B[4]+A[4]*B[3])/2-A[5]*B[5]+self.K*(A[1]*B[1]+A[2]*B[2])
    def fields(self,t,w):
        return t*self.h+(self.A.reshape(-1,len(w))@w).reshape(self.h.shape)
    def eq(self,F):
        return (self.linear(F)+self.quad(F,F))/self.weight
    def rows(self,t,w):
        return self.eq(self.fields(t,w)).ravel()
    def jac(self,t,w):
        F=self.fields(t,w)
        a=self.A
        mat=(self.linA+a[3]*F[4,:,:,None]+a[4]*F[3,:,:,None]
                  -2*a[5]*F[5,:,:,None]+2*self.K[:,:,None]*
                   (a[1]*F[1,:,:,None]+a[2]*F[2,:,:,None]))
        return (mat/self.weight[:,:,None]).reshape(-1,len(w))
    def second(self):
        mat=(self.linA[:,:,self.mask]/self.weight[:,:,None]).reshape(-1,sum(self.mask))
        target=(-self.quad(self.h,self.h)/self.weight).ravel()
        w=np.zeros(len(self.ids));w[self.mask]=lstsq(mat,target,cond=1e-12)[0]
        return w
    def cubic(self,w):
        y=self.fields(0.,w)
        density=(self.rad*self.v/self.sup**3)[:,None]
        return float(np.mean(2*self.h[0]*self.quad(self.h,y)*density))
    def audit(self,t,w):
        F=self.fields(t,w); e=self.eq(F); h,hs,hb=F[:3]
        P=self.sup[:,None]**2+2*h-2*self.hd[:,None]*hs-hs**2-hb**2
        rho2=(self.rad**2+self.z**2)[:,None]+2*h
        return dict(scalarMax=float(np.max(abs(e))),scalarRMS=float(np.mean(e*e)**.5),
                    minSupportSquared=float(P.min()),minRadiusSquared=float(rho2.min()))

def main():
    name=os.environ["SCIENCE_INPUT"]
    dense=(name=="resolved"); deg=15 if dense else 9; kmax=8 if dense else 6
    cache={}
    def screen(H):
        if H in cache:return cache[H]
        curve=meridian(8193,H)
        g=Grid(curve,95,25,4,deg,.5)
        w=g.second()
        out=dict(H=H,cubic=g.cubic(w),second=float(np.max(abs(
                (g.linear(g.fields(0.,w))+g.quad(g.h,g.h))/g.weight))),
                first=float(np.max(abs(g.linh/g.weight))))
        ua=np.linspace(1e-6,PI/2-1e-6,8001)
        r,z,v,vu,p,c,k,sup,hd=geom(curve,ua)
        D=2*max(1.,H,float(np.max(np.hypot(r,z))))
        out.update(Dsample=D,CDsample=float(max(max(abs(k)),max(abs(c/r)))*D),
                   minSupport=float(sup.min()))
        cache[H]=out
        return out
    Hs=np.linspace(.7,3.5,13)
    original=[screen(float(v)) for v in Hs]
    crossed=[]
    for a,b in zip(original,original[1:]):
        if a["cubic"]*b["cubic"]<0:
            h=brentq(lambda v:screen(v)["cubic"],a["H"],b["H"],xtol=1e-8)
            crossed.append(screen(float(h)))
    feasible=[w for w in crossed if w["CDsample"]<10] or [
             w for w in original if w["CDsample"]<10] or original
    chosen=min(feasible,key=lambda w:abs(w["cubic"]))
    curve=meridian(16385,chosen["H"])
    train=Grid(curve,71 if dense else 47,27 if dense else 21,kmax,deg,.5)
    held=[Grid(curve,102 if dense else 83,37,kmax,deg,.19),
          Grid(curve,127 if dense else 99,49,kmax,deg,.83)]
    second=train.second(); prev=np.zeros(len(train.ids)); old=0.
    ans=dict(input=name,original=original,roots=crossed,chosen=chosen,basis=train.ids,
             scope="fixed positive radial scalar equation; independent Cartesian development pending",
             stages=[])
    for t in (.001,.01,.04,.10,.22,.40,.65,.90):
        x=prev+(t*t-old*old)*second
        fit=least_squares(lambda w:train.rows(t,w),x,jac=lambda w:train.jac(t,w),
                          max_nfev=32,gtol=2e-11,ftol=2e-11,xtol=2e-11)
        prev=fit.x;old=t
        row=dict(t=t,status=int(fit.status),nfev=int(fit.nfev),train=train.audit(t,prev),
                 held=[g.audit(t,prev) for g in held],coeff=prev.tolist())
        ans["stages"].append(row)
        Path("mirror-return.json").write_text(json.dumps(ans,allow_nan=False)+"\n")
        print("MIRROR_STAGE",name,t,row["train"],row["held"],flush=True)

if __name__=="__main__":main()
