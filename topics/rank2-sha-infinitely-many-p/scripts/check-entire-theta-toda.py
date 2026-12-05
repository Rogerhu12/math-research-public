#!/usr/bin/env python3
"""Exact Toda polynomials and independent Abel jets of the three R307 sections."""

import argparse
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, gcd, isqrt
import json

B = 17
# Coefficients of 7 P_{k,17}(X), in ascending powers of X=x^3.
SOURCES = {
    "S": [-128*B**4, -80*B**3, -12*B**2, -53*B, 7],
    "H3": [7*v for v in (-2048*B**5, 12032*B**4, 8128*B**3,
                            400*B**2, -208*B, 1)],
    "H5": [7*v for v in (1024*B**5, -6784*B**4, -14912*B**3,
                            -272*B**2, 272*B, 1)],
}


def add_term(poly, power, amount):
    value = poly.get(power, 0) + amount
    if value:
        poly[power] = value
    else:
        poly.pop(power, None)


def product(left, right):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            add_term(result, i + j, a*b)
    return result


def derivative(poly):
    return {i-1: i*a for i, a in poly.items() if i}


def exact_quotient(numerator, denominator):
    remainder = numerator.copy()
    top = max(denominator)
    lc = denominator[top]
    quotient = {}
    while remainder and max(remainder) >= top:
        deg = max(remainder)
        coeff, rest = divmod(remainder[deg], lc)
        if rest:
            raise ArithmeticError("nonintegral polynomial quotient coefficient")
        shift = deg - top
        quotient[shift] = coeff
        for j, a in denominator.items():
            add_term(remainder, j + shift, -coeff*a)
    if remainder:
        raise ArithmeticError("nonzero polynomial remainder")
    return quotient


def next_toda(previous, current, n):
    first = derivative(current)
    bracket = product(current, derivative(first))
    for j, a in product(first, first).items():
        add_term(bracket, j, -a)
    numerator = {}
    for j, a in bracket.items():
        add_term(numerator, j + 3, 4*a)
        add_term(numerator, j, 4*B*a)
    for j, a in product(current, first).items():
        add_term(numerator, j + 2, 6*a)
    for j, a in product(current, current).items():
        add_term(numerator, j + 1, -34*n*a)
    return exact_quotient(numerator, previous)


def truncated_product(a, b, last):
    out = [F(0) for _ in range(last + 1)]
    for i, x in enumerate(a):
        for j in range(min(len(b), last-i+1)):
            out[i+j] += x*b[j]
    return out


def raw_jets(coefficients, max_degree):
    """Independently expand 7 S from x''=6x^2 and (log sigma)''=-x."""
    last = max_degree // 6
    w = [F(0) for _ in range(last + 1)]
    w[0] = F(1)
    if last:
        w[1] = F(-B, 7)
    for j in range(2, last + 1):
        w[j] = (6 * sum(w[i]*w[j-i] for i in range(1, j))
                / ((6*j-2)*(6*j-3)-12))
    log_sigma = [F(0)] + [-34*w[j]/((6*j)*(6*j-1)) for j in range(1,last+1)]
    exponential = [F(1)]
    for j in range(1, last + 1):
        exponential.append(sum(i*log_sigma[i]*exponential[j-i]
                               for i in range(1, j+1)) / j)
    expansion = [F(0) for _ in range(last+1)]
    power = [F(1)]
    for k in range(18):
        if k >= 2 and (k-2)%3 == 0:
            ell = (k-2)//3
            if ell < len(coefficients):
                shift = 5-ell
                terms = truncated_product(power, exponential, last)
                for j in range(last + 1 - shift):
                    expansion[j+shift] += coefficients[ell]*terms[j]
        if k < 17:
            power = truncated_product(power, w, last)
    jets = [0] * (max_degree + 1)
    for j, value in enumerate(expansion):
        raw = factorial(6*j)*value
        if raw.denominator != 1:
            raise ArithmeticError("scaled raw coefficient is not integral")
        jets[6*j] = raw.numerator
    return jets


def bareiss(matrix):
    """Fraction-free determinant, with row pivoting and verified division."""
    if not matrix:
        return 1
    a = [row.copy() for row in matrix]
    sign = previous = 1
    for k in range(len(a)-1):
        row = next((j for j in range(k,len(a)) if a[j][k]), None)
        if row is None:
            return 0
        if row != k:
            a[k], a[row] = a[row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                val, rest = divmod(pivot*a[i][j] - a[i][k]*a[k][j], previous)
                if rest:
                    raise ArithmeticError("nonexact Bareiss division")
                a[i][j] = val
        previous = pivot
    return sign*a[-1][-1]


def valuation(value, p):
    if not value:
        return None
    order = 0
    while value % p == 0:
        value //= p
        order += 1
    return order


def fingerprint(poly):
    """Canonical ascending terms, exponent/length u32 BE, then sign/magnitude."""
    digest = sha256()
    for i, a in sorted(poly.items()):
        magnitude = abs(a).to_bytes((abs(a).bit_length()+7)//8, "big")
        digest.update(i.to_bytes(4, "big"))
        digest.update(len(magnitude).to_bytes(4, "big"))
        digest.update(bytes([int(a < 0)]))
        digest.update(magnitude)
    return digest.hexdigest()


def emit(event):
    print(json.dumps(event, sort_keys=True, separators=(",", ":")), flush=True)


def inspect(source, nmax, primes):
    coeff = SOURCES[source]
    max_degree = max(6, 2*nmax-2, max(primes)+1)
    jets = raw_jets(coeff, max_degree)
    expected = (0, 5040) if source == "S" else (7, None)
    if jets[0] != expected[0] or (expected[1] is not None and jets[6] != expected[1]):
        raise ArithmeticError("incorrect R307 mass or first term")
    previous = {0: 1}
    current = {2+3*i: a for i,a in enumerate(coeff)}
    for n in range(1,nmax+1):
        degree = max(current)
        if degree > 17*n:
            raise ArithmeticError("Toda degree bound exceeded")
        jet_det = bareiss([[jets[i+j] for j in range(n)] for i in range(n)])
        if jet_det != current.get(17*n,0):
            raise ArithmeticError(f"origin determinant mismatch for {source}, N={n}")
        content = 0
        for value in current.values():
            content = gcd(content,value)
        leading = current[degree]
        emit({"type":"polynomial","source":source,"n":n,"degree":degree,
              "zero_order_at_origin":34*n-2*degree,"terms":len(current),
              "leading_sign":1 if leading>0 else -1,
              "leading_bits":abs(leading).bit_length(),"content_bits":content.bit_length(),
              "primitive_leading_bits":abs(leading//content).bit_length(),
              "v_content":[valuation(content,p) for p in primes],
              "v_primitive_leading":[valuation(leading//content,p) for p in primes],
              "sha256":fingerprint(current)})
        if n < nmax:
            previous, current = current, next_toda(previous,current,n)
    for p in primes:
        split = p%3 == 1
        degree = p-1 if split else p+1
        value = jets[degree]  # seven times the raw moment, not the Taylor coefficient
        v = valuation(value,p)
        raw_mod = value * pow(7,-1,p*p) % (p*p)
        emit({"type":"central_jet","source":source,"p":p,"split":split,"degree":degree,
              "raw_v":v,"raw_mod_p2":raw_mod,
              "raw_div_p_mod_p":raw_mod//p if raw_mod%p == 0 else None,
              "taylor_v":None if v is None else v-valuation(factorial(degree),p)})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n",type=int,default=24)
    parser.add_argument("--prime-bound",type=int,default=97)
    args = parser.parse_args()
    if args.max_n < 1 or args.prime_bound < 13:
        parser.error("require max-n >= 1 and prime-bound >= 13")
    primes = [p for p in range(11,args.prime_bound+1)
              if p!=17 and all(p%d for d in range(2,isqrt(p)+1))]
    emit({"type":"parameters","max_n":args.max_n,"prime_bound":args.prime_bound,
          "primes":primes,"source_scaling":7,"null_valuation":"infinity",
          "polynomial":"A_N=7^N F_N","curve_b":B,"origin_check":"independent Abel jets"})
    for source in SOURCES:
        inspect(source,args.max_n,primes)


if __name__ == "__main__":
    main()
