"""Rigorous positive central values for the two quadratic twists y^2=x^3±2125.

Use the weight-two functional equation of sign +1. Every numerical bound
in the certificate is obtained by integer arithmetic, including the bounds
on pi, exp(-2*pi/sqrt(N)), the finite sum, and the omitted tail.
"""
from fractions import Fraction
from hashlib import sha256
from json import dumps
from math import factorial

LIMIT = 5000
SCALE = 10**24
CURVES = [(2125, 510), (-2125, 1020)]


def ceil_div(a, b):
    return -(-a // b)


def atan_bounds(inverse):
    low = sum((Fraction((-1)**j, (2*j+1)*inverse**(2*j+1))
               for j in range(12)), Fraction())
    return low, low + Fraction(1, 25*inverse**25)


def exponential_bounds(root_conductor):
    a_low, a_high = atan_bounds(5)
    b_low, b_high = atan_bounds(239)
    x_low = 2*(16*a_low - 4*b_high) / root_conductor
    x_high = 2*(16*a_high - 4*b_low) / root_conductor
    assert 0 < x_low <= x_high < 1

    def partial(x, last):
        return sum(((-x)**j / factorial(j) for j in range(last + 1)),
                   Fraction())

    low = SCALE * partial(x_high, 9)
    high = SCALE * partial(x_low, 10)
    return low.numerator // low.denominator, ceil_div(high.numerator, high.denominator)


def smallest_prime_factors(limit):
    first = [0] * (limit + 1)
    for p in range(2, limit + 1):
        if first[p] == 0:
            for n in range(p, limit + 1, p):
                if first[n] == 0:
                    first[n] = p
    return first


def trace_at_prime(p, constant):
    if p in (2, 3, 5, 17):
        return 0
    squares = {a*a % p for a in range(1, (p+1)//2)}
    trace = 0
    for x in range(p):
        rhs = (x*x*x + constant) % p
        if rhs:
            trace += -1 if rhs in squares else 1
    return trace


def certify(constant, root_conductor, first):
    coefficients = [0] * (LIMIT + 1)
    coefficients[1] = 1
    for n in range(2, LIMIT + 1):
        p = first[n]
        if p == n:
            coefficients[n] = trace_at_prime(p, constant)
        else:
            coefficients[n] = coefficients[p] * coefficients[n//p]
            if root_conductor % p and n % (p*p) == 0:
                coefficients[n] -= p * coefficients[n//(p*p)]

    base_low, base_high = exponential_bounds(root_conductor)
    power_low = power_high = SCALE
    total_low = total_high = 0
    for n in range(1, LIMIT + 1):
        power_low = power_low * base_low // SCALE
        power_high = ceil_div(power_high * base_high, SCALE)
        lo = 2 * coefficients[n] * power_low
        hi = 2 * coefficients[n] * power_high
        total_low += min(lo, hi) // n
        total_high += ceil_div(max(lo, hi), n)

    next_high = ceil_div(power_high * base_high, SCALE)
    tail = ceil_div(4 * next_high * SCALE, SCALE - base_high)
    low, high = total_low-tail, total_high+tail
    assert 0 < low <= high
    return dict(constant=constant, conductor=root_conductor**2, scale=SCALE,
                cutoff=LIMIT, lower=low, upper=high, tail_upper=tail)


if __name__ == "__main__":
    first = smallest_prime_factors(LIMIT)
    rows = [certify(constant, conductor, first) for constant, conductor in CURVES]
    output = dumps(rows, sort_keys=True, separators=(",", ":"))
    print(output)
    print("output_sha256=" + sha256(output.encode("ascii")).hexdigest())
