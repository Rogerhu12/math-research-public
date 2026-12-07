"""Exact rank lower bound for the compact-control counterexample."""
from fractions import Fraction as F
from math import isqrt

n = 29274
points = [(F(-6027), F(-2223963)), (F(53958), F(10528848)),
          (F(85918), F(-23677192)), (F(-2975, 256), F(408757265, 4096))]
classes = [(-123, -21), (102, 51), (238, 1), (-119, -119)]
for (x, y), row in zip(points, classes):
    assert y*y == x*x*x - n*n*x
    for value, square_class in zip((x, x-n), row):
        q = value/F(square_class)
        assert q > 0
        assert isqrt(q.numerator)**2 == q.numerator
        assert isqrt(q.denominator)**2 == q.denominator
rows = [(-1, -n), (n, 2)] + classes
binary = []
for row in rows:
    bits = []
    for value in row:
        bits.append(int(value < 0))
        value = abs(value)
        for prime in (2, 3, 7, 17, 41):
            exponent = 0
            while value % prime == 0:
                value //= prime
                exponent ^= 1
            bits.append(exponent)
        assert value == 1
    binary.append(bits)
matrix = [row[:] for row in binary]
pivots = []
for column in range(12):
    row = next((j for j in range(len(pivots), 6) if matrix[j][column]), None)
    if row is None:
        continue
    k = len(pivots)
    matrix[k], matrix[row] = matrix[row], matrix[k]
    for j in range(6):
        if j != k and matrix[j][column]:
            matrix[j] = [a ^ b for a, b in zip(matrix[j], matrix[k])]
    pivots.append(column + 1)
assert len(pivots) == 6
assert pivots == [1, 2, 3, 4, 5, 11]
print({"curve_equations": 4, "square_class_ratios": 8,
       "rows": ["".join(map(str, row)) for row in binary],
       "rank": len(pivots), "pivots": pivots})
