"""Complete fixed cyclotomic certificate at p = 11 (mod 24).

The input consists of ten algebraic integers in Z[sqrt(3)]. All tested
rational primes divide one of the displayed 120 nonzero integer norms.
"""
from math import isqrt


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def scale(c, x):
    return c * x[0], c * x[1]


def product(x, y):
    a, b = x
    c, d = y
    return a * c + 3 * b * d, a * d + b * c


def norm(x):
    return x[0]**2 - 3*x[1]**2


def prime_factors(n):
    n = abs(n)
    assert n > 0
    d = 2
    while d <= isqrt(n):
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        yield n


A = [(-4, 0), (-2, 0), (-1, 0), (2, 0), (-4, 2), (-4, -2),
     (2, 2), (2, -2), (-1, 1), (-1, -1)]
rows = []
all_norms = []
for z in A:
    s = scale(10, z)
    square = product(s, s)
    b = add(scale(-1, square), scale(-380, s))
    c = add((2300, 0), scale(-1, square))
    items = [b, c] + [add(scale(2, b), product(a, c)) for a in A]
    ns = [abs(norm(w)) for w in items]
    assert len(ns) == 12 and min(ns) > 0
    all_norms.extend(ns)
    candidates = sorted({p for n in ns for p in prime_factors(n)
                         if p > 37 and p % 24 == 11})
    rows.append(candidates)

assert len(all_norms) == 120 and max(all_norms) == 1027280000
assert rows == [[947], [59], [59], [59, 179], [59, 83, 251], [59, 83, 251],
                [59, 83, 491, 659, 1091], [59, 83, 491, 659, 1091],
                [83, 659, 683], [83, 659, 683]]


def trace_at(p, j):
    assert j != 0
    if j == 1728 % p:
        a, b = -1, 0
    else:
        c = j * pow(j-1728, -1, p) % p
        a, b = -3*c, -2*c
    total = 0
    for x in range(p):
        symbol = pow((x**3 + a*x + b) % p, (p-1)//2, p)
        total -= -1 if symbol == p-1 else symbol
    return total


survivors = {}
for p in sorted({p for row in rows for p in row}):
    root = pow(3, (p+1)//4, p)
    assert root * root % p == 3
    residues = [(a+b*root) % p for a, b in A]
    assert len(set(residues)) == 10
    hits = []
    for z in residues:
        s = 10*z % p
        b, c = (-s*s-380*s) % p, (2300-s*s) % p
        if b and c and all((2*b+a*c) % p for a in residues):
            continue
        j = pow(s, 3, p)
        a_p = trace_at(p, j)
        assert a_p != 0
        hits.append((s, j, a_p))
    survivors[p] = hits

print("Maximum absolute norm", max(all_norms))
for p, hits in survivors.items():
    print(p, hits)
