"""Integer interval arithmetic and local rational polynomial tables for the continuum cubic coefficient."""
from fractions import Fraction as Q
from math import comb,factorial,isqrt
from r935_isolate_the_unique_twofold_ground_zero_with_regular_pole_polynomials import bernstein,trim,plus,scale,product,derivative
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import basis,combine,F


DEN=1<<114


class Box:
    __slots__=('a','b')
    def __init__(self,a,b=None):
        self.a=a;self.b=a if b is None else b
    @classmethod
    def exact(cls,x):
        u=Q(x)*DEN
        return cls(u.numerator//u.denominator,-((-u.numerator)//u.denominator))
    @classmethod
    def bounds(cls,l,r):
        return cls(cls.exact(l).a,cls.exact(r).b)
    def __neg__(x):return Box(-x.b,-x.a)
    def __add__(x,y):
        if not isinstance(y,Box):
            if not isinstance(y,(int,Q)):return NotImplemented
            y=Box.exact(y)
        return Box(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,Box):
            if not isinstance(y,(int,Q)):return NotImplemented
            y=Box.exact(y)
        p=(x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b)
        return Box(min(p)//DEN,-((-max(p))//DEN))
    __rmul__=__mul__
    def reciprocal(x):
        if x.a*x.b<=0:raise ValueError('interval denominator crosses zero')
        return Box(DEN*DEN//x.b,-((-DEN*DEN)//x.a))
    def __truediv__(x,y):
        if isinstance(y,(int,Q)):y=Box.exact(y)
        if not isinstance(y,Box):return NotImplemented
        return x*y.reciprocal()
    def __rtruediv__(x,y):return x.reciprocal()*y
    def sqrt(x):
        if x.a<0:raise ValueError('negative square-root interval')
        return Box(isqrt(x.a*DEN),isqrt(x.b*DEN)+1)
    def mag(x):return max(-x.a,x.b)
    def meet(x,y):
        z=Box(max(x.a,y.a),min(x.b,y.b))
        if z.a>z.b:raise ArithmeticError('inconsistent independent range enclosures')
        return z
    def serialized(x):return [str(Q(x.a,DEN)),str(Q(x.b,DEN))]


ZERO=Box(0);ONE=Box(DEN)


class T2:
    """Value and first two ordinary derivatives, optionally with interval nuisance parameters."""
    __slots__=('x','d','dd')
    def __init__(self,x,d=ZERO,dd=ZERO):self.x=x;self.d=d;self.dd=dd
    def __add__(x,y):
        if not isinstance(y,T2):
            t=x.x+y
            if t is NotImplemented:return NotImplemented
            return T2(t,x.d,x.dd)
        return T2(x.x+y.x,x.d+y.d,x.dd+y.dd)
    __radd__=__add__
    def __neg__(x):return T2(-x.x,-x.d,-x.dd)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,T2):
            if not isinstance(y,(Box,int,Q)):return NotImplemented
            return T2(x.x*y,x.d*y,x.dd*y)
        return T2(x.x*y.x,x.d*y.x+x.x*y.d,x.dd*y.x+2*x.d*y.d+x.x*y.dd)
    __rmul__=__mul__
    def reciprocal(x):
        r=x.x.reciprocal();d=-x.d*r*r
        return T2(r,d,-(x.dd*r+2*x.d*d)*r)
    def __truediv__(x,y):
        if isinstance(y,(Box,T2)):return x*y.reciprocal()
        if isinstance(y,(int,Q)):return x*Q(1,y)
        return NotImplemented
    def __rtruediv__(x,y):return x.reciprocal()*y
    def sqrt(x):
        q=x.x.sqrt();d=x.d/(2*q)
        return T2(q,d,(x.dd-2*d*d)/(2*q))


class D:
    """A separate derivative along S d/dz with the exact eigenfunction's differential equations."""
    __slots__=('x','d')
    def __init__(self,x,d):self.x=x;self.d=d
    def __add__(x,y):
        if not isinstance(y,D):return D(x.x+y,x.d)
        return D(x.x+y.x,x.d+y.d)
    __radd__=__add__
    def __neg__(x):return D(-x.x,-x.d)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,D):return D(x.x*y,x.d*y)
        return D(x.x*y.x,x.d*y.x+x.x*y.d)
    __rmul__=__mul__
    def reciprocal(x):
        r=1/x.x
        return D(r,-x.d*r*r)
    def __truediv__(x,y):
        if isinstance(y,D):return x*y.reciprocal()
        return D(x.x/y,x.d/y)
    def __rtruediv__(x,y):return x.reciprocal()*y
    def sqrt(x):
        q=x.x.sqrt()
        return D(q,x.d/(2*q))


def whole_range(p,levels=4):
    work=[bernstein(trim(p))]
    for _ in range(levels):
        nxt=[]
        for b in work:
            l=[b[0]];r=[b[-1]]
            while len(b)>1:
                b=[(x+y)/2 for x,y in zip(b,b[1:])]
                l.append(b[0]);r.append(b[-1])
            nxt.extend((l,r[::-1]))
        work=nxt
    return min(min(t) for t in work),max(max(t) for t in work)


def ground_error(l,r,A):
    v=[Q(0),Q(1)];s=[Q(1),Q(-1)];av=derivative(A);avv=derivative(av)
    def numerator(b):
        U=[b,1-b];u=product(U,U)
        T=plus(scale(u,-24),scale(product(v,U),-24*(1-b)),scale(product(s,plus(scale(U,1-b),scale(v,-(1-b)**2))),12))
        return plus(scale(product(product(s,u),plus(scale(av,2),scale(product(v,avv),4))),4),
                    scale(product(product(v,u),av),-48),product(T,A))
    m=numerator(l);p=numerator(l+1);n=numerator(l-1)
    a1=scale(plus(p,scale(n,-1)),Q(1,2));a2=plus(scale(plus(p,n),Q(1,2)),scale(m,-1))
    mag=lambda p:max(abs(x) for x in whole_range(p))
    alo,ahi=whole_range(A)
    if alo<=0:raise ValueError('positive ground reference enclosure unresolved')
    eta=(mag(m)+(r-l)*mag(a1)+(r-l)**2*mag(a2))/(4*l*l*alo)
    rel=eta*(ahi/alo)**2
    if rel>=1:raise ValueError('ground value and derivative comparison unresolved')
    B=plus(scale(A,-3),scale(product(s,av),2))
    ea=ahi*rel/(1-rel);eb=(mag(B)+ahi)*rel/(1-rel)
    even=lambda p:[x if i%2==0 else Q(0) for i in range(2*len(p)-1) for x in [p[i//2]]]
    return even(A),[0]+even(B),Box.bounds(-ea,ea),Box.bounds(-eb,eb),dict(A_min=str(alo),A_max=str(ahi),scaled_ground_residual=str(eta),
                eigenfunction_ratio_error=str(rel/(1-rel)),A_error=str(ea),B_error=str(eb))


class Table:
    def __init__(self,p,index,blocks):
        self.center=Q(2*index+1,2*blocks);p=trim(p)
        # Translate exact source coefficients before rounding. This keeps polar large-degree cancellations.
        shift=[sum(comb(j,i)*p[j]*self.center**(j-i) for j in range(i,len(p))) for i in range(len(p))]
        self.coeffs=[]
        for order in range(5):
            self.coeffs.append([Box.exact(x) for x in shift])
            shift=derivative(shift)
    def values(self,x,count):
        t=x-Box.exact(self.center);out=[]
        for coeffs in self.coeffs[:count]:
            v=ZERO
            for c in reversed(coeffs):v=c+t*v
            out.append(v)
        return out
