#!/usr/bin/env python3
"""New actual whole-MW paired Cartier/CM criterion. Public Actions ONLY.

Fixed primes 59,71,83; no old cross-Gram/SS-log/jet window is rerun.
Both decks and the entire original period are retained. Zero ranks accepted.
"""
from math import comb
import hashlib
import json
import signal
import sys
import time

from r1223_actual_cm_cross_gram_probe import (
    Fp2, trim, poly_add, poly_mul, poly_scale, poly_shift,
    poly_derivative, r_power, positive_inverse, solve_unique,
)


def alarm(signum, frame):
    raise TimeoutError("new R1233 paired criterion exceeded 110 seconds")


def coef(a, j):
    return a[j] if 0 <= j < len(a) else 0


def ppower(a, e, p):
    out = [1]
    while e:
        if e & 1:
            out = poly_mul(out, a, p)
        a = poly_mul(a, a, p) if e > 1 else a
        e >>= 1
    return out


def smul(a, b, n, p):
    out = [0]*(n+1)
    for i, x in enumerate(a[:n+1]):
        for j, y in enumerate(b[:n+1-i]):
            out[i+j] = (out[i+j]+x*y) % p
    return out


def sinv(a, n, p):
    out = [pow(a[0], -1, p)]+[0]*n
    for j in range(1, n+1):
        out[j] = -out[0]*sum(coef(a, i)*out[j-i] for i in range(1, j+1)) % p
    return out


def spower(a, e, n, p):
    out = [1]+[0]*n
    while e:
        if e & 1:
            out = smul(out, a, n, p)
        a = smul(a, a, n, p)
        e >>= 1
    return out


def scompose(a, x, n, p):
    out = [0]*(n+1)
    for c in reversed(a[:n+1]):
        out = smul(out, x, n, p)
        out[0] = (out[0]+c) % p
    return out


def binomial_series(e, n, p):
    out = [1]
    for j in range(1, n+1):
        out.append(out[-1]*(j-1-e)*pow(j, -1, p) % p)
    return out


def transpose(a):
    return [list(x) for x in zip(*a)]


def mv(a, v, p):
    return [sum(x*y for x, y in zip(row, v)) % p for row in a]


def mm(a, b, p):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) % p for col in bt] for row in a]


def rank(a, p):
    a = [r[:] for r in a]
    row = 0
    for col in range(len(a[0])):
        k = next((i for i in range(row, len(a)) if a[i][col] % p), None)
        if k is None:
            continue
        a[row], a[k] = a[k], a[row]
        z = pow(a[row][col], -1, p)
        a[row] = [z*x % p for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                z = a[i][col]
                a[i] = [(x-z*y) % p for x, y in zip(a[i], a[row])]
        row += 1
        if row == len(a):
            break
    return row


def solve_square(a, y, p):
    ans = solve_unique(transpose(a), y, p)
    ans += [0]*(len(a)-len(ans))
    assert mv(a, ans, p) == y
    return ans


def bpoly(coefficients, shift):
    out = [0]*(3*(len(coefficients)-1)+shift+1)
    for j, c in enumerate(coefficients):
        out[3*j+shift] = c
    return trim(out)


def dop(t, p):
    d1 = poly_derivative(t, p)
    d2 = poly_derivative(d1, p)
    ans = poly_mul([1, 0, 0, -1 % p], d2, p)
    ans = poly_add(ans, poly_scale(poly_shift(d1, 2), -4, p), p)
    return poly_add(ans, poly_scale(poly_shift(t, 1), -9*pow(4, -1, p), p), p)


def derivative_jets(t, n, p):
    out = []
    for _ in range(n):
        out.append(sum(t) % p)
        t = poly_derivative(t, p)
    return out


def periods(Q, p, n):
    k = n+1
    half, sixth = pow(2, -1, p), pow(6, -1, p)
    F, G = [1], [1]
    for j in range(1, k+1):
        F.append(F[-1]*(j-1+sixth)**2*pow((j-1+4*sixth)*j % p, -1, p) % p)
        G.append(G[-1]*(j-1+half)**2*pow((j-1+8*sixth)*j % p, -1, p) % p)
    f_over_g = smul(F, sinv(G, k, p), k, p)
    weight = spower(f_over_g, 3*k, k, p)
    g_over_f = smul(G, sinv(F, k, p), k, p)
    y_series = [0]+spower(g_over_f, 3, k-1, p)
    # Independent formal composition inverse: each new coefficient is linear.
    inverse = [0, 1]+[0]*(k-1)
    for j in range(2, k+1):
        inverse[j] = -scompose(y_series, inverse, j, p)[j] % p
    assert scompose(y_series, inverse, k, p) == [0, 1]+[0]*(k-1)
    assert scompose(inverse, y_series, k, p) == [0, 1]+[0]*(k-1)
    invQ = sinv(Q, k, p)
    answer = []
    for count, exponent in ((n+1, -pow(3, -1, p)), (n, pow(3, -1, p))):
        row = []
        for j in range(count):
            R = [-x % p for x in smul(binomial_series(j+exponent, k, p), invQ, k, p)]
            dr = poly_derivative(R, p)
            lagrange = smul(dr, weight, k-1, p)[k-1]*pow(k, -1, p) % p
            direct = scompose(R, inverse, k, p)[k]
            assert lagrange == direct, "two complete period readings disagree"
            row.append(lagrange)
        answer.append(row)
    return answer


def one_prime(p):
    assert p in (59, 71, 83)
    n, m = (p-5)//6, (p-1)//2
    q0 = comb(m, n) % p
    Q = [q0*comb(n, j)**2*pow(comb(2*n+2+j, j), -1, p) % p for j in range(n+1)]
    K0 = poly_mul(r_power(4*n+2, p), ppower(Q, p-3, p), p)
    AC = [[coef(K0, p*l+4*n+4-j) for j in range(n+1)] for l in range(n)]
    BC = [[coef(K0, p*l-j) for j in range(n)] for l in range(n+1)]
    assert rank(AC, p) == rank(BC, p) == n
    TA = positive_inverse(Q, p, n)
    assert mv(AC, TA, p) == [0]*n

    field = Fp2(p)
    qp = poly_derivative(Q, p)
    def datum(s):
        b3 = field.pow(s, 3)
        r = field.sub(field.one, b3)
        q = field.poly(Q, b3)
        ap = field.add(q, field.mul(field.c(3), field.mul(b3, field.poly(qp, b3))))
        return b3, r, q, ap
    roots = []
    for x in range(p):
        for y in range(p):
            s = (x, y)
            b3, r, q, ap = datum(s)
            if field.mul(s, q) == field.zero:
                assert r != field.zero and ap != field.zero
                roots.append(s)
    assert len(roots) == 3*n+1
    grams = [[[field.zero for _ in range(c)] for _ in range(c)] for c in (n+1, n)]
    qchecks = 0
    for s in roots:
        bp, r, q, ap = datum(s)
        sf = field.pow(s, p)
        bpf, rf, qf, apf = datum(sf)
        bs = field.mul(field.c(2), field.mul(field.pow(r, n+2), ap))
        bs2 = field.mul(bs, bs)
        bsf = field.mul(field.c(2), field.mul(field.pow(rf, n+2), apf))
        assert bs2[1] == 0 and field.mul(bsf, bsf) == bs2
        den = field.mul(field.mul(r, ap), field.mul(rf, apf))
        weight = field.div(field.mul(field.c(3*m*m*pow(2, -1, p)), bs2), den)
        for block, (size, shift) in enumerate(((n+1, 0), (n, 2))):
            left = [field.pow(s, 3*j+shift) for j in range(size)]
            right = [field.pow(sf, 3*j+shift) for j in range(size)]
            for i in range(size):
                for j in range(size):
                    grams[block][i][j] = field.add(grams[block][i][j], field.mul(weight, field.mul(left[i], right[j])))
            cartier = AC if block == 0 else BC
            outshift = 2 if block == 0 else 0
            for j in range(size):
                image = [row[j] for row in cartier]
                ct_f = field.poly(bpoly(image, outshift), sf)
                source = [0]*(3*j+shift)+[1]
                lhs = field.div(field.mul(field.c(-m), ct_f), field.mul(rf, apf))
                rhs = field.div(field.mul(field.c(-2*m), field.poly(dop(source, p), s)), field.mul(bs2, ap))
                assert lhs == rhs, "Cartier coefficient block disagrees with actual first-PD Q"
                qchecks += 1
    for G in grams:
        assert all(x[1] == 0 for row in G for x in row)
    GP, GM = [[[x[0] for x in row] for row in G] for G in grams]
    assert GP == transpose(GP) and GM == transpose(GM)
    assert rank(GP, p) == n+1 and rank(GM, p) == n
    assert mm(GP, BC, p) == mm(transpose(AC), GM, p)
    lp, lm = periods(Q, p, n)
    Tstar = positive_inverse([-x % p for x in r_power(n, p)], p, n)
    assert sum(x*y for x, y in zip(lm, r_power(n-1, p))) % p == 45343*pow(645120*q0 % p, -1, p) % p
    assert sum(x*y for x, y in zip(lp, Tstar)) % p == 4*pow(3*q0 % p, -1, p) % p
    tp = solve_square(GP, mv(transpose(AC), lm, p), p)
    tm = solve_square(GM, mv(transpose(BC), lp, p), p)
    assert tp == mv(BC, solve_square(GM, lm, p), p)
    plus_step, minus_step = mm(BC, AC, p), mm(AC, BC, p)
    paired, jets = [], []
    jp0 = jm0 = None
    for j in range(n+1):
        paired.append(tp+tm)
        returned_positive = dop(poly_scale(bpoly(tp, 0), -1, p), p)
        returned_negative = dop(bpoly(tm, 2), p)
        total = poly_add(returned_positive, returned_negative, p)
        col = derivative_jets(total, n, p)
        assert col == [(a+b) % p for a, b in zip(derivative_jets(returned_positive, n, p), derivative_jets(returned_negative, n, p))]
        if j == 0:
            jp0 = derivative_jets(returned_positive, n, p)
            jm0 = derivative_jets(returned_negative, n, p)
        jets.append(col)
        tp, tm = mv(plus_step, tp, p), mv(minus_step, tm, p)
    J = transpose(jets[:n])
    jet_rank = rank(J, p)
    assert rank(transpose(jets), p) == jet_rank
    assert rank(transpose(paired[:n]), p) == rank(transpose(paired), p)
    last = [0]*(n-1)+[1]
    target = rank([row+[last[i]] for i, row in enumerate(J)], p) == jet_rank
    first_order = next((i for i, x in enumerate(jets[0]) if x), None)
    return {
        "p": p, "n": n, "all_ss_roots": len(roots),
        "actual_Q_basis_root_checks": qchecks,
        "Cartier_block_ranks": [n, n], "Gram_block_ranks": [n+1, n],
        "period_readings_equal": True, "exact_duality_and_deck_signs_retained": True,
        "paired_orbit_rank": rank(transpose(paired[:n]), p),
        "whole_CM_jet_rank": jet_rank, "last_jet_in_whole_family": target,
        "first_whole_normal_CM_degree": None if first_order is None else n-first_order,
        "first_positive_component_jet_rank": int(any(jp0)),
        "first_negative_component_jet_rank": int(any(jm0)),
        "whole_first_normal_zero_profile": not any(jets[0]),
        "finite_source_sha256": hashlib.sha256(json.dumps({
            "p": p, "AC": AC, "BC": BC, "GP": GP, "GM": GM,
            "lp": lp, "lm": lm, "paired": paired, "jets": jets,
        }, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
    }


if __name__ == "__main__":
    assert len(sys.argv) == 1, "no variable scope"
    signal.signal(signal.SIGALRM, alarm)
    signal.alarm(110)
    started = time.monotonic()
    print(json.dumps({"probe": "NEW-R1233-actual-whole-MW-paired-CM-criterion",
                      "primes": [59, 71, 83],
                      "scope": "both decks, whole period, paired orbit; finite evidence only"}, sort_keys=True), flush=True)
    for prime in (59, 71, 83):
        print(json.dumps(one_prime(prime), sort_keys=True), flush=True)
    signal.alarm(0)
    print(json.dumps({"elapsed_seconds": round(time.monotonic()-started, 3)}, sort_keys=True), flush=True)
