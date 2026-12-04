"""Exact integer certificate for the fixed curve y^2=x^3+39x. Run with Python 3."""
from fractions import Fraction
from functools import cache
from math import isqrt

p, ell, A = 15289, 941, 39
P = (Fraction(3), Fraction(12))
Q = (Fraction(27), Fraction(144))


def add(R, S):
    if R is None:
        return S
    if S is None:
        return R
    x, y = R
    u, v = S
    if x == u and y == -v:
        return None
    slope = ((3*x*x+A)/(2*y)) if R == S else ((v-y)/(u-x))
    w = slope*slope-x-u
    return w, slope*(x-w)-y


def multiply(n, R, addition):
    result = None
    for bit in bin(n)[2:]:
        result = addition(result, result)
        if bit == "1":
            result = addition(result, R)
    return result


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def add_mod(R, S):
    if R is None:
        return S
    if S is None:
        return R
    x, y = R
    u, v = S
    num, den = (3*x*x+A, 2*y) if R == S else (v-y, u-x)
    slope = num * pow(den, -1, p*p) % (p*p)
    w = (slope*slope-x-u) % (p*p)
    return w, (slope*(x-w)-y) % (p*p)


def numerator(R):
    # The multiplier makes S formal at all bad primes. Check this directly.
    x, y = multiply(624, R, add)
    d = isqrt(x.denominator)
    assert d*d == x.denominator and d**3 == y.denominator
    assert all(d % q == 0 for q in (2, 3, 13))
    # Homogeneous multiplication numerator on the scaled curve at (a,b).
    modulus = p**3
    a, b, B = x.numerator % modulus, y.numerator % modulus, A*pow(d, 4, modulus) % modulus
    inv_2b = pow(2*b, -1, modulus)
    initial = (0, 1, 2*b, 3*a**4+6*B*a*a-B*B,
               4*b*(a**6+5*B*a**4-5*B*B*a*a-B**3))

    @cache
    def psi(n):
        if n < len(initial):
            return initial[n] % modulus
        k, odd = divmod(n, 2)
        if odd:
            return (psi(k+2)*psi(k)**3-psi(k-1)*psi(k+1)**3) % modulus
        return psi(k)*inv_2b*(psi(k+2)*psi(k-1)**2-psi(k-2)*psi(k+1)**2) % modulus

    # [ell]S is formal at p, and phi_ell is the primitive x numerator.
    assert d*psi(ell) % p == 0
    value = (a*psi(ell)**2-psi(ell-1)*psi(ell+1)) % modulus
    assert value % p
    return value


def normalized_log(a):
    modulus = p**2
    u = (pow(a, p-1, p**3)-1)//p
    return (u-p*u*u*pow(2, -1, modulus))*pow(p-1, -1, modulus) % modulus


plus = add(P, Q)
minus = add(P, (Q[0], -Q[1]))
for R, half_order in ((P, 2*ell), (Q, 2*ell), (plus, ell)):
    point = tuple(residue(coord, p*p) for coord in R)
    x, y = multiply(half_order, point, add_mod)
    assert y % p == 0 and (y//p) % p
    assert (3*x*x+A) % p
    if R == plus:
        assert x % p == 0 and add_mod(point, point)[0] % p == 710
    unit = 2*(y//p)*pow(3*x*x+A, -1, p) % p
    print("n, t([n]R)/p mod p:", 2*half_order, unit)

aP, aQ, aplus, aminus = map(numerator, (P, Q, plus, minus))
plus_ratio = aplus * pow(aminus, -1, p**3) % (p**3)
l1, l2, cross = map(normalized_log, (aP, aQ, plus_ratio))
det = (16*l1*l2-cross*cross) % (p**2)
print("log(a_P)/p, log(a_Q)/p, log(a_+/a_-)/p mod p^2:", l1, l2, cross)
print("16*(624*941)^4*det(H_MST) mod p^2:", det)
assert det % p == 0 and det % (p**2) != 0
