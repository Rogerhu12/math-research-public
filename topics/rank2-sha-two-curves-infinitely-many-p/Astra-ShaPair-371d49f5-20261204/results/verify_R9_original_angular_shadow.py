"""Graph-Frobenius shadows on the fixed third elliptic quotient at 47 and 79."""

from fractions import Fraction
from sympy import Poly, symbols


def shadow(prime):
    x = symbols("x")

    def polynomial(expr):
        return Poly(expr, x, modulus=prime)

    def residue(value):
        return value.numerator * pow(value.denominator, -1, prime) % prime

    r, s, scale, first_x, normalizer = map(
        residue,
        [Fraction(-3425, 3136), Fraction(-73, 48), Fraction(219, 137),
         Fraction(-3136, 25), Fraction(672, 5) ** 3],
    )
    sqrt_scale = next(z for z in range(prime) if (z*z-scale) % prime == 0)
    isom_y_scale = scale * sqrt_scale % prime
    k = r * pow(s, -1, prime) % prime
    cubic = polynomial((1 + 2*r*x)*(1 + (r-s)*x)*(1 + (r+s)*x))
    # t = r + 1/x. A is the equation t^(q-1) = k in this chart.
    # At a prime q, the binomial coefficients for exponent q-1 equal (-1)^j.
    A = polynomial(sum(pow(-r, j, prime) * x**j for j in range(prime))
                   - k*x**(prime-1))
    t = polynomial(r) + polynomial(x).invert(A)

    def power_mod(base, n):
        result = polynomial(1)
        while n:
            if n % 2:
                result = (result * base).rem(A)
            base = (base * base).rem(A)
            n //= 2
        return result

    constant = isom_y_scale * pow(first_x, 3*((prime+1)//2), prime)
    constant = constant * pow(normalizer, -1, prime) % prime
    B = (polynomial(constant*x*x) * power_mod(t, (prime-1)//2)
         * power_mod(t*t - polynomial(r*r), (prime+1)//2)).rem(A)

    while A.degree() > 1:
        # The zero divisor of y-B(x) consists of D_A and the residual
        # intersections. Replacing B by -B replaces them by their negatives.
        quotient, remainder = (cubic - B*B).div(A)
        assert remainder.is_zero
        A = quotient.monic()
        B = (-B).rem(A)
    assert A.degree() == 1
    u = -int(A.nth(0)) % prime
    v = int(B.nth(0)) % prime
    assert (v*v - int(cubic.eval(u))) % prime == 0

    lead = int(cubic.nth(3)) % prime
    point = (lead*u % prime, lead*v % prime)
    a2, a4 = int(cubic.nth(2)) % prime, lead * int(cubic.nth(1)) % prime

    def add(P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        X, Y = P
        U, V = Q
        if X == U and (Y + V) % prime == 0:
            return None
        if X == U:
            slope = (3*X*X + 2*a2*X + a4) * pow(2*Y, -1, prime)
        else:
            slope = (V-Y) * pow(U-X, -1, prime)
        Z = (slope*slope - a2 - X - U) % prime
        return Z, (slope*(X-Z) - Y) % prime

    order = 1
    current = point
    while current is not None:
        current = add(current, point)
        order += 1
    squares = {j*j % prime for j in range(1, prime)}
    counts = [0, 0, 0]
    for u in range(prime):
        f = int(cubic.eval(u)) % prime
        counts[0 if not f else 1 if f in squares else 2] += 1
    group_order = 1 + counts[0] + 2*counts[1]
    return (prime, r, s, scale, sqrt_scale, k, constant, str(cubic.as_expr()),
            (-int(A.nth(0)) % prime, v), point, order, group_order)




def rational_geometry():
    F = Fraction
    P = (F(-3136, 25), F(77112, 125))
    Q = (F(-144), F(1980))
    r, s = F(-3425, 3136), F(-73, 48)
    R = (F(1), F(25245, 50176))
    for d, (x, y) in ((137, P), (219, Q)):
        assert y*y == x*x*x-d*d*x
    assert P[0]*Q[0] == F(672, 5)**2
    assert R[1]**2 == (R[0]**2-r*r)*(R[0]**2-s*s)
    assert R[1] == P[1]*Q[1]/(F(672, 5)**3)
    a, b = 10275, 14308
    a2, a4 = 4033**2+24583**2, 4033**2*24583**2

    def image(t, w):
        X, W = 9408*t, 9408**2*w
        U = 2*(W+X*X)-a*a-b*b
        V = 2*X*U
        assert V*V == U*(U+4033**2)*(U+24583**2)
        return U, V

    def add(P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        x, y = P
        u, v = Q
        if x == u and y+v == 0:
            return None
        slope = ((3*x*x+2*a2*x+a4)/(2*y) if x == u
                 else (v-y)/(u-x))
        z = slope*slope-a2-x-u
        return z, slope*(x-z)-y

    origin = image(r, F(0))
    D = add(image(*R), (origin[0], -origin[1]))
    assert D == (F(28652396071, 6561),
                 F(-124457581357109000, 531441))
    result = []
    for p, expected_group, expected_point, expected_order in (
            (11, 8, (7, 0), 2), (19, 24, (9, 6), 12)):
        assert 4033**2 * 24583**2 * (4033**2-24583**2) % p != 0
        vals = [(x**3+a2*x*x+a4*x) % p for x in range(p)]
        count = 1+sum(1 if v == 0 else
                      2 if pow(v, (p-1)//2, p) == 1 else 0 for v in vals)
        red = tuple(t.numerator*pow(t.denominator, -1, p) % p for t in D)

        def add_mod(P, Q):
            if P is None:
                return Q
            if Q is None:
                return P
            x, y = P
            u, v = Q
            if x == u and (y+v) % p == 0:
                return None
            slope = ((3*x*x+2*a2*x+a4)*pow(2*y, -1, p) if x == u
                     else (v-y)*pow(u-x, -1, p)) % p
            z = (slope*slope-a2-x-u) % p
            return z, (slope*(x-z)-y) % p

        current, order = red, 1
        while current is not None:
            current = add_mod(current, red)
            order += 1
        assert (count, red, order) == (expected_group, expected_point, expected_order)
        result.append((p, count, red, order, 2*(p+1)-count))
    return D, result


if __name__ == "__main__":
    print("rational_geometry", rational_geometry())
    expected = {
        47: ((22, 18), (44, 36), 7, 56),
        79: ((60, 21), (77, 23), 11, 88),
    }
    for prime in (47, 79):
        result = shadow(prime)
        assert result[-4:] == expected[prime]
        print("shadow", result)
