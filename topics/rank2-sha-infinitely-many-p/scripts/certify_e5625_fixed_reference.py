#!/usr/bin/env python3
"""Exact interval certificate for y^2=x^3+5625 at conductor 24300.

The conductor is the independently published Cremona 24300z1 model.
The Fricke fixed-point evaluation certifies the sign without a root-number
black box. A second interval certifies the resulting central L-value.
All arithmetic is integer or Fraction; no floating point is used.
"""
from __future__ import annotations
from fractions import Fraction
from math import isqrt
import hashlib
import json
import pathlib

import certify_a102_actual_conductor as interval

DEPENDENCY_SHA256 = "7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5"
SCALE = interval.SCALE
TERMS = 2500
BAD = {2, 3, 5}


def coefficients(limit: int) -> list[int]:
    spf = list(range(limit + 1))
    for p in range(2, limit + 1):
        if spf[p] == p and p*p <= limit:
            for m in range(p*p, limit + 1, p):
                if spf[m] == m:
                    spf[m] = p
    ap = {}
    for p in range(2, limit + 1):
        if spf[p] != p:
            continue
        if p in BAD:
            ap[p] = 0
            continue
        legendre = [-1]*p
        legendre[0] = 0
        for y in range(1, (p+1)//2):
            legendre[y*y % p] = 1
        ap[p] = -sum(legendre[(x*x*x+5625) % p] for x in range(p))
        assert ap[p]*ap[p] <= 4*p
    a = [0]*(limit+1)
    a[1] = 1
    for n in range(2, limit+1):
        p = spf[n]
        m = n//p
        a[n] = ap[p]*a[m]
        if m % p == 0 and p not in BAD:
            a[n] -= p*a[m//p]
        assert abs(a[n]) <= 2*n
    return a


def main() -> None:
    dependency_bytes = pathlib.Path(interval.__file__).read_bytes()
    dependency_hash = hashlib.sha256(dependency_bytes).hexdigest()
    assert dependency_hash == DEPENDENCY_SHA256, "Interval dependency changed."
    a5 = interval.atan_interval(5, 80)
    a239 = interval.atan_interval(239, 24)
    pi_lo = 16*a5[0]-4*a239[1]
    pi_hi = 16*a5[1]-4*a239[0]
    sqrt3_scaled = isqrt(3*SCALE*SCALE)
    assert sqrt3_scaled**2 < 3*SCALE*SCALE < (sqrt3_scaled+1)**2
    sqrt3_lo = Fraction(sqrt3_scaled, SCALE)
    sqrt3_hi = Fraction(sqrt3_scaled+1, SCALE)
    # sqrt(24300)=90*sqrt(3), c=2*pi/sqrt(24300).
    c_lo = interval.scaled_fraction(pi_lo/(45*sqrt3_hi))
    c_hi = interval.scaled_fraction(pi_hi/(45*sqrt3_lo), True)
    assert c_hi*(TERMS+1) < interval.MAX_X
    a = coefficients(TERMS)
    fricke_fixed = (0, 0)
    central = (0, 0)
    for n in range(1, TERMS+1):
        if a[n] == 0:
            continue
        exp_hi_arg = interval.exp_minus(c_hi*n)
        exp_lo_arg = interval.exp_minus(c_lo*n)
        exponential = (exp_hi_arg[0], exp_lo_arg[1])
        fricke_fixed = interval.add_term(fricke_fixed, a[n], 1, exponential)
        central = interval.add_term(central, 2*a[n], n, exponential)
    # Hasse + multiplicativity give |a_n| <= d(n)*sqrt(n) <= 2*n.
    q_hi = interval.exp_minus(c_lo)[1]
    first_tail_hi = interval.exp_minus(c_lo*(TERMS+1))[1]
    denominator = SCALE-q_hi
    central_tail = interval.ceil_div(4*first_tail_hi*SCALE, denominator)
    fricke_tail = (
        interval.ceil_div(2*(TERMS+1)*first_tail_hi*SCALE, denominator)
        + interval.ceil_div(2*first_tail_hi*q_hi*SCALE, denominator**2)
    )
    fricke_fixed = (fricke_fixed[0]-fricke_tail, fricke_fixed[1]+fricke_tail)
    central = (central[0]-central_tail, central[1]+central_tail)
    assert fricke_fixed[0] > 0, "Fricke fixed-point interval did not exclude zero."
    assert central[0] > 0, "Central-value interval did not exclude zero."
    result = {
        "curve": "y^2=x^3+5625",
        "cremona_label": "24300z1",
        "conductor": 24300,
        "conductor_input": "Cremona ecdata allbsd.20000-29999, model [0,0,0,0,5625]",
        "bad_additive_primes": sorted(BAD),
        "sqrt_conductor": "90*sqrt(3)",
        "terms": TERMS,
        "fixed_point_scale": str(SCALE),
        "exponential_taylor_terms": interval.EXP_TERMS,
        "fricke_fixed_point_interval": interval.enclose_text(fricke_fixed),
        "central_L_value_interval": interval.enclose_text(central),
        "fricke_fixed_point_scaled_integers": [str(x) for x in fricke_fixed],
        "central_L_value_scaled_integers": [str(x) for x in central],
        "fricke_tail_upper": interval.decimal_out(fricke_tail, 50, True),
        "central_tail_upper": interval.decimal_out(central_tail, 50, True),
        "program_sha256": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
        "interval_dependency_sha256": dependency_hash,
        "coefficient_sha256": hashlib.sha256(",".join(map(str,a[1:])).encode()).hexdigest(),
        "root_number": 1,
        "conclusion": "f(i/sqrt(N))>0 forces sign +1; the complete central L-value is positive.",
    }
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
