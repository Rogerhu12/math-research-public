"""Interval rank of the intrinsic curvature scalars on one frozen clock metric.

Reads the binary64 coefficient word literally. Evaluates (s,q)=(pi/6,pi/8)
with no interpolation, floating FFT, shooting or differences. The target is
P_free(Gram(x)) plus the saved complex (4,-1) pin in ClockChord.
"""
import argparse
import hashlib
import json
import math
from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

import numpy as np


# A Gaussian integer over Z[sqrt(3)] is (a,b,c,d) = a+b*sqrt(3)+i(c+d*sqrt(3)).
ZERO = (0, 0, 0, 0)


def plus(x, y):
    return tuple(a+b for a,b in zip(x,y))


def times_int(x, a):
    return tuple(a*b for b in x)


def rotate(x, k):
    a,b,c,d = x
    return ((a,b,c,d),(-c,-d,a,b),(-a,-b,-c,-d),(c,d,-a,-b))[k%4]


def product(x, y):
    a,b,c,d = x
    A,B,C,D = y
    return (a*A+3*b*B-c*C-3*d*D, a*B+b*A-c*D-d*C,
            a*C+3*b*D+c*A+3*d*B, a*D+b*C+c*B+d*A)


COS2 = ((2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),
        (0,-1),(-1,0),(0,0),(1,0),(0,1))


def derivative_jet(frozen):
    """Exact integer numerators a,b of (a+b*sqrt(3))/den for raw derivatives."""
    x = frozen["x"]
    modes = frozen["modes"]
    pin = frozen["pin_coefficient"]
    pinfreq = frozen["pin_frequency"]
    if modes.shape != (len(x),4) or pin.shape != (3,len(pinfreq)):
        raise ValueError("inconsistent coefficient layout")
    floats = np.r_[x,pin.real.ravel(),pin.imag.ravel()]
    denom = max(float(v).as_integer_ratio()[1] for v in floats)

    def integer(v):
        p,q = float(v).as_integer_ratio()
        return p*(denom//q)

    def vector_jets():
        return [[ZERO for _ in range(6)] for _ in range(3)]

    field = defaultdict(vector_jets)
    for v, row in zip(x,modes):
        if v == 0:
            continue
        comp,n,j,k = map(int,row)
        odd = (j%2 == 1) if comp < 2 else (j%2 == 0)
        # Indexed exponentials for cos/sin angular harmonics. Each coefficient
        # here has a common denominator 4*denom including the half-angle factor.
        for sign in (-1,1):
            dst = field[sign*2*j,sign*k][comp]
            for d in range(6):
                a,b = COS2[(n+3*d-(3 if odd else 0))%12]
                value = (a,b,0,0)
                if comp == 1:
                    value = rotate(value,-sign)
                dst[d] = plus(dst[d],times_int(value,integer(v)*n**d))

    derivatives = {}
    for (m,k), a in field.items():
        meridian = [[a[c][d+1] for c in range(3)] for d in range(5)]
        angular = []
        for d in range(5):
            turn = (times_int(a[1][d],-1),a[0][d],ZERO)
            angular.append([plus(times_int(rotate(a[c][d],1),m),turn[c])
                            for c in range(3)])
        derivatives[m,k] = meridian,angular

    def empty_metric():
        return [[ZERO for _ in range(5)] for _ in range(3)]

    retained = defaultdict(empty_metric)
    for (m,k),(s1,q1) in derivatives.items():
        for (h,l),(s2,q2) in derivatives.items():
            freq = m+h
            if freq+4*(k+l) or abs(freq)==4:
                continue
            out = retained[freq]
            for comp,(left,right) in enumerate(((s1,s2),(s1,q2),(q1,q2))):
                for p in range(5):
                    value = out[comp][p]
                    for d in range(p+1):
                        weight = math.comb(p,d)
                        for c in range(3):
                            value = plus(value,times_int(product(left[d][c],
                                                       right[p-d][c]),weight))
                    out[comp][p] = value

    den = (4*denom)**2
    result = [{(p,q):[0,0] for p,q in INDICES} for _ in range(3)]
    for comp in range(3):
        for p,q in INDICES:
            value = ZERO
            for m,arr in retained.items():
                # All surviving m are divisible by 4. At q*=pi/8, exp(i*m*q*)=i^(m/4).
                value = plus(value,times_int(rotate(arr[comp][p],m//4+q),m**q))
            if value[2:] != (0,0):
                raise ArithmeticError("non-real exact projected Gram derivative")
            a,b = value[:2]
            for n,z in zip(pinfreq,pin[comp]):
                n = int(n)
                root = (*COS2[n%12],*COS2[(n-3)%12])  # 2*exp(i*n*pi/6).
                c = (integer(z.real),0,integer(z.imag),0)
                u,v = rotate(product(c,root),p+q+1)[:2] # 4q*=pi/2.
                scale = 16*denom*n**p*4**q
                a += scale*u
                b += scale*v
            result[comp][p,q] = a,b
    return result,den


# Every interval endpoint is an integer in units of 2^(-bits).
B = 1 << 192
INDICES = [(p,d-p) for d in range(5) for p in range(d+1)]


def ceildiv(a,b):
    return -((-a)//b)


@dataclass(frozen=True)
class I:
    lo: int
    hi: int

    def __add__(self,other):
        return I(self.lo+other.lo,self.hi+other.hi)

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __mul__(self,other):
        p = (self.lo*other.lo,self.lo*other.hi,self.hi*other.lo,self.hi*other.hi)
        return I(min(p)//B,ceildiv(max(p),B))

    def reciprocal(self):
        if self.lo <= 0 <= self.hi:
            raise ArithmeticError("denominator interval contains zero")
        return I(B*B//self.hi,ceildiv(B*B,self.lo))


def intval(x):
    return I(x*B,x*B)


IZ = intval(0)


class Jet:
    """Normalized bivariate Taylor coefficients through total degree four."""
    def __init__(self,a):
        self.a = a

    def __add__(self,other):
        return Jet({idx:self.a[idx]+other.a[idx] for idx in INDICES})

    def __neg__(self):
        return Jet({idx:-self.a[idx] for idx in INDICES})

    def __sub__(self,other):
        return self+-other

    def __mul__(self,other):
        if isinstance(other,I):
            return Jet({idx:value*other for idx,value in self.a.items()})
        out = {}
        for p,q in INDICES:
            total = IZ
            for i in range(p+1):
                for j in range(q+1):
                    total += self.a[i,j]*other.a[p-i,q-j]
            out[p,q] = total
        return Jet(out)

    def reciprocal(self):
        out = {(0,0):self.a[0,0].reciprocal()}
        for p,q in INDICES[1:]:
            total = IZ
            for i in range(p+1):
                for j in range(q+1):
                    if i or j:
                        total += self.a[i,j]*out[p-i,q-j]
            out[p,q] = -total*out[0,0]
        return Jet(out)

    def diff(self,axis):
        a,b = (1,0) if axis==0 else (0,1)
        return Jet({(p,q):self.a.get((p+a,q+b),IZ)*intval(1+(p if axis==0 else q))
                    for p,q in INDICES})


def rank_invariant(entries,den):
    sqlo = math.isqrt(3*B*B)
    jets = []
    for entry in entries:
        c = {}
        for (p,q),(a,b) in entry.items():
            l,h = sorted((b*sqlo,b*(sqlo+1)))
            div = den*math.factorial(p)*math.factorial(q)
            c[p,q] = I((a*B+l)//div,ceildiv(a*B+h,div))
        jets.append(Jet(c))
    e,f,g = jets
    det = e*g-f*f
    if e.a[0,0].lo <= 0 or det.a[0,0].lo <= 0:
        raise ArithmeticError("target is not verified positive definite at the audit point")
    m = ((e,f),(f,g))
    di = det.reciprocal()
    inv = ((g*di,-f*di),(-f*di,e*di))
    gamma = {}
    half = I(B//2,B//2)
    for k in range(2):
        for i in range(2):
            for j in range(2):
                terms = [inv[k][l]*(m[j][l].diff(i)+m[i][l].diff(j)-m[i][j].diff(l))
                         for l in range(2)]
                gamma[k,i,j] = (terms[0]+terms[1])*half
    rr = []
    for k in range(2):
        z = gamma[k,1,1].diff(0)-gamma[k,0,1].diff(1)
        for l in range(2):
            z += gamma[l,1,1]*gamma[k,0,l]-gamma[l,0,1]*gamma[k,1,l]
        rr.append(z)
    K = (e*rr[0]+f*rr[1])*di
    a,b = K.diff(0),K.diff(1)
    S = (g*a*a-(f*a*b)*intval(2)+e*b*b)*di
    jac = a*S.diff(1)-b*S.diff(0)
    return {name:j.a[0,0] for name,j in
            [('E',e),('F',f),('G',g),('det',det),('K',K),('K_s',a),
             ('K_q',b),('S',S),('S_s',S.diff(0)),('S_q',S.diff(1)),('rankJacobian',jac)]}


def main():
    global B, IZ
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("word",type=Path)
    p.add_argument("--bits",type=int,default=192)
    p.add_argument("--expect-sha256")
    p.add_argument("--inside",nargs=2,metavar=("LEFT","RIGHT"),
                   help="require the Jacobian interval to lie strictly inside these rationals")
    args = p.parse_args()
    digest = hashlib.sha256(args.word.read_bytes()).hexdigest()
    if args.expect_sha256 and digest != args.expect_sha256:
        raise ValueError("unrecognized input SHA-256")
    if args.bits < 64:
        raise ValueError("use at least 64 enclosure bits")
    B = 1 << args.bits
    IZ = intval(0)
    with np.load(args.word,allow_pickle=False) as frozen:
        raw,den = derivative_jet(frozen)
    result = rank_invariant(raw,den)
    if args.inside:
        left,right = map(Fraction,args.inside)
        jac = result['rankJacobian']
        if not left < Fraction(jac.lo,B) <= Fraction(jac.hi,B) < right:
            raise ArithmeticError("failed requested strict rank-Jacobian enclosure")
    with localcontext() as ctx:
        ctx.prec = 26
        centers = {name:str(Decimal(v.lo+v.hi)/Decimal(2*B)) for name,v in result.items()}
    print(json.dumps(dict(sha256=digest,
        materialPoint=["pi/6","pi/8"],denominator=str(B),approximateCenters=centers,
        intervalNumerators={name:[str(v.lo),str(v.hi)] for name,v in result.items()},
        nonzero=result['rankJacobian'].lo>0 or result['rankJacobian'].hi<0)))


if __name__=="__main__":
    main()
