#!/usr/bin/env python3
"""Verify the six-sigma section and the normalized jets of all three physical rows.

This script runs in the dedicated GitHub Actions workflow. The independent
coordinates are the invariant logarithm z and the algebraic uniformizer
v=x(z)^(-1/2). Every series calculation uses QQ or ZZ.
"""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from math import factorial
from pathlib import Path
import json
import sympy as sp

PRIMES = (11, 23, 47, 59, 71, 83, 107, 131, 167, 191, 227, 239, 251)
ORDER = max((p + 1) // 6 for p in PRIMES)
ONE = (Q(1),) + (Q(0),) * ORDER


def multiply(a, b):
    return tuple(sum((a[i] * b[j-i] for i in range(j + 1) if a[i] and b[j-i]), Q(0))
                 for j in range(ORDER + 1))


@lru_cache(None)
def power(a, n):
    if n == 0:
        return ONE
    if n < 0:
        assert a[0]
        inv = [1 / a[0]]
        for j in range(1, ORDER + 1):
            inv.append(-sum(a[i] * inv[j-i] for i in range(1, j + 1)) / a[0])
        return power(tuple(inv), -n)
    half = power(a, n // 2)
    square = multiply(half, half)
    return multiply(square, a) if n % 2 else square


def exponential(logarithm):
    assert logarithm[0] == 0
    coefficients = [Q(1)]
    for j in range(1, ORDER + 1):
        coefficients.append(sum(i * logarithm[i] * coefficients[j-i]
                                for i in range(1, j + 1)) / j)
    return tuple(coefficients)


def invariant_coordinate():
    # x=z^-2*a(z^6), x''=6x^2; (x')^2=4x^3+4 fixes a[1].
    a = [Q(1), Q(-1, 7)]
    for j in range(2, ORDER + 1):
        a.append(6 * sum(a[i] * a[j-i] for i in range(1, j))
                 / ((6*j-2)*(6*j-3)-12))
    # Check the first integral through all available orders.
    derivative = tuple((6*j-2)*v for j, v in enumerate(a))
    rhs = list(power(tuple(a), 3))
    rhs[1] += 1
    assert multiply(derivative, derivative) == tuple(4*v for v in rhs)
    log_sigma = (Q(0),) + tuple(-a[j] / ((6*j)*(6*j-1)) for j in range(1, ORDER + 1))
    return tuple(a), log_sigma


def algebraic_coordinate():
    # u=v^6, z=v*A(u), dz/dv=h(u), zeta(z(v))=C(u)/v.
    h = [Q(1)]
    for j in range(1, ORDER + 1):
        h.append(-h[-1] * (2*j-1) / (2*j))
    A = tuple(h[j] / (6*j+1) for j in range(ORDER + 1))
    C = tuple(-h[j] / (6*j-1) for j in range(ORDER + 1))
    ch = multiply(C, tuple(h))
    assert ch[0] == 1
    B = exponential((Q(0),) + tuple(ch[j] / (6*j) for j in range(1, ORDER + 1)))
    return A, B, tuple(h)


def physical_polynomials():
    X = sp.symbols("X")
    Y, Z, C = X+1, X-8, X+4
    J = X**2 + 20*X - 8
    B3 = X**3 + 228*X**2 + 48*X + 64
    L = X**3 - 96*X**2 + 48*X + 64
    psi5 = 32*Y**2*J - 27*X*C**3
    S7 = 7*X**2 - 4*X + 16
    W = 7*C**6 + 108*X**2*C**3 + 11664*X**4
    polynomials = [
        (-648, 72, X*Y*Z*C*J*(X*Z**3*(7*X+4)-512*(X-2)*Y**3)),
        (-200, 120, X*Y*Z*J*C*B3*psi5*W),
        (225, 90, X*Y*Z**2*C*L*psi5*S7),
    ]
    result = []
    for d, m, expression in polynomials:
        poly = sp.Poly(expression, X, domain=sp.ZZ)
        assert poly.degree() == m//6 - 1
        result.append((d, m, {i: int(c) for (i,), c in poly.terms()}))
    return result


def z_section(m, coeffs, a, sigma):
    # sigma^m P(x^3) = (sigma/z)^m sum c_i t^(m/6-i) a(t)^(3i).
    terms = [Q(0)] * (ORDER + 1)
    for i, c in coeffs.items():
        shift = m//6 - i
        term = power(a, 3*i)
        for j in range(shift, ORDER + 1):
            terms[j] += c * term[j-shift]
    return multiply(power(sigma, m), tuple(terms))


def normalized_six_sigma(log_sigma):
    # The conjugate degree-seven pair has sum 1 and norm 7.
    trace = [2, 1]
    for j in range(2, 6*ORDER + 1):
        trace.append(trace[j-1] - 7*trace[j-2])
    sums = [(-27)**(3*j) + 2*(-12)**(3*j) + 5**(6*j) + trace[6*j]
            for j in range(ORDER + 1)]
    assert sums[0] == 6 and 27+12+12+25+7+7 == 90
    # Product of the six multipliers is -1260*delta. Multiplying by
    # -1/(36*delta) gives the fixed leading 35*z^6.
    unit_series = exponential(tuple(log_sigma[j]*sums[j] for j in range(ORDER+1)))
    return (Q(0),) + tuple(35*v for v in unit_series[:-1])


def residue(value, p):
    assert value.denominator % p, (p, value)
    return value.numerator % p * pow(value.denominator, -1, p) % p


def main():
    a, log_sigma = invariant_coordinate()
    sigma = exponential(log_sigma)
    A, B, h = algebraic_coordinate()
    kernels = []
    for d, m, coeffs in physical_polynomials():
        z_coeffs = z_section(m, coeffs, a, sigma)
        if d == 225:
            assert z_coeffs == normalized_six_sigma(log_sigma)
            assert 6*ORDER >= 90 and z_coeffs[1] == 35
        reversed_poly = tuple(Q(coeffs.get(m//6-i, 0)) for i in range(ORDER+1))
        assert reversed_poly[0] == 0
        physical_v = multiply(multiply(reversed_poly, power(B, m)), h)
        first_cover = multiply(physical_v, power(A, -2))
        kernels.append((d, z_coeffs, physical_v, first_cover))
    for p in PRIMES:
        assert sp.isprime(p) and p % 12 == 11
        n, ell = p+1, (p+1)//6
        row = {}
        for d, z_coeffs, physical_v, first_cover in kernels:
            # Full coordinate residue identity, checked as an equality in QQ.
            substitution = multiply(physical_v, power(A, -n-1))
            assert substitution[ell] == z_coeffs[ell]
            exact = factorial(n)*z_coeffs[ell] / p
            digit = residue(exact, p)
            assert digit == residue(-first_cover[ell], p)
            row[d] = digit
        print(json.dumps({"p":p, "physical_jet_divided_by_p_mod_p":row}), flush=True)
    print(json.dumps({"status":"exact coefficient identities passed",
          "orders_in_z_checked_through":6*ORDER, "primes":PRIMES,
          "sigma_multiplier":"-1/(36*delta)", "leading_225":35,
          "rows_in_order":[-648,-200,225], "degrees":[72,120,90],
          "sympy":sp.__version__, "script_sha256":sha256(Path(__file__).read_bytes()).hexdigest()}),
          flush=True)


if __name__ == "__main__":
    main()
