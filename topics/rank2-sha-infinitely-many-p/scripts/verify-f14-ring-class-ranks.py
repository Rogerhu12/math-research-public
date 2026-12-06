"""Independently verify the two finite reductions and the torsion test printed by GP."""
import ast
import sys
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def is_prime(q):
    return q >= 2 and all(q % i for i in range(2, isqrt(q) + 1))


def cardinality(d, q):
    roots = [0] * q
    for y in range(q):
        roots[y * y % q] += 1
    return 1 + sum(roots[(x**3 + d) % q] for x in range(q))


def add(P, Q, q):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and (y + v) % q == 0:
        return None
    slope = (3*x*x * pow(2*y, -1, q) if P == Q else (v-y) * pow(u-x, -1, q)) % q
    a = (slope*slope-x-u) % q
    return a, (slope*(x-a)-y) % q


def mul(P, n, q):
    R = None
    while n:
        if n % 2:
            R = add(R, P, q)
        P = add(P, P, q)
        n //= 2
    return R


def reduction(P, q):
    if P[0].denominator % q == 0:
        return None
    return tuple(z.numerator * pow(z.denominator, -1, q) % q for z in P)


def good(d, q, ell):
    check(is_prime(q) and q != ell and gcd(6*d, q) == 1, "invalid reduction prime")


def verify(record):
    d, raw_P, raw_Q, cert, tors = record
    ell, *rows = cert
    check(ell in (11, 13) and len(rows) == 2 and rows[0][0] != rows[1][0], "invalid witness dimensions")
    P, Q = [tuple(Fraction(*v) for v in pair) for pair in (raw_P, raw_Q)]
    for x, y in (P, Q):
        check(y*y == x**3+d, "rational point is off the model")
    for q, n, a, b, raw_B in rows:
        good(d, q, ell)
        check(cardinality(d, q) == n and n % ell == 0 and n % (ell*ell), "incorrect group order")
        B = tuple(z % q for z in raw_B)
        x, y = B
        check((y*y-x**3-d) % q == 0 and mul(B, ell, q) is None, "incorrect cyclic generator")
        check(0 <= a < ell and 0 <= b < ell, "incorrect coefficient range")
        check(mul(B, a, q) == mul(reduction(P, q), n//ell, q), "first reduction mismatch")
        check(mul(B, b, q) == mul(reduction(Q, q), n//ell, q), "second reduction mismatch")
    a, b = rows[0][2:4]
    c, e = rows[1][2:4]
    check((a*e-b*c) % ell != 0, "dependent reduction rows")
    q, n = tors
    good(d, q, ell)
    check(cardinality(d, q) == n and n % ell != 0, "rational torsion witness failed")
    return d


def sixthfree(d):
    for p in (2, 3, 7, 17):
        while d % (p**6) == 0:
            d //= p**6
    return d


def main(path, base):
    rows = {}
    certs = set()
    for line in Path(path).read_text().splitlines():
        if line.startswith("CERT "):
            d = verify(ast.literal_eval(line.removeprefix("CERT ")))
            check(d not in certs, "repeated certificate")
            certs.add(d)
        elif line.startswith("ROW_DONE "):
            b, tw, quad, d, lo, hi, points, certified = ast.literal_eval(line.removeprefix("ROW_DONE "))
            check(b == base and d == sixthfree(b*tw*quad), "incorrect model")
            check(d not in rows and 0 <= points <= lo <= hi and certified in (0, 1), "inconsistent rank row")
            check((points >= 2) == bool(certified), "missing point certificate")
            rows[d] = (tw, quad, certified)
    check({(tw, quad) for tw, quad, _ in rows.values()} == {(t,q) for t in (1,784,9604) for q in (1,-343)}, "missing curves")
    check(certs == {d for d, (_, _, certified) in rows.items() if certified}, "receipt mismatch")
    print(f"Verified {len(rows)} distinct models and {len(certs)} independent point-pair certificates for base {base}.")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
