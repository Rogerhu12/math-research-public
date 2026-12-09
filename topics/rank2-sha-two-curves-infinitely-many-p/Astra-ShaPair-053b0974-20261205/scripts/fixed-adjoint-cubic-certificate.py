"""Exact rational intervals for the two cubic CM companions at s=2."""

from fractions import Fraction as F
from math import factorial, isqrt


SCALE = 10**45
LIMIT = 12000


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def atan_bounds(q):
    # Positive terms decrease. The first omitted term has positive sign.
    even_count = 48
    partial = sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(even_count))
    return partial, partial + F(1, (2*even_count+1)*q**(2*even_count+1))


def exp_minus(x, degree):
    assert 0 < x < 1
    return sum((-x)**k / factorial(k) for k in range(degree+1))


def prime_character(n, p):
    value = pow(n, (p-1)//2, p)
    return -1 if value == p-1 else value


def trace_ring(limit):
    traces = [0] * (limit+1)
    for x in range(-isqrt(limit), isqrt(limit)+1):
        for y in range(-isqrt(limit-x*x), isqrt(limit-x*x)+1):
            if x % 2 and y % 2 == 0 and (x+y) % 4 == 1:
                traces[x*x+y*y] += x * (x*x-3*y*y)
    return traces


def certify(d, primes, traces):
    a, b = atan_bounds(5)
    c, e = atan_bounds(239)
    pi_lower, pi_upper = 16*a-4*e, 16*b-4*c
    root = isqrt(32*SCALE**2)
    # Scaled bounds on the positive parameter and on exp(-parameter).
    lo = floor(2*pi_lower*SCALE**2/((root+1)*d))
    hi = ceil(2*pi_upper*SCALE**2/(root*d))
    tlo, thi = F(lo,SCALE), F(hi,SCALE)
    elo = floor(SCALE*exp_minus(thi,17))
    ehi = ceil(SCALE*exp_minus(tlo,16))
    assert 0 < elo <= ehi < SCALE

    power_lo = power_hi = SCALE
    total_lo = total_hi = 0
    fixed_point_lo = fixed_point_hi = 0
    for n in range(1,LIMIT+1):
        power_lo = power_lo*elo//SCALE
        power_hi = -(-power_hi*ehi//SCALE)
        coef = traces[n]
        for prime in primes:
            coef *= prime_character(n,prime)
        w_lo = power_lo*(SCALE+n*lo)
        w_hi = power_hi*(SCALE+n*hi)
        if coef < 0:
            w_lo, w_hi = w_hi, w_lo
        fixed_point_lo += min(coef*power_lo,coef*power_hi)
        fixed_point_hi += max(coef*power_lo,coef*power_hi)
        den = SCALE*n*n
        total_lo += 2*coef*w_lo//den
        total_hi += -(-2*coef*w_hi//den)

    upper_ratio = F(ehi,SCALE)
    first_omitted = F(power_hi,SCALE)*upper_ratio
    tail = 4*first_omitted*((1+(LIMIT+1)*thi)/(1-upper_ratio)
                          +thi*upper_ratio/(1-upper_ratio)**2)
    gap = 1-upper_ratio
    fixed_point_tail = 2*first_omitted*((LIMIT+1)**2/gap
                        + 2*(LIMIT+1)*upper_ratio/gap**2
                        + upper_ratio*(1+upper_ratio)/gap**3)
    assert F(fixed_point_lo,SCALE)>fixed_point_tail or F(fixed_point_hi,SCALE)<-fixed_point_tail
    return (F(total_lo,SCALE)-tail, F(total_hi,SCALE)+tail)


if __name__ == '__main__':
    traces = trace_ring(LIMIT)
    assert [traces[n] for n in (1,5,9,13)] == [1,22,-27,-18]
    for d, primes, expected in [(137,[137],916085),(219,[3,73],7252213)]:
        lo, hi = certify(d,primes,traces)
        low, high = floor(10**6*lo), ceil(10**6*hi)
        assert (low,high) == (expected,expected+1)
        print(f'{d}: {low}/1000000 < L(2) < {high}/1000000')
