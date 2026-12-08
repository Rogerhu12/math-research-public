"""Certify the independent marked jets of the common cubic packet.

Run from this directory with Python 3.9 or later. Real periods and coefficients
carry the primitive conductor of each member before transport to level 360.
"""
from fractions import Fraction
from math import factorial, lcm

import check_eminus648_cubic_cm_contact as cm
import check_eminus648_exact_central_value_p11 as iv


def fixed_jet(curve, conductor, n, pi):
    level = 3 * conductor**2
    bad = (2, 3) if curve == -648 else (2, 3, 5)
    omega = iv.over(cm.beta(Fraction(1, 6), Fraction(1, 2)),
                    iv.scale(iv.root(iv.point(-curve), 6), 3))
    cm.CUTOFF = 6300 if n <= 6 else 15000
    central = cm.central_value(curve, n, level, bad, pi)
    frame = iv.power(iv.over(iv.scale(pi, 2), iv.root(iv.point(3), 2)), n)
    multiplier = iv.scale(iv.over(frame, iv.power(omega, 2*n + 1)),
                          6 * factorial(n) * conductor)
    u1 = Fraction(-curve, 7)
    u2 = 6 * u1**2 / 78
    b6 = factorial(6) * u1 / 30
    b12 = factorial(12) * (u2 / 132 + (u1 / 30)**2 / 2)
    bs = [Fraction(1)]
    if n + 1 >= 6:
        bs.append(b6)
    if n + 1 >= 12:
        bs.append(b12)
    clearing = (n + 1) * lcm(*(v.denominator for v in bs)) * conductor**(4*n + 2)
    value = iv.scale(iv.times(central, multiplier), clearing)
    low = -((-value[0]) // iv.SCALE)
    high = value[1] // iv.SCALE
    assert low == high
    print("weight parameter", n, "curve", curve, "clearing", clearing, "integer", low)
    return Fraction(low, clearing)


def valuation(value, prime):
    def ord_int(a):
        assert a != 0
        count = 0
        while a % prime == 0:
            a //= prime
            count += 1
        return count
    return ord_int(value.numerator) - ord_int(value.denominator)


def main():
    pi = iv.minus(iv.scale(iv.arctan_reciprocal(5, 180), 16),
                  iv.scale(iv.arctan_reciprocal(239, 60), 4))
    # The two fixed E_-648 values already have their own exact certificates.
    jets = {(-648, 3): Fraction(629856), (-648, 12): Fraction(348136901387680204800)}
    for curve, conductor, n in [(-648, 72, 6), (-200, 120, 3), (-200, 120, 6), (-200, 120, 12)]:
        jets[curve, n] = fixed_jet(curve, conductor, n, pi)
    for (curve, n), value in sorted(jets.items()):
        print("H", curve, n, "=", value, "v11", valuation(value, 11), "v13", valuation(value, 13))
    for n, m in [(3, 6), (6, 12)]:
        scale_power = (m-n) // 3
        # u_C^(-2(m-n)) = (d_R/d_C)^((m-n)/3). Remove the shared d_R power.
        ratio = {d: jets[d, m] / (d**scale_power * jets[d, n]) for d in (-648, -200)}
        diff = ratio[-648] - ratio[-200]
        assert diff
        print("distinct normalized rows", n, m, ratio[-648], ratio[-200], "difference", diff)


if __name__ == "__main__":
    main()
