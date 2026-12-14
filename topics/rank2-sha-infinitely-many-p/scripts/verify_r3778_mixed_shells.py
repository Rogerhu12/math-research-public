#!/usr/bin/env python3
"""Independently check the finite mixed-shell Fourier congruences in (2).

Enumerate a+bJ in Z[omega]+Z[omega]J at norm q^j p^2, j=0,1,2.
Every entry on both sides is obtained from its own full lattice shell.
Coordinates printed as [x,y] mean x+y*omega modulo p^2, where
omega^2+omega+1=0 and delta=1+2*omega. No global cohomological claim
is tested here. There are no third-party dependencies.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from math import isqrt
import argparse
import json


ZERO = (0, 0)
ONE = (1, 0)
OMEGA_POWERS = (ONE, (0, 1), (-1, -1))
# First q-adic embedding (image of omega), generator of its kernel.
MARKS = {19: (7, (5, 2)), 37: (10, (7, 3))}


def bar(z):
    x, y = z
    return (x - y, -y)


def norm(z):
    x, y = z
    return x * x - x * y + y * y


def mul(z, w, modulus):
    x, y = z
    u, v = w
    return ((x * u - y * v) % modulus,
            (x * v + y * u - y * v) % modulus)


def scale(z, k, modulus):
    return ((k * z[0]) % modulus, (k * z[1]) % modulus)


def power(z, n, modulus):
    result = ONE
    while n:
        if n & 1:
            result = mul(result, z, modulus)
        z = mul(z, z, modulus)
        n //= 2
    return result


def over_bar(z, modulus):
    # z/bar(z) = z^2/N(z), with N(z) a study-prime unit.
    return scale(mul(z, z, modulus), pow(norm(z), -1, modulus), modulus)


def cubic_exponents(q, root):
    """Exponent e of C(u)=omega^e at the first embedding; -1 means zero."""
    lifts = {pow(root, e, q): e for e in range(3)}
    if len(lifts) != 3 or (root * root + root + 1) % q:
        raise ValueError(f"invalid marked cubic root at {q}")
    return [-1] + [lifts[pow(u, (q - 1) // 3, q)] for u in range(1, q)]


def eisenstein_points(max_norm):
    # 4N(x+y*omega)=(2x-y)^2+3y^2 gives both inclusive endpoints.
    bound = isqrt((4 * max_norm) // 3)
    for y in range(-bound, bound + 1):
        span = isqrt(4 * max_norm - 3 * y * y)
        for x in range((y - span + 1) // 2, (y + span) // 2 + 1):
            yield x, y, x * x - x * y + y * y


def check_pair(p, q):
    root, pi = MARKS[q]
    root2 = (-1 - root) % q
    if norm(pi) != q or (pi[0] + root * pi[1]) % q:
        raise ValueError(f"wrong generator or first q embedding for {q}")
    modulus = p * p
    d = p + 1
    m = d // 2
    character = cubic_exponents(q, root)

    @lru_cache(maxsize=None)
    def angular(x, y):
        return power(over_bar((x, y), modulus), m, modulus)

    # Store all lattice points with their multiplicities. Equal entries in a
    # given norm bucket agree in both q residues' characters and in the full
    # (z/bar(z))^m modulo p^2. The old-3 weight is constant on a norm bucket.
    buckets = defaultdict(Counter)
    for x, y, a_norm in eisenstein_points(q * q * modulus):
        if a_norm % p == 0:
            continue
        state = (angular(x % modulus, y % modulus),
                 character[(x + root * y) % q],
                 character[(x + root2 * y) % q])
        buckets[a_norm][state] += 1

    @lru_cache(maxsize=None)
    def pair_weights(a, b):
        au, a1, a2 = a
        bu, b1, b2 = b
        # The same v^m=(b*bar(a)/(bar(b)*a))^m enters both masks.
        v_m = mul(bu, bar(au), modulus)
        use01 = b1 != -1 and a2 != -1
        use10 = b2 != -1 and a1 != -1
        row01 = mul(v_m, OMEGA_POWERS[(b1 - a2) % 3], modulus) if use01 else ZERO
        row10 = mul(v_m, OMEGA_POWERS[(b2 - a1) % 3], modulus) if use10 else ZERO
        return row01, row10, use01, use10

    def shell(j):
        target = q ** j * modulus
        sx, sy, tx, ty = 0, 0, 0, 0
        pairs, active01, active10 = 0, 0, 0
        for a_norm, a_bucket in buckets.items():
            b_norm = target - a_norm
            b_bucket = buckets.get(b_norm)
            if not b_bucket:
                continue
            # 3|z in Z[omega] iff 9|N(z), since 3 is ramified.
            old_twice = 2 if a_norm % 9 == 0 or b_norm % 9 == 0 else -1
            for a, a_mult in a_bucket.items():
                for b, b_mult in b_bucket.items():
                    c01, c10, use01, use10 = pair_weights(a, b)
                    count = a_mult * b_mult
                    weight = count * old_twice
                    sx += weight * c01[0]
                    sy += weight * c01[1]
                    tx += weight * c10[0]
                    ty += weight * c10[1]
                    pairs += count
                    active01 += count * use01
                    active10 += count * use10
        # The four-variable theta series represents a norm prime to 3 in
        # 12*sigma_1(target) ways. Subtract the p-imprimitive sublattice.
        expected_pairs = 12 * p * (p + 1) * sum(q ** t for t in range(j + 1))
        if pairs != expected_pairs or not active01 or not active10:
            raise AssertionError((p, q, j, pairs, expected_pairs, active01, active10))
        factor = (-1) ** m * pow(36, -1, modulus)
        s01 = scale((sx, sy), factor, modulus)
        s10 = scale((tx, ty), factor, modulus)
        print(json.dumps(dict(p=p, q=q, k=2, j=j, norm=target,
                              primitive_pairs=pairs, active_01=active01,
                              active_10=active10, bol_sign=(-1) ** m,
                              S01=s01, S10=s10), sort_keys=True), flush=True)
        return s01, s10

    rows = [shell(j) for j in range(3)]
    theta_d = power(over_bar(pi, modulus), d, modulus)
    theta_minus_d = power(over_bar(bar(pi), modulus), d, modulus)
    if mul(theta_d, theta_minus_d, modulus) != ONE:
        raise AssertionError((p, q, "inconsistent marked theta"))
    for j in (1, 2):
        lower01, lower10 = rows[j - 1]
        upper01, upper10 = rows[j]
        right01 = mul(theta_d, lower10, modulus)
        right10 = mul(theta_minus_d, lower01, modulus)
        error01 = tuple((x + y) % modulus for x, y in zip(upper01, right01))
        error10 = tuple((x + y) % modulus for x, y in zip(upper10, right10))
        print(json.dumps(dict(p=p, q=q, k=2, j=j, theta_d=theta_d,
                              theta_minus_d=theta_minus_d, error_01=error01,
                              error_10=error10), sort_keys=True), flush=True)
        if error01 != ZERO or error10 != ZERO:
            raise AssertionError((p, q, j, rows[j], rows[j - 1], error01, error10))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--p", type=int, choices=(11, 17))
    parser.add_argument("--q", type=int, choices=(19, 37))
    args = parser.parse_args()
    for study_prime in ((args.p,) if args.p else (11, 17)):
        for old_prime in ((args.q,) if args.q else (19, 37)):
            check_pair(study_prime, old_prime)
