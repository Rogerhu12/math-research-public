"""Integer interval certificate for the central second derivative of E: y^2=x^3+225."""

import hashlib
import json
from fractions import Fraction
from math import factorial

CONDUCTOR = 24300
TERMS = 2048
END = 1040
PANELS_PER_UNIT = 512
SCALE = 1 << 128


def ceil_div(a, b):
    return -((-a) // b)


def atan_bounds(x, odd):
    """Alternating partial sums through odd, odd+1, for 0 < x < 1."""
    lower = sum((-1)**i * x**(2*i + 1) / (2*i + 1) for i in range(odd + 1))
    return lower, lower + x**(2*odd + 3) / (2*odd + 3)


def step_exponential():
    # Machin's identity; keep elementary rational brackets for reproducibility.
    l5, h5 = atan_bounds(Fraction(1, 5), 5)
    l239, h239 = atan_bounds(Fraction(1, 239), 5)
    assert Fraction(314159, 100000) < 16*l5 - 4*h239
    assert 16*h5 - 4*l239 < Fraction(314160, 100000)
    assert 173205**2 < 3 * 100000**2 < 173206**2
    # sqrt(24300)=90 sqrt(3), so c=2*pi/sqrt(N)=pi/(45 sqrt(3)).
    lower_c = Fraction(314159, 45*173206)
    upper_c = Fraction(314160, 45*173205)
    assert Fraction(1, 26) < lower_c < upper_c < 1
    def partial(x, n):
        return sum((-x)**j / factorial(j) for j in range(n + 1))
    l = SCALE * partial(upper_c / PANELS_PER_UNIT, 5)
    h = SCALE * partial(lower_c / PANELS_PER_UNIT, 6)
    return l.numerator // l.denominator, ceil_div(h.numerator, h.denominator)


def fourier_coefficients():
    spf = list(range(TERMS + 1))
    for p in range(2, TERMS + 1):
        if spf[p] == p and p*p <= TERMS:
            for n in range(p*p, TERMS + 1, p):
                if spf[n] == n:
                    spf[n] = p
    powers = {}
    for p in range(2, TERMS + 1):
        if spf[p] != p:
            continue
        if p in (2, 3, 5):
            ap = 0
        else:
            squares = {x*x % p for x in range(1, p)}
            rhs = ((x*x*x + 225) % p for x in range(p))
            ap = -sum(0 if a == 0 else (1 if a in squares else -1) for a in rhs)
            assert ap*ap <= 4*p
        powers[p] = ap
        old, new, n = 1, ap, p
        while n*p <= TERMS:
            old, new = new, ap*new - (0 if p in (2, 3, 5) else p)*old
            n *= p
            powers[n] = new
    coeff = [0, 1]
    for n in range(2, TERMS + 1):
        p = spf[n]
        rest = n
        while rest % p == 0:
            rest //= p
        coeff.append(powers[n // rest] * coeff[rest])
    assert all(abs(a) <= 2*n for n, a in enumerate(coeff))
    return coeff


def split_series_at_endpoint(i, qlo, qhi, coeff, tail):
    # Enclose positive and negative parts separately, both decreasing in y.
    k = TERMS * PANELS_PER_UNIT // i
    pl = ph = nl = nh = 0
    low_power = high_power = SCALE
    for n in range(1, k + 1):
        low_power = low_power*qlo // SCALE
        high_power = ceil_div(high_power*qhi, SCALE)
        a = coeff[n]
        if a >= 0:
            pl += a*low_power
            ph += a*high_power
        else:
            nl -= a*low_power
            nh -= a*high_power
    return pl, ph + tail, nl, nh + tail


def main():
    coeff = fourier_coefficients()
    step_lo, step_hi = step_exponential()
    qlo = qhi = SCALE
    for _ in range(PANELS_PER_UNIT):
        qlo = qlo*step_lo // SCALE
        qhi = ceil_div(qhi*step_hi, SCALE)
    # For q=e^(-cy), q < 26/27. At n=k+1, ny>2048. See the note.
    tail = ceil_div(SCALE*120000, 2**78)
    start = PANELS_PER_UNIT
    left = split_series_at_endpoint(start, qlo, qhi, coeff, tail)
    log_lo = log_hi = 0
    total_lo = total_hi = 0
    for i in range(start, END*PANELS_PER_UNIT):
        qlo = qlo*step_lo // SCALE
        qhi = ceil_div(qhi*step_hi, SCALE)
        right = split_series_at_endpoint(i + 1, qlo, qhi, coeff, tail)
        next_lo = log_lo + SCALE // (i + 1)
        next_hi = log_hi + ceil_div(SCALE, i)
        f_lo, f_hi = right[0] - left[3], left[1] - right[2]
        w_lo, w_hi = log_lo**2, next_hi**2
        total_lo += min(f_lo*w_lo, f_lo*w_hi)
        total_hi += max(f_hi*w_lo, f_hi*w_hi)
        left, log_lo, log_hi = right, next_lo, next_hi

    divisor = SCALE**3 * PANELS_PER_UNIT
    # Above END use |f|<=8 e^(-y/26), log^2 y<=y^2, and e>2.
    tail_y = Fraction(16*(26*END**2 + 2*26**2*END + 2*26**3), 2**(END // 26))
    lower = Fraction(2*total_lo, divisor) - tail_y
    upper = Fraction(2*total_hi, divisor) + tail_y
    digits = 1000000
    lo = lower.numerator*digits // lower.denominator
    hi = ceil_div(upper.numerator*digits, upper.denominator)
    assert 0 < lo < hi
    out = {"curve_d":225, "N":CONDUCTOR, "Mellin_scale":"sqrt(N)/(2*pi)",
           "terms":TERMS, "last_y":END, "panels_per_unit":PANELS_PER_UNIT,
           "fixed_point_bits":128, "coefficient_sha256":hashlib.sha256(
               json.dumps(coeff[1:], separators=(",", ":")).encode()).hexdigest(),
           "completed_second_derivative_interval_numerators":[lo,hi],
           "interval_denominator":digits}
    encoded = json.dumps(out, sort_keys=True, separators=(",", ":"))
    print(encoded, flush=True)
    print("certificate_sha256", hashlib.sha256(encoded.encode()).hexdigest(), flush=True)


if __name__ == "__main__":
    main()
