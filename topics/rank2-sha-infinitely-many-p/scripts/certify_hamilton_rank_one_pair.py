#!/usr/bin/env python3
"""Certify the two rank-one curves in the odd Hamilton test by rational enclosures."""

from fractions import Fraction
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import subprocess

import certify_a102_actual_conductor as iv


TERMS = 700
CASES = ((5, 2700), (18000, 6075))
INTERVAL_HASH = "7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5"


def tate_data(d):
    # PARI's conductor and coefficients use the minimal curve, including the
    # good prime 2 of E_18000. The nonminimal short equation is the input only.
    program = f"""
E=ellminimalmodel(ellinit([0,0,0,0,{d}]));
print(vector(5,i,E[i]));
print(ellglobalred(E)[1]);
print(ellan(E,{TERMS}));
quit;
"""
    run = subprocess.run(["gp", "-qf"], input=program, text=True,
                         capture_output=True, check=True)
    assert not run.stderr, run.stderr
    model, conductor, coefficients = map(json.loads, run.stdout.splitlines())
    assert len(coefficients) == TERMS and coefficients[0] == 1
    assert all(isinstance(a, int) and abs(a) <= 2*n
               for n, a in enumerate(coefficients, 1))
    return model, conductor, coefficients


def certify(d, expected_conductor, pi, grid):
    model, conductor, coeffs = tate_data(d)
    assert conductor == expected_conductor
    scale = iv.SCALE
    sqrt_n = isqrt(conductor * scale**2)
    c_lo = iv.scaled_fraction(2 * pi[0] * scale / (sqrt_n + 1))
    c_hi = iv.scaled_fraction(2 * pi[1] * scale / sqrt_n, True)
    assert c_hi * (TERMS + 1) < iv.MAX_X
    fricke = (0, 0)
    derivative = (0, 0)
    for n, a in enumerate(coeffs, 1):
        if not a:
            continue
        lo, hi = n*c_lo, n*c_hi
        lower_x, upper_x = iv.exp_minus(lo), iv.exp_minus(hi)
        exp_range = (upper_x[0], lower_x[1])
        corners = [value * factor for value in exp_range
                   for factor in (scale - hi, scale - lo)]
        term = (min(corners) // scale, iv.ceil_div(max(corners), scale))
        fricke = iv.add_term(fricke, a, 1, term)
        e1 = (iv.e1_at(hi, upper_x, grid)[0], iv.e1_at(lo, lower_x, grid)[1])
        derivative = iv.add_term(derivative, 2*a, n, e1)

    first = TERMS + 1
    q = Fraction(iv.exp_minus(c_lo)[1], scale)
    q_first = Fraction(iv.exp_minus(first*c_lo)[1], scale)
    geom = 1 / (1 - q)
    moment1 = q * geom**2
    moment2 = q * (1 + q) * geom**3
    sum_n = first*geom + moment1
    sum_nn = first**2*geom + 2*first*moment1 + moment2
    # |a_n|<=2n, |1-cn|<=1+cn, E1(cn)<=exp(-cn)/(cn).
    fricke_tail = iv.scaled_fraction(
        2*q_first*(sum_n + Fraction(c_hi, scale)*sum_nn), True)
    derivative_tail = iv.scaled_fraction(
        4*q_first*geom/(first*Fraction(c_lo, scale)), True)
    fricke = (fricke[0] - fricke_tail, fricke[1] + fricke_tail)
    derivative = (derivative[0] - derivative_tail, derivative[1] + derivative_tail)
    # If the sign is positive, the derivative of t f(it/sqrt(N)) at 1 is zero.
    assert fricke[1] < 0 or fricke[0] > 0, (d, "Fricke sign undetermined", fricke)
    # Under the resulting negative sign the split Mellin formula gives L'(1).
    assert derivative[0] > 0, (d, "central derivative undetermined", derivative)
    return {
        "d": d, "minimal_model": model, "conductor": conductor, "root_number": -1,
        "fricke_derivative": iv.enclose_text(fricke),
        "central_L_derivative": iv.enclose_text(derivative),
        "fricke_tail_upper": iv.decimal_out(fricke_tail, 40, True),
        "central_derivative_tail_upper": iv.decimal_out(derivative_tail, 40, True),
        "coefficients_sha256": sha256(",".join(map(str, coeffs)).encode()).hexdigest(),
    }


def main():
    assert sha256(Path(iv.__file__).read_bytes()).hexdigest() == INTERVAL_HASH
    a = iv.atan_interval(5, 80)
    b = iv.atan_interval(239, 24)
    pi = (16*a[0] - 4*b[1], 16*a[1] - 4*b[0])
    grid = iv.make_e1_grid()
    result = {
        "terms": TERMS, "interval_library_sha256": INTERVAL_HASH,
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "curves": [certify(d, conductor, pi, grid) for d, conductor in CASES],
    }
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
