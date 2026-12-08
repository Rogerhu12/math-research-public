"""Verify the original degree-360 quotient, its divisor, and marked fibers over Q."""
from collections import Counter
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path

from sympy import Poly, QQ, Rational, primerange, symbols


X = symbols("X")
Y = X + 1
Z = X - 8
C = X + 4
J = X**2 + 20 * X - 8
L = X**3 - 96 * X**2 + 48 * X + 64
psi5 = 32 * Y**2 * J - 27 * X * C**3
norm7 = 7 * X**2 - 4 * X + 16
B3 = X**3 + 228 * X**2 + 48 * X + 64
W = 7 * C**6 + 108 * X**2 * C**3 + 11664 * X**4


def poly(expression):
    return Poly(expression, X, domain=QQ)


def homogeneous(polynomial, numerator, denominator):
    """Return den**deg(P) * P(num/den) by exact polynomial arithmetic."""
    result = poly(0)
    for index, coefficient in enumerate(polynomial.all_coeffs()):
        result = result * numerator + coefficient * denominator**index
    return result


def physical_quotient():
    row225 = poly(X * Y * Z**2 * C * L * psi5 * norm7)
    row200 = poly(X * Y * Z * J * C * B3 * psi5 * W)
    # X(2z) = X Z^3/(64Y^3), X(delta z) = -C^3/(27X^2).
    # sigma(2z)=-2y sigma^4 and sigma(delta z)=delta*x*sigma^3.
    # The scalar -27/64 in s_A leaves a common factor 27 on the two axes.
    a = -poly(Y**3) * homogeneous(row225, poly(X * Z**3), poly(64 * Y**3))
    b = poly(X**2) * homogeneous(row200, poly(-C**3), poly(27 * X**2))
    assert a.degree() == b.degree() == 59
    common = a.gcd(b)
    numerator, denominator = a.exquo(common), b.exquo(common)
    assert numerator.degree() == denominator.degree() == 27
    assert numerator.gcd(denominator).degree() == 0
    assert numerator.LC() == denominator.LC()
    return numerator.monic(), denominator.monic(), common


def kernel_divisor():
    # Write each of the eight multipliers a+b*omega in O_K/420.
    # Every kernel in the degree-balanced sigma quotient is killed by 420.
    level = 420
    zeros = [(4, 8), (10, 0), (6, 4), (2, -4)]
    poles = [(1, 2), (5, 10), (9, 6), (3, -6)]
    divisor = Counter()
    for a, b in zeros + poles:
        norm = a*a - a*b + b*b
        assert level * a % norm == level * b % norm == 0
    for u in range(level):
        for v in range(level):
            def multiplicities(multipliers):
                return sum((a*u - b*v) % level == 0 and
                           (b*u + (a-b)*v) % level == 0
                           for a, b in multipliers)
            order = lcm(level // gcd(u, level), level // gcd(v, level))
            multiplicity = multiplicities(zeros) - multiplicities(poles)
            if multiplicity:
                divisor[order, multiplicity] += 1
    zero_degree = sum(count * m for (_, m), count in divisor.items() if m > 0)
    pole_degree = -sum(count * m for (_, m), count in divisor.items() if m < 0)
    assert zero_degree == pole_degree == 6 * 27
    print("CM kernel divisor: (exact additive order, signed multiplicity): number of geometric points")
    print(sorted(divisor.items()))


def certify_irreducibility(polynomial):
    """Eliminate possible rational factor degrees by good finite-field reductions."""
    _, integral = polynomial.clear_denoms(convert=True)
    possible = set(range(1, integral.degree() // 2 + 1))
    for ell in primerange(2, 10000):
        if integral.LC() % ell == 0:
            continue
        reduction = integral.set_modulus(ell)
        if reduction.gcd(reduction.diff()).degree() != 0:
            continue
        factors = reduction.factor_list()[1]
        degrees = sorted(f.degree() for f, multiplicity in factors
                         for _ in range(multiplicity))
        attainable = {0}
        for degree in degrees:
            attainable |= {previous + degree for previous in attainable}
        surviving = possible & attainable
        if surviving != possible:
            print("irreducibility witness", ell, degrees, "remaining rational degrees", sorted(surviving))
            possible = surviving
        if not possible:
            return
    raise AssertionError(f"rational factor degrees not yet excluded: {possible}")


def main():
    print("script SHA256", sha256(Path(__file__).read_bytes()).hexdigest())
    num, den, common = physical_quotient()
    print("physical numerator/denominator degree, cancelled degree", num.degree(), den.degree(), common.degree())
    print("monic numerator factors", num.factor_list())
    print("monic denominator factors", den.factor_list())
    kernel_divisor()
    # Read the first two coefficients in w=1/X at infinity, after division.
    n, d = num.all_coeffs(), den.all_coeffs()
    a1 = n[1] - d[1]
    a2 = n[2] - d[2] - d[1] * a1
    assert a1 == 7150 and int(a2.p) * pow(int(a2.q), -1, 11) % 11 == 1
    print("U(1/w)=1 + a1*w + a2*w^2, (a1,a2) =", a1, a2)
    equality = num - den
    assert equality.degree() == 26
    print("finite U=1 factors", equality.factor_list())
    certify_irreducibility(equality)
    values = []
    for x, y in [(-6, 3), (6, 21)]:
        assert y*y == x**3 + 225
        mark = Rational(x**3, 225)
        value = num.eval(mark)/den.eval(mark)
        assert value.is_Rational and value != 0 and value != 1
        print("E225 point", (x,y), "X", mark, "U(X)", value)
        primitive_parts = []
        for integer in (abs(int(value.p)), abs(int(value.q))):
            for old_prime in (2, 3, 5, 7):
                while integer % old_prime == 0:
                    integer //= old_prime
            primitive_parts.append(integer)
        print("coprime numerator and denominator after removing old primes", *primitive_parts)
        assert all(part > 1 for part in primitive_parts)
        values.append(value)
    assert values[0] != values[1]
    print("verified two distinct nonzero rational fibers, each distinct from the equality fiber")


if __name__ == "__main__":
    main()
