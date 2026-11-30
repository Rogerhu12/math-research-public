"""Intrinsic curvature constraints on the diameter of an exact long-shoulder realization."""
from fractions import Fraction as Q
from math import comb, isqrt

from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import Material
from r935_actual_broad_shoulder_and_shared_closed_material import WAIST,CENTRAL


def interval(value):
    return value if isinstance(value, tuple) else (value,value)


def plus(a,b):
    a,b=interval(a),interval(b)
    return a[0]+b[0],a[1]+b[1]


def times(a,b):
    a,b=interval(a),interval(b)
    q=[x*y for x in a for y in b]
    return min(q),max(q)


def minus(a,b):
    b=interval(b);return plus(a,(-b[1],-b[0]))


def sq(a):
    l,h=interval(a)
    return (0 if l<=0<=h else min(l*l,h*h),max(l*l,h*h))


def divide(a,b):
    l,h=interval(b)
    if l<=0:raise ValueError('a positive intrinsic denominator lacks an interval lower bound')
    return times(a,(1/h,1/l))


def norm_bound(a):
    l,h=a
    return (0 if l<=0<=h else min(abs(l),abs(h)),max(abs(l),abs(h)))


def q(value):
    return Q.from_float(float(value))


def smooth(t):
    return t**3*(10-15*t+6*t*t)


def central(t0,t1,F):
    rw=q(WAIST);delta=q(F.r1-WAIST);dz=q(F.dz);k=q(CENTRAL)
    t=(t0,t1);c=(1-t1,1-t0);vv=times(30,sq(times(t,c)))
    dv=times(60,times(times(t,c),minus(1,times(2,t))))
    D=(rw+delta*smooth(t0),rw+delta*smooth(t1))
    a=sq(plus(dz**2,times(k**2,sq(vv))))
    return divide(times(-delta*dz**2,dv),times(D,a))


def derivative(values,width):
    n=len(values)-1
    return [n*(b-a)/width for a,b in zip(values,values[1:])]


def value(c,x):
    n=len(c)-1
    return sum(comb(n,i)*x**i*(1-x)**(n-i)*p for i,p in enumerate(c))


def turn(cell,w,which):
    get=(lambda a:(min(a),max(a))) if which is None else (lambda a:interval(value(a,which)))
    r=[q(a) for a in cell[:,0]];z=[q(a) for a in cell[:,1]]
    dr,dz=derivative(r,w),derivative(z,w)
    r1,z1=get(dr),get(dz)
    r2,z2=get(derivative(dr,w)),get(derivative(dz,w))
    numerator=times(z1,minus(times(r1,z2),times(r2,z1)))
    return divide(numerator,times(get(r),sq(plus(sq(r1),sq(z1)))))


def sqrt_upper(a):
    n=1<<80;x=isqrt((a.numerator*n*n)//a.denominator)
    return Q(x+(x*x*a.denominator<a.numerator*n*n),n)


def curvature_diameter(F,count=256):
    peak=(Q(),None);ceiling=Q()
    def record(loc,whole,point):
        nonlocal peak,ceiling
        ceiling=max(ceiling,norm_bound(whole)[1]);m=norm_bound(point)[0]
        if m>peak[0]:peak=(m,loc)
    for i in range(count):
        l,r=Q(i,count),Q(i+1,count);mid=(l+r)/2
        record(('center',str(mid)),central(l,r,F),central(mid,mid,F))
    for i,(left,right) in enumerate(zip(F.turn.x,F.turn.x[1:])):
        cell=F.turn.c[:,i,:];w=q(right)-q(left)
        record(('turn',i,'1/2'),turn(cell,w,None),turn(cell,w,Q(1,2)))
    lower,loc=peak
    if lower<=0:raise ValueError('no nonzero intrinsic curvature witness')
    return dict(material=F.tag(),region='entire active core (central bridge, published positional turn, intrinsically flat end)',peak_abs_K_lower=str(lower),peak_abs_K_upper=str(ceiling),
                sampled_witness=loc,ten_over_rootK_upper=str(sqrt_upper(100/lower)),
                finite_material_comparison='smooth ideal defined by the recorded real binary radial coefficients',
                interpretation='Every new exact realization with reach at least D/10 satisfies D squared at most 100/peak_abs_K_lower.')


if __name__=='__main__':
    import json
    result=curvature_diameter(Material(None,96))
    print(json.dumps(result,sort_keys=True),flush=True)
