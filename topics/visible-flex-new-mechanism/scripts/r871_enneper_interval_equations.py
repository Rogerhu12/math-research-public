"""Outward fixed-precision dyadic intervals and the R871 negative-curvature equations.

All public numerical calls use a new science unit. No work on import.
The integer endpoints represent a closed interval multiplied by 2**-88.
"""
from dataclasses import dataclass
from decimal import Context, Decimal, ROUND_HALF_EVEN
from fractions import Fraction
from math import isqrt


BITS = 88
DEN = 1 << BITS


def up(a, b):
    return -((-a) // b)


@dataclass(frozen=True)
class I:
    lo: int
    hi: int

    def __post_init__(self):
        if self.lo > self.hi:
            raise ArithmeticError("two certified enclosures became disjoint")

    @classmethod
    def point(cls, value):
        f = Fraction(value)
        return cls(f.numerator * DEN // f.denominator, up(f.numerator * DEN, f.denominator))

    def __add__(self, other):
        other = val(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-val(other))

    def __rsub__(self, other):
        return val(other) - self

    def __mul__(self, other):
        other = val(other)
        p = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I(min(p)//DEN, up(max(p), DEN))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = val(other)
        if other.lo <= 0 <= other.hi:
            raise ArithmeticError("interval division includes zero")
        return self * I(DEN*DEN//other.hi, up(DEN*DEN, other.lo))

    def __rtruediv__(self, other):
        return val(other) / self

    def sq(self):
        m = max(self.lo*self.lo, self.hi*self.hi)
        n = 0 if self.lo <= 0 <= self.hi else min(self.lo*self.lo,self.hi*self.hi)
        return I(n//DEN, up(m,DEN))

    def sqrt(self):
        if self.lo < 0:
            raise ArithmeticError("negative square-root operand")
        h = isqrt(self.hi*DEN)
        return I(isqrt(self.lo*DEN), h + (h*h != self.hi*DEN))

    def meet(self, other):
        other = val(other)
        return I(max(self.lo,other.lo), min(self.hi,other.hi))

    def pack(self):
        return [str(self.lo), str(self.hi)]


def val(x):
    return x if isinstance(x,I) else I.point(x)


def union(a,b):
    a,b=val(a),val(b)
    return I(min(a.lo,b.lo),max(a.hi,b.hi))


def exp_minus(x):
    """Enclose exp(-x) for an exact nonnegative node of the dyadic lattice."""
    if x < 0:
        raise ValueError("nonnegative exponent required")
    if x >= 96*DEN:
        return I(0,1)
    ctx=Context(prec=140,rounding=ROUND_HALF_EVEN)
    # dyadic values with 88 fractional bits and magnitude <=96 have an exact
    # decimal expansion in this context. Decimal exp is correctly rounded.
    d=ctx.divide(Decimal(-x),Decimal(DEN))
    f=ctx.exp(d)
    return union(I.point(Fraction(ctx.next_minus(f))), I.point(Fraction(ctx.next_plus(f))))


def bump(x):
    s=x.sq()
    def at(u):
        if u >= DEN:
            return val(0)
        a=val(Fraction(u,DEN))/(1-val(Fraction(u,DEN)))
        return union(exp_minus(a.hi), exp_minus(a.lo))
    return I(at(s.hi).lo, at(s.lo).hi)


def constants():
    t=val(Fraction(3,4))
    a=val(Fraction(1,64))
    h=a.sq()/4
    delta=h/4
    c=t/val(2).sqrt()
    return t,a,h,delta,c


def initial(offset, amplitude):
    """offset is the true signed initial y-label minus the bump centre."""
    _,_,_,delta,_=constants()
    e=val(amplitude)
    if max(abs(e.lo),abs(e.hi)) > (delta/256).lo:
        raise ValueError("amplitude outside R871 range")
    u=val(0)
    v=e*bump(2*val(offset)/delta)
    scale=1/(2+u-v)
    return u,v,scale,scale


def rhs(b):
    """Fields (u,v,X,Y,p,y), positive integration lengths in both directions."""
    u,v,xs,ys,p,y=b
    d=1+p.sq()+y.sq()
    wp,wy=2*p/d,2*y/d
    trace=v-u+u*v
    fp=-((1+u)*wp+wy)*trace
    fq=-((v-1)*wp+wy)*trace
    c=xs*ys*wp*trace
    return (xs*fp, ys*fq, c, c, xs, (1-v)*xs)


def base(p,y):
    """Enneper position, world tangents and orthonormal frame as column lists."""
    m=1+p.sq()+y.sq()
    a=[1-p.sq()+y.sq(),2*p*y,2*p]
    b=[2*p*y,1+p.sq()-y.sq(),-2*y]
    n=[-2*p/m,2*y/m,(1-p.sq()-y.sq())/m]
    f=[p-p*p.sq()/3+p*y.sq(), y+p.sq()*y-y*y.sq()/3, p.sq()-y.sq()]
    return f,a,b,[[w/m for w in a],[w/m for w in b],n]


def relative_rhs(fields, world, direction):
    """World[0:9] is A-I row-major, [9:12] is F-F_E. True direction is (dp,dy)."""
    u,v,_,_,p,y=fields
    dp,dy=direction
    den=2+u-v
    dl=2*(u-v)/den
    dm=-2*(u+v)/den
    dn=(2*(u-v)-4*u*v)/den
    m=1+p.sq()+y.sq()
    b1=(dp*dn+dy*dm)/m
    b2=(dp*dm+dy*dl)/m
    _,f1,f2,e=base(p,y)
    tang=[b1*e[0][k]+b2*e[1][k] for k in range(3)]
    # E_E (Omega - Omega_E) E_E^T = n t^T - t n^T.
    rot=[[e[2][i]*tang[j]-tang[i]*e[2][j] for j in range(3)] for i in range(3)]
    vel=[dp*f1[j]+dy*f2[j] for j in range(3)]
    deriv=[]
    for i in range(3):
        for j in range(3):
            deriv.append(rot[i][j]+sum(world[3*i+k]*rot[k][j] for k in range(3)))
    deriv.extend(sum(world[3*i+k]*vel[k] for k in range(3)) for i in range(3))
    return deriv


def six_polar(fields,world):
    """World F,F_r,F_phi,F_rr,F_rphi,F_phiphi at actual null labels."""
    u,v,_,_,p,y=fields
    f,f1,f2,e=base(p,y)
    def rotate(w):
        return [w[i]+sum(world[3*i+k]*w[k] for k in range(3)) for i in range(3)]
    def mix(a,b,x,y):
        return [x*b1+y*b2 for b1,b2 in zip(a,b)]
    def plus(a,b):
        return [x+y for x,y in zip(a,b)]
    f1,f2,n=rotate(f1),rotate(f2),rotate(e[2])
    m=1+p.sq()+y.sq()
    wp,wy=2*p/m,2*y/m
    den=2+u-v
    L,M,N=-4/den,-2*(u+v)/den,4*(1+u-v-u*v)/den
    def second(a,b,c):
        return plus(mix(f1,f2,a,b),[c*z for z in n])
    fpp=second(wp,-wy,N)
    fpy=second(wy,wp,M)
    fyy=second(-wp,wy,L)
    r=(p.sq()+y.sq()).sqrt()
    co,si=p/r,y/r
    fr=mix(f1,f2,co,si)
    fa=mix(f1,f2,-y,p)
    def hessian(a,b,c,d):
        return plus(mix(fpp,fpy,a*c,a*d+b*c),[b*d*z for z in fyy])
    return [plus(f,world[9:12]),fr,fa,hessian(co,si,co,si),
            plus(hessian(co,si,-y,p),mix(f1,f2,-si,co)),
            plus(hessian(-y,p,-y,p),mix(f1,f2,-p,-y))]
