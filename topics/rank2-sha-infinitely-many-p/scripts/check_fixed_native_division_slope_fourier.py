"""Exact marked Fourier certificate over F_(2663^2), using only Python integers.

An element r + s*i, i^2=-1, is encoded by r + 2663*s, with both digits
least nonnegative residues.  Fourier transforms use a positive exponent.
"""

from functools import cache
from itertools import product


P = 2663
D = 222
OMEGA = 3644315
ZETA = 1606249
COLUMNS = ((1, 2), (1, 6), (1, 8), (1, 12))


def field(r, s=0):
    return r % P + P * (s % P)


def add(a, b):
    return field(a % P + b % P, a // P + b // P)


def neg(a):
    return field(-(a % P), -(a // P))


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    r, s = a % P, a // P
    t, u = b % P, b // P
    return field(r*t - s*u, r*u + s*t)


def conj(a):
    return field(a % P, -(a // P))


def power(a, n):
    result = 1
    while n:
        if n % 2:
            result = mul(result, a)
        a = mul(a, a)
        n //= 2
    return result


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError
    norm = mul(b, conj(b))
    return mul(a, mul(conj(b), pow(norm, -1, P)))


def plus(left, right):
    if left is None or right is None:
        return right if left is None else left
    x, y, u = left
    xx, yy, uu = right
    if x == xx and add(y, yy) == 0:
        return None
    if x == xx:
        slope = divide(mul(3, mul(x, x)), mul(2, y))
    else:
        slope = divide(sub(y, yy), sub(x, xx))
    new_x = sub(sub(mul(slope, slope), x), xx)
    return new_x, sub(mul(slope, sub(x, new_x)), y), add(add(u, uu), slope)


def times(point, n):
    result = None
    while n:
        if n % 2:
            result = plus(result, point)
        point = plus(point, point)
        n //= 2
    return result


def division_unit(x, y):
    y2 = mul(2, y)
    cube = power(x, 3)
    initial = (0, 1, y2, mul(mul(3, x), add(cube, 4)),
               mul(mul(4, y), sub(add(mul(cube, cube), mul(20, cube)), 8)))

    @cache
    def psi(n):
        if n < 5:
            return initial[n]
        m = n // 2
        if n % 2:
            return sub(mul(psi(m+2), power(psi(m), 3)),
                       mul(psi(m-1), power(psi(m+1), 3)))
        return divide(mul(psi(m), sub(mul(psi(m+2), power(psi(m-1), 2)),
                                      mul(psi(m-2), power(psi(m+1), 2)))), y2)

    assert psi(D) == 0
    return divide(neg(mul(psi(D-1), psi(D+1))), power(x, D*D))


def transform(row, roots):
    result = []
    for k in range(36):
        total = 0
        for i, a in enumerate(row):
            total = add(total, mul(a, roots[i*k % 36]))
        result.append(total)
    return result


def determinant(matrix):
    matrix = [row[:] for row in matrix]
    result = 1
    for k in range(4):
        pivot = next((i for i in range(k, 4) if matrix[i][k]), None)
        if pivot is None:
            return 0
        if k != pivot:
            matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
            result = neg(result)
        result = mul(result, matrix[k][k])
        for j in range(k+1, 4):
            t = divide(matrix[j][k], matrix[k][k])
            matrix[j] = [sub(a, mul(t, b)) for a, b in zip(matrix[j], matrix[k])]
    return result


def main():
    assert power(OMEGA, 3) == 1 and OMEGA != 1
    assert power(ZETA, 36) == 1 and all(power(ZETA, n) != 1 for n in (12, 18))
    generators = [(6470856, 6808929, 0), (625571, 6806990, 0)]
    base = (2, P-3, 0)
    assert times(base, 6) is None and all(times(base, n) is not None for n in (2, 3))
    for point, eigen in zip(generators, (26, 10)):
        x, y, _ = point
        assert power(y, 2) == add(power(x, 3), 1)
        assert times(point, 37) is None
        assert times(point, eigen)[:2] == (mul(OMEGA, x), y)
    indices = [pow(2, k, 37) for k in range(36)]
    assert len(set(indices)) == 36
    left, right = [[times(g, k) for k in indices] for g in generators]
    values = []
    for i, left_point in enumerate(left):
        row = []
        for j, right_point in enumerate(right):
            x, y, _ = plus(plus(base, left_point), right_point)
            xx, yy, u = times((x, y, 0), D-1)
            assert (xx, yy) == (x, neg(y))
            a = divide(neg(u), D)
            row.append(mul(a, conj(x)))
            if i == j == 0:
                xi = division_unit(x, y)
                witness = power(xi, (P*P-1)//11)
                assert (xi, witness) == (5395238, 2072)
                print("xi, xi^((p^2-1)/11)", xi, witness)
        values.append(row)
    roots = [power(ZETA, i) for i in range(36)]
    first = [transform(row, roots) for row in values]
    spectrum = [transform(col, roots) for col in zip(*first)]
    def coefficient(i, j):
        return spectrum[j % 36][i % 36]
    count = sum(bool(c) for row in spectrum for c in row)
    assert count == 1296 and coefficient(0, 0) == 2393
    print("nonzero, trivial character", count, coefficient(0, 0))
    determinants = []
    for a, b in product((6, -6), repeat=2):
        matrix = []
        for j, frobenius in ((1, False), (3, False), (1, True), (3, True)):
            row = []
            for r, s in COLUMNS:
                if frobenius:
                    value = conj(coefficient(-r+j*a, -s+j*b))
                else:
                    value = coefficient(r+j*a, s+j*b)
                row.append(neg(value))
            matrix.append(row)
        det = determinant(matrix)
        determinants.append(det)
        print("tame exponents, determinant", a, b, det)
    assert determinants == [5015051, 265900, 4445748, 5442527]


if __name__ == "__main__":
    main()
