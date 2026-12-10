"""A modular certificate for the first inert return to index 1 on E_137 and E_219.

The chosen torsion bases can have any Gaussian phase; this test certifies
nonvanishing of the fixed characteristic-zero sums, not their exact values.
Run under Python 3.8+. No external packages or files are required.
"""
from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def residue_table(l):
    squares = {a * a % l for a in range(1, l)}
    return [0] + [1 if a in squares else -1 for a in range(1, l)]


def finite_sum(d, ell, i, P):
    f = 8*d
    assert prime(ell) and i*i % ell == ell-1
    assert (P[1]**2 - P[0]**3 + d*d*P[0]) % ell == 0

    def neg(A):
        return None if A is None else (A[0], -A[1] % ell)

    def rotate(A):
        return None if A is None else (-A[0] % ell, i*A[1] % ell)

    def slope(A, B):
        x, y = A
        if A == B:
            return (3*x*x-d*d) * pow(2*y, -1, ell) % ell
        return (y-B[1]) * pow(x-B[0], -1, ell) % ell

    def chord_sum(A, B, slope_value):
        x = (slope_value**2 - A[0] - B[0]) % ell
        y = (slope_value*(A[0] - x) - A[1]) % ell
        return x, y

    def add(A, B):
        if A is None:
            return B
        if B is None:
            return A
        if A == neg(B):
            return None
        return chord_sum(A, B, slope(A, B))

    def multiple(k, A):
        if k < 0:
            return multiple(-k, neg(A))
        result = None
        while k:
            if k % 2:
                result = add(result, A)
            A = add(A, A)
            k //= 2
        return result

    assert multiple(f, P) is None
    # The integers below give f/lambda for every Gaussian prime above 2d.
    quotients = [(f//2, -f//2)]
    if d == 137:
        quotients += [(11*f//137, s*4*f//137) for s in (-1,1)]
        old_primes = (137,)
    else:
        quotients += [(f//3, 0), (3*f//73, 8*f//73), (3*f//73, -8*f//73)]
        old_primes = (3, 73)
    for x, y in quotients:
        assert add(multiple(x,P), multiple(y,rotate(P))) is not None
    # P is a generator of the *whole* Gaussian f-torsion, not just of an
    # abstract cyclic group of order f. The two ordinary axes meet only at O.
    assert rotate(rotate(P)) == neg(P)
    points = [None, P]
    cumulative = [0, 0]
    for j in range(1, f-1):
        m = slope(points[j], P)
        points.append(chord_sum(points[j], P, m))
        cumulative.append((cumulative[j] + m) % ell)
    assert points[-1] == neg(P)
    e1 = -cumulative[-1]*pow(f, -1, ell) % ell
    e = [(j*e1 + v) % ell for j,v in enumerate(cumulative)]
    assert e[-1] == -e1 % ell
    rotated = list(map(rotate, points))
    signs = [(l, residue_table(l)) for l in old_primes]
    sign_by_norm = []
    for a in range(d):
        s = 1
        for l, table in signs:
            s *= table[a % l]
        sign_by_norm.append(s)
    total = count = 0
    for a, A in enumerate(points):
        # Batch-invert the nonzero x-coordinate differences in this row.
        row = []
        products = [1]
        for b in range(1-(a%2), f, 2):
            chi = sign_by_norm[(a*a+b*b) % d]
            if not chi:
                continue
            B = rotated[b]
            denominator = ((A[0]-B[0]) % ell) if A and B else 1
            assert denominator
            products.append((products[-1]*denominator) % ell)
            row.append((b, B, chi, denominator))
        inverse = pow(products[-1], -1, ell)
        for j in reversed(range(len(row))):
            b, B, chi, denominator = row[j]
            denominator_inverse = inverse*products[j] % ell
            inverse = inverse*denominator % ell
            if A is None:
                x,y = B
                eQ = -i*e[b] % ell
            elif B is None:
                x,y = A
                eQ = e[a]
            else:
                m = (A[1]-B[1])*denominator_inverse % ell
                x,y = chord_sum(A,B,m)
                eQ = (e[a]-i*e[b]+m) % ell
            if a % 2:
                unit = 1 if (a+b) % 4 == 1 else -1
            else:
                unit = i if (a-b) % 4 == 1 else -i
            # g conjugate(c) = (5a+4b) + i(4a-5b).
            xa, xb = (5*a + 4*b) % f, (4*a - 5*b) % f
            x_mirror = add(points[xa], rotated[xb])[0]
            assert x != 0
            value = x_mirror * (-eQ - y*pow(x, -1, ell))
            total = (total + chi*unit*value) % ell
            count += 1
        assert inverse == 1
    return count, total, total*pow(4*f, -1, ell) % ell


for d, prime_to_d, root_i, base, expected in (
    (137, 1201217, 1200121, (3, 954561), (591872, 1008194, 34754)),
    (219, 12278017, 12274513, (630270, 10802675), (1327104, 12100723, 3668663)),
):
    actual = finite_sum(d, prime_to_d, root_i, base)
    assert actual == expected, (d, actual, expected)
    print(f"d={d}, ell={prime_to_d}, terms={actual[0]}, 4f S(P)={actual[1]}, S(P)={actual[2]}")
