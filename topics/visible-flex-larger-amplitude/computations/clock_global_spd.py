"""Certify global positive definiteness of the frozen finite-clock material metric.

Input comes from the public finite-clock source's NPZ writer. No initial-state
coefficient tables, optimizer, or geometry integration are used. All acceptance
checks are rational. See the mathematical derivation in global_spd() below.
"""
import argparse
import hashlib
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np


def dyadic(x):
    return Fraction.from_float(float(x))


def bernstein_controls(coefficients):
    """Integer-scaled Bernstein representation on [-1,1] of an integer polynomial."""
    c = coefficients[:]
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    d = len(c) - 1
    # Substitution x=2u-1
    a = [
        (1 << j) * sum(c[k] * math.comb(k, j) * (-1 if (k-j) % 2 else 1)
                        for k in range(j, d+1))
        for j in range(d+1)
    ]
    den = [math.comb(d,j) for j in range(d+1)]
    unit = math.lcm(*den)
    return [sum(a[j] * math.comb(i,j) * (unit // den[j]) for j in range(i+1))
            for i in range(d+1)]


def bernstein_positive(coefficients):
    """Return node count or None; a positive hull proves strict positivity."""
    stack = [(0, bernstein_controls(coefficients))]
    visited = 0
    while stack:
        depth, row = stack.pop()
        visited += 1
        if min(row) > 0:
            continue
        if min(row[0], row[-1]) <= 0 or depth >= 18:
            return None
        left = []
        right = []
        while row:
            shift = len(row)-1
            left.append(row[0] << shift)
            right.append(row[-1] << shift)
            row = [a+b for a,b in zip(row, row[1:])]
        stack.extend(((depth+1,left),(depth+1,right[::-1])))
    return visited


def chebyshev(order, second=False):
    p = [[1]]
    if order > 0:
        p.append([0, 2 if second else 1])
    while len(p) <= order:
        a, b = p[-2:]
        v = [0] + [2*x for x in b]
        for i,x in enumerate(a):
            v[i] -= x
        p.append(v)
    return p


def multiply(a,b):
    result = [0] * (len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            result[j+k] += x*y
    return result


def meridian_polynomials(r,z):
    """Return integer-scaled r(cos s) and |(r',z')|² polynomials."""
    nmax = max([0] + list(r) + list(z))
    unit = max([1] + [abs(v.denominator) for v in [*r.values(),*z.values()]])
    T, U = chebyshev(nmax), chebyshev(nmax,True)
    p, sr, cz = [[0]*(nmax+1) for _ in range(3)]
    for n,v in r.items():
        a = int(v*unit)
        for k,t in enumerate(T[n]):
            p[k] += a*t
        if n:
            for k,t in enumerate(U[n-1]):
                sr[k] += n*a*t
    for n,v in z.items():
        a = int(v*unit)
        for k,t in enumerate(T[n]):
            cz[k] += n*a*t
    aa, bb = multiply(sr,sr), multiply(cz,cz)
    e = [0]*(max(len(aa)+2,len(bb)))
    for k,t in enumerate(aa):
        e[k] += t
        e[k+2] -= t
    for k,t in enumerate(bb):
        e[k] += t
    return p,e,unit


def strict_lower_polynomial(p,unit,bound):
    c = [t*bound.denominator for t in p]
    c[0] -= bound.numerator*unit
    return bernstein_positive(c)


def global_spd(inp):
    # Gram is convex under the clock average. Rotate the tangent vectors to
    # the moving cylindrical triad first: their Gram is exactly unchanged.
    # Jensen gives P_res Gram(D) >= Gram(P_res D). Its large axisymmetric
    # part has singular values r0 and sqrt(r0'^2+z0'^2) at every meridian.
    modes, x = inp["modes"], inp["x"]
    if modes.shape != (len(x),4) or not np.issubdtype(modes.dtype,np.integer):
        raise ValueError("expected integer rows (c,n,j,k)")
    r,z = defaultdict(Fraction),defaultdict(Fraction)
    U = defaultdict(lambda: [[Fraction() for _ in range(3)] for _ in range(2)])
    tiny = Fraction()
    for row,v0 in zip(modes,x):
        v=dyadic(v0)
        if not v:
            continue
        c,n,j,k = map(int,row)
        if c not in (0,1,2) or min(n,j) < 0:
            raise ValueError("invalid cylindrical mode")
        a = abs(v)
        if j == 0 and k == 0:
            if c == 0:
                r[n] += v
            elif c == 2:
                z[n] += v
            else:
                raise ValueError("unexpected nonzero sine-zero (T) term")
        if 2*j + 4*k == 0 and (j or k):
            # Frobenius and operator norm <= sum of absolute component bounds.
            tiny += (n + 2*j + int(c != 2))*a
        w = (2*j,k)
        terms = [(w, a)] if w == (0,0) else [(w,a/2),((-w[0],-w[1]),a/2)]
        for wave,amplitude in terms:
            A = U[wave]
            A[0][c] += n*amplitude
            A[1][c] += 2*j*amplitude
            if c != 2:
                A[1][1-c] += amplitude
    # Target = P_res Gram(D) - current (4,-1) Fourier pair + literal pin.
    # For the current pair bound each complex Gram coefficient by the exact
    # convolution of uniform coefficient bounds for the actual tangent vectors.
    diff = []
    pin = inp["pin_coefficient"]
    if len(pin) != 3:
        raise ValueError("pin must have E,F,G rows")
    for i,j in ((0,0),(0,1),(1,1)):
        cur = Fraction()
        for w,A in U.items():
            B = U.get((4-w[0],-1-w[1]))
            if B is not None:
                cur += sum(A[i][c]*B[j][c] for c in range(3))
        frozen = sum(abs(dyadic(a.real))+abs(dyadic(a.imag))
                     for a in pin[len(diff)])
        diff.append(2*(cur+frozen))
    perturb = max(diff[0]+diff[1],diff[1]+diff[2])
    rp,ep,unit = meridian_polynomials(dict(r),dict(z))
    # Search simply supplies easy decimal thresholds. Every accepted bound
    # below is proved from Bernstein controls at rational subdivisions.
    accepted = None
    for i in range(15,0,-1):
        a = Fraction(i,20)
        rnodes = strict_lower_polynomial(rp,unit,a)
        if rnodes is None:
            continue
        enodes = strict_lower_polynomial(ep,unit*unit,a*a)
        if enodes is not None:
            accepted=(a,rnodes,enodes)
            break
    if accepted is None:
        raise ArithmeticError("no jointly certified positive meridian threshold")
    a,rnodes,enodes=accepted
    if a <= tiny:
        raise ArithmeticError("transported tangent perturbation exceeds meridian margin")
    lower=(a-tiny)**2-perturb
    def ceiling(v,n=9):
        scale=10**n
        return (-((-v.numerator*scale)//v.denominator), scale)
    def floor(v,n=9):
        scale=10**n
        return (v.numerator*scale//v.denominator,scale)
    print("certified min(r0,|meridian derivative|) >",a,
          "positive Bernstein nodes",rnodes,enodes)
    print("norm perturbation mean cylindrical derivative <=",ceiling(tiny))
    print("norm of removed Gram Fourier pair plus frozen pin <=",ceiling(perturb))
    print("global frozen metric eigenvalue lower bound >=",floor(lower))
    if lower <= 0:
        raise ArithmeticError("global SPD reserve nonpositive")
    return lower


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("state",type=Path)
    parser.add_argument("--expect-sha256")
    args=parser.parse_args()
    digest=hashlib.sha256(args.state.read_bytes()).hexdigest()
    if args.expect_sha256 and digest!=args.expect_sha256:
        raise ValueError("unrecognized SHA-256")
    print("input sha256",digest)
    with np.load(args.state,allow_pickle=False) as inp:
        global_spd(inp)


if __name__=="__main__":
    main()

