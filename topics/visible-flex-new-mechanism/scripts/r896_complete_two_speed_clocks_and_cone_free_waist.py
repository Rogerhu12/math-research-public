"""R896 two finite-time common height clocks on all physical support directions."""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq

RHO=.195
RAMP=1.e-5
MAX_SPEED=50.
WIDTH=.64
INNER=(.148,.568)
OUTER=(.578,.998)

def smooth(x):return x**3*(10+x*(-15+6*x))
def smooth1(x):return 30*x*x*(1-x)**2
def smooth2(x):return 60*x*(1-x)*(1-2*x)
def S_int(x):return x**4*(2.5+x*(-3.+x))

class Extrema:
    def __init__(self,lo,hi):
        self.lo,self.hi=lo,hi;self.C=2/(3*np.sqrt(3))
        self.v1=1/(np.sqrt(2)*hi);self.v2=1/(np.sqrt(2)*lo)
        self.qa=RHO/np.sqrt(3);self.qb=self.qa+RHO*self.C*np.log(hi/lo)
        self.A=RHO*(1-np.sqrt(2/3))/hi
        self.B=self.A+RHO*self.C*(self.v2-self.v1)
    def q(self,v):
        if v<=self.v1:return RHO*self.hi*v/np.hypot(1.,self.hi*v)
        if v<=self.v2:return self.qa+RHO*self.C*np.log(v/self.v1)
        return self.qb+RHO*(self.lo*v/np.hypot(1.,self.lo*v)-1/np.sqrt(3))
    def area(self,v):
        v=np.asarray(v)
        a=RHO*(1-1/np.hypot(1.,self.hi*v))/self.hi
        b=self.A+RHO*self.C*(v-self.v1)
        c=self.B+RHO*(np.sqrt(2/3)-1/np.hypot(1.,self.lo*v))/self.lo
        return np.where(v<=self.v1,a,np.where(v<=self.v2,b,c))
    def jets(self,q):
        # Each inactive branch is clipped to its genuine interval before evaluation.
        q=np.asarray(q)
        k=np.minimum(q,self.qa)/RHO
        z=np.maximum(q-self.qb,0.)/RHO+1/np.sqrt(3)
        if np.any(z>=1):raise ArithmeticError('height clock left its finite inverse domain')
        a=k/(self.hi*np.sqrt(1-k*k));b=self.v1*np.exp(np.clip(q-self.qa,0,self.qb-self.qa)/(RHO*self.C))
        c=z/(self.lo*np.sqrt(1-z*z))
        v=np.where(q<=self.qa,a,np.where(q<=self.qb,b,c))
        d=np.where(q<=self.qa,self.hi,self.lo)
        G=d/np.hypot(1.,d*v)**3;Gp=-3*d**3*v/np.hypot(1.,d*v)**5
        middle=(q>self.qa)&(q<self.qb);safe=np.where(middle,v,1.)
        G=np.where(middle,self.C/safe,G);Gp=np.where(middle,-self.C/safe**2,Gp)
        return v,1/(RHO*G),-Gp/(RHO**2*G**3)

@lru_cache(maxsize=8)
def quadrature(n):
    nodes,w=np.polynomial.legendre.leggauss(n)
    return (1+nodes)/2,w/2

class Growth:
    def __init__(self,endpoints,n=32):
        self.E=Extrema(*endpoints);self.n=n
        def mass(v):
            self.setup(v)
            return self.ia+self.ib+self.ic+.5*RAMP*v
        top=mass(MAX_SPEED)
        if top>1:
            self.v=brentq(lambda v:mass(v)-1,0.,MAX_SPEED,xtol=1.e-14)
            mass(self.v);self.dwell=0.
        else:
            self.v=MAX_SPEED;mass(self.v);self.dwell=(1-top)/self.v
        self.down=self.up+self.dwell;self.span=self.down+RAMP
        self.closure=self.ia+self.ib+self.ic+self.dwell*self.v+.5*RAMP*self.v-1
        if abs(self.closure)>1.e-12:raise ArithmeticError('finite height root did not close')
    def ramp_q(self,x,first):
        return self.e*S_int(x) if first else self.endq-self.e*S_int(1-x)
    def integral(self,z,first):
        x,w=quadrature(self.n)
        z=np.asarray(z)
        gs=self.E.jets(self.ramp_q((z[...,None]/self.e)*x,first))[0]
        return z*(gs@w)
    def setup(self,v):
        self.endq=self.E.q(v)
        if v==0:
            self.e=0.;self.ia=self.ib=self.ic=self.up=0.;return
        self.e=min(RAMP,self.endq);self.up=self.endq+self.e
        self.ia=float(self.integral(self.e,True));self.ic=float(self.integral(self.e,False))
        self.a0=float(self.E.area(self.E.jets(self.e/2)[0]))
        self.ib=float(self.E.area(self.E.jets(self.endq-self.e/2)[0])-self.a0)
    def speed_ramp(self,z,first):
        x=z/self.e
        q=self.ramp_q(x,first);v,vq,vqq=self.E.jets(q)
        dq=smooth(x) if first else smooth(1-x)
        ddq=(smooth1(x) if first else -smooth1(1-x))/self.e
        return v,vq*dq,vqq*dq**2+vq*ddq
    def table(self,z):
        # Return f and its first three physical height derivatives. The world
        # uses f''' for the true derivative of the normal after its offset.
        z=np.asarray(z,float);out=np.zeros(z.shape+(4,))
        first=(z>0)&(z<self.e)
        m=(z>=self.e)&(z<self.endq)
        last=(z>=self.endq)&(z<self.up)
        dwell=(z>=self.up)&(z<self.down)
        decel=(z>=self.down)&(z<self.span)
        if np.any(first):
            b=z[first];out[first]=np.stack((self.integral(b,True),*self.speed_ramp(b,True)),axis=-1)
        if np.any(m):
            q=z[m]-self.e/2;v,d,dd=self.E.jets(q)
            out[m]=np.stack((self.ia+self.E.area(v)-self.a0,v,d,dd),axis=-1)
        if np.any(last):
            b=z[last]-self.endq
            out[last]=np.stack((self.ia+self.ib+self.integral(b,False),*self.speed_ramp(b,False)),axis=-1)
        if np.any(dwell):
            b=z[dwell]-self.up
            out[dwell]=np.stack((self.ia+self.ib+self.ic+b*self.v,b*0+self.v,b*0,b*0),axis=-1)
        if np.any(decel):
            x=(z[decel]-self.down)/RAMP
            out[decel]=np.stack((1-self.v*RAMP*(.5-x+S_int(x)),
                self.v*(1-smooth(x)),-self.v*smooth1(x)/RAMP,-self.v*smooth2(x)/RAMP**2),axis=-1)
        out[z>=self.span,0]=1.
        return out
    def cuts(self):
        out=[0.,self.e,self.endq,self.up,self.down,self.span]
        for c in (self.E.qa,self.E.qb):
            if self.e/2<c<self.endq-self.e/2:out.append(c+self.e/2)
            elif 0<c<=self.e/2:
                out.append(self.e*brentq(lambda x:self.ramp_q(x,True)-c,0,1))
            elif self.endq-self.e/2<=c<self.endq:
                out.append(self.endq+self.e*brentq(lambda x:self.ramp_q(x,False)-c,0,1))
        return out
    def receipt(self):
        # A monotone Darboux integral brackets each entire very short ramp,
        # in addition to its independent Gauss estimate. This is a floating
        # observation of the exact schedule in the paper.
        n=512;x=np.linspace(0.,1.,n+1)
        pairs=[]
        for first,saved in ((True,self.ia),(False,self.ic)):
            y=self.E.jets(self.ramp_q(x,first))[0]
            pairs.append([self.e*y[:-1].sum()/n,saved,self.e*y[1:].sum()/n])
        return dict(v=self.v,span=self.span,dwell=self.dwell,inverse_turns=[self.E.qa,self.E.qb],
                    original_clock_darboux=pairs,closure_float=self.closure,
                    conversion_and_roundoff_certified=False)

class TwoClocks:
    def __init__(self,n=32):
        self.inner=Growth(INNER,n);self.outer=Growth(OUTER,n)
        self.left=self.inner.span;self.right=WIDTH-self.outer.span
        if not 0<self.left<self.right<WIDTH:raise ValueError('no positive bridge waist')
    def cuts(self):
        return np.unique(np.clip(np.r_[[self.left-s for s in self.inner.cuts()],
                                [self.right+s for s in self.outer.cuts()]],0,WIDTH))
    def row(self,t):
        t=np.asarray(t);s=self.inner.table(self.left-t);s[...,1::2]*=-1
        outer=self.outer.table(t-self.right)
        s=np.where((t==0)[...,None],np.array([1.,0.,0.,0.]),s)
        outer=np.where((t==WIDTH)[...,None],np.array([1.,0.,0.,0.]),outer)
        return s,outer
