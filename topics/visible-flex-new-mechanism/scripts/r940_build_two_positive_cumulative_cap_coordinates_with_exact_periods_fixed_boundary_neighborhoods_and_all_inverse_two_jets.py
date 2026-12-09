"""Positive cumulative radial and angular changes of coordinates with the full two-jet inverse."""
import numpy as np
from scipy.interpolate import BSpline


class Basis:
    def __init__(self,start,end,radial,angular):
        self.a,self.b=start,end
        t=np.r_[[start]*3,np.linspace(start,end,radial+1),[end]*3]
        n=len(t)-4
        self.raw=BSpline(t,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.ant=self.raw.antiderivative()
        self.weight=self.ant(end)-self.ant(start)
        self.radial_nodes=np.array([np.mean(t[i+1:i+4]) for i in range(3,n-3)])
        self.k=angular
        self.h=2*np.pi/angular
        self.angle_nodes=np.arange(angular)*self.h

    def rad(self,x,derivative=0):
        x=np.asarray(x)
        if derivative==-1:
            v=self.ant(np.clip(x,self.a,self.b))-self.ant(self.a)
        else:
            v=self.raw(np.clip(x,self.a,self.b),nu=derivative)
            v[(x<=self.a)|(x>=self.b)]=0
        return v

    @staticmethod
    def cardinal(z,derivative):
        t=np.clip(z,-2.,2.)
        powers=4 if derivative<0 else 3-derivative
        values=sum(c*np.maximum(t-j,0.)**powers for c,j in ((1.,-2),(-4.,-1),(6.,0),(-4.,1),(1.,2)))
        factor={-1:24.,0:6.,1:2.,2:1.}[derivative]
        v=values/factor
        if derivative==-1:return np.where(z>=2,1.,np.where(z<=-2,0.,v))
        return np.where(abs(z)>=2,0.,v)

    def ang(self,u,derivative=0):
        t=np.asarray(u)[:,None]/self.h;cent=np.arange(self.k)[None,:]
        if derivative==-1:
            return self.h*sum(self.cardinal(t-cent+j*self.k,-1)-self.cardinal(-cent+j*self.k,-1) for j in (-1,0,1))
        z=(t-cent+self.k/2)%self.k-self.k/2
        return self.cardinal(z,derivative)/self.h**derivative

    def symmetric(self,a):
        k=self.k;j=np.arange(k)
        return (a+a[:,(-j)%k]+a[:,(k//2-j)%k]+a[:,(k//2+j)%k])/4


class PositiveClocks:
    def __init__(self,basis,rho,nu):
        self.b=basis
        self.rho=basis.symmetric(rho)
        self.nu=basis.symmetric(nu)
        if min(self.rho.min(),self.nu.min())<=0:raise ValueError("nonpositive speed coefficient")
        # These normalizations preserve a full unit interval and one full angular period identically.
        self.rho*=np.sum(basis.weight)/(basis.weight@self.rho)[None,:]
        self.nu/=self.nu.mean(axis=1,keepdims=True)
        self.low=float(min(1.,self.rho.min())*min(1.,self.nu.min()))

    def eval_r(self,s,u,second=False):
        b=self.b
        P=b.rad(s,-1);B=b.rad(s);U=b.ang(u);U1=b.ang(u,1)
        a=self.rho-1.
        def pair(L,A):return np.einsum("ij,ij->i",L@a,A)
        radial=s+pair(P,U);ds=1+pair(B,U);du=pair(P,U1)
        # Remove floating normalization residue on the entire identity collars.
        keep=(s>b.a)&(s<b.b);radial=np.where(keep,radial,s);ds=np.where(keep,ds,1.);du=np.where(keep,du,0.)
        if not second:return radial,ds,du
        return radial,ds,du,pair(b.rad(s,1),U),pair(B,U1),np.where(keep,pair(P,b.ang(u,2)),0.)

    def inverse_r(self,radial,u):
        lo=np.minimum(radial,self.b.a);hi=np.maximum(radial,self.b.b)
        for _ in range(46):
            mid=(lo+hi)/2
            a=self.eval_r(mid,u)[0]
            lo,hi=np.where(a<radial,mid,lo),np.where(a>=radial,mid,hi)
        return np.where((radial>self.b.a)&(radial<self.b.b),(lo+hi)/2,radial)

    def full(self,s,u):
        s=np.asarray(s);u=np.asarray(u)
        w,ws,wu,wss,wsu,wuu=self.eval_r(s,u,True)
        b=self.b;a=self.nu-1
        P=b.ang(u,-1);V=b.ang(u);D=b.rad(w);D1=b.rad(w,1)
        def pair(C,R):return np.einsum("ij,ij->i",C@a,R)
        v=u+pair(D,P);vr=pair(D1,P);vt=1+pair(D,V)
        vrr=pair(b.rad(w,2),P);vrt=pair(D1,V);vtt=pair(D,b.ang(u,1))
        J=np.stack((ws,wu,vr*ws,vr*wu+vt),axis=1).reshape(-1,2,2)
        w2=np.stack((wss,wsu,wsu,wuu),axis=1).reshape(-1,2,2)
        xss=vrr*ws*ws+vr*wss
        xsu=vrr*ws*wu+vrt*ws+vr*wsu
        xuu=vrr*wu*wu+2*vrt*wu+vr*wuu+vtt
        v2=np.stack((xss,xsu,xsu,xuu),axis=1).reshape(-1,2,2)
        return w,v,J,np.stack((w2,v2),axis=1)

    def transformed_six(self,F,s,u):
        sig,angle,J,J2=self.full(s,u)
        I=np.linalg.inv(J)
        Y=np.empty_like(F);Y[:,0]=F[:,0]
        Y[:,1:3]=np.einsum("nia,nic->nac",I,F[:,1:3])
        F2=F[:,[3,4,4,5]].reshape(-1,2,2,3)
        adj=F2-np.einsum("nkc,nkij->nijc",Y[:,1:3],J2)
        Q=np.einsum("nia,njb,nijc->nabc",I,I,adj)
        Y[:,3:]=Q.reshape(-1,4,3)[:,[0,1,3]]
        return Y,sig,angle,J
