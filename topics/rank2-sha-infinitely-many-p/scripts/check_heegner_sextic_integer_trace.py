#!/usr/bin/env python3
"""Evaluate the fixed trace sequence for the six physical Heegner branches."""

import argparse
from collections import defaultdict


def quadratic_product(a, b):
    x, y = a
    v, w = b
    return x * v + 2 * y * w, x * w + y * v + 2 * y * w


def sextic_product(a, b, modulus):
    out = [[0, 0] for _ in range(5)]
    for i in range(3):
        for j in range(3):
            x, y = quadratic_product(a[2*i:2*i+2], b[2*j:2*j+2])
            out[i+j][0] += x
            out[i+j][1] += y
    for k in (4, 3):
        for j, factor in enumerate(((475, 600), (69, 120), (9, 0))):
            x, y = quadratic_product(out[k], factor)
            out[k-3+j][0] += x
            out[k-3+j][1] += y
    result = tuple(x for pair in out[:3] for x in pair)
    return tuple(x % modulus for x in result) if modulus else result


def combine(*terms):
    return tuple(sum(c * a[i] for c, a in terms) for i in range(6))


ONE = (1, 0, 0, 0, 0, 0)
U = (0, 1, 0, 0, 0, 0)
Z = (0, 0, 1, 0, 0, 0)
K = (1429, 2123, 154, 140, -11, -7)
TRACE = (6, 6, 18, 18, 918, 2358)


def integer_trace(m, modulus=0):
    def mul(x, y):
        return sextic_product(x, y, modulus)

    z2 = mul(Z, Z)
    z3 = mul(z2, Z)
    a4 = combine((-75, ONE), (-60, U))
    b4 = combine((274, ONE), (420, U))
    a12 = combine((-9, a4), (-30, z2))
    b12 = combine((-27, b4), (70, z3), (42, mul(a4, Z)))
    delta12 = combine((-64, mul(mul(a12, a12), a12)), (-432, mul(b12, b12)))
    k3 = mul(mul(K, K), K)
    difference = combine((1944, mul(k3, k3)), (-12**6, delta12))
    assert all(x % modulus == 0 if modulus else x == 0 for x in difference)

    x = combine((3, ONE), (6, U), (2, Z))
    y = combine((3, a4), (10, z2))
    z = combine((-3699, ONE), (-5670, U), (35, z3), (21, mul(a4, Z)))
    powers = []
    for value, degree in ((x, m-1), (y, (m-1)//2), (z, (m-1)//3)):
        table = [ONE]
        for _ in range(degree):
            table.append(mul(table[-1], value))
        powers.append(table)

    coefficients = {(0, 0, 0): 1}
    for _ in range(m - 1):
        next_coefficients = defaultdict(int)
        for (i, j, k), c in coefficients.items():
            next_coefficients[i+1, j, k] += c * (i + 4*j + 6*k + 2)
            if i:
                next_coefficients[i-1, j+1, k] -= c * i
            if j:
                next_coefficients[i, j-1, k+1] -= c * 4*j
            if k:
                next_coefficients[i, j+2, k-1] -= c * 6*k
        coefficients = {key: c % modulus if modulus else c
                        for key, c in next_coefficients.items()}

    total = (0,) * 6
    for (i, j, k), c in coefficients.items():
        term = mul(mul(powers[0][i], powers[1][j]), powers[2][k])
        total = combine((1, total), (c, term))
    value = sum(a*b for a, b in zip(TRACE, mul(K, total)))
    return value % modulus if modulus else value


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=int, nargs="?")
    parser.add_argument("--modulus", type=int, default=0)
    args = parser.parse_args()
    if args.index is None:
        checks = [(3, 0, -41472), (6, 0, 638668800),
                  (12, 0, 254368877311387238400), (72, 71**3, 20164)]
        for n, modulus, expected in checks:
            value = integer_trace(n, modulus)
            assert value == expected
            print(f"a_{n} = {value}" + (f" mod {modulus}" if modulus else ""))
    else:
        if args.index < 1 or args.modulus < 0:
            parser.error("index must be positive and modulus nonnegative")
        print(integer_trace(args.index, args.modulus))
