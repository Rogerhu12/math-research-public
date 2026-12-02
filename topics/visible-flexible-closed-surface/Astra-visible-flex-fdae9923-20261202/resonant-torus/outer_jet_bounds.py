"""Outward integral and angular derivative bounds for the outer fixed-g third jet."""
import numpy as np
from fractions import Fraction as F
from mpmath import iv
from finite_window_tube_interval import I,dyad,pack,lo,hi,meridian
from finite_twojet import splines

class D:
    def __init__(self,a,b=None,c=None):self.d=(a,b if b is not None else I(0.),c if c is not None else I(0.))
    def __add__(self,x):
        if not isinstance(x,D):x=D(x)
        return D(*[a+b for a,b in zip(self.d,x.d)])
    __radd__=__add__
    def __neg__(self):return D(*[-v for v in self.d])
    def __sub__(self,x):return self+-x
    def __mul__(self,x):
        if not isinstance(x,D):x=D(x)
        a,b,c=self.d;e,f,g=x.d
        return D(a*e,b*e+a*f,c*e+2*b*f+a*g)
    __rmul__=__mul__
    def inv(self):
        a,b,c=self.d;e=I(1.)/a
        return D(e,-b*e.sq(),2*b.sq()*e.sq()*e-c*e.sq())
    def __truediv__(self,x):return self*(x if isinstance(x,D) else D(x)).inv()
    def sqrt(self):
        a,b,c=self.d;r=a.sqrt()
        return D(r,b/(2*r),c/(2*r)-b.sq()/(4*r*r*r))

def endpoint3(c,t):
    t=[F(float(x)) for x in t]
    a=[F(float(x)) for x in c]
    for k in [5,4,3]:
        a=[k*(v-u)/(t[j+k+1]-t[j+1]) for j,(u,v) in enumerate(zip(a,a[1:]))]
        t=t[1:-1]
    return a[-1]

def integrate(a):
    # Dot lengths <=16,384. Add a signed-independent gamma bound to every
    # prefix. Endpoints are rounded away one more binary64 step.
    assert len(a.a)<=16384
    abs_total=max(np.max(abs(a.a)),np.max(abs(a.b)))*len(a.a)
    pad=hi(abs_total*1e-11+1e-290)
    return I(lo(np.r_[0.,np.cumsum(a.a)]-pad),hi(np.r_[0.,np.cumsum(a.b)]+pad))

def bounds(raw,ng=2048,fields=False):
    iv.dps=32;sp=splines(256);q=F(9,20000)
    r=meridian(2048)[0][-1,0]
    dsc=raw['desc'];table=np.pad(raw['coeff'],((3,3),(0,0)))
    zeros=lambda n:[I(np.zeros(ng)) for _ in range(n)]
    angles=[iv.mpf([i,i+1])*2*iv.pi/(3*ng) for i in range(ng)]
    ms=list(map(int,np.unique(dsc[:,0])))
    trig={}
    for m in ms:
        for j in range(5):
            arg=[m*x+j*iv.pi/2 for x in angles]
            for pol,fun in enumerate((iv.cos,iv.sin)):
                trig[m,j,pol]=pack([fun(z) for z in arg])*m**j
    base=[];ref=[];update=[]
    for jj in [1,2]:
        for c,pol in [(0,0),(1,1),(2,0)]:
            idx=(jj-1)*3+c
            base.append((3*jj,c,pol,q**jj*F(float(sp.c[-1,idx]))))
            ref.append((3*jj,c,pol,q**jj*endpoint3(sp.c[:,idx],sp.t)))
    for col,(m,c,pol) in enumerate(dsc):
        update.append((int(m),int(c),int(pol),endpoint3(table[:,col],raw['knots'])))
    def plain(data,order,rad):
        v=zeros(3)
        if order==0:v[0]=v[0]+rad
        for m,c,p,a in data:v[c]=v[c]+dyad(a)*trig[m,order,p]
        return v
    def rot(v):return [-v[1],v[0],I(0.)]
    def plus(a,b):return [u+v for u,v in zip(a,b)]
    def derivs(data,rad):
        P=[plain(data,k,rad) for k in range(5)]
        W=[plus(P[k+1],rot(P[k])) for k in range(4)]
        W2=[plus(W[k+1],rot(W[k])) for k in range(3)]
        def wrap(v):return [D(*p) for p in zip(*v[:3])]
        return wrap(P),wrap(W),wrap(W2)
    H,W,_=derivs(ref,dyad(F(39,10))*pack([iv.pi])[0])
    _,C1,C2=derivs(base,r)
    Hc,_,_=derivs(update,I(0.))
    dot=lambda a,b:sum((v*w for v,w in zip(a,b)),D(I(0.)))
    speed=dot(C1,C1).sqrt();T=[v/speed for v in C1];normal=[T[1],-T[0],D(I(0.))]
    curvature=dot(C2,normal)/(speed*speed)
    assert curvature.d[0].b.max()<-1
    s3=dot(T,W)
    avg=lambda x:integrate(x)[-1]/ng
    rho=avg(speed.d[0]);r3=avg(s3.d[0]);mz=avg((H[2]*speed).d[0])/rho
    assert r3.a>0
    v0=s3/rho-speed*(r3/rho.sq())
    L=pack([2*iv.pi/3])[0]
    prefix=integrate(v0.d[0]);part=prefix[:-1]+v0.d[0]*I(0.,1.)
    U3=D(part*(L/ng),v0.d[0],v0.d[1])
    ncoef=D(-r3)/(D(rho)*curvature)
    original=[ncoef*normal[j]+D(rho)*U3*T[j]+(D(mz) if j==2 else D(I(0.)))-H[j] for j in range(3)]
    def world_derivatives(components):
        rr=[list(s) for s in zip(*(v.d for v in components))]
        rawd=[rr[0],plus(rr[1],rot(rr[0])),plus(plus(rr[2],rot(rr[1])),rot(plus(rr[1],rot(rr[0]))))]
        return rawd
    def component_bounds(w):
        return [max(max(abs(t.a).max(),abs(t.b).max()) for t in row) for row in w]
    fourth_field=[v-j for v,j in zip(original,Hc)]
    normal_patch=[v+dot(Hc,normal)*n for v,n in zip(fourth_field,normal)]
    fourth=component_bounds(world_derivatives(fourth_field));base=component_bounds(world_derivatives(original))
    print('rho bounds',rho.a,rho.b,'rho3 bounds',r3.a,r3.b,'kappa upper',curvature.d[0].b.max(),'fourth delta bounds',fourth,'original delta bounds',base,flush=True)
    if fields:
        return world_derivatives(normal),world_derivatives(normal_patch),world_derivatives(original)
    return fourth,base
if __name__=='__main__':
    import sys
    bounds(np.load(sys.argv[1]))
