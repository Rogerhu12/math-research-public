#!/usr/bin/env python3
"""Check the single original etale trace at 13873 using python-flint 0.9.0.

The input is the multiplication law of y^2=x^3+17 and the polynomial P4
in S. All 2312 orbits are represented by F_p[X]/D_b, with X=x^3.
"""
from functools import lru_cache
from flint import nmod_poly

P = 13873
B = 17
DEGREE = 34
GENERATOR = 5
H = (P - 1) // 6


def poly(value):
    return value if isinstance(value, nmod_poly) else nmod_poly([value % P], P)


X = nmod_poly([0, 1], P)
ONE = poly(1)
ZERO = poly(0)


def exact_div(a, b):
    quotient, remainder = divmod(a, b)
    assert not remainder
    return quotient


class Ratio:
    """A reduced rational function of X, with monic denominator."""

    def __init__(self, numerator, denominator=1):
        numerator, denominator = poly(numerator), poly(denominator)
        if not denominator:
            raise ZeroDivisionError("zero rational function denominator")
        common = numerator.gcd(denominator)
        numerator = exact_div(numerator, common)
        denominator = exact_div(denominator, common)
        normalize = pow(int(denominator.leading_coefficient()), -1, P)
        self.num, self.den = numerator * normalize, denominator * normalize

    @staticmethod
    def of(value):
        return value if isinstance(value, Ratio) else Ratio(value)

    def __add__(self, other):
        other = Ratio.of(other)
        return Ratio(self.num * other.den + other.num * self.den, self.den * other.den)

    __radd__ = __add__

    def __neg__(self):
        return Ratio(-self.num, self.den)

    def __sub__(self, other):
        return self + (-Ratio.of(other))

    def __rsub__(self, other):
        return Ratio.of(other) - self

    def __mul__(self, other):
        other = Ratio.of(other)
        return Ratio(self.num * other.num, self.den * other.den)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Ratio.of(other)
        return Ratio(self.num * other.den, self.den * other.num)

    def __pow__(self, n):
        return Ratio(self.num ** n, self.den ** n)

    def diff(self):
        return Ratio(self.num.derivative() * self.den - self.num * self.den.derivative(),
                     self.den ** 2)

    def compose(self, point):
        degree = max(self.num.degree(), self.den.degree())

        def homogenize(polynomial):
            result = poly(int(polynomial.leading_coefficient()))
            den_power = ONE
            for i in reversed(range(polynomial.degree())):
                den_power = den_power * point.den
                result = result * point.num + den_power * int(polynomial[i])
            return result * point.den ** (degree - polynomial.degree())

        return Ratio(homogenize(self.num), homogenize(self.den))


RX = Ratio(X)


@lru_cache(maxsize=None)
def x_multiplier(n):
    """Return x([n]P)/x(P). Recover y([n]P)/y(P) by differentiating."""
    if n == 1:
        return Ratio(1)
    if not n % 2:
        previous = x_multiplier(n // 2)
        point_x3 = RX * previous ** 3
        return previous * (point_x3 - 8 * B) / (4 * (point_x3 + B))
    previous = x_multiplier(n - 1)
    previous_y = (previous + 3 * RX * previous.diff()) / (n - 1)
    slope_ratio = (previous_y - 1) / (previous - 1)
    return (RX + B) / RX * slope_ratio ** 2 - previous - 1


def etale_modulus():
    # Here pi = 1+68*delta reduces to Frobenius and b = 1-68*delta is etale.
    # The finite solutions of x([68*delta]P)=x(P) come from the b-kernel.
    delta_x = -(RX + 4 * B) / (3 * RX)
    multiplier = delta_x * x_multiplier(68).compose(RX * delta_x ** 3)
    polynomial = (multiplier - 1).num
    polynomial *= pow(int(polynomial.leading_coefficient()), -1, P)
    assert polynomial.degree() == H
    assert [int(polynomial[i]) for i in range(3)] == [3519, 13804, 185]
    assert polynomial.gcd(polynomial.derivative()) == ONE
    return polynomial


def main():
    modulus = etale_modulus()
    first = modulus.derivative()
    second = first.derivative()

    def quotient(numerator, denominator):
        gcd, inverse, _ = (denominator % modulus).xgcd(modulus)
        if gcd != ONE:
            raise ArithmeticError("nonunit in the etale orbit algebra")
        return (numerator * inverse) % modulus

    def evaluate(ratio):
        return quotient(ratio.num, ratio.den)

    def trace(value):
        # For monic squarefree D, sum over the roots = [X^(h-1)](value * D' mod D).
        return int(((value * first) % modulus)[H - 1])

    source_poly = ((X + B) * (X - 8 * B) *
                   (X ** 2 - 4 * B * pow(7, -1, P) * X + 16 * B ** 2 * pow(7, -1, P)))
    # M^p = v_S(Q)^p / (Dr_b(Q)/b)^34. After x^3=X it is invariant under mu_6.
    numerator = X.pow_mod((2 * P - 68) // 3, modulus) * source_poly.pow_mod(P, modulus)
    denominator = pow(6, 34, P) * (X + B).pow_mod(17, modulus) * first.pow_mod(34, modulus)
    mass_p = quotient(numerator, denominator)
    assert trace(mass_p) == 0

    multiplier = x_multiplier(GENERATOR)
    sigma_ratio = RX * multiplier ** 3
    sigma = evaluate(sigma_ratio)

    def shift(function, argument=sigma):
        return function.compose_mod(argument, modulus)

    # The denominator of x(5P)/x(P) is (r_5/5)^2. Its constant is irrelevant
    # to the logarithmic derivative. R_5^0 is proportional to
    # den(multiplier)^17 * X^-16 * multiplier^2 * P4(X_5) / P4(X)^25.
    log_derivative = (17 * quotient(multiplier.den.derivative(), multiplier.den)
                      - 16 * quotient(ONE, X)
                      + 2 * evaluate(multiplier.diff() / multiplier)
                      + quotient(shift(source_poly.derivative()), shift(source_poly))
                      * evaluate(sigma_ratio.diff())
                      - 25 * quotient(source_poly.derivative(), source_poly)) % modulus
    # d_Q * x*y = (7X+4B)/2 + 3X(X+B)D_b''/D_b'.
    d_scaled = ((7 * X + 4 * B) * pow(2, -1, P)
                + 3 * X * (X + B) * quotient(second, first)) % modulus
    kernel = quotient(6 * X * (X + B) * log_derivative, 25 * d_scaled)

    def orbit_sums(n):
        """Return sigma^n(X), sum sigma^j(M^p), and sum j*sigma^j(M^p), 0<=j<n."""
        if n == 1:
            return sigma, mass_p, ZERO
        half = n // 2
        argument, total, weighted = orbit_sums(half)
        translated_total = shift(total, argument)
        doubled_total = total + translated_total
        doubled_weighted = weighted + shift(weighted + half * total, argument)
        doubled_argument = shift(argument, argument)
        if n % 2:
            next_value = shift(mass_p, doubled_argument)
            doubled_weighted += 2 * half * next_value
            doubled_total += next_value
            doubled_argument = shift(sigma, doubled_argument)
        return doubled_argument, doubled_total, doubled_weighted

    identity, total, weighted = orbit_sums(H)
    assert identity == X and not total
    # H^p = h^-1 sum j*sigma^-j(M^p), written with forward compositions.
    primitive_p = -mass_p - pow(H, -1, P) * weighted
    assert primitive_p == shift(primitive_p + mass_p)
    assert trace(primitive_p) == 0
    orbit_trace = trace(primitive_p * kernel.pow_mod(P, modulus))
    # The full etale trace is six times the quotient trace, pZ=-34d, b=2 mod p.
    original_j = -6 * pow(2 * DEGREE, -1, P) * orbit_trace % P
    # Fixed-tame residue formula (3), computed from its two separate kernels.
    # The 2/3/7 term uses D log v_S; the 5 term uses D log r_5.
    plain_section = quotient(4 * (X + B) + 6 * X * (X + B)
                             * quotient(source_poly.derivative(), source_poly), d_scaled)
    division_section = quotient(3 * X * (X + B)
                                * quotient(multiplier.den.derivative(), multiplier.den),
                                25 * d_scaled)
    source_part = -6 * pow(34, -1, P) * trace(mass_p * plain_section.pow_mod(P, modulus)) % P
    primitive_part = -6 * trace(primitive_p * division_section.pow_mod(P, modulus)) % P
    assert (source_part, primitive_part) == (10023, 5056)
    assert (source_part + primitive_part) % P == 2 * original_j % P
    print(f"p={P} b_mod_p=2 quotient_degree={H} generator={GENERATOR}")
    print(f"etale_quotient_trace={orbit_trace} original_J_mod_p={original_j}")
    print(f"bJ_native_237={source_part} bJ_5_primitive={primitive_part}")
    assert original_j == 603, "the independent original sigma recurrence gives 603"


if __name__ == "__main__":
    main()
