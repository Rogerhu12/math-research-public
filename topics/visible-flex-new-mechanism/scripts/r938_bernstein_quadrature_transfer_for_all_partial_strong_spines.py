"""All partial integrals: exact frozen quadrature moments and explicit algebraic-to-binary knot transport."""
from fractions import Fraction as Q
from math import comb,factorial
import numpy as np
from r938_whole_position_boxes_for_the_registered_47_change_strong_sphere import mild,long,data,INNER,OUTER

def F(v):return Q.from_float(float(v))
def ceil_q(x,bits=94):
    unit=1<<bits
    return Q(-((-x.numerator*unit)//x.denominator),unit)

def beta_moments(n=245):
    xs,ws=mild.rule()
    v=[(F(z)+1)/2 for z in xs];w=[F(z)/2 for z in ws]
    if min(v)<=0 or max(v)>=1 or min(w)<=0:raise ArithmeticError('unsupported quadrature range')
    d=max(t.denominator for t in v);h=max(t.denominator for t in w)
    arg=[int(t*d) for t in v];mass=[int(t*h) for t in w]
    power=[(d-u)**n for u in arg];base=h*d**n
    signed=[]
    for k in range(n+1):
        raw=comb(n,k)*sum(t*z for t,z in zip(mass,power))
        signed.append((n+1)*raw-base)
        if k<n:power=[(z//(d-u))*u for z,u in zip(power,arg)]
    err=Q(sum(map(abs,signed)),(n+1)*base)
    return ceil_q(err),sum(w),dict(degree=n,common_signed_denominator_hex=hex((n+1)*base),
            signed_numerators_hex=[hex(t) for t in signed],total_absolute_upper=str(ceil_q(err)),
            mass=str(sum(w)),source='frozen scipy 128 nodes and weights interpreted as dyadic rationals')

def exact_breaks(kind):
    def cuts(m,angle):
        edge=(F(m.TURN)*angle+F(m.RAMP))/2
        return [-edge,-edge+F(m.RAMP),edge-F(m.RAMP),edge],edge
    A,r=cuts(mild,F(np.pi));B,s=cuts(long,F(long.ANGLE))
    a=[-F(mild.L)/2,F(mild.L)/2,*A]
    if kind=='long':a+=B
    if kind=='axial':a+=[-F(OUTER),-F(INNER),F(INNER),F(OUTER)]
    return sorted(set(a)),s if kind=='long' else r

def spine_bounds(kind,err,mass):
    m=long if kind=='long' else mild;M=F(long.ANGLE) if kind=='long' else F(np.pi)
    _,_,coef,native=data(kind)
    target,e=exact_breaks(kind)
    native=list(map(F,native))
    if len(native)!=len(target) or not all(l<r for l,r in zip(native,native[1:])):
        raise ArithmeticError('paired break sequence changed')
    gap=max(abs(x-y) for x,y in zip(native,target));d=abs(F(m.EDGE)-e)
    u=(4*d+gap)/(F(m.TURN)*M)
    g=[abs(F(z.real))+abs(F(z.imag)) for z in coef]
    A=sum(g);D=sum(j*g[j]*(1+u)**(j-1) for j in range(1,len(g)))
    extra=A*Q(15,8)*gap/(F(OUTER)-F(INNER)) if kind=='axial' else Q(0)
    E=F(mild.L)*(A*err+mass*(D*u+extra))+(2*(len(native)-1)+1)*gap*A
    omega=F(long.ANGLE) if kind=='long' else F(mild.START)*F(np.pi)
    poly=Q(0)
    for j,z in enumerate(coef):
        val=omega**j/factorial(j)
        expected_re=(1,0,-1,0)[j%4]*val
        expected_im=(0,-1,0,1)[j%4]*val
        poly+=abs(F(z.real)-expected_re)+abs(F(z.imag)-expected_im)
    poly+=abs(omega)**len(coef)/factorial(len(coef))
    # A ray reaches at most R+sqrt(2)*sigma beyond the centerline, less than 2R.
    if not F(mild.SIGMA)*2<F(mild.R):raise ArithmeticError('tail-length bound no longer applies')
    extra_velocity=(F(mild.L)+2*F(mild.R))*poly
    angle=4*d/F(m.TURN)*(1 if kind=='long' else F(mild.START))
    return dict(polynomial_integral=ceil_q(E),unit_speed_integral=ceil_q(E+extra_velocity),
        director=ceil_q(angle),maximum_paired_break_gap=gap,phase_edge_gap=d,
        quadrature_term=ceil_q(F(mild.L)*A*err),frozen_velocity_taylor_error=ceil_q(poly))

def strip_boxes(labels):
    """Eighty exact rational bisections on each labelled cubed-sphere ray."""
    sig=F(mild.SIGMA);r=F(mild.R);a=F(mild.L)/2;b=F(mild.W)
    def hinge(x):
        if x<=0:return Q(0)
        if x>=sig:return x*x-sig*x+2*sig*sig/7
        z=x/sig
        return sig*sig*z**5*(1-z+2*z*z/7)
    def binary(x,lower):
        f=float(x)
        if (lower and F(f)>x) or (not lower and F(f)<x):
            return np.nextafter(f,-np.inf if lower else np.inf)
        return f
    out=[]
    for axis,side,x,y in labels:
        if axis not in (0,1,2) or side not in (-1,1) or max(abs(x),abs(y))>1:raise ValueError('invalid cubed-sphere label')
        v=[None]*3;i,j=[k for k in range(3) if k!=axis]
        v[axis]=side*F(mild.SCALE[axis]);v[i]=F(x)*F(mild.SCALE[i]);v[j]=F(y)*F(mild.SCALE[j])
        def test(z):return (z*v[2])**2+hinge(abs(z*v[0])-a)+hinge(abs(z*v[1])-b)-r*r
        lo=Q(0);hi=Q(2)
        if test(hi)<=0:raise ArithmeticError('unbracketed material radius')
        for _ in range(80):
            mid=(lo+hi)/2
            if test(mid)<0:lo=mid
            else:hi=mid
        out.append([[binary(min(lo*vk,hi*vk),True),binary(max(lo*vk,hi*vk),False)] for vk in v])
    return np.array(out)
