#!/usr/bin/env python3
"""Certify the central value of the other even Hamilton companion, E_50000."""

from fractions import Fraction
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import subprocess

import certify_a102_actual_conductor as iv


INTERVAL_SHA = "7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5"
TERMS = 350
PARI = f"""
E=ellminimalmodel(ellinit([0,0,0,0,50000]));
print(vector(5,i,E[i]));
print(ellglobalred(E)[1]);
print(ellrootno(E));
print(ellan(E,{TERMS}));
A=msfromell(E,1);
print(mseval(A[1],A[2],[oo,0]));
quit;
"""


def main():
    assert sha256(Path(iv.__file__).read_bytes()).hexdigest() == INTERVAL_SHA
    run = subprocess.run(["gp", "-qf", "-s", "256M"], input=PARI, text=True,
                         capture_output=True, check=True)
    assert not run.stderr.strip(), run.stderr
    model, conductor, sign, an, symbol = run.stdout.splitlines()
    model = json.loads(model)
    conductor = int(conductor)
    sign = int(sign)
    an = json.loads(an)
    symbol = Fraction(symbol.strip())
    assert conductor == 675 and model == [0, 0, 1, 0, 781]
    assert len(an) == TERMS and an[0] == 1 and sign in (-1, 1)
    assert all(isinstance(a, int) and abs(a) <= 2*n for n,a in enumerate(an, 1))
    result = {
        "coefficient": 50000, "model": model, "conductor": conductor,
        "root_number": sign, "real_modular_symbol_infinity_to_zero": str(symbol),
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "kernel_sha256": INTERVAL_SHA,
        "coefficients_sha256": sha256(",".join(map(str, an)).encode()).hexdigest(),
    }
    if sign == -1:
        assert symbol == 0
        result["L_at_one"] = "zero by the functional equation"
    else:
        a, b = iv.atan_interval(5, 80), iv.atan_interval(239, 24)
        pi = (16*a[0] - 4*b[1], 16*a[1] - 4*b[0])
        scale = iv.SCALE
        root = isqrt(conductor*scale**2)
        c_lo = iv.scaled_fraction(2*pi[0]*scale/(root+1))
        c_hi = iv.scaled_fraction(2*pi[1]*scale/root, True)
        assert (TERMS+1)*c_hi < iv.MAX_X
        total = (0, 0)
        for n, coefficient in enumerate(an, 1):
            exp_range = (iv.exp_minus(n*c_hi)[0], iv.exp_minus(n*c_lo)[1])
            total = iv.add_term(total, 2*coefficient, n, exp_range)
        q = Fraction(iv.exp_minus(c_lo)[1], scale)
        q_first = Fraction(iv.exp_minus((TERMS+1)*c_lo)[1], scale)
        tail = iv.scaled_fraction(4*q_first/(1-q), True)
        enclosure = (total[0]-tail, total[1]+tail)
        result["central_interval"] = iv.enclose_text(enclosure)
        result["absolute_tail_upper"] = iv.decimal_out(tail, 40, True)
        if symbol == 0:
            assert enclosure[0] <= 0 <= enclosure[1]
            result["L_at_one"] = "zero by the exact rational modular symbol"
        else:
            assert enclosure[0] > 0
            result["L_at_one"] = "strictly positive"
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

