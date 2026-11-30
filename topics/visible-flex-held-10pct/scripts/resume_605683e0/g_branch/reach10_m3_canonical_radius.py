"""The frozen physical radius of R145, with exact ramps and an enclosed analytic bridge."""
from fractions import Fraction as Q
import math
from pathlib import Path
import json
import numpy as np
from mpmath import iv

iv.dps=65


def number(q):
    q=Q(q)
    return iv.mpf(q.numerator)/q.denominator


def endpoints(v):
    return float(np.nextafter(float(v.a),-np.inf)),float(np.nextafter(float(v.b),np.inf))


def clip(v,a,b):
    l,h=endpoints(v)
    return iv.mpf([max(a,min(b,l)),max(a,min(b,h))])


def integral_sin(phi):
    """Primitive of the exact sine of a cubic/quadratic on [0,1]."""
    p=[iv.mpf(1)];c=[iv.mpf(0)]*(28*(len(phi)-1)+1)
    for n in range(28):
        if n%2:
            sign=(-1)**((n-1)//2)
            for j,v in enumerate(p):c[j]+=sign*v/math.factorial(n)
        new=[iv.mpf(0)]*(len(p)+len(phi)-1)
        for j,a in enumerate(p):
            for k,b in enumerate(phi):new[j+k]+=a*b
        p=new
    c=[v/(i+1) for i,v in enumerate(c)]
    # |phi|<2 everywhere. The degree-27 Taylor remainder is at most 2^28/28!.
    err=number(Q(2**28,math.factorial(28)))
    def evaluate(u):
        z=iv.mpf(0)
        for a in reversed(c):z=z*u+a
        return u*(z+iv.mpf([-1,1])*err)
    return evaluate


class CanonicalRadius:
    def __init__(self,T0):
        cfg=json.loads((Path(__file__).parent/'reach10-m3-profile.json').read_text())
        spec=cfg['multistage_flat']
        self.eta=Q(spec['eta']);D=Q.from_float(.06906940543198851)
        ratio=D/Q(spec['reference_delta']);self.segs=[];s=Q(0);a=Q(1);acc=Q(0)
        for v0,v1,lr in spec['up']+spec['down']:
            v0,v1,L=Q(v0),Q(v1),ratio*Q(lr)
            self.segs.append((s,s+L,a,v0,v1));acc=max(acc,abs(v1-v0)/(L*(1-self.eta)))
            a+=L*(v0+v1)/2;s+=L
        if a!=1 or acc>=4:raise ValueError('Unbound frozen multistage shoulder')
        self.start=s
        w=number(Q.from_float(.04));r=number(Q.from_float(.3));wr=-7*w/r
        c=number(Q.from_float(3.35));f=number(Q.from_float(.2))
        t=iv.atan2(1,w);p=t+f*(iv.pi/2-t);ep=p-t;ps=wr/(1+w*w)**number(Q(3,2))
        if float(p.b)>=2 or float(abs(ps).b)>=4 or float(c.b)>=4:raise ValueError('Bridge derivative budget')
        self.J1=integral_sin([0,0,3*p,-2*p]);self.J3=integral_sin([p,0,-ep])
        self.L1=number(Q(3,2))*p/c;self.L3=-2*ep/ps;self.sin=iv.sin(p)
        self.L2=(1-r-self.L1*self.J1(1)-self.L3*self.J3(1))/self.sin
        if float(self.L2.a)<=0:raise ValueError('Nonpositive physical plateau')
        self.end=number(s)+self.L1+self.L2+self.L3
        self.shift=max(map(abs,endpoints(self.end-number(Q.from_float(float(T0))))))
        if self.shift>1e-11:raise ValueError('Wrong frozen arclength')
        self.sigma_error=float(np.nextafter(2*self.shift/T0+1e-15,np.inf))
        self.cache={}

    def raw(self,x):
        x=Q.from_float(float(x));eta=self.eta
        if x<=self.start:
            for l,h,a,v0,v1 in self.segs:
                if x<=h:
                    u=(x-l)/(h-l);z=min(u,1-u)
                    if z<eta:F=(z**4/(4*eta**2)-z**5/(10*eta**3))/(1-eta)
                    else:F=(z*z/2-eta*z/2+Q(3,20)*eta*eta)/(1-eta)
                    if u>Q(1,2):F+=u-Q(1,2)
                    return number(a+(h-l)*(v0*u+(v1-v0)*F))
        y=number(x-self.start)
        u=clip(y/self.L1,0,1);v=clip((y-self.L1-self.L2)/self.L3,0,1)
        # Physical plateau distance in [0,L2]. Evaluate via normalized clipping.
        plateau=self.L2*clip((y-self.L1)/self.L2,0,1)
        return 1-self.L1*self.J1(u)-plateau*self.sin-self.L3*self.J3(v)

    def radius(self,x):
        if x not in self.cache:
            l,h=endpoints(self.raw(x))
            # Compare the exact end with the fixed numerical reference meridian
            # through tau(s)=s+(T-T0) smoothstep(s/T0), |a'|<=1, tau'(0,T0)=1.
            self.cache[x]=(float(np.nextafter(l-self.shift-1e-15,-np.inf)),
                           float(np.nextafter(h+self.shift+1e-15,np.inf)))
        return self.cache[x]
