"""Exercise the whole signed batch on an explicit moving, non-diagonal metric."""
import importlib.util
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
import numpy as np

source = Path(__file__).with_name('3f95_r262_fixed_waist_signed_gram.py')
spec = importlib.util.spec_from_file_location('signed_gram_at_test', source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
G, I = module.G, module.I

def enclose(x):
    return I(np.nextafter(x-4e-15,-np.inf), np.nextafter(x+4e-15,np.inf))

class Test(module.SignedGram):
    def __init__(self, diagonal=False):
        self.diagonal=diagonal
        self.n,self.nt=144,24
        self.degree=1
        self.half_order=3
        self.order=self.reference_order=0 if diagonal else 2
        self.rows=G.time_rows(3)
        self.nodes=np.arange(-2,self.nt+3)
        self.shifts=(np.arange(self.n)[None,:]+self.nodes[:,None])%self.n
        self.norm=1-Q(1,2)*(Q(355,113)*self.order/self.n)**2
        self.time_remainder=Q(225,64)*Q(5,4)*(Q(355,339)*self.reference_order/self.nt)**6/factorial(6)
        self.endpoint_error=Q(5,4)*self.order/2**48
        self.threshold=Q('.0045') if diagonal else Q('.025')
        self.self_rank=True
    def reference(self,x,phi,der):
        if self.diagonal:
            return [np.ones_like(x+phi)*p for p in ((0,0,0) if der else (.2,0,-.2))]
        if der:
            return [.04+0*(x+phi),0*(x+phi),.02+0*(x+phi)]
        return [.11+.04*x+.015*np.cos(2*phi),.01*np.sin(phi)+0*x,-.04+.02*x-.03*np.cos(phi)]
    def current(self,x,phi,t,der):
        if self.diagonal:
            delta=(0,0,0) if der else (.0048,0,0)
            return [v+t*d for v,d in zip(self.reference(x,phi,der),delta)]
        delta=(.001+0*phi,0*phi,0*phi) if der else (.003+.001*x+.0004*np.cos(phi),.001*np.cos(phi),-.002*np.sin(phi))
        return [v+t*d for v,d in zip(self.reference(x,phi,der),delta)]
    def intervals(self,j,s,der):
        x=np.array([float((a+b)/2) for a,b in s])[:,None]; phi=2*np.pi*np.arange(self.n)[None,:]/self.n
        self.initial_residual=list(map(enclose,self.reference(x,phi,der)))
        times=(self.nodes/self.nt)[:,None,None]
        values=self.current(x,phi,times,der)
        frozen=self.reference(x,phi+times*np.pi/3,der)
        unit=I(np.ones((len(s),1)))
        return [enclose(a-b) for a,b in zip(values,frozen)],unit,unit

def dense(t,radii):
    result=0.
    a=2*np.pi*np.arange(911)[None,:]/911
    for x in radii:
        tau=np.arange(161)[:,None]/160
        e,f,g=t.reference(x,a+tau*np.pi/3,False)
        v,m,u=t.current(x,a,tau,False)
        v,m,u=v-e,m-f,u-g
        e,g=e+1,g+1
        det=e*g-f*f
        half=(v*g+u*e-2*m*f)/(2*det)
        rad=np.sqrt(np.maximum(0,half**2-(v*u-m*m)/det))
        result=max(result,float(np.max(abs(half)+rad)))
    return result

cases=[]
for diagonal in (True,False):
    t=Test(diagonal)
    parts=[(Q(i,16),Q(i+1,16)) for i in range(4,8)]
    data,lower=t.batch(5,parts)
    t.angular_fourth=True
    t.direct_rayleigh=True
    cubic,cubic_lower=t.batch(5,parts)
    original,_=G.Gram.batch(t,5,parts)
    actual=dense(t,np.linspace(.25,.5,17))
    assert float(max(data))>=actual-1.e-14 and lower<=actual+1.e-14
    assert np.all(cubic<=data) and float(max(cubic))>=actual-1.e-14
    assert lower<=cubic_lower<=actual+1.e-14
    if diagonal:
        assert actual==.004 or abs(actual-.004)<1e-15
        assert abs(max(data)-.004)<1.e-11 and max(original)>.00599
    cases.append([diagonal,actual,lower,float(max(data)),float(max(original)),float(max(cubic)),cubic_lower])
print(json.dumps(cases, allow_nan=False))
