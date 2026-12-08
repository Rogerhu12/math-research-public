"""Certify the fixed cubic Hodge jet of E_-648 and the E_5625 rank-zero period.

The underlying rational interval primitives come from the weight-26 certificate.
The two calls enclose primitive eigenforms of weights 8 and 2 respectively.
"""
from fractions import Fraction
from hashlib import sha256
from math import factorial

import check_eminus648_exact_central_value_p11 as iv

CUTOFF = 3000


def beta(a, b):
    half = iv.rational(Fraction(1, 2))

    def piece(x, y):
        # Here x is a reciprocal integer.
        return iv.times(iv.root(half, x.denominator), iv.half_beta_piece(x, y))

    return iv.plus(piece(a, b), piece(b, a))


def euler_coefficients(curve, exponent, bad_primes):
    spf = [0] * (CUTOFF + 1)
    for prime in range(2, CUTOFF + 1):
        if spf[prime] == 0:
            for j in range(prime, CUTOFF + 1, prime):
                if spf[j] == 0:
                    spf[j] = prime
    coeffs = [0] * (CUTOFF + 1)
    coeffs[1] = 1
    for j in range(2, CUTOFF + 1):
        prime = spf[j]
        if prime in bad_primes:
            continue
        part = j // prime
        if part != 1:
            coeffs[j] = coeffs[prime] * coeffs[part]
            if part % prime == 0:
                coeffs[j] -= prime**exponent * coeffs[part // prime]
            continue
        trace = 0
        if prime % 3 == 1:
            squares = {i * i % prime for i in range(1, (prime + 1) // 2)}
            rhs = [(x**3 + curve) % prime for x in range(prime)]
            trace = prime - 2 * sum(v in squares for v in rhs) - rhs.count(0)
        previous, current = 2, trace
        for _ in range(2, exponent + 1):
            previous, current = current, trace * current - prime * previous
        coeffs[j] = current
    return coeffs


def central_value(curve, n, level, bad_primes, pi):
    rate = iv.over(iv.scale(pi, 2), iv.root(iv.point(level), 2))
    q = iv.exp_negative(rate)
    coeffs = euler_coefficients(curve, 2*n + 1, bad_primes)

    def polynomial(x):
        val = iv.point(1)
        for i in range(n, 0, -1):
            val = iv.plus(iv.point(1), iv.scale(iv.times(x, val), 1, i))
        return val

    fixed = iv.point(0)
    central = iv.point(0)
    for j in range(CUTOFF, 0, -1):
        fixed = iv.times(q, iv.plus(fixed, iv.point(coeffs[j])))
        term = iv.scale(polynomial(iv.scale(rate, j)), coeffs[j], j**(n + 1))
        central = iv.times(q, iv.plus(central, term))
    j = CUTOFF + 1
    ratio = iv.scale(q, j, j - n - 1)
    assert ratio[1] < iv.SCALE
    tail_scale = iv.over(iv.scale(iv.power(q, j), 2), iv.minus(iv.point(1), ratio))
    fixed_bound = iv.scale(tail_scale, j**(n + 1))[1]
    l_bound = iv.times(tail_scale, polynomial(iv.scale(rate, j)))[1]
    fixed = iv.plus(fixed, (-fixed_bound, fixed_bound))
    assert fixed[0] > 0 or fixed[1] < 0
    print("curve", curve, "weight", 2*n + 2, "Fricke point integer bracket",
          fixed[0] // iv.SCALE, -((-fixed[1]) // iv.SCALE))
    print("Euler array SHA-256", sha256(("\n".join(map(str, coeffs)) + "\n").encode()).hexdigest())
    return iv.scale(iv.plus(central, (-l_bound, l_bound)), 2)


def identify(value, denominator, expected):
    cleared = iv.scale(value, denominator)
    lo = -((-cleared[0]) // iv.SCALE)
    hi = cleared[1] // iv.SCALE
    assert lo == hi and Fraction(lo, denominator) == expected
    return lo


def main():
    pi = iv.minus(iv.scale(iv.arctan_reciprocal(5, 180), 16),
                  iv.scale(iv.arctan_reciprocal(239, 60), 4))
    a, b, c = Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)
    omega_d = iv.over(beta(a, c), iv.scale(iv.root(iv.point(648), 6), 3))
    omega_r = iv.over(iv.plus(beta(b, c), beta(b, a)),
                      iv.scale(iv.root(iv.point(5625), 6), 3))
    l_d = central_value(-648, 3, 15552, (2, 3), pi)
    l_r = central_value(5625, 0, 24300, (2, 3, 5), pi)
    multiplier = iv.scale(iv.over(iv.power(iv.over(iv.scale(pi, 2),
                                                     iv.root(iv.point(3), 2)), 3),
                                  iv.power(omega_d, 7)), 6*factorial(3)*72)
    h3 = iv.times(l_d, multiplier)
    print("H_D(3) clearing lattice", 4 * 72**14, "unique integer",
          identify(h3, 4 * 72**14, 629856))
    print("H_D(3) = 629856; cubic t coefficient =", Fraction(629856, 6 * (-3888)**3))
    print("R0 real-period quotient clearing lattice", 18 * 90**3, "unique integer",
          identify(iv.over(l_r, omega_r), 18 * 90**3, 3))
    print("L(E_5625,1)/Omega_real = 3")


if __name__ == "__main__":
    main()
