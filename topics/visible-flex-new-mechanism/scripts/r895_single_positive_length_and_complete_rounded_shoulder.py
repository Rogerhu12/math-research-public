"""A complete variable-curvature shoulder from one convex Euclidean length equation.

The Cartesian curve is one degree-six Bézier polynomial. The finite radial
registration uses one positive, C2, piecewise quintic speed with exact integral;
the speed of the underlying Cartesian polynomial is independently bounded.
"""
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,dot,bernstein,positive_inverse
from r895_unit_speed_spatial_shoulders import add,sub,mul,unit,cross,elevate


def difference(poly,n):
    return [mul(n,sub(b,a)) for a,b in zip(poly,poly[1:])]


def scalar_length(left,right):
    c=[]
    for v,w in zip(left,right,strict=True):
        c.append(np.sqrt(sum((x+w0)**2 for x,w0 in zip(v,w,strict=True))))
    return (sum(c[1:-1])+(c[0]+c[-1])*.5)/(len(c)-1)


def scalar_vector(p):
    return tuple(lift(v).value for v in p)


def smooth(x):return x**3*(10+x*(-15+6*x))


def smooth_integral(x):return x**4*(2.5+x*(-3+x))


class RoundedShoulder:
    def __init__(self,left,right,length,angular_tangent,*,rate_logs=(0.,0.),roll=0.,bow_sign=1,n=24):
        if type(n)!=int or n<8 or bow_sign not in (-1,1):raise ValueError('invalid physical arclength rule')
        self.n=n;self.length=lift(length)
        p0,v0,c0=left;p1,v1,c1=right
        a=unit(v0);b=unit(v1)
        e=sub(c0,mul(dot(a,c0),a));f=sub(c1,mul(dot(b,c1),b))
        chord=sub(p1,p0);dist=dot(chord,chord).sqrt()
        d=mul(1/dist,chord);nn=unit(sub(angular_tangent,mul(dot(angular_tangent,d),d)))
        sn,cs=lift(roll).sincos();director=mul(bow_sign,add(mul(cs,nn),mul(sn,cross(d,nn))))
        delta=(self.length-dist)/(8*(1+self.length*(1+dot(e,e)+dot(f,f))))
        if np.any(delta.value<=0):raise ValueError('no meridional slack')
        u,v=[delta*lift(x).exp() for x in rate_logs]
        if np.any(u.value<=0) or np.any(v.value<=0):raise ValueError('nonpositive endpoint rate')
        poly=[p0,add(p0,mul(u/5,a)),add(add(p0,mul(2*u/5,a)),mul(u*u/20,e)),
              add(sub(p1,mul(2*v/5,b)),mul(v*v/20,f)),sub(p1,mul(v/5,b)),p1]
        zero=mul(0.,director)
        self.base=list(zip(*(elevate([x[i] for x in poly]) for i in range(3)),strict=True))
        # 64*x^3*(1-x)^3 = (64 / binomial(6,3)) * B_{3,6}.
        self.bow=[zero,zero,zero,mul(64/20,director),zero,zero,zero]
        D,V=difference(self.base,6),difference(self.bow,6)
        xs=np.arange(n+1)/n
        def vectors(poly,x):
            return tuple(bernstein([p[k] for p in poly],x) for k in range(3))
        left_der=[vectors(D,x) for x in xs];right_der=[vectors(V,x) for x in xs]
        lv=list(map(scalar_vector,left_der));rv=list(map(scalar_vector,right_der))
        def scalar(x):
            return scalar_length(lv,[tuple(x*v for v in r) for r in rv])
        low=scalar(0.)
        if np.any(low>=self.length.value):raise ValueError('finite baseline exceeds prescribed length')
        high=np.maximum(self.length.value,1.)+np.zeros_like(low)
        for _ in range(24):
            if np.all(scalar(high)>self.length.value):break
            high=np.where(scalar(high)>self.length.value,high,2*high)
        else:raise ArithmeticError('no bracketed positive rounded-shoulder root')
        weights=np.ones(n+1)/n;weights[[0,-1]]*=.5
        def speeds(x):
            w=[add(a,mul(x,b)) for a,b in zip(left_der,right_der,strict=True)]
            return [(z,dot(z,z).sqrt()) for z in w]
        def length_at(x):
            return sum((a*v for a,(_,v) in zip(weights,speeds(x),strict=True)),Jet(0.))
        def change(x):
            return sum((a*dot(z,h)/v for a,(z,v),h in zip(weights,speeds(x),right_der,strict=True)),Jet(0.))
        self.amplitude,root=positive_inverse(self.length,0.,high,length_at,change,scalar_primitive=scalar)
        self.speed=[p for _,p in speeds(self.amplitude)]
        self.poly=[add(p,mul(self.amplitude,q)) for p,q in zip(self.base,self.bow,strict=True)]
        self.prefix=[Jet(0.)]
        for lo,hi in zip(self.speed,self.speed[1:]):
            self.prefix.append(self.prefix[-1]+(lo+hi)/(2*n))
        self.endpoints=(p0,p1)
        self.record=dict(root=root,halfspace_rule=n,minimum_positive_root=float(np.min(self.amplitude.value)),
            minimum_length_slope=float(np.min(change(self.amplitude).value)),max_baseline_fraction=float(np.max(low/self.length.value)),
            attained_finite_length_error=float(np.max(abs(self.prefix[-1].value-self.length.value))),
            min_clock_speed=float(np.min([np.min(x.value) for x in self.speed])),
            endpoint_rates=[float(np.min(u.value)),float(np.min(v.value))],
            Cartesian_speed_verified_on_all_angle_cells=False)

    def at(self,arc):
        s=lift(arc)
        if np.any(s.value<0) or np.any(s.value>self.length.value):raise ValueError('outside the rounded shoulder')
        out=self.endpoints[0];maxres=0.;maxbr=0.
        for i,(a,b) in enumerate(zip(self.speed,self.speed[1:])):
            l,h=self.prefix[i:i+2]
            inside=(s.value>=l.value)&((s.value<h.value) if i+1<self.n else True)
            if i+1==self.n:inside=inside|(s.value==self.length.value)
            if not np.any(inside):continue
            y=(s-l).where(inside,0.)
            y=Jet(coefficients={**y.c,(0,0,0):np.where((s.value==self.length.value)&(i+1==self.n),
                         (h-l).value,np.clip(y.value,0.,(h-l).value))})
            def primitive(t):return (a*t+(b-a)*smooth_integral(t))/self.n
            def derivative(t):return (a+(b-a)*smooth(t))/self.n
            x,rec=positive_inverse(y,0.,1.,primitive,derivative,
                 scalar_primitive=lambda t:(a.value*t+(b.value-a.value)*smooth_integral(t))/self.n)
            t=(i+x)/self.n
            pos=tuple(bernstein([p[k] for p in self.poly],t) for k in range(3))
            out=tuple(v.where(inside,w) for v,w in zip(pos,out,strict=True))
            maxres=max(maxres,rec['residual']);maxbr=max(maxbr,rec['bracket'])
        return out,dict(**self.record,maximum_inverse_residual=maxres,maximum_inverse_bracket=maxbr)
