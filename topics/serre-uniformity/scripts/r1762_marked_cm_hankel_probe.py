#!/usr/bin/env python3
"""R1762 adjacent Hankel tests for the rank-one negative projection.

Four fixed primes, four original positive tests, two adjacent minors.
The two readings are the full marked Gram and the normalized Jacobi primitive.
No P2/P3 solve, other-prime search, or whole-rank scan is performed.
"""
from collections import defaultdict
import hashlib
import json
from math import comb

from r1223_actual_cm_cross_gram_probe import (
    Fp2, poly_derivative, poly_mul, positive_inverse,
)
from r1233_actual_whole_mw_cm_flag_probe import sinv, smul, spower


PRIMES = (107, 131, 167, 227)


def positive_tests(p, k, a1):
    """Build T_i in X=1-b^3, checking period and profile normalization."""
    half, sixth = pow(2, -1, p), pow(6, -1, p)
    f, g = [1], [1]
    for degree in range(1, k + 1):
        f.append(f[-1] * (degree - 1 + sixth) ** 2
                 * pow((degree - 1 + 4 * sixth) * degree, -1, p) % p)
        g.append(g[-1] * (degree - 1 + half) ** 2
                 * pow((degree - 1 + 8 * sixth) * degree, -1, p) % p)
    ratio = smul(g, sinv(f, k, p), k, p)
    y_series = [0] + spower(ratio, 3, k - 1, p)
    inverse_g = sinv(g, k, p)
    tests = []
    for i in range(1, 5):
        j = k - i
        assert 1 <= j <= k - 1
        yj = spower(y_series, j, k, p)
        gyj = smul(g, yj, k, p)
        hj = gyj[k] * pow(g[k], -1, p) % p
        ei = a1 * (3*j) * (3*j+1) * comb((p+3)//2, 3*i) % p
        assert ei != 0
        scale = a1 * pow(ei, -1, p) % p
        test = [scale * (gyj[d] - hj*g[d]) % p for d in range(k)]
        # Through X^k this is (Y^j - h_j)/e_i, including the missing X^k
        # coefficient in T_i itself. This is the full R1762 period boundary.
        jet = smul(test, inverse_g, k, p)
        assert [(ei*c) % p for c in jet] == [
            a1 * (v - (hj if d == 0 else 0)) % p
            for d, v in enumerate(yj)
        ]
        tests.append(test)
    return tests


def one_prime(p):
    k, m = (p + 1)//6, (p - 1)//2
    n, a = k - 1, 2*k
    p0 = comb(m, n) % p
    q = [p0 * comb(n, j)**2 * pow(comb(2*n+2+j, j), -1, p) % p
         for j in range(n+1)]
    a1 = sum(q) % p
    assert q[-1] == 1 and a1 == -p0 % p
    ta = positive_inverse(q, p, n)
    qp = poly_derivative(q, p)
    tests = positive_tests(p, k, a1)
    field = Fp2(p)

    # The antiderivative is fixed at 0. All denominators are units.
    wprime = [0]*a + [(-c * pow(3, -1, p)) % p for c in poly_mul(q, q, p)]
    assert len(wprime) < p
    w = [0] + [c * pow(j+1, -1, p) % p for j, c in enumerate(wprime)]
    assert poly_derivative(w, p) == wprime
    assert sum(w) % p == -p0 * ta[0] % p

    # Enumerate every actual marked lift, retaining b as well as C=b^3.
    cubes = defaultdict(list)
    for real in range(p):
        for imag in range(p):
            b = (real, imag)
            cubes[field.pow(b, 3)].append(b)
    marked = {c: bs for c, bs in cubes.items()
              if c == field.zero or field.poly(q, c) == field.zero}
    assert len(marked) == n+1 and marked[field.zero] == [field.zero]
    assert all(len(bs) == 3 for c, bs in marked.items() if c != field.zero)
    assert sum(map(len, marked.values())) == 3*n+1

    def aprime(c):
        return field.add(field.poly(q, c),
                         field.mul(field.mul(field.c(3), c), field.poly(qp, c)))

    # At endpoint beta=1 there is exactly one marked lift. Its contribution
    # is included independently in the primitive and in the b-node Gram.
    endpoint = [(sum(t) * ta[0]) % p for t in tests]
    primitive = [field.c(v) for v in endpoint]
    canonical = [field.zero] * len(tests)
    scale = field.c(6*m*m)
    audited = []
    for c, bs in sorted(marked.items()):
        beta = field.sub(field.one, c)
        cp = field.pow(c, p)
        betap = field.sub(field.one, cp)
        am, af = aprime(c), aprime(cp)
        b_good = field.mul(field.c(2), field.mul(field.pow(beta, n+2), am))
        b_good_f = field.mul(field.c(2), field.mul(field.pow(betap, n+2), af))
        good_square = field.mul(b_good, b_good)
        assert good_square == field.mul(b_good_f, b_good_f) and good_square[1] == 0
        denom = field.mul(field.mul(beta, am), field.mul(betap, af))
        weight = field.div(field.mul(field.c(3*m*m*pow(2,-1,p)), good_square), denom)
        mother_p = field.poly(ta, cp)
        reads = [field.poly(test, beta) for test in tests]
        for b in bs:
            bp = field.pow(b, p)
            assert bp in marked[cp] and field.pow(bp, 3) == cp
            for i, read in enumerate(reads):
                term = field.mul(weight, field.mul(read, mother_p))
                canonical[i] = field.add(canonical[i], term)
        audited.append([c, sorted(bs), beta, weight, mother_p])
        if c == field.zero:
            assert weight == scale
            continue
        k_beta = field.mul(field.mul(beta, c), field.poly(qp, beta))
        beta_a = field.pow(beta, a)
        assert k_beta != field.zero and k_beta[1] == beta_a[1] == 0
        w_p = field.pow(field.poly(w, beta), p)
        assert w_p == field.mul(field.c(-3), field.mul(beta_a, field.mul(k_beta, mother_p)))
        quotient_weight = field.neg(field.div(w_p, k_beta))
        for i, read in enumerate(reads):
            primitive[i] = field.add(primitive[i], field.mul(quotient_weight, read))

    assert canonical == [field.mul(scale, term) for term in primitive]
    assert all(v[1] == 0 for v in canonical)
    # Explicitly test the extension on an exterior coefficient in F_(p^2).
    # Its p-th power would have the opposite sign; only the mother is twisted.
    ext = (0, 1)
    ext_sum = field.zero
    for c, bs in marked.items():
        beta = field.sub(field.one, c)
        test = field.add(field.poly(tests[0], beta),
                         field.mul(ext, field.poly(tests[1], beta)))
        wp = field.pow(field.poly(w, beta), p)
        if c == field.zero:
            coeff = field.neg(field.div(wp, field.c(p0)))
        else:
            kb = field.mul(field.mul(beta, c), field.poly(qp, beta))
            coeff = field.neg(field.div(wp, kb))
        ext_sum = field.add(ext_sum, field.mul(coeff, test))
    assert field.mul(scale, ext_sum) == field.add(canonical[0], field.mul(ext, canonical[1]))
    s = [v[0] for v in canonical]
    minors = [(s[i]*s[i+2] - s[i+1]**2) % p for i in range(2)]
    return {
        "p": p, "marked_b_nodes": 3*n+1, "interior_beta": n,
        "endpoint_terms_over_6m2": endpoint,
        "Gcan_s1_to_s4": s, "adjacent_2_by_2_minors": minors,
        "rank_one_full_rank_common_nonzero_root_branch_excluded": any(minors),
        "nodes_and_physical_weights_sha256": hashlib.sha256(
            json.dumps(audited, separators=(",", ":")).encode("ascii")).hexdigest(),
    }


if __name__ == "__main__":
    for prime in PRIMES:
        print(json.dumps(one_prime(prime), sort_keys=True), flush=True)
