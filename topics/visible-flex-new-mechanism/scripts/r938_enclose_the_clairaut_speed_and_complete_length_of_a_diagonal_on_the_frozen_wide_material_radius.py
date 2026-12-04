"""Directed through-geodesic lengths on the radius defined by the two stored arclength curves."""
from fractions import Fraction as Q
import numpy as np
from flint import arb
from scipy.optimize import brentq
import r938_resolve_every_possible_positive_curvature_interval_in_the_actual_arclengths_of_two_changed_mirrors as islands

ar = islands.interval
hull = islands.combine


def rational(value):
    return Q.from_float(float(value))


def norm(x):
    return sum(y**2 for y in x).sqrt()


def unit(x):
    length=norm(x)
    if not length>0:
        raise ArithmeticError('Cannot normalize a vector containing zero')
    return [v/length for v in x]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def bounds(x):
    return [islands.lower(x),islands.upper(x)]


def limits(x):
    return hull(ar(0),ar(1)) if x is None else hull(x.lower(),x.upper())


def positive_angle(c):
    # Intersect with the mathematical range of a scalar product of unit vectors.
    lo,hi=bounds(c)
    lo=max(-1.,min(1.,lo));hi=max(-1.,min(1.,hi))
    return hull(ar(rational(hi)).acos(),ar(rational(lo)).acos())


def smooth_interval(x,scale):
    lo,hi=bounds(x)
    return hull(ar(islands.gate(rational(lo),[Q(0),scale])),ar(islands.gate(rational(hi),[Q(0),scale])))


class Profile:
    def __init__(self,definition,field,sign_scale,blend,curve_depth,grid):
        curves=definition['meridians'];self.L=ar(rational(definition['length']))
        knots=list(map(rational,definition['source_knots']))
        end=list(map(rational,definition['gate']))
        w,q=[list(map(rational,definition[k])) for k in ('W','Q')]
        if min(w+q)<0 or min(knots)!=0 or max(knots)!=1 or min(sign_scale,blend)<=0:
            raise ValueError('Invalid stored activation or radial basis')
        charts=[islands.ArcChart(c,curve_depth) for c in curves]
        self.arc_length=[bounds(c.total) for c in charts]
        point=sorted({Q(i,grid) for i in range(grid+1)}|set(knots)|{x for x in end if 0<x<1})
        self.p0,self.v0=[ar(rational(t)) for t in field['physical'][0,:2]]
        p,v=self.p0,self.v0
        self.rows=[];self.w=[];self.k=[]
        scale=ar(rational(sign_scale));activation=rational(blend)
        for a,b in zip(point[:-1],point[1:],strict=True):
            f0,f1=[c.range(a,b) for c in charts];F=f0*f1
            def regular(z):
                return z/(z**2+scale**2).sqrt()
            sign=hull(regular(F.lower()),regular(F.upper()))
            g=hull(ar(islands.gate(a,end)),ar(islands.gate(b,end)))
            for f in (f0,f1):g*=smooth_interval(-f,activation)
            wc,qc=[islands.cubic(knots,c,a,b) for c in (w,q)]
            W=hull(ar(min(wc)),ar(max(wc)));A=hull(ar(min(qc)),ar(max(qc)))
            acc=F*(W*sign-A*g)
            width=ar(b-a)*self.L;t=hull(arb(0),width)
            allp=p+t*v+t**2*acc/2
            if not allp>0:
                raise ArithmeticError('The directed radius lower bound reached zero')
            self.w.append(width);self.rows.append(allp);self.k.append(-acc/allp)
            p,v=p+width*v+width**2*acc/2,v+width*acc
        self.p1,self.v1=p,v
        self.lo=np.asarray([islands.lower(x) for x in self.rows]);self.hi=np.asarray([islands.upper(x) for x in self.rows])
        self.dm=np.asarray([float(x.mid()) for x in self.w])

    def summary(self):
        return dict(cells=len(self.rows),generating_arclengths=self.arc_length,
            radius=[float(self.lo.min()),float(self.hi.max())],
            endpoint_radii=[bounds(self.p0),bounds(self.p1)],endpoint_derivatives=[bounds(self.v0),bounds(self.v1)],
            gaussian_range=[min(islands.lower(x) for x in self.k),max(islands.upper(x) for x in self.k)])

    def angle(self,c):
        return sum(w*c/(p*(p**2-c**2).sqrt()) for w,p in zip(self.w,self.rows,strict=True))

    def shoot(self,j,count):
        shift=2*arb.pi()*j/count;target=float(shift.mid())
        # Monotone directed verification follows the floating lower and upper proposals.
        def estimate(curve):
            def shift_for(c):
                return float(self.dm@(c/(curve*np.sqrt(curve*curve-c*c))))
            cap=float(self.lo.min())*(1-1e-9)
            if shift_for(cap)<target:return None
            return brentq(lambda c:shift_for(c)-target,0.,cap,xtol=1e-14)
        a,b=estimate(self.lo),estimate(self.hi)
        if a is None or b is None:return dict(status='root not bracketed by this resolution')
        def verify(z,side):
            for rel in (2e-12,3e-11,4e-10,5e-9,8e-8,1e-6):
                val=max(0.,z-rel) if side<0 else z+rel
                if val>=self.lo.min():continue
                num=ar(rational(val));A=self.angle(num)
                if (A<shift if side<0 else A>shift):return num
            return None
        ca,cb=verify(a,-1),verify(b,1)
        if ca is None or cb is None:return dict(status='angle quadrature did not enclose the root')
        c=hull(ca,cb)
        # p/sqrt(p^2-c^2) decreases with p and increases with |c|.
        def time_for(p,k):return 1/(1-(k/p)**2).sqrt()
        length=sum(w*hull(time_for(p.upper(),ca),time_for(p.lower(),cb))
                   for w,p in zip(self.w,self.rows,strict=True))
        return dict(status='root enclosed',constant=bounds(c),length=bounds(length),
                    angle=bounds(shift),c=c,length_ball=length)
