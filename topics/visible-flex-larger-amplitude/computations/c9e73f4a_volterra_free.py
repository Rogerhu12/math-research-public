"""Physical radius and true developable-cap controls with per-mode exact discrete endpoint reprojection."""
import numpy as np
from scipy.interpolate import BSpline
from c9e73f4a_true_volterra import integ,box,odd,parity

class Rolled:
    def __init__(self,original,coef):
        self.base=original;self.eta=original.eta;self.rho=original.rho;self.coef=np.asarray(coef)
        k=np.r_[[self.eta]*3,np.linspace(self.eta,self.rho,len(coef)+4),[self.rho]*3]
        self.B=BSpline(k,np.eye(len(k)-4)[:,3:-3],3);self.I=self.B.antiderivative();self.I0=self.I(self.eta)
        self.nodes,self.w=np.polynomial.legendre.leggauss(7)
        self.stations=np.unique(np.r_[np.linspace(0,2.8,401),k,self.eta+original.ramp])
        self.xy=np.vstack(([0,0],np.cumsum(self.segment(self.stations[:-1],self.stations[1:]),axis=0)))
    def turn(self,z):
        a=np.abs(z);v=np.clip(a,self.eta,self.rho);b=self.base
        t=np.clip((a-b.eta)/b.ramp,0,1.);o=np.maximum(0.,a-b.eta-b.ramp)
        ang=-b.c*(b.ramp*(2.5*t**4-3*t**5+t**6)+o)
        kap=-b.c*box(t)
        return np.sign(z)*(ang-(self.I(v)-self.I0)@self.coef),kap-(self.B(v)@self.coef)*((a>=self.eta)&(a<=self.rho))
    def segment(self,l,r):
        h=(r-l)/2;q=l[...,None]+h[...,None]*(1+self.nodes);a,_=self.turn(q)
        return np.stack([h*(np.sin(a)@self.w),h*(np.cos(a)@self.w)],axis=-1)
    def values(self,z):
        z=np.asarray(z);a=abs(z);i=np.minimum(np.searchsorted(self.stations,a,side='right')-1,len(self.stations)-2)
        v=self.xy[i]+self.segment(self.stations[i],a);ang,k=self.turn(z)
        return np.stack([v[...,0],0*z,np.sign(z)*v[...,1]-z]),np.stack([np.sin(ang),0*z,np.cos(ang)-1]),np.stack([k*np.cos(ang),0*z,-k*np.sin(ang)]),ang,k
    def polar(self,p,r,q):
        z=r[...,None]*np.cos(q);a,_,_,th,k=self.values(z)
        return a+np.stack([0*z+p,-r[...,None]*np.sin(q),z]),np.stack([np.cos(th),0*z,-np.sin(th)]),k

class Free:
    def __init__(self,m,nr=9,nc=5):
        self.m=m;self.C=m.C.copy();self.W=[v.copy() for v in m.W];self.Ce=m.endc.copy();self.p0=m.C[2,0].copy()
        s=m.s;self.lo=lo=.014;self.hi=hi=s[-1]-.014
        k=np.r_[[lo]*3,np.linspace(lo,hi,nr+4),[hi]*3]
        self.R=BSpline(k,np.eye(len(k)-4)[:,3:-3],3);self.nr=nr;self.nc=nc;self.n=nr+nc
        k=np.r_[[0.]*3,np.linspace(0,s[-1],13),[s[-1]]*3]
        self.K=BSpline(k,np.eye(len(k)-4)[:,1:-1],3)(s);self.I=integ(self.K,s)
        self.q=np.linspace(0,np.pi/2,len(self.Ce[0]));self.mask=box(s/s[-1])
    def bind(self,x):
        m=self.m;s=m.s;rc=x[:self.nr]*.009;qc=x[self.nr:]*.5
        def extra(v,i):return (self.R(np.clip(v,self.lo,self.hi),i)@rc)*((v>=self.lo)&(v<=self.hi))
        m.body.radial_extra=extra;m.body.cap=Rolled(m.body.g.endcap,qc)
        r=m.r=m.body.radial(s);m.rpp=m.body.radial(s,2)
        if r.min()<.035:raise ValueError('radius lost positivity')
        d=m.body.radial(s,1)/r;co=np.cos(self.q);si=np.sin(self.q);rho=m.body.rho;k=-m.body.cap.turn(rho*co)[1]
        m.endc=np.array([parity(rho*k*co*co),odd(rho*rho*k*co*si),parity(rho*k*si*si)])
        M=self.K;IM=self.I;P0=integ(d[:,None]*M,s);V=integ(IM/r[:,None]**2,s)
        for n,k in enumerate(m.ks):
            W=self.W[n] if n<len(self.W) else None;h=self.C[0,:,n]+self.mask*(m.endc[0,n]-self.Ce[0,n])
            H=h[:,None] if W is None else np.column_stack([h,W[0]])
            I=integ(H,s);B=-k*I;P=integ(d[:,None]*H,s)-k*k*integ(I/r[:,None]**2,s);P[:,0]+=self.p0[n]
            my=P0-k*k*V;b=-k*IM;j=int(k==0);L=np.vstack([b[-1],my[-1]])[j:];need=np.stack([-B[-1],-P[-1]])[j:];need[:,0]+=m.endc[1+j:,n]
            scale=np.linalg.norm(L,axis=1);dd=np.linalg.lstsq(L/scale[:,None],need/scale[:,None],rcond=1e-11)[0]
            O=np.stack([H+M@dd,B+b@dd,P+my@dd]);m.C[:,:,n]=O[:,:,0]
            if W is not None:m.W[n]=O[:,:,1:]
