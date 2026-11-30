"""Six jets and an independent geometric fixture for the redistributed-radius spatial capsule."""
import hashlib,importlib.util,inspect,json,textwrap,types
from pathlib import Path
import numpy as np

def load(name):
    p=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

D=load('3f95_r262_spatial_pulse_descent')
V=load('3f95_r262_spatial_capsule_jets')
class PulseCapsule(V.SpatialCapsule):
    def __init__(self,n=40):
        self.body=V.C.S.Capsule();self.lo=np.pi/2;self.end=self.lo+2*np.pi
        a,b,c,e=map(float,(D.A,D.B,D.C,D.E))
        self.g,self.w=np.polynomial.legendre.leggauss(n)
        k=(15/16)*((1-self.g**2)**2*np.cos(e*self.g))@self.w
        ratio=(np.cos(a)-np.cos(b))/np.cos(c)
        self.pos=1/(k*(np.sin(b)-np.sin(a))-ratio*(1-k*np.sin(c)));self.neg=self.pos*ratio
        ys=[v+d for v in (a,b,c) for d in (-e,e)]
        ks=set(self.body.planar.knots)
        for origin in (self.lo,self.lo+np.pi,self.end):
            for z in ys:
                for x in (origin-z,origin+z):
                    if self.lo<x<self.end:ks.add(x)
        self.knots=np.array(sorted(ks))
        def moment(x):
            lam=float(V.C.EPS)*np.sin(2*x)
            return np.stack((self.radius(x)*np.cos(x)*(-2*np.sin(lam/2)**2),self.cut(x)*np.cos(x)*np.cos(lam)),axis=-1)
        m=sum(self.integral(moment,l,r) for l,r in zip(self.knots,self.knots[1:]))
        self.xi=m[0]/m[1]
        self.prefix=[np.zeros(9)]
        for l,r in zip(self.knots,self.knots[1:]):self.prefix.append(self.prefix[-1]+self.integral(self.integrand,l,r))
        self.kbar=self.prefix[-1][0]/(2*np.pi);self.anchor=np.array([0.,1.,0.])

    def radius(self,x):
        y=np.arcsin(np.minimum(1.,np.abs(np.cos(x))))
        def phi(z):
            v=np.clip(z/float(D.E),-1.,1.)
            return np.where(v<=-1,0.,np.where(v>=1,1.,.5+(15/16)*(v-2*v**3/3+v**5/5)))
        return np.sign(np.cos(x))*(self.pos*(phi(y-float(D.A))-phi(y-float(D.B)))-self.neg*phi(y-float(D.C)))

    def integrand(self,x):
        T,N,B,K,h,hp=self.frame(x)
        P=self.radius(x)-self.xi*self.cut(x)
        return np.column_stack((K,h*K,P,T,P[:,None]*T))

# Retain exactly the same physical jet evaluation; change its sole radius provider.
text=textwrap.dedent(inspect.getsource(V.SpatialCapsule.evaluate))
token='C.S.spine.curve_functions(x)[2]'
if text.count(token)!=1:raise ValueError('Unexpected previous six-jet kernel')
env=dict(vars(V));exec(compile(text.replace(token,'self.radius(x)'),str(Path(__file__)), 'exec'),env)
PulseCapsule.evaluate=env['evaluate']
fixture=types.FunctionType(V.fixture.__code__,{**vars(V),'SpatialCapsule':PulseCapsule})
if __name__=='__main__':
    old=V.SpatialCapsule();child=PulseCapsule();diff=di=0.
    for s in (.10,.87,1.21,1.89,2.77):
        for u in (.53,2.19,4.11):
            p=old.evaluate(0.,s,u);q=child.evaluate(0.,s,u)
            for key in ('P','V','U','A','B','D'):diff=max(diff,float(np.max(np.abs(p[key]-q[key]))))
            p=old.evaluate(1.,s,u);q=child.evaluate(1.,s,u);di=max(di,float(np.linalg.norm(p['P']-q['P'])))
    assert diff<2e-13 and di>.001
    print(json.dumps(dict(**fixture(),old_vs_new_initial_six_jet=diff,actual_final_position_difference=di,
        positive=child.pos,negative=child.neg),sort_keys=True))
