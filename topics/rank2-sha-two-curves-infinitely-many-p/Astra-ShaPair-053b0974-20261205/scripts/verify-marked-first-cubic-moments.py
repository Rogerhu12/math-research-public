"""Determine the two marked cubic moments by a finite ray sum and rational isolation.

Inputs for the two complex central values are the published exact intervals in
R257 (3). No Hecke coefficient or approximate functional equation is recomputed.
Run with plain Python 3.8 or later.
"""
from fractions import Fraction as F
from math import isqrt

TESTS = (
    (137, 1201217, 1200121, (3, 954561), 916085, 591872, 1122304, 256),
    (219, 12278017, 12274513, (630270, 10802675), 7252213, 1327104, 12269825, 4096),
)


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
            total = (total + chi*unit*(-x*eQ-y)) % ell
            count += 1
        assert inverse == 1
    return count, total, total*pow(4*f, -1, ell) % ell


def sqrt_bounds(x, precision=10**25):
    x = F(x)
    low = isqrt((x.numerator*precision**2)//x.denominator)
    return F(low, precision), F(low+1, precision)


def atan_bounds(q):
    # 16 terms, alternating decreasing series for arctan(1/q).
    partial = sum(F((-1)**n, (2*n+1)*q**(2*n+1)) for n in range(16))
    error = F(1,33*q**33)
    return partial, partial+error


def scale_bounds(d):
    a_low, a_high = sqrt_bounds(2)
    b_low = b_high = F(1)
    for _ in range(6):
        a_low, b_low = (a_low+b_low)/2, sqrt_bounds(a_low*b_low)[0]
        a_high, b_high = (a_high+b_high)/2, sqrt_bounds(a_high*b_high)[1]
    # b_n <= AGM <= a_n, with outward rounding.
    pi_low = 16*atan_bounds(5)[0] - 4*atan_bounds(239)[1]
    pi_high = 16*atan_bounds(5)[1] - 4*atan_bounds(239)[0]
    sqrt_low, sqrt_high = sqrt_bounds(d)
    return d*sqrt_low*b_low**3/pi_high**2, d*sqrt_high*a_high**3/pi_low**2


def ceil(x):
    return -((-x.numerator)//x.denominator)


for d, ell, i, P, L_numerator, expected_count, expected_raw, expected_J in TESTS:
    count, raw, J_P = finite_sum(d, ell, i, P)
    assert (count, raw) == (expected_count, expected_raw)
    D0 = 4*(8*d)**2
    c_low, c_high = scale_bounds(d)
    lower = ceil(D0*c_low*F(L_numerator,10**6))
    upper_fraction = D0*c_high*F(L_numerator+1,10**6)
    upper = upper_fraction.numerator//upper_fraction.denominator
    # Include ALL four orientations for the chosen primitive Gaussian basis P.
    residues = sorted({D0*J_P*z % ell for z in (1,-1,i,-i)})
    survivors = []
    for r in residues:
        start = r+ell*ceil(F(lower-r,ell))
        survivors.extend(range(start,upper+1,ell))
    assert survivors == [D0*expected_J]
    print(f"d={d}, ell={ell}, i={i}, P={P}, terms={count}, 4fJ(P)={raw}, J(P)={J_P}")
    print(f"4f^2 J in [{lower},{upper}], residues={residues}, surviving J={expected_J}")
