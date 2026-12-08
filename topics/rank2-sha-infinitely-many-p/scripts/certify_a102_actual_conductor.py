#!/usr/bin/env python3
"""Integer interval certificate for y^2=x^3-102*x, conductor 665856.

No floating point or external numerical package is used.  Every interval [l,u]
represents [l/10^80,u/10^80].  The exponential is enclosed by a positive Taylor
series at x/1024, its positive remainder, reciprocal, and ten squarings.
For E1 use 1/b <= 1/t <= 1/a on each geometric grid cell [a,b], integrate
exp(-t) exactly with the preceding interval routine, and bound the final tail.
This independently reproduces the actual-conductor row, without reconstructing
the earlier multi-conductor program from an unavailable working directory.
"""
from __future__ import annotations
from bisect import bisect_left
from fractions import Fraction
import hashlib
import json
import pathlib

SCALE = 10**80
TERMS = 6000
EXP_TERMS = 80
MAX_X = 120 * SCALE
BAD = {2, 3, 17}

def ceil_div(a: int, b: int) -> int:
    assert b > 0
    return -((-a) // b)

def atan_interval(a: int, count: int) -> tuple[Fraction, Fraction]:
    total = sum((Fraction((-1)**k, (2*k+1)*a**(2*k+1))
                 for k in range(count)), Fraction(0))
    other = total + Fraction((-1)**count, (2*count+1)*a**(2*count+1))
    return min(total, other), max(total, other)

def scaled_fraction(x: Fraction, upper: bool = False) -> int:
    numerator = x.numerator * SCALE
    return ceil_div(numerator, x.denominator) if upper else numerator // x.denominator

def exp_minus(x: int) -> tuple[int, int]:
    """Enclose exp(-x/SCALE); all division is outward integer rounding."""
    assert 0 <= x <= MAX_X
    if x == 0:
        return SCALE, SCALE
    # u=x/(1024*SCALE) < 1/8. The positive tail after term 80 is
    # at most twice term 81, since all successive ratios are below 1/2.
    term_lo = term_hi = SCALE
    total_lo = total_hi = SCALE
    for n in range(1, EXP_TERMS + 1):
        den = 1024 * SCALE * n
        term_lo = term_lo * x // den
        term_hi = ceil_div(term_hi * x, den)
        total_lo += term_lo
        total_hi += term_hi
    next_hi = ceil_div(term_hi * x, 1024 * SCALE * (EXP_TERMS + 1))
    total_hi += 2 * next_hi
    lo = SCALE * SCALE // total_hi
    hi = ceil_div(SCALE * SCALE, total_lo)
    for _ in range(10):
        lo = lo * lo // SCALE
        hi = ceil_div(hi * hi, SCALE)
    return max(0, lo), min(SCALE, hi)

def coefficients(limit: int) -> list[int]:
    spf = list(range(limit + 1))
    for p in range(2, limit + 1):
        if spf[p] == p and p * p <= limit:
            for m in range(p * p, limit + 1, p):
                if spf[m] == m:
                    spf[m] = p
    ap: dict[int, int] = {}
    for p in range(2, limit + 1):
        if spf[p] != p:
            continue
        if p in BAD:
            ap[p] = 0
            continue
        legendre = [-1] * p
        legendre[0] = 0
        for y in range(1, (p+1)//2):
            legendre[y*y % p] = 1
        ap[p] = -sum(legendre[(x*x*x - 102*x) % p] for x in range(p))
        assert ap[p]*ap[p] <= 4*p
    a = [0] * (limit + 1)
    a[1] = 1
    for n in range(2, limit + 1):
        p = spf[n]
        m = n // p
        a[n] = ap[p] * a[m]
        if m % p == 0 and p not in BAD:
            a[n] -= p * a[m//p]
        assert abs(a[n]) <= 2*n
    return a

def make_e1_grid():
    nodes = [SCALE//1024]
    while nodes[-1] < MAX_X:
        nodes.append(min(MAX_X, ceil_div(1001*nodes[-1], 1000)))
    exps = [exp_minus(x) for x in nodes]
    lowers = [0] * len(nodes)
    uppers = [0] * len(nodes)
    # Integral from T to infinity <= exp(-T)/T.
    uppers[-1] = ceil_div(exps[-1][1] * SCALE, nodes[-1])
    for i in range(len(nodes)-2, -1, -1):
        a, b = nodes[i], nodes[i+1]
        mass_lo = max(0, exps[i][0] - exps[i+1][1])
        mass_hi = exps[i][1] - exps[i+1][0]
        lowers[i] = lowers[i+1] + mass_lo*SCALE//b
        uppers[i] = uppers[i+1] + ceil_div(mass_hi*SCALE, a)
    return nodes, exps, lowers, uppers

def e1_at(x: int, ex: tuple[int, int], grid) -> tuple[int, int]:
    nodes, exps, lowers, uppers = grid
    assert nodes[0] <= x <= nodes[-1]
    j = bisect_left(nodes, x)
    if nodes[j] == x:
        return lowers[j], uppers[j]
    b = nodes[j]
    mass_lo = max(0, ex[0] - exps[j][1])
    mass_hi = ex[1] - exps[j][0]
    return (lowers[j] + mass_lo*SCALE//b,
            uppers[j] + ceil_div(mass_hi*SCALE, x))

def add_term(total: tuple[int, int], coefficient: int, denominator: int,
             interval: tuple[int, int]) -> tuple[int, int]:
    l, u = interval
    if coefficient < 0:
        l, u = u, l
    return (total[0] + coefficient*l//denominator,
            total[1] + ceil_div(coefficient*u, denominator))

def decimal_out(x: int, places: int, upper: bool) -> str:
    factor = 10**places
    n = ceil_div(x*factor, SCALE) if upper else x*factor//SCALE
    sign = "-" if n < 0 else ""
    n = abs(n)
    return sign + str(n//factor) + "." + str(n%factor).zfill(places)

def enclose_text(iv: tuple[int,int], places: int = 12) -> list[str]:
    return [decimal_out(iv[0], places, False), decimal_out(iv[1], places, True)]

def main():
    a5 = atan_interval(5, 80)
    a239 = atan_interval(239, 24)
    pi_lo = 16*a5[0] - 4*a239[1]
    pi_hi = 16*a5[1] - 4*a239[0]
    assert Fraction(314159,100000) < pi_lo < pi_hi < Fraction(314160,100000)
    # sqrt(665856)=816, so c=2*pi/816=pi/408 exactly.
    c_lo = scaled_fraction(pi_lo / 408)
    c_hi = scaled_fraction(pi_hi / 408, True)
    assert c_hi*(TERMS+1) < MAX_X
    a = coefficients(TERMS)
    grid = make_e1_grid()
    even = (0, 0)
    odd = (0, 0)
    for n in range(1, TERMS+1):
        if not a[n]:
            continue
        x_lo, x_hi = c_lo*n, c_hi*n
        at_lo, at_hi = exp_minus(x_lo), exp_minus(x_hi)
        exponential = (at_hi[0], at_lo[1])
        e1 = (e1_at(x_hi, at_hi, grid)[0],
              e1_at(x_lo, at_lo, grid)[1])
        even = add_term(even, 2*a[n], n, exponential)
        odd = add_term(odd, 2*a[n], n, e1)
    # |a_n|<=d(n)*sqrt(n)<=2*n and E1(c*n)<=exp(-c*n)/(c*n).
    q_hi = exp_minus(c_lo)[1]
    first_tail_hi = exp_minus(c_lo*(TERMS+1))[1]
    even_tail = ceil_div(4*first_tail_hi*SCALE, SCALE-q_hi)
    odd_tail = ceil_div(even_tail*SCALE, c_lo*(TERMS+1))
    even = (even[0]-even_tail, even[1]+even_tail)
    odd = (odd[0]-odd_tail, odd[1]+odd_tail)
    assert even[0] > 0 and odd[0] > 0
    result = {
        "curve": "y^2=x^3-102*x",
        "conductor": 665856,
        "sqrt_conductor": 816,
        "terms": TERMS,
        "fixed_point_scale": str(SCALE),
        "exponential_taylor_terms": EXP_TERMS,
        "e1_grid_ratio": "1001/1000 rounded upwards in fixed point",
        "e1_grid_size": len(grid[0]),
        "e1_grid_end": 120,
        "even_sign_expression": enclose_text(even),
        "odd_sign_derivative_expression": enclose_text(odd),
        "even_sign_interval_scaled_integers": [str(x) for x in even],
        "odd_sign_interval_scaled_integers": [str(x) for x in odd],
        "even_tail_upper": decimal_out(even_tail, 30, True),
        "odd_tail_upper": decimal_out(odd_tail, 30, True),
        "coefficient_sha256": hashlib.sha256(
            ",".join(map(str,a[1:])).encode()).hexdigest(),
        "program_sha256": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
        "conclusion": "Both rigorous lower bounds are positive."
    }
    print(json.dumps(result, indent=2), flush=True)

if __name__ == "__main__":
    main()
