#!/usr/bin/env python3
"""Certify the two central derivatives for the quartic toric rank-one pair."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

import certify_a102_actual_conductor as interval
import certify_odd_gaussian_rank_one_twists as odd

EXPECTED_INTERVAL = "7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5"
EXPECTED_COEFFICIENT_BLOB = "6953f1b7cd1be2d162845e7f094525b6ceb846a6"


def bounds(d, conductor, label, terms, pi, grid):
    scale = interval.SCALE
    root = isqrt(conductor * scale**2)
    c_lo = interval.scaled_fraction(2 * pi[0] / Fraction(root + 1, scale))
    c_hi = interval.scaled_fraction(2 * pi[1] / Fraction(root, scale), True)
    assert c_hi * (terms + 1) <= interval.MAX_X
    assert terms <= odd.TERMS
    coefficients = odd.coefficients(d)[1:terms + 1]
    running = (0, 0)
    for n, an in enumerate(coefficients, start=1):
        if an == 0:
            continue
        lower = n * c_lo
        upper = n * c_hi
        e1_lo = interval.e1_at(upper, interval.exp_minus(upper), grid)[0]
        e1_hi = interval.e1_at(lower, interval.exp_minus(lower), grid)[1]
        running = interval.add_term(running, 2 * an, n, (e1_lo, e1_hi))
    # E1(x) <= exp(-x)/x and |a_n| <= d(n)*sqrt(n) <= 2n.
    first = terms + 1
    q_upper = Fraction(interval.exp_minus(c_lo)[1], scale)
    initial = Fraction(interval.exp_minus(first * c_lo)[1], scale)
    tail = interval.scaled_fraction(
        4 * initial / (first * Fraction(c_lo, scale) * (1 - q_upper)), True
    )
    final = (running[0] - tail, running[1] + tail)
    assert final[0] > 0, (label, final)
    return {
        "d": d, "conductor": conductor, "cremona": label, "terms": terms,
        "root_number_from_54_curve_certificate": -1,
        "central_L_derivative": interval.enclose_text(final),
        "tail_upper": interval.decimal_out(tail, 50, True),
        "coefficients_sha256": hashlib.sha256(
            ",".join(map(str, coefficients)).encode()
        ).hexdigest(),
    }


def main():
    interval_bytes = Path(interval.__file__).read_bytes()
    assert hashlib.sha256(interval_bytes).hexdigest() == EXPECTED_INTERVAL
    coeff_bytes = Path(odd.__file__).read_bytes()
    header = b"blob " + str(len(coeff_bytes)).encode("ascii") + b"\x00"
    assert hashlib.sha1(header + coeff_bytes).hexdigest() == EXPECTED_COEFFICIENT_BLOB
    a = interval.atan_interval(5, 80)
    b = interval.atan_interval(239, 24)
    pi = (16*a[0] - 4*b[1], 16*a[1] - 4*b[0])
    grid = interval.make_e1_grid()
    curves = [
        bounds(-50, 43200, "43200hn1", 2200, pi, grid),
        bounds(100, 900, "900c1", 500, pi, grid),
    ]
    print(json.dumps({
        "curves": curves,
        "interval_primitive_sha256": EXPECTED_INTERVAL,
        "coefficient_source_git_blob": EXPECTED_COEFFICIENT_BLOB,
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()
