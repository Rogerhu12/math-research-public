"""Certify the derivative at one for the -11 quadratic twist of y^2=x^3+225."""
from fractions import Fraction
from math import isqrt

import certify_a102_actual_conductor as interval
import certify_odd_gaussian_rank_one_twists as original


TERMS = 6000
SCALE = interval.SCALE


def twist_value(n):
    """The primitive quadratic character of discriminant -11 is (n/11)."""
    residue = n % 11
    if residue == 0:
        return 0
    return 1 if residue in {1, 3, 4, 5, 9} else -1


def main():
    # The conductor is 24300*11^2, so c=2*pi/sqrt(conductor)=pi/(495*sqrt(3)).
    aa = interval.atan_interval(5, 80)
    bb = interval.atan_interval(239, 24)
    pi_lo, pi_hi = 16 * aa[0] - 4 * bb[1], 16 * aa[1] - 4 * bb[0]
    sqrt_lo = isqrt(3 * SCALE**2)
    c_lo = interval.scaled_fraction(pi_lo / (495 * Fraction(sqrt_lo + 1, SCALE)))
    c_hi = interval.scaled_fraction(pi_hi / (495 * Fraction(sqrt_lo, SCALE)), True)
    assert c_hi * (TERMS + 1) <= interval.MAX_X
    original.TERMS = TERMS
    coefficients = original.coefficients(225)
    grid = interval.make_e1_grid()
    total = (0, 0)
    for n in range(1, TERMS + 1):
        an = coefficients[n] * twist_value(n)
        if not an:
            continue
        x_lo, x_hi = c_lo * n, c_hi * n
        lower = interval.e1_at(x_hi, interval.exp_minus(x_hi), grid)[0]
        upper = interval.e1_at(x_lo, interval.exp_minus(x_lo), grid)[1]
        total = interval.add_term(total, 2 * an, n, (lower, upper))
    first = TERMS + 1
    ratio = Fraction(interval.exp_minus(c_lo)[1], SCALE)
    first_power = Fraction(interval.exp_minus(first * c_lo)[1], SCALE)
    # |a_n|<=2n and E1(cn)<=exp(-cn)/(cn).
    tail = interval.scaled_fraction(
        4 * first_power / (first * Fraction(c_lo, SCALE) * (1 - ratio)), True)
    total = (total[0] - tail, total[1] + tail)
    print("derivative interval", interval.enclose_text(total), flush=True)
    print("tail upper", interval.decimal_out(tail, 30, True), flush=True)
    assert total[0] > 0, "the interval does not certify a positive derivative"


if __name__ == "__main__":
    main()
