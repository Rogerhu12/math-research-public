"""R974 curved-dwell primitives in Bernstein form, with one material arclength inverse."""
from fractions import Fraction as F
from math import comb
import numpy as np

from continuous_dwell_material_jets import Jet, add, dot, scale, sqrt

DEGREE = 11
PROFILES = 8
WORDS_PER_DWELL = 2 * PROFILES
CURVE_WORDS = 6 * WORDS_PER_DWELL


def product(p, q):
    result = [F(0)] * (len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            result[i+j] += x*y
    return result


def primitive(p):
    return [F(0)] + [v/(i+1) for i,v in enumerate(p)]


def derivative(p):
    return [i*v for i,v in enumerate(p) if i]


def at(p, x):
    return sum(c*x**i for i,c in enumerate(p))


def basis():
    x, end = [0,1], [1,-1]
    pair = product(x,end)
    odd = product(product(pair,pair),[1,-2])
    odd = list(map(F,odd))
    marks = (F(1,4), F(1,2), F(3,4))
    potentials = [primitive(odd),primitive(product(odd,product([-marks[0],1],[-marks[2],1])))]
    for j in marks:
        g = product(product(pair,pair),pair)
        for k in marks:
            if k != j:
                g = product(g,product([-k,1],[-k,1]))
        g = [F(v)/at(g,j) for v in g]
        slope = at(derivative(g),j)
        potentials.extend([product([-j,1],g),product([1+j*slope,-slope],g)])
    controls=[]
    for v in potentials:
        b=[sum(v[k]*F(comb(i,k),comb(DEGREE,k)) for k in range(min(i,len(v)-1)+1))
           for i in range(DEGREE+1)]
        if any(b[:3]+b[-3:]):
            raise ValueError("the exact polynomial basis lost a clamped endpoint")
        controls.append(b)
    c = np.asarray(controls,dtype=float)
    # The convex-hull bound for the derivative of each f = potential'.
    cap=DEGREE*(DEGREE-1)*np.max(abs(np.diff(c,n=2,axis=1)),axis=1)
    return c,cap


BASIS, DERIVATIVE_BOUND = basis()


def square_tensor(n):
    a=np.zeros((n+1,n+1,2*n+1))
    for i in range(n+1):
        for j in range(n+1):
            a[i,j,i+j]=comb(n,i)*comb(n,j)/comb(2*n,i+j)
    return a


PRODUCT = square_tensor(DEGREE-1)


def squared(p):
    def mul(a,b):
        return np.einsum("...i,...j,ijk->...k",a,b,PRODUCT,optimize=True)
    return Jet(mul(p.v,p.v),2*mul(p.v,p.d),2*(mul(p.d,p.d)+mul(p.v,p.dd)))


def columns(j):
    return Jet(j.v[...,None],j.d[...,None],j.dd[...,None])


def bo_der(j):
    n=j.v.shape[-1]-1
    return Jet(*(n*np.diff(a,axis=-1) for a in (j.v,j.d,j.dd)))


def integral(j):
    def op(x):
        return np.concatenate((np.zeros_like(x[...,:1]),np.cumsum(x,axis=-1)/x.shape[-1]),axis=-1)
    return Jet(*(op(x) for x in (j.v,j.d,j.dd)))


def endpoint(j):
    return Jet(j.v[...,-1],j.d[...,-1],j.dd[...,-1])


def table(n,u):
    t=np.asarray(u)[...,None]
    inds=np.arange(n+1)
    return np.array([comb(n,k) for k in inds])*t**inds*(1-t)**(n-inds)


class CurvePolynomial:
    def __init__(self,j):
        self.c=j
        self.d=bo_der(j)
        self.dd=bo_der(self.d)
    def value(self,t,ix):
        b=table(self.c.v.shape[-1]-1,t)
        return np.sum(b*self.c.v[ix],axis=-1)
    def __call__(self,t,ix):
        n=self.c.v.shape[-1]-1
        v,ds,dds=table(n,t.v),table(n-1,t.v),table(n-2,t.v)
        project=lambda b,a:np.sum(b*a[ix],axis=-1)
        fu=project(ds,self.d.v)
        return Jet(project(v,self.c.v),project(v,self.c.d)+fu*t.d,
                   project(v,self.c.dd)+2*project(ds,self.d.d)*t.d+
                   project(dds,self.dd.v)*t.d*t.d+fu*t.dd)


def perpendiculars(V):
    a,b,c=V
    length=sqrt(1-c*c)
    return [[-a*c/length,-b*c/length,length],[b/length,-a/length,0*c]]


class Dwell:
    def __init__(self,V,original_length,words,delta,total,phase,sp):
        self.V=V
        self.N=perpendiculars(V)
        self.original_length=original_length
        self.radius=sp["curved_dwell_radius"]
        self.safety_length=original_length**2*(14./15)/(original_length+sp["curved_dwell_collapse_length"])
        U=[]
        derivative_bound_squared=0*original_length+sp["curved_dwell_smoothing"]**2
        for axis in range(2):
            entries=words[axis::2]
            U.append(Jet(*(np.stack([getattr(a,key) for a in entries],axis=-1)@BASIS
                           for key in ("v","d","dd"))))
            for coefficient,deriv in zip(entries,DERIVATIVE_BOUND):
                derivative_bound_squared+=len(words)*coefficient**2*float(deriv)**2
        raw_square=squared(bo_der(U[0]))+squared(bo_der(U[1]))
        q=endpoint(integral(raw_square))
        b=self.safety_length
        if sp["curved_dwell_curvature_scale"]=="original":
            b=original_length**2
            cost=8*self.radius*total
        elif sp["curved_dwell_curvature_scale"]=="near-radius":
            cost=2*self.radius*(1+delta/2)
        else:
            raise ValueError("unknown curved-dwell curvature scale")
        self.factor=np.sin(np.pi*phase/2)**2*b/sqrt(b*b*(1+2*q/delta)+
                    cost**2*derivative_bound_squared)
        U=[a*columns(self.factor) for a in U]
        W=[bo_der(a) for a in U]
        square=squared(W[0])+squared(W[1])
        squared_integral=integral(square)
        self.B=endpoint(squared_integral)
        self.k=(1-self.B)/(1+self.B)
        self.U=[CurvePolynomial(a) for a in U]
        self.W=[CurvePolynomial(a) for a in W]
        self.Wprime=[CurvePolynomial(bo_der(a)) for a in W]
        self.square=CurvePolynomial(bo_der(squared_integral))
        self.square_prime=CurvePolynomial(bo_der(bo_der(squared_integral)))
        self.S=CurvePolynomial(squared_integral)
        self.analytic_curvature_bound=(15*(1+delta/2)*original_length/(56*self.radius*total) if
            sp["curved_dwell_curvature_scale"]=="original" else original_length/(original_length+sp["curved_dwell_collapse_length"])/self.radius)

    def bind(self,length):
        self.length=length
        self.scale=length/(1+self.B)

    def primitive(self,t,ix):
        b=self.S(t,ix)
        u=[a(t,ix) for a in self.U]
        w=[a(t,ix) for a in self.W]
        dw=[a(t,ix) for a in self.Wprime]
        v=[a.at(ix) for a in self.V]
        n=[[a.at(ix) for a in axis] for axis in self.N]
        a=self.scale.at(ix)
        sq=self.square(t,ix)
        den=1+sq
        sqprime=self.square_prime(t,ix)
        xyz=scale(a,add(scale(t-b,v),add(scale(2*u[0],n[0]),scale(2*u[1],n[1]))))
        numerator=add(scale(1-sq,v),add(scale(2*w[0],n[0]),scale(2*w[1],n[1])))
        tangent=scale(1/den,numerator)
        derivative=add(scale(-sqprime,v),add(scale(2*dw[0],n[0]),scale(2*dw[1],n[1])))
        derivative=scale(1/den,add(derivative,scale(-sqprime,tangent)))
        return a*(t+b),xyz,tangent,derivative,a*den,a*sqprime

    def normalized_inverse(self,target,ix):
        # The real polynomial has derivative >= 1. Safeguarded corrections
        # followed by true bisection also cover any nearly stationary endpoint.
        one=np.ones(len(ix))
        lo=np.zeros_like(one);hi=one.copy()
        x=np.clip(target.real/(1+self.B.v[ix].real),0.,1.)
        tol=3*np.finfo(float).eps
        for iteration in range(64):
            error=x+self.S.value(x,ix).real-target.real
            speed=1+self.square.value(x,ix).real
            if np.any(speed<=0):
                raise ArithmeticError("represented curved-dwell arclength derivative is nonpositive")
            active=(abs(error)>tol*speed)&(hi-lo>tol)
            if not np.any(active):
                break
            lo=np.where(active&(error<0),x,lo)
            hi=np.where(active&(error>=0),x,hi)
            candidate=x-error/speed
            permitted=(lo<candidate)&(candidate<hi)&(iteration%4!=3)
            x=np.where(active,np.where(permitted,candidate,(lo+hi)/2),x)
        else:
            for _ in range(54):
                mid=(lo+hi)/2
                take=mid+self.S.value(mid,ix).real<target.real
                lo=np.where(take,mid,lo);hi=np.where(take,hi,mid)
            x=np.where(active,(lo+hi)/2,x)
        if np.iscomplexobj(target) or np.iscomplexobj(self.B.v):
            x=x.astype(complex)
            for _ in range(2):
                x-=(x+self.S.value(x,ix)-target)/(1+self.square.value(x,ix))
        return x

    def inverted(self,material,ix,unused):
        a=self.scale.at(ix)
        if np.any(a.v.real<=0):
            raise ArithmeticError("a zero-width curved dwell was selected for an interior material point")
        x=self.normalized_inverse(material.v/a.v,ix)
        s,_,_,_,speed,acc=self.primitive(Jet(x),ix)
        xq=(material.d-s.d)/speed.v
        xqq=(material.dd-s.dd-2*speed.d*xq-acc.v*xq*xq)/speed.v
        _,pos,T,dt,velocity,_=self.primitive(Jet(x,xq,xqq),ix)
        return pos,T,[d.v/velocity.v for d in dt],float(np.max(abs(s.v-material.v),initial=0.))
