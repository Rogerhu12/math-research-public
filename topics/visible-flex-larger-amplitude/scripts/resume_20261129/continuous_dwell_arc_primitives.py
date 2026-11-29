"""Bernstein primitives and actual implicit physical arclength on a rational spherical arc."""
from math import comb
import numpy as np
from continuous_dwell_material_jets import Jet,atan,exp,tanh,scale,add

STOP=(0.,0.,1.,1.)
KNOTS=(0.,.19,.38,.62,.81,1.)
R=.17

def multiply(p,q):
    m,n=len(p)-1,len(q)-1
    return [sum(comb(m,j)*comb(n,i-j)/comb(m+n,i)*p[j]*q[i-j]
                for j in range(max(0,i-n),min(m,i)+1)) for i in range(m+n+1)]

def integral(p):
    out=[0*p[0]]
    for c in p:out.append(out[-1]+c/len(p))
    return out

def bernstein(co,t,index):
    n=len(co)-1;v=1-t
    return sum(co[i][index]*(comb(n,i)*t**i*v**(n-i)) for i in range(n+1))

class Polynomial:
    def __init__(self,p):
        self.cf=tuple(np.stack([getattr(c,k) for c in p]) for k in ("v","d","dd"))
        self.first=tuple((len(p)-1)*np.diff(c,axis=0) for c in self.cf[:2])
        self.second=(len(p)-2)*np.diff(self.first[0],axis=0)
    def value(self,s,index):return bernstein(self.cf[0],s,index)
    def __call__(self,s,index):
        t=s.v;x=bernstein(self.cf[0],t,index)
        d=bernstein(self.first[0],t,index);dd=bernstein(self.second,t,index)
        q=bernstein(self.cf[1],t,index);qq=bernstein(self.cf[2],t,index);dq=bernstein(self.first[1],t,index)
        return Jet(x,q+d*s.d,qq+2*dq*s.d+dd*s.d*s.d+d*s.dd)

class Arc:
    def __init__(self,i,data,word):
        self.A,self.E,_,self.d,self.k=data
        lo,hi=KNOTS[i:i+2];n=len(word)
        rates=np.polynomial.chebyshev.chebvander(2*np.linspace(lo,hi,n+1)-1,n)[:,1:]
        p=[(hi-lo)*exp(24*tanh(sum(x*v for x,v in zip(word,row))/24)) for row in rates]
        hp=multiply(p,STOP);twice=multiply(hp,STOP)
        f=[integral(v) for v in (p,hp,twice)]
        self.J=tuple(Polynomial(z) for z in f);self.P=Polynomial(p)
        j0,j1,j2=[z[-1] for z in f]
        self.free_length=j0+self.k**2*j2
        self.free_position=add(scale(j0-self.k**2*j2,self.A),scale(2*self.k*j1,self.E))
    def full(self,scale_free):
        h=self.k;co=(1-h*h)/(1+h*h);si=2*h/(1+h*h)
        m=R*self.d+scale_free*self.free_length
        z=add(scale(R*si,self.A),scale(R*(1-co),self.E))
        return m,add(z,scale(scale_free,self.free_position))
    def length_value(self,t,index,sc):
        k=self.k.v[index];z=k*t*t*(3-2*t)
        return 2*R*np.arctan(z)+sc.v[index]*(self.J[0].value(t,index)+k*k*self.J[2].value(t,index))
    def speed_value(self,t,index,sc):
        k=self.k.v[index];z=k*t*t*(3-2*t);dz=6*k*t*(1-t)
        return 2*R*dz/(1+z*z)+sc.v[index]*(1+z*z)*self.P.value(t,index)
    def sample(self,t,index,sc):
        k=self.k.at(index);z=k*t*t*(3-2*t);dz=6*k*t*(1-t)
        sc=sc.at(index);den=1+z*z;co=(1-z*z)/den;si=2*z/den;rate=2*dz/den
        A=[v.at(index) for v in self.A];E=[v.at(index) for v in self.E]
        T=add(scale(co,A),scale(si,E));Ts=scale(rate,add(scale(-si,A),scale(co,E)))
        j0,j1,j2=[f(t,index) for f in self.J]
        m=2*R*atan(z)+sc*(j0+k*k*j2)
        xyz=add(scale(R*si+sc*(j0-k*k*j2),A),scale(R*(1-co)+2*sc*k*j1,E))
        return m,xyz,T,Ts,R*rate+sc*den*self.P(t,index)
    def inverted(self,material,index,sc):
        target=material.v;lo=np.zeros(target.shape);hi=np.ones(target.shape)
        t=np.clip(target.real/self.length_value(hi,index,sc).real,0.,1.)
        converged=np.zeros(t.shape,dtype=bool)
        for _ in range(60):
            val=self.length_value(t,index,sc).real-target.real
            rate=self.speed_value(t,index,sc).real
            if np.any(rate<=0):raise ArithmeticError("nonpositive rate in bracketed physical arclength inverse")
            step=val/rate
            converged|=(abs(step)<=3*np.finfo(float).eps)|(hi-lo<=3*np.finfo(float).eps)
            if np.all(converged):break
            lo=np.where((val<0)&~converged,t,lo);hi=np.where((val>=0)&~converged,t,hi)
            nxt=t-step
            # Midpoint on every fourth unresolved iteration retains a bracket
            # for flat endpoint clocks; Newton normally reaches double precision earlier.
            inner=(nxt>lo)&(nxt<hi)&((_+1)%4!=0)
            t=np.where(converged,t,np.where(inner,nxt,(lo+hi)/2))
        if not np.all(converged):
            # Finish the original full binary precision when the safeguarded
            # iterations meet a particularly ill-conditioned material weight.
            for _ in range(53):
                mid=(lo+hi)/2;left=self.length_value(mid,index,sc).real<target.real
                lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
            t=np.where(converged,t,(lo+hi)/2)
        if np.iscomplexobj(target) or np.iscomplexobj(self.k.v) or np.iscomplexobj(sc.v):
            t=t.astype(complex)
            for _ in range(2):t=t+(target-self.length_value(t,index,sc))/self.speed_value(t,index,sc)
        length,_,_,_,speed=self.sample(Jet(t),index,sc)
        if np.any(speed.v.real<=0):raise ArithmeticError("nonpositive continuous material speed")
        tq=(material.d-length.d)/speed.v
        k=self.k.v[index];z=k*t*t*(3-2*t);zp=6*k*t*(1-t);zpp=6*k*(1-2*t)
        second=2*R*(zpp*(1+z*z)-2*z*zp*zp)/(1+z*z)**2
        second=second+sc.v[index]*(2*z*zp*self.P.value(t,index)+(1+z*z)*bernstein(self.P.first[0],t,index))
        tqq=(material.dd-length.dd-2*speed.d*tq-second*tq*tq)/speed.v
        _,pos,T,Ts,speed=self.sample(Jet(t,tq,tqq),index,sc)
        return pos,T,[x.v/speed.v for x in Ts],float(np.max(abs(length.v-target),initial=0.))
