"""Find rationally certified pairs of rank at least two differing by a 13-twist."""

import ast
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import sys

from scan_complete_mordell_torus_cosets import mordell_coefficient, prime_divisors


def add(p, q, modulus):
    if p is None:
        return q
    if q is None:
        return p
    x, y = p
    a, b = q
    if a == x and (y + b) % modulus == 0:
        return None
    if p == q:
        slope = 3 * x * x * pow(2 * y, -1, modulus)
    else:
        slope = (b - y) * pow(a - x, -1, modulus)
    xx = (slope * slope - x - a) % modulus
    return xx, (slope * (x - xx) - y) % modulus


def multiply(n, p, modulus):
    result = None
    while n:
        if n % 2:
            result = add(result, p, modulus)
        p = add(p, p, modulus)
        n //= 2
    return result


def finite_rows(b, points):
    rows = []
    for ell in (29, 59, 89, 149, 179, 239, 269, 359, 389, 419):
        if b % ell == 0:
            continue
        assert ell % 3 == 2 and (ell + 1) % 5 == 0
        order = ell + 1
        images = []
        for x, y, d in points:
            if d % ell:
                point = x * pow(d, -2, ell) % ell, y * pow(d, -3, ell) % ell
                images.append(multiply(order // 5, point, ell))
            else:
                images.append(None)
        generator = next((p for p in images if p is not None), None)
        if generator is None:
            continue
        table = {multiply(i, generator, ell): i for i in range(5)}
        rows.append((ell, [table[p] for p in images]))
    return rows


def find_certificate(b):
    points = []
    for denominator in (1, 2, 3, 4, 5):
        const = b * denominator**6
        bound = 9000 if denominator == 1 else 4800
        for x in range(-bound, bound + 1):
            if gcd(x, denominator) > 1:
                continue
            y_squared = x**3 + const
            if y_squared <= 0:
                continue
            y = isqrt(y_squared)
            if y * y == y_squared:
                points.append((x, y, denominator))
    if len(points) < 2:
        return None
    rows = finite_rows(b, points)
    for (s, first), (t, second) in combinations(rows, 2):
        for i, j in combinations(range(len(points)), 2):
            matrix = ([first[i], first[j]], [second[i], second[j]])
            if (first[i] * second[j] - first[j] * second[i]) % 5:
                torsion_prime = next((q for q in (11, 17, 23, 41, 47, 53, 71, 83)
                                       if (q + 1) % 5 and b % q), None)
                if torsion_prime:
                    return points[i], points[j], s, t, matrix, torsion_prime
    return None


def main(directory):
    sources = {}
    for file in sorted(Path(directory).glob('allgens.*')):
        for row in file.read_text().splitlines():
            conductor, iso, number, raw, rank, _ = row.split(maxsplit=5)
            if int(rank) < 2:
                continue
            model = ast.literal_eval(raw)
            b = mordell_coefficient(model, prime_divisors(int(conductor)))
            if b is not None and b % 13:
                sources[b] = (conductor + iso + number, int(rank))
    priority = [37, 37**3, -648, 225, -200, 2500, 1744, 65]
    keys = sorted(sources, key=lambda b: (priority.index(b) if b in priority else len(priority), abs(b)))
    found = 0
    for b in keys:
        certificate = find_certificate(b * 13**3)
        if certificate:
            print('Source', b, sources[b], 'quadratic twist', b * 13**3,
                  'points (X,Y,d), two reduction primes, mod-5 rows, torsion prime',
                  certificate, flush=True)
            found += 1
        if found >= 14:
            break
    print('Number of certificates found', found, flush=True)
    if found == 0:
        raise SystemExit('No certificates in the specified search.')


if __name__ == '__main__':
    main(sys.argv[1])
