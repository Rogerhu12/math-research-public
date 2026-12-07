"""Check separation of the original 124 Jacobi roots under the full old exponent."""
from check_original_jacobi_124_and_its_torsion_support import L, Quotient, main, polynomial_gcd


def multiplication_pair(ring, n):
    mul, add = ring.mul, ring.add
    s = [0, 1]

    def square(x):
        return mul(x, x)

    def double(pair):
        x, z = pair
        xx, zz, xz = square(x), square(z), mul(x, z)
        return square(add(xx, zz, 7)), mul([4], mul(xz, add(add(xx, xz, -42), zz, -7)))

    def differential_add(left, right):
        x, z = left
        y, w = right
        return square(add(mul(x, y), mul(z, w), 7)), mul(s, square(add(mul(x, w), mul(y, z), -1)))

    left, right = ([1], []), (s, [1])
    for bit in bin(n)[2:]:
        middle = differential_add(left, right)
        if bit == '0':
            left, right = double(left), middle
        else:
            left, right = middle, double(right)
    return left


def determinant(matrix):
    n = len(matrix)
    out = 1
    for i in range(n):
        j = next((j for j in range(i, n) if matrix[j][i]), None)
        if j is None:
            return 0
        if j != i:
            matrix[i], matrix[j] = matrix[j], matrix[i]
            out = -out
        pivot = matrix[i][i]
        out = out * pivot % L
        inverse = pow(pivot, -1, L)
        for j in range(i + 1, n):
            factor = matrix[j][i] * inverse % L
            for k in range(i, n):
                matrix[j][k] = (matrix[j][k] - factor * matrix[i][k]) % L
    return out


def check(polynomial):
    ring = Quotient(polynomial)
    n = len(polynomial) - 1
    x, z = multiplication_pair(ring, 14168)
    assert x[:4] == [182815, 203711, 235097, 402597]
    assert z[:4] == [186358, 290695, 292046, 284896]
    assert polynomial_gcd(polynomial, z) == [1]
    xp, zp = [[1]], [[1]]
    for _ in range(1, n):
        xp.append(ring.mul(xp[-1], x))
        zp.append(ring.mul(zp[-1], z))
    matrix = []
    for i in range(n):
        row = ring.mul(xp[i], zp[n - i - 1])
        matrix.append(row + [0] * (n - len(row)))
    result = determinant(matrix)
    assert result == 470995
    print("old exponent", 14168, "dimension", n, "determinant", result)


if __name__ == "__main__":
    check(main())
