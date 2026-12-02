"""Frozen original equatorial normal-angle chart, returning smoothly to physical azimuth."""
import numpy as np
from mixed_codazzi_shoulder import AngularRows


class SupportChart:
    def __init__(self,definition,width):
        if width<=0:
            raise ValueError("The coordinate transition must have positive width")
        self.width=width
        self.m=np.asarray(definition["core_frequencies"])
        self.c=np.array([float.fromhex(v) for v in definition["core_coefficients_hex"]])
        self.w=(1-self.m*self.m)*self.c
        if np.abs(self.w).sum()>=1:
            raise ValueError("The Fourier L1 bound does not certify a monotone reference chart")

    def transition(self,l):
        t=np.clip(np.asarray(l)/self.width,0.,1.)
        return 1-t**3*(10-15*t+6*t*t),-30*t*t*(1-t)**2/self.width

    def phase(self,xi):
        phase=xi[:,None]*self.m
        return np.sin(phase)@(self.w/self.m),np.cos(phase)@self.w

    def geometry(self,l,xi):
        q,qp=self.phase(xi)
        v,dv=self.transition(l)
        return 1+qp[:,None]*v,q[:,None]*dv

    def inverse(self,l,u):
        v,_=self.transition(l)
        if v==0:return u.copy()
        x=u.copy()
        for _ in range(10):
            q,qp=self.phase(x)
            residual=x+v*q-u
            x-=residual/(1+v*qp)
            if np.max(abs(residual))<3e-15:break
        if np.max(abs(x+v*self.phase(x)[0]-u))>2e-13:
            raise ValueError("The physical inverse of the reference chart failed")
        return x

    def bind_ports(self,ports):
        xi=ports.x
        u=xi+self.phase(xi)[0]
        frequencies=ports.rf
        projection=np.column_stack([np.ones(len(xi)),2*np.cos(xi[:,None]*frequencies)]).T/len(xi)
        selected=ports.left_modes
        def equator(delta,derivative=False):
            c=self.c.copy()
            c[selected]+=delta
            w=(1-self.m**2)*c
            normal=xi.copy()
            for _ in range(12):
                phase=normal[:,None]*self.m
                residual=normal+np.sin(phase)@(w/self.m)-u
                rho=1+np.cos(phase)@w
                if np.min(rho)<=0:
                    raise ValueError("Trial equator lost convexity at a true material angle")
                normal-=residual/rho
                if np.max(abs(residual))<3e-15:break
            phase=normal[:,None]*self.m
            C,S=np.cos(phase),np.sin(phase)
            rho=1+C@w
            if np.min(rho)<=0 or np.max(abs(normal+S@(w/self.m)-u))>2e-13:
                raise ValueError("The varied support does not invert at the reference material angles")
            if derivative:
                m=self.m[selected]
                dnormal=-(S[:,selected]*((1-m*m)/m))/rho[:,None]
                rho_phi=-S@(self.m*w)
                drho=C[:,selected]*(1-m*m)+rho_phi[:,None]*dnormal
                return projection@(drho/rho[:,None]**2)
            sampled=-1/rho
            gap=2*np.sum(c[self.m%4==2])
            return projection@sampled,(xi,np.ones(len(xi)),np.zeros(len(xi)),sampled),float(gap)
        ports.equator=equator


class SupportAngularRows(AngularRows):
    def __init__(self,K,count,profile,chart):
        super().__init__(K,count,profile)
        self.chart=chart
        self.angles=(np.arange(count)+.271)*2*np.pi/count
        self.q,self.qp=chart.phase(self.angles)
        self.Sx=self.C[:,1:]*self.f
        self.Cx=np.column_stack([np.zeros(count),-self.S*self.f])
        self.proj_m=2*self.S.T/count

    def rhs(self,x,y,jacobian=False):
        K=self.K;r,p,pp=self.profile.evaluate(x);lam=p/r
        eta,ep=self.chart.transition(x)
        inv=1/(1+self.qp[:,None]*eta)
        vel=self.q[:,None]*ep
        m=self.S@y[:K];n=self.C@y[K:]
        mt=self.Sx@y[:K];nt=self.Cx@y[K:]
        if np.any(abs(n)<1e-10):
            raise FloatingPointError("A chart trial reached the Gauss denominator")
        L=(m*m-r*pp)/n
        Lt=(2*m*mt-L*nt)/n
        if not jacobian:
            fm=(Lt+vel*mt)*inv-lam*m
            fn=(mt+vel*nt)*inv+r*p*L+lam*n
            return np.vstack([self.proj_m@fm,self.project@fn])
        def pair(proj,weight,base,derivative,dbase):
            return (np.einsum("ia,an,aj->ijn",proj,weight,base,optimize=True)
                  + np.einsum("ia,an,aj->ijn",proj,derivative,dbase,optimize=True))
        mm=pair(self.proj_m,(2*mt/n-2*m*nt/n**2)*inv-lam,self.S,(2*m/n+vel)*inv,self.Sx)
        mn=pair(self.proj_m,(L*nt/n-Lt)*inv/n,self.C,-L*inv/n,self.Cx)
        nm=pair(self.project,r*p*2*m/n,self.S,inv,self.Sx)
        nn=pair(self.project,lam-r*p*L/n,self.C,vel*inv,self.Cx)
        return np.concatenate([np.concatenate([mm,mn],axis=1),np.concatenate([nm,nn],axis=1)],axis=0)
