#!/usr/bin/env python3
"""Exact finite Smith calculations for the original fixed Euler kernels.

Executed only in GitHub Actions.  The input is the complete degree-90
E_225 section, not a surrogate period.  These finite calculations do not
assert an asymptotic denominator bound or assume any bad-prime condition.
Sources: the fixed degree-fourteen polynomial note and the fixed even
Euler-operator note of 2026-12-09 in this topic.
"""
from fractions import Fraction as F
from math import factorial
from collections import Counter
from pathlib import Path
import argparse
import json
import time

def mul(a, b, n):
    out = [F(0) for _ in range(n + 1)]
    for i, x in enumerate(a[:n + 1]):
        if not x:
            continue
        for j, y in enumerate(b[:n + 1 - i]):
            if y:
                out[i + j] += x * y
    return out

def inv(a, n):
    assert a[0]
    out = [F(1) / a[0]] + [F(0)] * n
    for j in range(1, n + 1):
        out[j] = -sum((a[i] * out[j-i] for i in range(1, min(j, len(a)-1)+1)), F(0)) / a[0]
    return out

def power(a, k, n):
    if k < 0:
        return power(inv(a, n), -k, n)
    out = [F(1)] + [F(0)] * n
    base = list(a[:n+1]) + [F(0)] * max(0, n+1-len(a))
    while k:
        if k & 1:
            out = mul(out, base, n)
        k //= 2
        if k:
            base = mul(base, base, n)
    return out

def poly_mul(a, b):
    return mul(a, b, len(a)+len(b)-2)

def original_polynomial(n):
    sq = poly_mul([1,1], [1,1])
    a = [32*x for x in poly_mul(sq, [-8,20,1])]
    b = [27*x for x in poly_mul([0,1], power([4,1], 3, 3))]
    b5 = [a[i]-b[i] for i in range(5)]
    p = [F(1)]
    for factor in ([0,1], [1,1], [64,-16,1], [4,1],
                   [64,48,-96,1], b5, [16,-4,7]):
        p = poly_mul(p, factor)
    assert len(p) == 15 and p[-1] == 35 and p[1] == -(2**26)
    out = [F(0)] * (n+1)
    for i, value in enumerate(p):
        if 0 <= 15-i <= n:
            out[15-i] = value
    assert out[0] == 0 and out[1] == 35
    return out

def theta_coefficients(n):
    # s=w^6, w=x^{-1/2}; z=w V, dz=D dw, sigma=w L.
    D = [F(1)]
    for j in range(1, n+1):
        D.append(D[-1] * F(1-2*j, 2*j))
    V = [D[j] / (6*j+1) for j in range(n+1)]
    H = [-D[j] / (6*j-1) for j in range(n+1)]
    DH = mul(D, H, n)
    L90 = [F(1)] + [F(0)]*n
    for j in range(1, n+1):
        L90[j] = F(15,j) * sum((DH[k]*L90[j-k] for k in range(1,j+1)), F(0))
    Vinv = inv(V, n)
    base = mul(mul(mul(original_polynomial(n), L90, n), D, n), Vinv, n)
    step = power(Vinv, 6, n)
    powers = [F(1)] + [F(0)]*n
    y = {0:F(0)}
    u = {0:F(0)}
    norm = F(35**2 * factorial(6), 540**6)
    for j in range(1,n+1):
        powers = mul(powers, step, n)
        ordinary = sum((base[i]*powers[j-i] for i in range(j+1)), F(0))
        k = 6*j
        u[k] = factorial(k)*ordinary
        y[k] = F(factorial(k), 540**k) * ordinary**2 / norm
    assert u[6] == 35*factorial(6) and y[6] == 1
    return y, u

def gauss(a, b, c, n):
    out = [F(1)]
    for i in range(1,n+1):
        out.append(out[-1]*(a+i-1)*(b+i-1)/((c+i-1)*i))
    return out

def original_kernels(n):
    jmax = (n+2)//2
    y, u = theta_coefficients(jmax)
    print("THETA_READY", jmax, flush=True)
    A = gauss(F(1,12), F(7,12), F(2,3), n)
    B = gauss(F(5,12), F(11,12), F(4,3), n)
    step = power(mul(B, inv(A,n), n), 6, n)
    powers = [F(1)] + [F(0)]*n
    even = [F(0)]*(n+1)
    plus = [F(0)]*(n+1)
    minus = [F(0)]*(n+1)
    x0 = F(-4,27)
    for j in range(1,jmax+1):
        shift = 2*j-2
        powers = mul(powers, step, n-shift)
        k = 6*j
        scalar = y[k] * x0**(-2*j)
        for i, value in enumerate(powers):
            even[shift+i] += scalar*value/(k*k-1)**6
            plus[shift+i] += scalar*value/(k-1)
            minus[shift+i] += scalar*value/(k+1)
        if j % 8 == 0:
            print("COMPOSITION", j, jmax, flush=True)
    W = [F(1)]*(n+1)
    hplus = mul(W, power(B,-2,n), n)
    hminus = mul(W, power(A,-2,n), n)
    plus = [x0*x0*x for x in mul(hplus,plus,n)]
    minus = [x0*x0*x for x in mul(hminus,minus,n)]
    assert plus[0] == F(1,5) and minus[0] == F(1,7)
    assert even[0] == x0**(-2)/35**6
    return {"B_even_6":even, "P1_plus":plus, "P1_minus":minus}, y, u

def vp_int(a,p):
    if a == 0:
        raise ValueError("valuation of zero requires a precision")
    a=abs(a)
    v=0
    while a % p == 0:
        a//=p
        v+=1
    return v

def vp_rat(a,p):
    return None if not a else vp_int(a.numerator,p)-vp_int(a.denominator,p)

def smith_exponents(coeffs, m, p, precision):
    # Work with the exact rational matrix, reduced after one common scaling.
    vals = [vp_rat(x,p) for x in coeffs[:2*m-1] if x]
    scale = max(0,-min(vals))
    modulus = p**precision
    residues=[]
    for value in coeffs[:2*m-1]:
        if not value:
            residues.append(0)
            continue
        vn=vp_int(value.numerator,p)
        vd=vp_int(value.denominator,p)
        degree=scale+vn-vd
        assert degree >= 0
        unitn=value.numerator//p**vn
        unitd=value.denominator//p**vd
        residues.append((unitn*pow(unitd,-1,modulus)*pow(p,degree,modulus))%modulus)
    matrix=[[residues[i+j] for j in range(m)] for i in range(m)]
    offset=0
    exponents=[]
    for k in range(m):
        best=None
        for i in range(k,m):
            for j in range(k,m):
                value=matrix[i][j]%modulus
                if value:
                    v=vp_int(value,p)
                    if best is None or v<best[0]:
                        best=(v,i,j)
                        if v==0:
                            break
            if best is not None and best[0]==0:
                break
        if best is None:
            raise ArithmeticError(f"insufficient precision or a singular matrix: p={p}, m={m}, pivot={k}")
        v,i,j=best
        if v:
            divisor=p**v
            for a in range(k,m):
                for b in range(k,m):
                    assert matrix[a][b] % divisor == 0
                    matrix[a][b]=(matrix[a][b]//divisor)%(modulus//divisor)
            modulus//=divisor
            offset+=v
        matrix[k],matrix[i]=matrix[i],matrix[k]
        for row in matrix:
            row[k],row[j]=row[j],row[k]
        pivot_inverse=pow(matrix[k][k],-1,modulus)
        for a in range(k+1,m):
            factor=matrix[a][k]*pivot_inverse%modulus
            for b in range(k+1,m):
                matrix[a][b]=(matrix[a][b]-factor*matrix[k][b])%modulus
            matrix[a][k]=0
        exponents.append(offset-scale)
    assert exponents == sorted(exponents)
    return exponents

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--max-size",type=int,default=48)
    parser.add_argument("--precision",type=int,default=160)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if args.max_size < 16:
        raise ValueError("the fixed polynomial must be included completely")
    sizes=[m for m in (8,12,16,24,32,40,48) if m<=args.max_size]
    if args.max_size not in sizes:
        sizes.append(args.max_size)
    start=time.monotonic()
    kernels,y,u=original_kernels(2*args.max_size-2)
    rows=[]
    for p in (17,19,23,31):
        eps=1 if p%3==2 else -1
        h=(p+eps)//3
        native="P1_plus" if eps==1 else "P1_minus"
        r=p+eps
        print("NATIVE_VALUATIONS",p,r,vp_rat(u[r],p),vp_rat(y[r],p),flush=True)
        for m in sizes:
            for name in ("B_even_6",native):
                exponents=smith_exponents(kernels[name],m,p,args.precision)
                row={"p":p,"m":m,"kernel":name,"det_valuation":sum(exponents),
                     "negative_length":sum(max(0,-e) for e in exponents),
                     "positive_length":sum(max(0,e) for e in exponents),
                     "exponents":[[e,n] for e,n in sorted(Counter(exponents).items())]}
                if name==native and p>17 and m>=2*h:
                    q,b=divmod(2*m-h-1,h)
                    expected=[-q-1]*b+[-q]*(h-b)
                    assert exponents[:h]==expected, (row,expected)
                    row["first_pole_lattice_checked"]=True
                rows.append(row)
                print("SMITH",json.dumps(row,sort_keys=True),flush=True)
    result={"source":"complete degree-90 E225 theta section and fixed v-coordinate",
            "scope":"finite exact Smith data only; no asymptotic or bad-prime conclusion",
            "max_size":args.max_size,"modular_precision":args.precision,"rows":rows,
            "elapsed_seconds":time.monotonic()-start}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print("CERTIFICATE_COMPLETE",len(rows),result["elapsed_seconds"],flush=True)

if __name__=="__main__":
    main()
