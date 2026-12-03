"""Certify the two central rank tests for the fixed simultaneous dyadic twist."""

from math import isqrt


def ternary_count(value, coefficient):
    return sum(
        4 * x * x + y * y + coefficient * z * z == value
        for x in range(-isqrt(value // 4), isqrt(value // 4) + 1)
        for y in range(-isqrt(value), isqrt(value) + 1)
        for z in range(-isqrt(value // coefficient), isqrt(value // coefficient) + 1)
    )


def character_438(odd_n):
    # (438/n) = (2/n)(3/n)(n/73), including vanishing at the bad primes.
    symbol_2 = 1 if odd_n % 8 in (1, 7) else -1
    symbol_3 = {1: 1, 5: -1, 7: -1, 11: 1}.get(odd_n % 12, 0)
    symbol_73 = {0: 0, 1: 1, 72: -1}[pow(odd_n % 73, 36, 73)]
    return symbol_2 * symbol_3 * symbol_73


def prefix_lower_bound(limit, scale):
    coefficients = [0] * (limit + 1)
    radius = isqrt(limit)
    for x in range(-radius, radius + 1):
        for y in range(-radius, radius + 1):
            n = x * x + y * y
            if n <= limit and x % 2 and (x + y) % 4 == 1:
                coefficients[n] += x * character_438(n)
    prefix = minimum = scale
    assert coefficients[1] == 1
    for n in range(2, limit + 1):
        prefix += scale * coefficients[n] // n
        minimum = min(minimum, prefix)
    return minimum


if __name__ == "__main__":
    counts = (ternary_count(137, 8), ternary_count(137, 32))
    minimum = prefix_lower_bound(2000, 4096)
    assert counts == (24, 8)
    assert minimum == 4096
    print("274 Tunnell counts", *counts)
    print("438 scaled prefix minimum", minimum, "at scale", 4096, "through", 2000)

