"""Enclose the true arclength radius of the R1312 cylindrical waist.

The physical quadrant has Y=sum a_k sin(ku), Z=sum b_k cos(ku), x=0.
Its normalized perimeter is r=(2/pi) integral_0^{pi/2} sqrt(S) du with
S=Y_u^2+Z_u^2. The product-to-sum identity gives the rational cosine
coefficients below. Only even coefficients occur, hence the same function
is a polynomial sum g_{2j} T_j(x) in x=cos(2u). On [-1,1],
|T'_j|<=j^2 follows from |sin(jv)|<=j|sin(v)|. The nearest of 257
uniform x nodes is within 1/256, giving the global positive speed floor.

Put f=sqrt(S). For j>0 the coefficient of order j in f^2 gives
2 f f^(j)/j! = S^(j)/j! - sum_{i=1}^{j-1} f^(i)f^(j-i)/(i!(j-i)!).
Taking absolute values and the speed floor bounds every displayed F[j].
A length h interval therefore has 12-node Gauss *average* error at most
h^24 F[24]/(25*binom(24,12)^2). Indeed the Hermite interpolant agreeing in
value and derivative at the 12 Gaussian nodes has error bounded pointwise
by sup |f^(24)| times their monic nodal polynomial squared /24!. Its
degree is at most 23, where quadrature is exact. The squared monic
shifted-Legendre polynomial on [0,1] has integral 1/(25*binom(24,12)^2).
All 64 true quadrant panels have h=pi/128<22/(7*128); the same analytic
bound applies to the two half-panels on every final partial subarc.

Legendre roots are isolated by exact opposite rational signs and bisection.
The 12 disjoint intervals exhaust all roots by degree. The exact Gaussian
weight is 2/((1-x^2)P'_12(x)^2). All nodes, weights, arguments, cosines,
squares, roots and sums in the independent integral are outward intervals.
The final mpmath endpoint mantissas and exponents are converted to exact
rationals before adding the analytic truncation error. The binary64 radius
reported by the material chart is evaluated against this true interval.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import comb,factorial
from pathlib import Path
from mpmath import iv

HARD='10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f'


def value(p,x):
    out=0
    for a in reversed(p):out=out*x+a
    return out


def interval(q):
    return iv.mpf(q.numerator)/q.denominator


def exact_endpoint(data):
    sign,mantissa,exponent,_=data
    return (-1)**sign*Q(mantissa)*Q(2)**exponent


def quadrature():
    a,b=[Q(1)],[Q(0),Q(1)]
    for n in range(1,12):
        c=[Q(0)]+[(2*n+1)*x for x in b]
        for j,x in enumerate(a):c[j]-=n*x
        a,b=b,[x/(n+1) for x in c]
    dp=[interval(i*x) for i,x in enumerate(b) if i]
    nodes=[]
    for j in range(-128,128):
        l,r=Q(j,128),Q(j+1,128);vl,vr=value(b,l),value(b,r)
        if not vl or not vr:raise ArithmeticError('root at dyadic endpoint')
        if (vl>0)==(vr>0):continue
        for _ in range(104):
            m=(l+r)/2
            if (value(b,m)>0)==(vl>0):l=m
            else:r=m
        x=iv.mpf([interval(l).a,interval(r).b])
        den=(1-x**2)*value(dp,x)**2
        if den.a<=0:raise ArithmeticError('uncertain positive Gaussian weight')
        nodes.append((x,2/den))
    if len(nodes)!=12 or any(a[0].b>=b[0].a for a,b in zip(nodes,nodes[1:])):
        raise ArithmeticError('did not isolate all 12 Gaussian roots')
    return nodes


def speed_squared(path):
    data=path.read_bytes()
    if sha256(data).hexdigest()!=HARD:raise ValueError('wrong R1312 physical patch')
    xyz=json.loads(data)['pieces'][0]['coefficients'][0]
    if any(map(Q,xyz[0])):raise ValueError('waist is not in x=0')
    a,b=[list(map(Q,c)) for c in xyz[1:]];n=len(a);g=[Q(0)]*(2*n-1)
    for i in range(1,n):
        for j in range(1,n):
            c=i*j*a[i]*a[j]/2;s=i*j*b[i]*b[j]/2
            g[i+j]+=c-s;g[abs(i-j)]+=c+s
    if any(g[1::2]):raise ValueError('unexpected odd speed harmonic')
    return g


def enclosure(path):
    iv.dps=40
    g=speed_squared(path)
    def cheb(x):
        a,b=Q(1),x;out=g[0]
        for c in g[2::2]:
            out+=c*b;a,b=b,2*x*b-a
        return out
    lower=min(cheb(Q(i,128)) for i in range(-128,129))-sum(j*j*abs(a) for j,a in enumerate(g[::2]))/256
    m=Q(9,16)
    if lower<=m*m:raise ArithmeticError('unverified speed floor')
    bound=[None]
    for j in range(1,25):
        s=sum(abs(a)*k**j for k,a in enumerate(g))/factorial(j)
        bound.append((s+sum(bound[i]*bound[j-i] for i in range(1,j)))/(2*m))
    trunc=(Q(22,7*128))**24*bound[-1]/(25*comb(24,12)**2)
    C=[(k,interval(a)) for k,a in enumerate(g) if a];quad=quadrature();total=iv.mpf(0)
    for j in range(64):
        for x,w in quad:
            u=iv.pi*(2*j+1+x)/256
            total+=w*iv.sqrt(sum(a*iv.cos(k*u) for k,a in C))/128
    a,b=map(exact_endpoint,total._mpi_);scale=10**21
    lo=Q(((a-trunc)*scale).__floor__(),scale);hi=Q(((b+trunc)*scale).__ceil__(),scale)
    computed=Q.from_float(.8590125446526646)
    budget=max(abs(computed-lo),abs(computed-hi))
    if budget>=Q(203,10**18):raise ArithmeticError('binary64 calibration discrepancy')
    return dict(physical_sha256=HARD,panels=64,gaussian_order=12,precision=iv.dps,
        speed_squared_lower=str(lower),derivative24_over_factorial_upper=str(bound[-1]),
        analytic_quadrature_average_error_upper=str(trunc),radius=[str(lo),str(hi)],
        binary64_radius_hex=float(computed).hex(),binary64_absolute_error_upper=str(budget))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('collar',type=Path)
    print(json.dumps(enclosure(parser.parse_args().collar)))
