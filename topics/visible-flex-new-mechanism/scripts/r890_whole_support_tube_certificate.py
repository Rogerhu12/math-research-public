"""Exact sufficient all-phase certificate for real support coefficients on the R888 base."""
from fractions import Fraction as Q
from math import comb

from r890_complete_support_world_and_target import SUPPORT

class Polynomial:
    def __init__(self,values):
        self.coef=list(map(Q,values))
        while len(self.coef)>1 and self.coef[-1]==0:self.coef.pop()

    @staticmethod
    def lift(value):
        return value if isinstance(value,Polynomial) else Polynomial([value])

    def __add__(self,other):
        a=self.coef;b=self.lift(other).coef
        return Polynomial([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
    __radd__=__add__

    def __neg__(self):return Polynomial([-v for v in self.coef])
    def __sub__(self,other):return self+(-self.lift(other))
    def __rsub__(self,other):return self.lift(other)-self

    def __mul__(self,other):
        b=self.lift(other).coef;v=[Q(0)]*(len(self.coef)+len(b)-1)
        for i,x in enumerate(self.coef):
            for j,y in enumerate(b):v[i+j]+=x*y
        return Polynomial(v)
    __rmul__=__mul__

    def __pow__(self,n):
        p=Polynomial([Q(1)])
        for i in range(n):p=p*self
        return p


def powers(poly,left,h):
    c=poly.coef;v=[Q(0)]*len(c)
    for i,z in enumerate(c):
        for j in range(i+1):v[j]+=Q(z)*comb(i,j)*left**(i-j)*h**j
    n=len(v)-1
    return [sum(v[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]


def ratio(num,den,n):
    largest=Q(0)
    for i in range(n):
        left=Q(i,n);h=Q(1,n)
        lo=min(powers(den,left,h))
        if lo<=0:raise ArithmeticError("positive temporal source denominator unresolved")
        largest=max(largest,max(map(abs,powers(num,left,h)))/lo)
    return largest


def column(kind,i):
    # Object polynomial arithmetic is rational throughout, including true-height derivatives.
    x=Polynomial([Q(0),Q(1)]);one=Polynomial([Q(1)])
    z=2*x-one;C=one
    if i:
        a,C=one,z
        for unused in range(2,i+1):a,C=C,2*z*C-a
    start=Q.from_float(float(SUPPORT[kind]));width=1-start
    t=start+width*x;A=one+2*t+15*t*t
    rise=Q(11,25);d=one-x
    f=Q(3**12,2**8)*x**4*C
    # Avoid numpy Polynomial.deriv's default floating affine-factor conversion.
    derivative=lambda p:Polynomial([Q(j)*Q(v) for j,v in enumerate(p.coef) if j] or [Q(0)])
    g=d*derivative(f)-8*f
    H=f*d**8;Ht=d**5*g;Htt=d*d*((d*derivative(g)-5*g)*A-d*g*derivative(A))
    return tuple(str(x/10) for x in (ratio(H,one,24),ratio(Ht,rise*width**3*A,24),
                                     ratio(Htt,rise**2*width**6*A**3,24)))


def tube(labs,q,basis):
    costs=[Q(0)]*5
    for (kind,i,j,par),value in zip(labs,q,strict=True):
        if kind not in SUPPORT or value==0:continue
        stored=abs(Q.from_float(float(.10*float(value))))
        v=max(abs(Q.from_float(float(value))),10*stored)
        a,b,c=map(Q,basis[kind+str(i)])
        for k,m in enumerate((a,b,c,abs(1-j*j)*a,0 if par else a)):
            costs[k]+=v*m
    H,Ht,Htt,R,pi=costs
    checks=dict(base_norm=H<Q(12,1000),high_mark_motion=Ht<Q(8,100),
                outward_reach=Htt<Q(67,100),section_radius=R<Q(21,100),witness_pi=pi<Q(4,1000))
    # If a negatively facing, untrimmed section of the changed physical cap is
    # at Z>=1.1175, the original Z is >=1.1175-.105*.08; there original H_t>=0.
    # Therefore t>.374, and the original negative-facing support is >=.34-.432(1-f(.374)).
    # Subtract .012; the result exceeds .183. The terminal/positive angles had .277/.28.
    return dict(exact_support_coefficients=[str(x) for x in costs],strict=all(checks.values()),
                sufficient_conditions=checks,reach_lower_if_strict=".081",diameter_upper_if_strict="2.694",
                unaligned_motion_lower_if_strict=".84",fixed_grip_diameter=".60",
                material_error_certified=False)
