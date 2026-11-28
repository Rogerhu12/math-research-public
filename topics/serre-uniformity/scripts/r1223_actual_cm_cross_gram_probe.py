#!/usr/bin/env python3
"""NEW R1218--R1223 actual CM cross-Gram, public Actions execution only.

Fixed primes: 59, 71, 83.  Python standard library only.
Two readings: original canonical Gram and independently solved primitive trace.
No old R1199/R1201 functional is computed.  No all-prime assertion is made.
"""
from math import comb
import json
import signal
import sys
import time


def timeout_handler(signum, frame):
    raise TimeoutError("fixed R1223 probe exceeded its 110-second budget")


class Fp2:
    """F_p[i], i^2=-1, only for the three fixed p=3 mod 4 primes."""
    def __init__(self, p):
        self.p = p
        assert p % 4 == 3
        self.zero = (0, 0)
        self.one = (1, 0)

    def c(self, x):
        return (x % self.p, 0)

    def add(self, x, y):
        return ((x[0]+y[0]) % self.p, (x[1]+y[1]) % self.p)

    def neg(self, x):
        return ((-x[0]) % self.p, (-x[1]) % self.p)

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def mul(self, x, y):
        return ((x[0]*y[0]-x[1]*y[1]) % self.p,
                (x[0]*y[1]+x[1]*y[0]) % self.p)

    def pow(self, x, k):
        assert k >= 0
        ans = self.one
        while k:
            if k & 1:
                ans = self.mul(ans, x)
            x = self.mul(x, x)
            k >>= 1
        return ans

    def inv(self, x):
        norm = (x[0]*x[0]+x[1]*x[1]) % self.p
        assert norm
        z = pow(norm, -1, self.p)
        return (x[0]*z % self.p, -x[1]*z % self.p)

    def div(self, x, y):
        return self.mul(x, self.inv(y))

    def poly(self, coefs, x):
        ans = self.zero
        for c in reversed(coefs):
            ans = self.add(self.mul(ans, x), self.c(c))
        return ans


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def poly_add(a, b, p):
    c = [0]*max(len(a), len(b))
    for j in range(len(a)):
        c[j] += a[j]
    for j in range(len(b)):
        c[j] += b[j]
    return trim([x % p for x in c])


def poly_scale(a, z, p):
    return trim([z*x % p for x in a])


def poly_mul(a, b, p):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j]+x*y) % p
    return trim(c)


def poly_shift(a, j):
    return [0]*j+list(a)


def poly_derivative(a, p):
    return trim([j*a[j] % p for j in range(1, len(a))])


def r_power(k, p):
    return [comb(k, j)*(-1)**j % p for j in range(k+1)]


def positive_inverse(target, p, n):
    """D_op P=b*target(B), by the exact triangular coefficient formula."""
    inv2 = pow(2, -1, p)
    out = [0]*(n+1)
    for j in range(n, -1, -1):
        up = 3*(j+1)*(3*j+2)*out[j+1] if j < n else 0
        den = 9*(j+inv2)**2 % p
        assert den
        out[j] = (up-target[j])*pow(den, -1, p) % p
    check = []
    for j in range(n+1):
        up = 3*(j+1)*(3*j+2)*out[j+1] if j < n else 0
        check.append((up-9*(j+inv2)**2*out[j]) % p)
    assert check == [c % p for c in target]
    return out


def solve_unique(columns, target, p):
    """Independent overdetermined finite F_p linear solve, not an ODE recursion."""
    nc = len(columns)
    nr = max(max(map(len, columns)), len(target))
    matrix = [
        [(columns[j][i] if i < len(columns[j]) else 0) % p
         for j in range(nc)]
        + [(target[i] if i < len(target) else 0) % p]
        for i in range(nr)
    ]
    original = [row[:] for row in matrix]
    row = 0
    pivots = []
    for col in range(nc):
        pivot = next((k for k in range(row, nr) if matrix[k][col]), None)
        assert pivot is not None, ("nonunique primitive", col)
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        z = pow(matrix[row][col], -1, p)
        matrix[row] = [z*x % p for x in matrix[row]]
        for k in range(nr):
            if k != row and matrix[k][col]:
                z = matrix[k][col]
                matrix[k] = [(x-z*y) % p
                             for x, y in zip(matrix[k], matrix[row])]
        pivots.append((row, col))
        row += 1
    for k in range(row, nr):
        assert all(x == 0 for x in matrix[k][:-1])
        assert matrix[k][-1] == 0, "primitive equation inconsistent"
    out = [0]*nc
    for k, col in pivots:
        out[col] = matrix[k][-1]
    for r in original:
        assert sum(x*y for x, y in zip(r[:-1], out)) % p == r[-1]
    return trim(out)


def primitive_polynomial(Q, TA, p, n):
    """f_A=u H_A(B), d f_A=u TA/(r A) db, solved in degree <=2n+1."""
    Qprime = poly_derivative(Q, p)
    r = [1, -1 % p]
    # L H = 3 B r Q H' + ((3B-2)Q-6B r Q')H.
    first = poly_scale(poly_shift(poly_mul(r, Q, p), 1), 3, p)
    zeroth = poly_add(
        poly_mul([-2 % p, 3], Q, p),
        poly_scale(poly_shift(poly_mul(r, Qprime, p), 1), -6, p), p)
    columns = []
    for j in range(2*n+2):
        col = poly_shift(zeroth, j)
        if j:
            col = poly_add(col, poly_scale(poly_shift(first, j-1), j, p), p)
        columns.append(col)
    H = solve_unique(columns, TA, p)
    assert len(H)-1 == 2*n+1
    return H


def wronskian_primitive(Q, T, p, n):
    """F_T=r^(2n+3)(A T'-T A'), computed directly as a B-polynomial."""
    Qprime = poly_derivative(Q, p)
    Tprime = poly_derivative(T, p)
    term1 = poly_scale(poly_shift(poly_mul(Q, Tprime, p), 1), 3, p)
    aprime = poly_add(Q, poly_scale(poly_shift(Qprime, 1), 3, p), p)
    W = poly_add(term1, poly_scale(poly_mul(T, aprime, p), -1, p), p)
    F = poly_mul(r_power(2*n+3, p), W, p)
    assert len(F)-1 <= 4*n+3
    return F


def one_prime(p):
    assert p in (59, 71, 83)
    assert p > 37 and p % 12 == 11
    n = (p-5)//6
    m = (p-1)//2
    assert m == 3*n+2
    field = Fp2(p)
    Q0 = comb(m, n) % p
    Q = [
        Q0*comb(n, j)**2*pow(comb(2*n+2+j, j), -1, p) % p
        for j in range(n+1)
    ]
    assert Q[-1] == 1
    Qprime = poly_derivative(Q, p)
    TA = positive_inverse(Q, p, n)
    Sstar = [comb(n, j)*(-1)**(n-j) % p for j in range(n+1)]
    Tstar = positive_inverse(Sstar, p, n)
    H_A = primitive_polynomial(Q, TA, p, n)
    Fstar = wronskian_primitive(Q, Tstar, p, n)
    FA = wronskian_primitive(Q, TA, p, n)

    # Independent polynomial identity F'_T=r^(2n+2) A D_op(T).
    # In B coordinates, divide the b^2 factor: 3 dF/dB=r^(2n+2)Q*target.
    for F, target in ((Fstar, Sstar), (FA, Q)):
        lhs = poly_scale(poly_derivative(F, p), 3, p)
        rhs = poly_mul(r_power(2*n+2, p), poly_mul(Q, target, p), p)
        assert trim(lhs) == trim(rhs), "Wronskian derivative mismatch"

    def datum(s):
        b3 = field.pow(s, 3)
        r = field.sub(field.one, b3)
        q = field.poly(Q, b3)
        aprime = field.add(
            q, field.mul(field.c(3), field.mul(b3, field.poly(Qprime, b3))))
        return b3, r, q, aprime

    roots = []
    for a in range(p):
        for b in range(p):
            s = (a, b)
            b3, r, q, aprime = datum(s)
            if field.mul(s, q) == field.zero:
                assert r != field.zero and aprime != field.zero
                roots.append(s)
    assert len(roots) == 3*n+1

    cross = field.zero
    self_pair = field.zero
    trace_cross = field.zero
    trace_self = field.zero
    phase_errors = 0
    for s in roots:
        b3, r, q, aprime = datum(s)
        sp = field.pow(s, p)
        assert sp == (s[0], -s[1] % p)
        bp3, rp, qp, ap = datum(sp)
        Bs = field.mul(field.c(2), field.mul(field.pow(r, n+2), aprime))
        Bs2 = field.mul(Bs, Bs)
        phase_errors += (Bs2[1] != 0)
        Bsp = field.mul(field.c(2), field.mul(field.pow(rp, n+2), ap))
        assert field.mul(Bsp, Bsp) == Bs2
        den = field.mul(field.mul(r, aprime), field.mul(rp, ap))
        ta = field.poly(TA, b3)
        tap = field.poly(TA, bp3)
        tst = field.poly(Tstar, b3)

        # Reading 1: the unchanged canonical actual-Lie Gram.
        cross = field.add(cross, field.div(field.mul(Bs2, field.mul(tst, tap)), den))
        self_pair = field.add(self_pair, field.div(field.mul(Bs2, field.mul(ta, tap)), den))

        # Reading 2: the independently solved global primitive.
        hp = field.poly(H_A, bp3)
        h = field.poly(H_A, b3)
        assert h == field.div(field.mul(field.c(m), ta), field.mul(r, aprime))
        trace_cross = field.add(trace_cross, field.mul(field.poly(Fstar, b3), hp))
        trace_self = field.add(trace_self, field.mul(field.poly(FA, b3), hp))

    assert phase_errors == 0
    assert cross[1] == self_pair[1] == trace_cross[1] == trace_self[1] == 0
    gram_scale = 3*m*m*pow(2, -1, p) % p
    gram_cross = gram_scale*cross[0] % p
    gram_self = gram_scale*self_pair[0] % p
    primitive_cross = -6*m*trace_cross[0] % p
    primitive_self = -6*m*trace_self[0] % p
    assert gram_cross == primitive_cross
    assert gram_self == primitive_self
    return {
        "p": p, "n": n, "ss_roots": len(roots), "Q0": Q0,
        "new_cross_sum": cross[0],
        "B_vstar_vA_over_gamma2": gram_cross,
        "same_cross_from_primitive_trace": primitive_cross,
        "B_actual_Splus_vA": -gram_cross*pow(3, -1, p) % p,
        "new_CM_self_sum": self_pair[0],
        "B_vA_vA_over_gamma2": gram_self,
        "same_self_from_primitive_trace": primitive_self,
        "all_canonical_Bs_squared_in_Fp": True,
        "H_A_B_degree": len(H_A)-1,
        "actual_Splus_scale": "vstar multiplied by -1/(3 gamma^2), a proved unit",
    }


if __name__ == "__main__":
    assert len(sys.argv) == 1, "no variable primes or unbounded options"
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(110)
    start = time.monotonic()
    print(json.dumps({
        "probe": "NEW-R1223-actual-CM-cross-Gram",
        "primes": [59, 71, 83],
        "scope": "direction test only; no all-prime claim; no old window",
        "readings": ["canonical actual Gram", "independent primitive trace"],
    }, sort_keys=True), flush=True)
    for prime in (59, 71, 83):
        print(json.dumps(one_prime(prime), sort_keys=True), flush=True)
    signal.alarm(0)
    print(json.dumps({"elapsed_seconds": round(time.monotonic()-start, 3)},
                     sort_keys=True), flush=True)
