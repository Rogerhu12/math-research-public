#!/usr/bin/env python3
"""Certify analytic rank one for the original two conductor-24300 Gaussian-neighbor curves."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from math import isqrt
from pathlib import Path

import certify_a102_actual_conductor as interval

SCALE = interval.SCALE
TERMS = 2200
EXPECTED_DEPENDENCY = "7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5"


def coefficients(d: int) -> list[int]:
    smallest = list(range(TERMS + 1))
    for prime in range(2, isqrt(TERMS) + 1):
        if smallest[prime] == prime:
            for n in range(prime * prime, TERMS + 1, prime):
                if smallest[n] == n:
                    smallest[n] = prime
    ap = {}
    for prime in range(2, TERMS + 1):
        if smallest[prime] != prime:
            continue
        if prime in (2, 3, 5):
            ap[prime] = 0
            continue
        legendre = [-1] * prime
        legendre[0] = 0
        for y in range(1, (prime + 1) // 2):
            legendre[y * y % prime] = 1
        ap[prime] = -sum(legendre[(x**3 + d) % prime] for x in range(prime))
        assert ap[prime]**2 <= 4 * prime
    out = [0] * (TERMS + 1)
    out[1] = 1
    for n in range(2, TERMS + 1):
        prime = smallest[n]
        m = n // prime
        out[n] = ap[prime] * out[m]
        if m % prime == 0 and prime not in (2, 3, 5):
            out[n] -= prime * out[m // prime]
        assert abs(out[n]) <= 2 * n
    return out


def certify(d, label, c_lo, c_hi, grid):
    a = coefficients(d)
    fricke = (0, 0)
    derivative = (0, 0)
    for n in range(1, TERMS + 1):
        if not a[n]:
            continue
        x_lo, x_hi = n * c_lo, n * c_hi
        at_lo, at_hi = interval.exp_minus(x_lo), interval.exp_minus(x_hi)
        exp_range = (at_hi[0], at_lo[1])
        # Derivative of t*f(i*t/sqrt(N)) at t=1, with q=exp(-2*pi*t/sqrt(N)).
        corners = [value * factor for value in exp_range
                   for factor in (SCALE - x_hi, SCALE - x_lo)]
        term = (min(corners) // SCALE, interval.ceil_div(max(corners), SCALE))
        fricke = interval.add_term(fricke, a[n], 1, term)
        e1 = (interval.e1_at(x_hi, at_hi, grid)[0],
              interval.e1_at(x_lo, at_lo, grid)[1])
        derivative = interval.add_term(derivative, 2 * a[n], n, e1)
    first = TERMS + 1
    q = Fraction(interval.exp_minus(c_lo)[1], SCALE)
    first_power = Fraction(interval.exp_minus(first * c_lo)[1], SCALE)
    c_upper = Fraction(c_hi, SCALE)
    c_lower = Fraction(c_lo, SCALE)
    # For n=first+k bound |a_n|*|1-cn| by 2*n*(1+c_upper*n).
    moments = (1 / (1 - q), q / (1 - q)**2, q * (1 + q) / (1 - q)**3)
    sum_n = first * moments[0] + moments[1]
    sum_nn = first**2 * moments[0] + 2 * first * moments[1] + moments[2]
    fricke_tail = interval.scaled_fraction(
        2 * first_power * (sum_n + c_upper * sum_nn), True)
    # E1(cn) <= exp(-cn)/(cn) and |a_n| <= 2n.
    derivative_tail = interval.scaled_fraction(
        4 * first_power / (first * c_lower * (1 - q)), True)
    fricke = (fricke[0] - fricke_tail, fricke[1] + fricke_tail)
    derivative = (derivative[0] - derivative_tail, derivative[1] + derivative_tail)
    assert fricke[1] < 0 or fricke[0] > 0, (label, "Fricke derivative includes zero", fricke)
    # For global sign +1 the Fricke identity makes t*f(i*t/sqrt(N)) even in log(t).
    # A nonzero derivative forces sign -1. The Mellin integral then gives L'(1)=2*sum a_n E1(cn)/n.
    assert derivative[0] > 0, (label, "central derivative not certified positive", derivative)
    return {
        "d": d, "cremona": label, "conductor": 24300, "root_number": -1,
        "fricke_derivative": interval.enclose_text(fricke),
        "central_L_derivative": interval.enclose_text(derivative),
        "fricke_tail_upper": interval.decimal_out(fricke_tail, 50, True),
        "central_derivative_tail_upper": interval.decimal_out(derivative_tail, 50, True),
        "coefficients_sha256": hashlib.sha256(
            ",".join(map(str, a[1:])).encode()).hexdigest(),
    }


def main():
    assert hashlib.sha256(Path(interval.__file__).read_bytes()).hexdigest() == EXPECTED_DEPENDENCY
    a = interval.atan_interval(5, 80)
    b = interval.atan_interval(239, 24)
    pi_lo, pi_hi = 16 * a[0] - 4 * b[1], 16 * a[1] - 4 * b[0]
    root = isqrt(3 * SCALE**2)
    c_lo = interval.scaled_fraction(pi_lo / (45 * Fraction(root + 1, SCALE)))
    c_hi = interval.scaled_fraction(pi_hi / (45 * Fraction(root, SCALE)), True)
    assert c_hi * (TERMS + 1) <= interval.MAX_X
    grid = interval.make_e1_grid()
    output = [certify(d, label, c_lo, c_hi, grid) for d, label in (
        (405, "24300r2"), (10125, "24300t2"))]
    print(json.dumps({
        "terms": TERMS,
        "interval_primitive_sha256": EXPECTED_DEPENDENCY,
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "curves": output,
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()
