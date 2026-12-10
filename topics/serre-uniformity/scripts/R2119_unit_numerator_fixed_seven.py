import os
assert os.environ.get('GITHUB_ACTIONS') == 'true', 'Run only in this public repository GitHub Actions.'

from math import isqrt


def prime_factors(n):
    n = abs(n)
    found = []
    divisor = 2
    while divisor <= isqrt(n):
        if n % divisor == 0:
            found.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1 if divisor == 2 else 2
    if n > 1:
        found.append(n)
    return found


def quadratic_norm(u, v, d):
    return u * u - d * v * v


def trace_at(p):
    a = 3 * 1727
    b = 2 * 1727**2
    assert (4 * a**3 + 27 * b**2) % p
    squares = bytearray(p)
    for y in range(1, (p + 1) // 2):
        squares[y * y % p] = 1
    trace = 0
    for x in range(p):
        f = (x**3 + a * x + b) % p
        if f:
            trace += 1 - 2 * squares[f]
    return trace


n, den = 863, 432
candidates = set()
for d, a, b in ((77, -155, 24), (14, -713, 30)):
    pairs = ((n - a, -b), (n + a, b),
             (n * n + a * a + d * b * b - 4 * den * den, 2 * a * b))
    for u, v in pairs:
        value = quadratic_norm(u, v, d)
        factors = prime_factors(value)
        print("norm", d, value, factors)
        candidates.update(p for p in factors if p > 37)
for p in sorted(candidates):
    print("trace", p, trace_at(p))
