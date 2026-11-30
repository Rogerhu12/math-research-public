#!/usr/bin/env python3
"""The four original R1565.(7) affine rows, only on the specified public Actions window."""

import hashlib
import json
import math
import os

if os.environ.get("GITHUB_ACTIONS") != "true":
    raise SystemExit("Mathematical execution is restricted to public GitHub Actions.")

from original_cartier_fixed_rows_probe import Fp, coefficient, rref_report

PRIMES = (47, 59, 71, 83, 107, 131, 167, 227, 1019)
LABELS = ("P2", "L(-32)", "K'(16)", "K''(16)")


def compose(field, coeffs, argument, limit=None):
    result = []
    for value in reversed(coeffs):
        result = field.add(field.mul(result, argument, limit), [value])
    return result


def power(field, value, exponent, limit=None):
    result = [1]
    while exponent:
        if exponent & 1:
            result = field.mul(result, value, limit)
        exponent //= 2
        if exponent:
            value = field.mul(value, value, limit)
    return result


def ratio(field, numerator, denominator, limit):
    return field.mul(numerator, field.series_inverse(denominator, limit), limit)


def parity_parts(field, coeffs):
    # Substitute B=(1+Y)/2 before separating constant and linear powers of Y.
    half = pow(2, -1, field.p)
    transformed = compose(field, coeffs, [half, half])
    return field.trim(transformed[::2]), field.trim(transformed[1::2])


def pencil_report(rows, p):
    # The existing audited routine handles three variables; the third here is identically zero.
    padded = [{"name": name, "coefficients": [u, v, 0, rhs]}
              for name, (u, v, rhs) in rows]
    result = rref_report(padded, p)
    if result["rank"] == result["augmented_rank"] == 2:
        for i, (_, (a, b, c)) in enumerate(rows):
            for _, (d, e, f) in rows[i + 1:]:
                determinant = (a * e - b * d) % p
                if determinant:
                    inv = pow(determinant, -1, p)
                    sol = [(c * e - b * f) * inv % p, (a * f - c * d) * inv % p]
                    assert all((u * sol[0] + v * sol[1] - rhs) % p == 0
                               for _, (u, v, rhs) in rows)
                    result["unique_u1_u2"] = sol
                    return result
        raise AssertionError("Missing rank-two minor")
    return result


def one_prime(p):
    assert p > 37 and p % 12 == 11 and all(p % i for i in range(2, math.isqrt(p) + 1))
    field = Fp(p)
    g = (p + 1) // 12
    k, N, a = 2 * g, 2 * g - 1, 4 * g
    B, X = [0, 1], [1, -1]
    norm = field.hyp2(-N, -N, a + 1, N)
    P = field.scale(norm, pow(norm[-1], -1, p))
    PX = compose(field, P, X)
    A1 = sum(P) % p
    assert P[-1] == 1 and PX == field.scale(P, -1) and A1 == -P[0] % p
    dP = field.trim([i * value for i, value in enumerate(P) if i])
    BX = field.mul(B, X)
    H = field.sub(field.mul([-1, 2], P), field.scale(field.mul(BX, dP), 3))
    physical_g = field.scale(H, -2)
    modulus = field.mul(X, P)
    b_power = field.powmod(B, a + 1, modulus)
    inverse_b_power = field.invmod(b_power, modulus)

    # r(1-B) = r0 + u1 B^k + u2 B^(k+1) in the R1565 coordinates.
    denominator = field.mul(X, power(field, PX, 3, k), k)
    r0 = field.scale(field.series_inverse(denominator, k), pow(A1, 3, p))
    factor = field.scale(field.mul(power(field, X, a), PX), pow(A1, -1, p))
    p2_weight = power(field, X, a - 1)
    p_even, p_odd = parity_parts(field, P)
    assert not p_even and len(p_odd) == g

    def physical_rows(f):
        target = field.mod(field.mul(physical_g, f), modulus)
        D = field.mod(field.mul(target, inverse_b_power), modulus)
        assert field.mod(field.mul(D, b_power), modulus) == target
        even, odd = parity_parts(field, D)
        top = coefficient(D, N)

        def geometry(z, limit):
            times = lambda left, right: field.mul(left, right, limit)
            plus_one = field.add(field.scale(z, 2), [1])
            V = ratio(field, times(field.sub([4], z), times(plus_one, plus_one)),
                      field.scale(z, 27), limit)
            A = ratio(field, times(field.add(z, [2]), plus_one), field.scale(z, 9), limit)
            C = ratio(field, times(field.sub(z, [1]), plus_one), field.scale(z, 9), limit)
            Pv = compose(field, p_odd, V, limit)
            # Both stated source CM points are internal supersingular roots.
            assert coefficient(Pv, 0) == 0
            L = field.add(compose(field, even, V, limit),
                          times(A, compose(field, odd, V, limit)))
            L = field.add(L, field.scale(times(C, Pv), 2 * top))
            return L

        p2 = coefficient(field.mul(p2_weight, f, a + 1), a)
        L_minus32 = coefficient(geometry([(-32) % p], 1), 0)
        z = [16, 1]
        L_16 = geometry(z, 3)
        normalizer = field.mul(power(field, z, g - 1, 3), field.add(z, [32]), 3)
        K = ratio(field, L_16, normalizer, 3)
        # Ordinary derivatives, including the 2! of the last row.
        return [p2, L_minus32, coefficient(K, 1), 2 * coefficient(K, 2) % p]

    fs = [field.mul(factor, r, a + 1)
          for r in (r0, [0] * k + [1], [0] * (k + 1) + [1])]
    assert coefficient(fs[0], 0) == 1
    assert field.mul(fs[0], power(field, P, 2, k), k) == field.scale(
        power(field, X, a - 1, k), A1 * A1)
    base, first, second = [physical_rows(f) for f in fs]
    u, v = 2, 3
    check = physical_rows(field.add(fs[0], field.add(field.scale(fs[1], u),
                                                    field.scale(fs[2], v))))
    assert check == [(a0 + u * a1 + v * a2) % p for a0, a1, a2 in zip(base, first, second)]
    rows = [(name, [c1, c2, -c0 % p])
            for name, c0, c1, c2 in zip(LABELS, base, first, second)]
    prefixes = []
    first_bad = None
    for end, (name, _) in enumerate(rows, 1):
        status = {"last_row": name, **pencil_report(rows[:end], p)}
        prefixes.append(status)
        if first_bad is None and status["augmented_rank"] > status["rank"]:
            first_bad = status
    mother_only = pencil_report(rows[1:], p)
    return {"p": p, "g": g, "A1": A1, "columns": ["u1", "u2", "rhs"],
            "mother_only": mother_only,
            "rows": dict(rows), "prefixes": prefixes, "first_inconsistent_prefix": first_bad,
            "full": prefixes[-1]}


def main():
    digest = hashlib.sha256()
    outcomes = []
    for p in PRIMES:
        report = one_prime(p)
        encoded = json.dumps(report, sort_keys=True, separators=(",", ":"))
        digest.update((encoded + "\n").encode())
        print("PRIME_REPORT=" + encoded, flush=True)
        outcomes.append({"p": p, "full": report["full"],
                         "first_inconsistent_prefix": report["first_inconsistent_prefix"]})
    print("FINAL=" + json.dumps({"primes": PRIMES, "outcomes": outcomes,
                                 "all_rows_sha256": digest.hexdigest(),
                                 "scope": "Four R1565 necessary rows on the nine fixed primes only"},
                                sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
