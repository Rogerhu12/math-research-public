#!/usr/bin/env python3
"""An exact central-value enclosure for y^2=x^3+153.

All finite computations use integer or rational arithmetic. With conductor
280908 and root sign +1, modularity and the functional equation give
L(E,1)=2 sum a_n exp(-2*pi*n/sqrt(N))/n. The accompanying proof determines
the conductor and sign independently from the local characters.
"""
from fractions import Fraction
from math import factorial, isqrt

CONDUCTOR = 4 * 3**5 * 17**2
CUTOFF = 2048
SCALE = 10**48


def floor_rational(x):
    return x.numerator // x.denominator


def ceiling_rational(x):
    return -floor_rational(-x)


def atan_bounds(denominator):
    # Terms with even index are positive. Consecutive partial sums enclose.
    x = Fraction(1, denominator)
    upper = sum((-1)**k * x**(2*k + 1) / (2*k + 1) for k in range(35))
    lower = upper - x**71 / 71
    return lower, upper


def q_bounds():
    a_lo, a_hi = atan_bounds(5)
    b_lo, b_hi = atan_bounds(239)
    pi_lo = 16*a_lo - 4*b_hi
    pi_hi = 16*a_hi - 4*b_lo
    root_floor = isqrt(CONDUCTOR * SCALE**2)
    x_lo = 2*pi_lo*SCALE / (root_floor + 1)
    x_hi = 2*pi_hi*SCALE / root_floor
    assert 0 < x_lo < x_hi < 1
    lo = sum((-x_hi)**k / factorial(k) for k in range(26))
    hi = sum((-x_lo)**k / factorial(k) for k in range(25))
    return floor_rational(SCALE*lo), ceiling_rational(SCALE*hi)


def coefficients():
    small_factor = list(range(CUTOFF + 1))
    for p in range(2, isqrt(CUTOFF) + 1):
        if small_factor[p] == p:
            for n in range(p*p, CUTOFF + 1, p):
                if small_factor[n] == n:
                    small_factor[n] = p
    result = [0, 1] + [0]*(CUTOFF - 1)
    prime_trace = {}
    for n in range(2, CUTOFF + 1):
        p = small_factor[n]
        if p in (2, 3, 17):
            continue
        if p not in prime_trace:
            squares = {a*a % p for a in range(1, (p + 1)//2)}
            trace = 0
            for x in range(p):
                residue = (x**3 + 153) % p
                if residue:
                    trace += -1 if residue in squares else 1
            prime_trace[p] = trace
        m = n // p
        result[n] = prime_trace[p] * result[m]
        if m % p == 0:
            result[n] -= p * result[m//p]
    return result


def main():
    q_lo, q_hi = q_bounds()
    assert 0 < q_lo < q_hi < SCALE
    values = coefficients()
    pow_lo = pow_hi = SCALE
    total_lo = total_hi = 0
    for n in range(1, CUTOFF + 1):
        pow_lo = pow_lo * q_lo // SCALE
        pow_hi = (pow_hi * q_hi + SCALE - 1) // SCALE
        coeff = 2*values[n]
        lo, hi = (pow_lo, pow_hi) if coeff >= 0 else (pow_hi, pow_lo)
        total_lo += (coeff*lo)//n
        total_hi += -((-coeff*hi)//n)
    # Deligne/Hasse and multiplicativity give |a_n| <= d(n)*sqrt(n) <= 2n.
    # Multiply 4*q^(B+1)/(1-q) by SCALE and round upwards.
    numerator = 4*pow_hi*q_hi
    denominator = SCALE - q_hi
    tail = (numerator + denominator - 1)//denominator
    lo, hi = total_lo - tail, total_hi + tail
    assert lo > 0 and hi >= lo
    print(f"N={CONDUCTOR} sign=+1 B={CUTOFF}")
    print(f"lower={lo}/{SCALE}")
    print(f"upper={hi}/{SCALE}")
    print(f"tail<={tail}/{SCALE}")


if __name__ == "__main__":
    main()
