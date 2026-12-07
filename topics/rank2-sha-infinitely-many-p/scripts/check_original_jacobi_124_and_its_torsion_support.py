"""Verify both original degree-124 Jacobi sections and rule out torsion at all their additional zeros."""
from hashlib import sha256
from math import gcd, isqrt, prod

L = 512579
N = 253
B_MARK = 33151307
A_CURVE = -595
B_CURVE = -5586
E_MARK = -14
U = (E_MARK % L, 0)
P = (119948, 415692)
V = (188201, 342917)


def inv(value):
    return pow(value % L, -1, L)


def curve(x):
    return (x**3 + A_CURVE * x + B_CURVE) % L


def neg(point):
    return None if point is None else (point[0], -point[1] % L)


def chord(left, right):
    """Return the sum and the chord divided by the vertical at that sum."""
    if left is None or right is None:
        return left or right, ()
    x, y = left
    u, v = right
    if x == u and (y + v) % L == 0:
        return None, (x,)
    if left == right:
        slope = (3 * x**2 + A_CURVE) * inv(2 * y) % L
    else:
        slope = (v - y) * inv(u - x) % L
    z = (slope**2 - x - u) % L
    return (z, (slope * (x - z) - y) % L), (x, y, slope, z)


def add(left, right):
    return chord(left, right)[0]


def multiply(n, point):
    if n < 0:
        return multiply(-n, neg(point))
    result = None
    while n:
        if n % 2:
            result = add(result, point)
        point = add(point, point)
        n //= 2
    return result


def delta(point):
    """The fixed degree-seven CM map from its three kernel x-coordinates."""
    x, y = point
    denominator = x**3 + 63 * x**2 + 1211 * x + 7357
    first = (3 * x**2 + 126 * x + 1211) * inv(denominator) % L
    second_ratio = (6 * x + 126) * inv(denominator) % L
    second = (first**2 - second_ratio) % L
    third = (first**3 - 3 * first * second_ratio * inv(2) + 3 * inv(denominator)) % L
    derivative = 3 * x**2 + A_CURVE
    image_x = 7 * x + 126 + 4 * curve(x) * second - 2 * derivative * first
    image_derivative = 7 + 6 * derivative * second - 8 * curve(x) * third - 12 * x * first
    root = pow(L - 7, (L + 1) // 4, L)
    return image_x * inv(root**2) % L, y * image_derivative * inv(root**3) % L


def orbit(point, step):
    result = []
    current = point
    for _ in range(N):
        result.append(current)
        current = add(current, step)
    assert current == point
    return result


def evaluate_chord(line, point):
    if not line:
        return 1
    x, y = point
    if len(line) == 1:
        return (x - line[0]) % L
    u, v, slope, final_x = line
    return (y - v - slope * (x - u)) * inv(x - final_x) % L


def miller_weight():
    """The divisor of w is (N-1)[-V]+[U-V]-(N-1)[O]-[U]."""
    step = neg(V)
    current = step
    instructions = []
    for bit in bin(N)[3:]:
        current, line = chord(current, current)
        instructions.append((True, line))
        if bit == '1':
            current, line = chord(current, step)
            instructions.append((False, line))
    assert current is None
    denominator = chord(U, step)[1]

    def evaluate(point):
        result = 1
        for square, line in instructions:
            if square:
                result = result**2 % L
            result = result * evaluate_chord(line, point) % L
        return result * inv(evaluate_chord(denominator, point)) % L

    return evaluate


def character(j):
    if gcd(j, N) != 1:
        return 0
    at_11 = 1 if pow(j, 5, 11) == 1 else -1
    at_23 = 1 if pow(j, 11, 23) == 1 else -1
    return at_11 * at_23


def polynomial_value(coefficients, x):
    result = 0
    for coefficient in reversed(coefficients):
        result = (result * x + coefficient) % L
    return result


def interpolate(xs, ys):
    polynomial = []
    newton_basis = [1]
    for x, y in zip(xs, ys):
        difference = (y - polynomial_value(polynomial, x)) * inv(polynomial_value(newton_basis, x)) % L
        polynomial.append(0)
        polynomial = [(a + difference * b) % L for a, b in zip(polynomial, newton_basis)]
        newton_basis = [(a - x * b) % L for a, b in zip([0] + newton_basis, newton_basis + [0])]
    return polynomial


def polynomial_gcd(left, right):
    left, right = left[:], right[:]
    while right:
        while len(left) >= len(right):
            offset = len(left) - len(right)
            scale = left[-1] * inv(right[-1]) % L
            for i, coefficient in enumerate(right):
                left[offset + i] = (left[offset + i] - scale * coefficient) % L
            while left and left[-1] == 0:
                left.pop()
        left, right = right, left
    return [a * inv(left[-1]) % L for a in left]


def main():
    assert all(L % j for j in range(2, isqrt(L) + 1)) and L % 4 == 3
    for generator, eigenvalue in [(P, -B_MARK), (V, B_MARK)]:
        x, y = generator
        assert curve(x) == y**2 % L
        assert multiply(N, generator) is None
        assert multiply(11, generator) and multiply(23, generator)
        assert delta(generator) == multiply(eigenvalue % N, generator)
    roots = [point[0] for point in orbit(U, P)[1:(N+1)//2]]
    assert len(set(roots)) == 126
    weight = miller_weight()
    xs, ys = [], []
    symmetric_factor = None
    for x in range(30, L):
        y = pow(curve(x), (L+1)//4, L)
        point = (x, y)
        s = (x - E_MARK) % L
        if y**2 % L != curve(x) or not s or multiply(N, point) is None:
            continue
        translated = orbit(point, V)
        if None in translated:
            continue
        try:
            weights = [weight(q) for q in translated]
            a = prod(weights) % L
            b = weight(neg(point)) * weight(add(point, neg(V))) % L
            factor = pow(b, (N-1)//2, L) * inv(a) % L
        except ValueError:  # A divisor or an intermediate Miller chord meets this orbit.
            continue
        assert a**2 % L == pow(b, N, L)
        if symmetric_factor is None:
            symmetric_factor = factor
        assert factor == symmetric_factor
        value, scalar = 0, 1
        for j, (q, multiplier) in enumerate(zip(translated, weights)):
            if character(j):
                base_value = prod(q[0] - root for root in roots) % L
                value = (value + character(j) * scalar * base_value) % L
            scalar = scalar * factor * multiplier % L
        assert scalar == 1
        xs.append(s)
        ys.append(value * inv(s) % L)
        if len(xs) == 130:
            break
    assert len(set(xs)) == 130
    polynomial = interpolate(xs[:125], ys[:125])
    assert all(polynomial_value(polynomial, s) == y for s, y in zip(xs, ys))
    polynomial = [a * inv(polynomial[-1]) % L for a in polynomial]
    reciprocal = [polynomial[124-i] * pow(-7, 124-i, L) * inv(polynomial[0]) % L for i in range(125)]
    result = polynomial_gcd(polynomial, reciprocal)
    assert result == [1]
    assert symmetric_factor == 474197
    digest = sha256(','.join(map(str, polynomial)).encode('ascii')).hexdigest()
    assert digest == "5233eecc6689f0dc95477690cc822d4272062b3076e7769c434ee615b845810e"
    print("prime", L, "symmetric theta scalar", symmetric_factor)
    print("degree", len(polynomial)-1, "reciprocal gcd", result)
    print("ascending monic coefficients SHA-256", digest)

    return polynomial


def prime_list(limit):
    return [p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


class Quotient:
    """Arithmetic in F_L[s]/modulus, for a monic modulus given in ascending order."""

    def __init__(self, modulus):
        self.modulus = modulus

    def add(self, a, b, factor=1):
        v = [(a[i] if i < len(a) else 0) + factor * (b[i] if i < len(b) else 0)
             for i in range(max(len(a), len(b)))]
        return self.reduce(v)

    def reduce(self, v):
        v = v[:]
        degree = len(self.modulus) - 1
        for i in range(len(v)-1, degree-1, -1):
            scalar = v[i] % L
            if scalar:
                shift = i - degree
                for j, c in enumerate(self.modulus[:-1]):
                    v[shift+j] -= scalar * c
        v = [c % L for c in v[:degree]]
        while v and v[-1] == 0:
            v.pop()
        return v

    def mul(self, a, b):
        if not a or not b:
            return []
        v = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                v[i+j] += x*y
        return self.reduce(v)

    def pow(self, a, n):
        v = [1]
        while n:
            if n % 2:
                v = self.mul(v, a)
            a = self.mul(a, a)
            n //= 2
        return v


def cumulative_small_torsion_bound():
    t0, t1 = 2, 508
    l_power = 1
    primes = prime_list(249)
    exponents = dict.fromkeys(primes, 0)
    for n in range(1, 249):
        l_power *= L
        trace = t1
        t0, t1 = t1, 508*t1-L*t0
        if n % 2:
            continue
        order = l_power + 1 - trace
        for p in primes:
            exponent = 0
            while order % p == 0:
                exponent += 1
                order //= p
            exponents[p] = max(exponents[p], exponent)
    return prod(p**e for p, e in exponents.items())


def multiplication_denominator(ring, n):
    mul = ring.mul
    add = ring.add
    s = [0, 1]

    def square(a):
        return mul(a, a)

    def double(point):
        x, z = point
        xx, zz, xz = square(x), square(z), mul(x, z)
        return (square(add(xx, zz, 7)), mul([4], mul(xz, add(add(xx, xz, -42), zz, -7))))

    def differential_add(left, right):
        x, z = left
        y, w = right
        return (square(add(mul(x, y), mul(z, w), 7)), mul(s, square(add(mul(x, w), mul(y, z), -1))))

    left, right = ([1], []), (s, [1])
    for bit in bin(n)[2:]:
        middle = differential_add(left, right)
        if bit == '0':
            left, right = double(left), middle
        else:
            left, right = middle, double(right)
    return left[1]


def check_cubic(polynomial):
    cubic = [163233, 1553, 182034, 1]
    field = Quotient(cubic)
    s = [0, 1]
    assert not field.reduce(polynomial)
    assert polynomial_gcd(cubic, field.add(field.pow(s, L), s, -1)) == [1]
    x = field.add(s, [14], -1)
    d = field.add(field.add(field.pow(x, 3), x, -595), [5586], -1)
    q = L**3
    assert field.pow(d, (q-1)//2) == [L-1]
    t3 = 508**3 - 3*L*508
    group_order = q + 1 + t3
    small = 1
    remaining = group_order
    for p in prime_list(249):
        while remaining % p == 0:
            small *= p
            remaining //= p
    assert (group_order, small) == (134673586602206656, 9664)
    # The Kummer ladder on the original curve also tests the twist over F_(L^3).
    assert not multiplication_denominator(field, group_order)
    assert multiplication_denominator(field, small)
    print("cubic group order and smooth part", group_order, small)


def verify_all_nontorsion(polynomial):
    derivative = [i * coefficient % L for i, coefficient in enumerate(polynomial) if i]
    assert polynomial_gcd(polynomial, derivative) == [1]
    bound = cumulative_small_torsion_bound()
    assert bound == 119450367162707481112392394555845891031742419766117632342038167031601839079280522700603206230902972191272141401396251197440000
    denominator = multiplication_denominator(Quotient(polynomial), bound)
    result = polynomial_gcd(polynomial, denominator)
    assert result == [1]
    print("bounded-prime multiple", bound)
    print("gcd with its multiplication denominator", result)
    check_cubic(polynomial)


if __name__ == "__main__":
    verify_all_nontorsion(main())
