"""Find the simple roots of the physical seventh Toda section in the 7-adic origin disk."""

import hashlib
import json
from functools import lru_cache

from flint import fmpz_poly, nmod_poly


x = fmpz_poly([0, 1])
one = fmpz_poly([1])
cube = x**3
curve = cube + 1
psi5 = 32 * curve**2 * (cube**2 + 20 * cube - 8) - 27 * cube * (cube + 4)**3
old = (
    cube * curve * (cube - 8)**2 * (cube + 4)
    * (cube**3 - 96 * cube**2 + 48 * cube + 64)
    * psi5 * (7 * cube**2 - 4 * cube + 16)
)


def exact_quotient(numerator, denominator):
    quotient, remainder = divmod(numerator, denominator)
    assert remainder.is_zero()
    return quotient


def primitive(polynomial):
    factor = int(polynomial.content())
    if int(polynomial.leading_coefficient()) < 0:
        factor = -factor
    return exact_quotient(polynomial, fmpz_poly([factor]))


def toda_seventh():
    previous, current = one, old
    for index in range(1, 7):
        derivative = current.derivative()
        numerator = (
            4 * curve * (current * derivative.derivative() - derivative**2)
            + 6 * x**2 * current * derivative - 90 * index * x * current**2
        )
        previous, current = current, exact_quotient(numerator, previous)
    assert current.degree() == 315
    assert int(current[315]) == -(35 * 720)**7 or int(current[315]) == (35 * 720)**7
    assert all(current[index] == 0 for index in range(316) if index % 3)
    return current


@lru_cache(maxsize=None)
def division(index):
    """The odd division polynomial or the even one divided by 2y."""
    if index in (1, 2):
        return one
    if index == 3:
        return 3 * x * (cube + 4)
    if index == 4:
        return 2 * (cube**2 + 20 * cube - 8)
    half = index // 2
    if index % 2:
        left = division(half + 2) * division(half)**3
        right = division(half - 1) * division(half + 1)**3
        if half % 2:
            right *= 16 * curve**2
        else:
            left *= 16 * curve**2
        return left - right
    return division(half) * (
        division(half + 2) * division(half - 1)**2
        - division(half - 2) * division(half + 1)**2
    )


def valuation7(integer):
    integer = abs(int(integer))
    assert integer > 0
    valuation = 0
    while integer % 7 == 0:
        integer //= 7
        valuation += 1
    return valuation


def origin_data(poly):
    """Count roots in the formal disk after passing to 1/x^3."""
    poly = primitive(poly)
    assert poly.degree() % 3 == 0
    assert all(poly[index] == 0 for index in range(len(poly)) if index % 3)
    reverse = [int(poly[index]) for index in range(poly.degree(), -1, -3)]
    number = next(index for index, value in enumerate(reverse) if value % 7)
    return {"degree_on_quotient": len(reverse) - 1, "origin_count": number,
            "constant_valuation": valuation7(reverse[0])}


def test_fixed_torsion(orbit_polynomial, prime):
    """Test whether the prime-to-characteristic 4410-torsion contains the whole orbit."""
    expanded = [0] * (3 * orbit_polynomial.degree() + 1)
    for index, coefficient in enumerate(orbit_polynomial):
        expanded[3 * index] = int(coefficient) % prime
    modulus = nmod_poly(expanded, prime)
    if modulus.degree() != len(expanded) - 1:
        return None
    variable = nmod_poly([0, 1], prime)
    z = variable**3
    cubic = z + 1

    @lru_cache(maxsize=None)
    def reduced_division(index):
        if index in (1, 2):
            return nmod_poly([1], prime)
        if index == 3:
            return (3 * variable * (z + 4)) % modulus
        if index == 4:
            return (2 * (z**2 + 20 * z - 8)) % modulus
        half = index // 2
        if index % 2:
            left = reduced_division(half + 2) * reduced_division(half)**3
            right = reduced_division(half - 1) * reduced_division(half + 1)**3
            if half % 2:
                right *= 16 * cubic**2
            else:
                left *= 16 * cubic**2
            return (left - right) % modulus
        return (reduced_division(half) * (
            reduced_division(half + 2) * reduced_division(half - 1)**2
            - reduced_division(half - 2) * reduced_division(half + 1)**2
        )) % modulus

    remainder = (cubic * reduced_division(4410)) % modulus
    return remainder.is_zero()


def orbit_records(target):
    quotient = primitive(fmpz_poly([int(target[3 * j]) for j in range(106)]))
    factors = quotient.factor()[1]
    output = []
    for factor, exponent in factors:
        reversed_coeffs = [int(factor[i]) for i in range(factor.degree(), -1, -1)]
        zeros = next(i for i, value in enumerate(reversed_coeffs) if value % 7)
        output.append({
            "degree": factor.degree(), "multiplicity": exponent, "origin_count": zeros,
            "entire_orbit_killed_by_4410_mod_65537": test_fixed_torsion(factor, 65537),
        })
    return sorted(output, key=lambda row: (row["degree"], row["origin_count"]))


def permutation_certificates(target):
    """Record one long prime cycle and one isolated transposition, if present."""
    polynomial = primitive(fmpz_poly([int(target[3 * j]) for j in range(106)]))
    from math import isqrt

    def is_prime(value):
        return value >= 2 and all(value % d for d in range(2, isqrt(value) + 1))

    output = {}
    for prime in range(11, 1182):
        if not is_prime(prime):
            continue
        reduced = nmod_poly([int(c) % prime for c in polynomial], prime)
        if reduced.degree() != 105 or reduced.gcd(reduced.derivative()).degree() > 0:
            continue
        factors = reduced.factor()[1]
        degrees = sorted(factor.degree() for factor, _ in factors)
        row = {"prime": prime, "degrees": degrees}
        if "long_prime" not in output and any(53 <= d < 104 and is_prime(d) for d in degrees):
            output["long_prime"] = row
        if "single_two" not in output and [d for d in degrees if d % 2 == 0] == [2]:
            output["single_two"] = row
        if len(output) == 2:
            break
    return output


def diagonal_rotation_certificates(target):
    """Lift Frobenius through x^3=S and y^2=S+1 at fixed split primes."""
    from math import lcm

    original = [int(target[3 * j]) for j in range(106)]
    output = []
    for prime in (13, 19, 31, 37, 43, 61):
        reduced = nmod_poly([c % prime for c in original], prime)
        if reduced.degree() != 105 or reduced.gcd(reduced.derivative()).degree() > 0:
            continue
        factors = [factor for factor, _ in reduced.factor()[1]]
        if any(int(factor[0]) == 0 or int(factor(-1)) == 0 for factor in factors):
            continue
        exponent = lcm(*(factor.degree() for factor in factors))
        cycles = []
        for factor in factors:
            degree = factor.degree()
            sign = (-1)**degree
            lead_inverse = pow(int(factor.leading_coefficient()), -1, prime)
            norm_x3 = (sign * int(factor[0]) * lead_inverse) % prime
            norm_y2 = (sign * int(factor(-1)) * lead_inverse) % prime
            c3 = pow(norm_x3, ((prime - 1) // 3) * (exponent // degree), prime)
            c2 = pow(norm_y2, ((prime - 1) // 2) * (exponent // degree), prime)
            cycles.append([degree, c3, c2])
        output.append({"prime": prime, "cycles": sorted(cycles)})

    return output


def scalar_class(numerator, denominator, exponent):
    """Compare the rational power class with the subspace on 2, 3 and 5."""
    from math import gcd

    common = gcd(numerator, denominator)
    numerator //= common
    denominator //= common
    sign = -1 if numerator * denominator < 0 else 1
    numerator, denominator = abs(numerator), abs(denominator)
    local = {}
    for prime in (2, 3, 5, 7):
        order = 0
        while numerator % prime == 0:
            numerator //= prime
            order += 1
        while denominator % prime == 0:
            denominator //= prime
            order -= 1
        local[prime] = order % exponent
    value = numerator * denominator**(exponent - 1)
    lower, upper = 0, 1
    while upper**exponent <= value:
        upper *= 2
    while lower + 1 < upper:
        middle = (lower + upper) // 2
        if middle**exponent <= value:
            lower = middle
        else:
            upper = middle
    return {"sign": sign, "local": local, "other_is_power": lower**exponent == value}


def main():
    target = toda_seventh()
    primitive_target = primitive(target)
    assert valuation7(target.content()) == 0
    simple_or_higher = primitive(primitive_target.gcd(primitive_target.derivative()))
    radical = primitive(exact_quotient(primitive_target, simple_or_higher))
    multiple_radical = primitive(radical.gcd(simple_or_higher))
    simple = primitive(exact_quotient(radical, multiple_radical))
    torsion49 = division(49)
    assert torsion49.degree() == 1200 and torsion49.leading_coefficient() == 49
    common = primitive(simple.gcd(torsion49))
    simple_without_torsion49 = primitive(exact_quotient(simple, common))
    records = {
        "target": origin_data(target),
        "rational_orbits": orbit_records(target),
        "permutation_certificates": permutation_certificates(target),
        "diagonal_rotations": diagonal_rotation_certificates(target),
        "cubic_determinant": scalar_class(-int(target[0]), int(target[315]), 3),
        "quadratic_rotation": scalar_class(-int(target(-1)), int(target[315]), 2),
        "multiplicity_one": origin_data(simple),
        "multiplicity_one_without_49_torsion": origin_data(simple_without_torsion49),
    }
    assert records["target"]["origin_count"] == 21
    assert records["target"]["constant_valuation"] == 7
    report = json.dumps(records, separators=(",", ":"), sort_keys=True)
    print(report)
    print("sha256", hashlib.sha256(report.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
