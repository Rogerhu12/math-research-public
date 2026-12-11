#!/usr/bin/env python3
"""Check the finite-field Lang derivative and the complete quartic sum."""
from functools import lru_cache

def prime(value):
    if value < 2:
        return False
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 1
    return True

def factors(value):
    answer = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            answer.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    if value > 1:
        answer.append(value)
    return answer

def add(first, second, ell):
    if first is None:
        return second
    if second is None:
        return first
    x, y = first
    u, v = second
    if x == u:
        if (y + v) % ell == 0:
            return None
        slope = 3 * x * x * pow(2 * y, -1, ell) % ell
    else:
        slope = (v - y) * pow(u - x, -1, ell) % ell
    z = (slope * slope - x - u) % ell
    return z, (slope * (x - z) - y) % ell

def multiply(number, point, ell):
    answer = None
    while number:
        if number & 1:
            answer = add(answer, point, ell)
        point = add(point, point, ell)
        number //= 2
    return answer

def neg(point, ell):
    return None if point is None else (point[0], -point[1] % ell)

def division_value(number, point, ell):
    x, y = point
    @lru_cache(None)
    def value(index):
        if index == 0:
            return 0
        if index == 1:
            return 1
        if index == 2:
            return 2 * y % ell
        if index == 3:
            return (3 * x**4 + 2700 * x) % ell
        if index == 4:
            return 4 * y * (x**6 + 4500 * x**3 - 405000) % ell
        half = index // 2
        if index & 1:
            return (value(half + 2) * value(half)**3 -
                    value(half - 1) * value(half + 1)**3) % ell
        return (value(half) * pow(2 * y, -1, ell) *
                (value(half + 2) * value(half - 1)**2 -
                 value(half - 2) * value(half + 1)**2)) % ell
    return value(number)

def character(value, ell):
    value %= ell
    if not value:
        return 0
    return 1 if pow(value, (ell - 1) // 2, ell) == 1 else -1

tested = 0
prime_pairs = set()
checks = []
for ell in range(31, 2501):
    if ell % 3 != 1 or not prime(ell):
        continue
    eligible = [p for p in factors(ell - 1) if 7 <= p <= 43]
    if not eligible:
        continue
    quadratic = [character(x**3 + 225, ell) for x in range(ell)]
    order = ell + 1 + sum(quadratic)
    eligible = [p for p in eligible if order % p]
    if not eligible:
        continue
    group_factors = factors(ell - 1)
    generator = next(g for g in range(2, ell)
                     if all(pow(g, (ell - 1) // t, ell) != 1 for t in group_factors))
    index = {}
    value = 1
    for exponent in range(ell - 1):
        index[value] = exponent
        value = value * generator % ell
    square_root = next(t for t in range(ell) if t * t % ell == ell - 3)
    for delta in (square_root, -square_root % ell):
        omega = (delta - 1) * pow(2, -1, ell) % ell
        point_p = (-6 % ell, 3)
        point_q = (6, 21)
        omega_p = (omega * point_p[0] % ell, point_p[1])
        delta_p = add(point_p, multiply(2, omega_p, ell), ell)
        first = multiply(12, delta_p, ell)
        second = multiply(12, point_q, ell)
        plus = add(second, first, ell)
        minus = add(second, neg(first, ell), ell)
        if plus is None or minus is None or not plus[1] or not minus[1]:
            continue
        if plus[0] == minus[0]:
            continue
        two_torsion = quadratic.count(0)
        assert two_torsion in (0, 3)
        branch = int(two_torsion == 3)
        def lang_derivative(point):
            x, y = point
            product = 1
            for a in range(ell):
                if quadratic[a] == 1 and a != x:
                    product = product * (x - a) % ell
            return 2 * pow(y, 1 + branch, ell) * product % ell
        derivative_ratio = lang_derivative(minus) * pow(lang_derivative(plus), -1, ell) % ell
        y_ratio = minus[1] * pow(plus[1], -1, ell) % ell
        quartic = 0
        for u in range(1, ell):
            value = (u - 1) * ((u * plus[0] - minus[0])**3 + 225 * (u - 1)**3)
            quartic += character(value, ell) * index[u]
        for p in eligible:
            y_plus = multiply(pow(p, -1, order), plus, ell)
            y_minus = multiply(pow(p, -1, order), minus, ell)
            psi_ratio = (division_value(p, y_minus, ell) *
                         pow(division_value(p, y_plus, ell), -1, ell)) % ell
            first_residue = (order * index[psi_ratio] + index[derivative_ratio]) % p
            second_residue = (2 * index[derivative_ratio] -
                              2 * index[y_ratio] - quartic) % p
            assert first_residue == 0, ("Lang ratio", ell, p, delta, first_residue)
            assert second_residue == 0, ("quartic sum", ell, p, delta, second_residue)
            tested += 1
            prime_pairs.add((ell, p))
            if len(checks) < 12:
                checks.append((ell, p, delta, order, index[derivative_ratio] % p,
                               quartic % p, branch))
assert tested > 100
print("LANG_RATIO_AND_QUARTIC_ALL_PASSED", tested)
print("DISTINCT_AUXILIARY_STUDY_PAIRS", len(prime_pairs))
print("SAMPLE_ELL_P_DELTA_ORDER_LANG_QUARTIC_BRANCH", checks)
print("These finite checks support the stated identities and do not prove any assertion about infinitely many study primes.")
