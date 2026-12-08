"""One fixed p=71 check for the normalized six-branch Heegner differential."""
from fractions import Fraction
from functools import lru_cache
import numpy as np
p = 71
m = p * p
n = p + 2

def field_multiply(x, y, h):
    a, b = x
    c, d = y
    return ((a * c - b * d) % h, (a * d + b * c - b * d) % h)

def field_inverse(x, h):
    a, b = x
    c = pow((a * a - a * b + b * b) % h, -1, h)
    return ((a - b) * c % h, -b * c % h)

def field_add(x, y, h):
    return ((x[0] + y[0]) % h, (x[1] + y[1]) % h)

def field_subtract(x, y, h):
    return ((x[0] - y[0]) % h, (x[1] - y[1]) % h)

def field_scale(x, k, h):
    return (x[0] * k % h, x[1] * k % h)

def residue_point_add(P, Q):
    if not P:
        return Q
    if not Q:
        return P
    x, y = P
    u, v = Q
    if x == u:
        if field_add(y, v, p) == (0, 0):
            return None
        L = field_multiply(field_scale(field_multiply(x, x, p), 3, p), field_inverse(field_scale(y, 2, p), p), p)
    else:
        L = field_multiply(field_subtract(v, y, p), field_inverse(field_subtract(u, x, p), p), p)
    X = field_subtract(field_subtract(field_multiply(L, L, p), x, p), u, p)
    return (X, field_subtract(field_multiply(L, field_subtract(x, X, p), p), y, p))

def residue_point_multiply(P, k):
    R = None
    while k:
        if k % 2:
            R = residue_point_add(R, P)
        P = residue_point_add(P, P)
        k //= 2
    return R

def find_basis():
    F = [(a, b) for a in range(p) for b in range(p)]
    squares = {field_multiply(e, e, p): e for e in F}
    for x in F:
        rhs = field_add(field_multiply(field_multiply(x, x, p), x, p), (1, 0), p)
        if rhs not in squares:
            continue
        P = (x, squares[rhs])
        U = residue_point_multiply(P, 24)
        if U is not None and U[0] != (0, 0) and (residue_point_multiply(P, 36) is not None):
            assert residue_point_multiply(P, 72) is None
            return P

class Series:
    """A truncated series over the unramified quadratic ring modulo 71²."""


    def __init__(self, a=0, b=0):
        self.a = self.arr(a)
        self.b = self.arr(b)

    @staticmethod
    def arr(x):
        if isinstance(x, np.ndarray):
            return x % m
        z = np.zeros(n, np.int64)
        z[0] = x % m
        return z

    @staticmethod
    def of(x):
        return x if isinstance(x, Series) else Series(x)

    def __add__(self, x):
        x = Series.of(x)
        return Series(self.a + x.a, self.b + x.b)
    __radd__ = __add__

    def __neg__(self):
        return Series(-self.a, -self.b)

    def __sub__(self, x):
        return self + -Series.of(x)

    def __rsub__(self, x):
        return Series.of(x) - self

    def __mul__(self, x):
        if not isinstance(x, Series):
            return Series(self.a * x, self.b * x)
        c = np.convolve(self.a, x.a)[:n]
        d = np.convolve(self.b, x.b)[:n]
        e = np.convolve(self.a + self.b, x.a + x.b)[:n]
        return Series(c - d, e - c - 2 * d)
    __rmul__ = __mul__

    def __pow__(self, k):
        z = Series(1)
        x = self
        while k:
            if k % 2:
                z = z * x
            k //= 2
            if k:
                x = x * x
        return z

    def inv(self):
        a, b = field_inverse(self.coeff(0), m)
        y = Series(a, b)
        for i in range((n - 1).bit_length()):
            y = y * (2 - self * y)
        return y

    def __truediv__(self, x):
        return self * Series.of(x).inv()

    def coeff(self, k):
        return (int(self.a[k]), int(self.b[k]))

    def eq(self, x):
        z = self - x
        return not (np.any(z.a) or np.any(z.b))

    def slice(self, i, j=None):
        stop = n if j is None else min(j, n)
        a = np.zeros(n, np.int64)
        b = a.copy()
        a[:stop - i] = self.a[i:stop]
        b[:stop - i] = self.b[i:stop]
        return Series(a, b)

    def shift(self, k):
        a = np.zeros(n, np.int64)
        b = a.copy()
        a[k:] = self.a[:n - k]
        b[k:] = self.b[:n - k]
        return Series(a, b)

    def deriv(self):
        return Series(np.r_[self.a[1:] * np.arange(1, n), 0], np.r_[self.b[1:] * np.arange(1, n), 0])
t = Series(1).shift(1)
one = Series(1)
w = Series(0, 1)

def division_polynomial_72(x, T):
    """Standard division recurrence, with each even polynomial divided by 2y."""
    x2 = x * x
    x3 = x2 * x
    v = {1: one, 2: one, 3: 3 * x2 * x2 + 6 * T * x2 + 12 * x - T * T, 4: 2 * (x3 * x3 + 5 * T * x2 * x2 + 20 * x3 - 5 * T * T * x2 - 4 * T * x - 8 - T ** 3)}
    v4 = 16 * (x3 + T * x + 1) ** 2

    def psi(j):
        if j not in v:
            h = j // 2
            if j % 2:
                A = psi(h + 2) * psi(h) ** 3
                B = psi(h - 1) * psi(h + 1) ** 3
                v[j] = A - v4 * B if h % 2 else v4 * A - B
            else:
                v[j] = psi(h) * (psi(h + 2) * psi(h - 1) ** 2 - psi(h - 2) * psi(h + 1) ** 2)
        return v[j]
    return psi(72)

def lift(P):
    """Lift one residue point, first modulo 71², then in doubling t-adic precision."""
    x = Series(*P[0])
    zero = Series()
    val = division_polynomial_72(x, zero)
    diff = (division_polynomial_72(x + p, zero) - val).coeff(0)
    assert all((c % p == 0 for c in (*val.coeff(0), *diff)))
    h = field_multiply(tuple((c // p for c in val.coeff(0))), field_inverse(tuple((c // p for c in diff)), p), p)
    x = x - Series(*field_scale(h, p, m))
    assert division_polynomial_72(x, zero).eq(0)
    k = 1
    while k < n:
        y = division_polynomial_72(x, t)
        dpsi = (division_polynomial_72(x + one.shift(k), t) - y).slice(k)
        dx = (y.slice(k) / dpsi).slice(0, min(k, n - k))
        x = x - dx.shift(k)
        k *= 2
    assert division_polynomial_72(x, t).eq(0)
    rhs = x ** 3 + t * x + 1
    y = Series(*P[1])
    for i in range(10):
        y = (y + rhs / y) * pow(2, -1, m)
    assert (y * y).eq(rhs)
    return (x, y)
residue_P = find_basis()
residue_Q = (field_multiply((0, 1), residue_P[0], p), residue_P[1])
P = lift(residue_P)
Q = lift(residue_Q)

def point_add(R, T):
    if R is None:
        return T
    if T is None:
        return R
    x, y = R
    u, v = T
    if x.coeff(0) == u.coeff(0):
        if (v + y).eq(0):
            return None
        assert x.eq(u) and y.eq(v)
        l = (3 * x * x + t) / (2 * y)
    else:
        l = (v - y) / (u - x)
    X = l * l - x - u
    return (X, l * (x - X) - y)

@lru_cache(None)
def point(i, j):
    if i == j == 0:
        return None
    if i > 36 or j > 36:
        if i > 36 and j > 36:
            z = point(72 - i, 72 - j)
            return (z[0], -z[1])
    if i == 0 and j == 1:
        return P
    if i == 1 and j == 0:
        return Q
    u = i // 2
    v = j // 2
    d = point(u, v)
    z = point_add(d, d)
    if i % 2:
        z = point_add(z, Q)
    if j % 2:
        z = point_add(z, P)
    return z

def branch(a, b, d):
    """Use the twelve elements of the actual kernel and the same ordered slopes."""
    H = {(6 * k * a % 72, 6 * (k * b + l * d) % 72) for k in range(12) for l in range(12)}
    assert len(H) == 12
    H.remove((0, 0))
    kernel_x_sum = sum((point(i, j)[0] for i, j in H), Series())
    quotient_x = lambda i, j: sum((point((i + k) % 72, (j + l) % 72)[0] for k, l in H), point(i % 72, j % 72)[0]) - kernel_x_sum
    quotient_a = t - 5 * sum((3 * point(i, j)[0] ** 2 + t for i, j in H), Series())
    quotient_b = 1 - 7 * sum((5 * point(i, j)[0] ** 3 + 3 * t * point(i, j)[0] + 2 for i, j in H), Series())
    discriminant = -16 * (4 * quotient_a ** 3 + 27 * quotient_b ** 2)
    c4 = -48 * quotient_a
    c6 = -864 * quotient_b
    e = [quotient_x(0, 3 * d), quotient_x(3 * a, 3 * b), quotient_x(3 * a, 3 * (b + d))]
    h = [quotient_x(0, 2 * d), quotient_x(2 * a, 2 * b), quotient_x(2 * a, 2 * (b + d)), quotient_x(2 * a, 2 * (b - d))]
    D2 = 4 * (e[0] - e[1]) * (e[1] - e[2]) * (e[2] - e[0])
    D3 = 2 * quotient_a - 3 * (h[0] * h[1] + h[2] * h[3])
    assert (D2 ** 2).eq(discriminant) and (D3 ** 3).eq(discriminant)
    X = c4 / D3
    Y = c6 / D2
    assert (Y ** 2).eq(X ** 3 - 1728)
    if Y.coeff(0)[0] % p or Y.coeff(0)[1] % p:
        g = -3 * X.deriv() / Y
    else:
        g = -2 * Y.deriv() / (X * X)
    return (g, (X ** 3).coeff(0))
branch_table = [(12, 0, 1, one), (3, 3, 4, -one), (3, 0, 4, -one), (6, 1, 2, w * w), (3, 1, 4, w), (3, 2, 4, w * w)]
G = Series()
j_centers = []
for a, b, d, c in branch_table:
    g, j = branch(a, b, d)
    G = G + c * g
    j_centers.append(j)
A = Series(1)
B = Series(1)
for s, Z in [(0, A), (1, B)]:
    c = Fraction(1, 1)
    for i in range(s, n - 3 + s, 3):
        c *= Fraction(-(4 * i + 1) * (4 * i + 7), 108 * (i + 3) * (i + 2))
        k = i + 3 - s
        if k >= p:
            break
        Z.a[k] = c.numerator * pow(c.denominator, -1, m) % m
lambda_fraction = Fraction(p)
for i in range(0, p + 1, 3):
    lambda_fraction *= Fraction(-(4 * i + 1) * (4 * i + 7), 108 * (i + 3) * (i + 2))
lambda_residue = lambda_fraction.numerator * pow(lambda_fraction.denominator, -1, p) % p
assert lambda_residue == 62
value = (G * (A / B) ** (p + 1) * pow(p + 1, -1, m)).coeff(p)
assert residue_P == ((0, 3), (40, 9))
assert j_centers == [(4868, 0), (1603, 568), (1035, 4473), (1728, 0), (2249, 3479), (3811, 1562)]
assert value == (33 * p, 0)
assert -(value[0] // p) * pow(lambda_residue, -1, p) % p == 51
print('p, basis P(ωP,P), j-centers mod p²:', p, residue_P, j_centers)
print('hraw_(p+1) mod p²:', value)
print('lambda mod p, normalized residue:', lambda_residue, 51)
