#!/usr/bin/env python3
"""R1363 primitive/Legendre common-root probe. Public Actions only.
The variable x is t^2. This is not a prior fixed CM, Hahn or jet window.
No finite output establishes uniform nonvanishing or a Serre counterexample.
"""
import argparse
import hashlib
import json
import math
import os
import time

def trim(a, p):
    a = [v % p for v in a]
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a

def remainder(a, b, p):
    a = trim(a[:], p)
    b = trim(b[:], p)
    assert b != [0]
    lead = pow(b[-1], -1, p)
    while a != [0] and len(a) >= len(b):
        shift = len(a) - len(b)
        c = a[-1] * lead % p
        for j, value in enumerate(b):
            a[j + shift] = (a[j + shift] - c * value) % p
        a = trim(a, p)
    return a

def gcd(a, b, p):
    while b != [0]:
        a, b = b, remainder(a, b, p)
    scale = pow(a[-1], -1, p)
    return [(v * scale) % p for v in a]

def evaluate(a, x, p):
    value = 0
    for v in reversed(a):
        value = (value * x + v) % p
    return value

def one_prime(p):
    n = (p - 5) // 6
    m = (p - 1) // 2
    assert p % 12 == 11 and n % 2 == 1 and 2 * n + 1 < p
    # G(x)=t^{-1} integral_0^t (s^2-1)^n ds, x=t^2.
    # The actual R1363 F_n is (-2/3)*binom(m,n)*G, a unit multiple.
    G = [((-1) ** (n-j) * math.comb(n, j) * pow(2*j+1, -1, p)) % p
         for j in range(n+1)]
    # L(x)=P_n(t)/t, from the literal Rodrigues coefficient formula.
    factorial = [1] * (2*n+1)
    for j in range(1, 2*n+1):
        factorial[j] = factorial[j-1] * j % p
    inverse = [1] * (2*n+1)
    inverse[-1] = pow(factorial[-1], -1, p)
    for j in range(2*n, 0, -1):
        inverse[j-1] = inverse[j] * j % p
    L = []
    for j in range((n+1)//2, n+1):
        value = factorial[2*j] * inverse[j] * inverse[n-j] * inverse[2*j-n]
        value *= (-1) ** (n-j) * pow(pow(2, n, p), -1, p)
        L.append(value % p)
    assert evaluate(L, 1, p) == 1
    assert G[0] != 0 and evaluate(G, 1, p) != 0
    common = gcd(G, L, p)
    row = {"p": p, "n": n, "gcd_degree": len(common)-1}
    if len(common) > 1:
        row["monic_gcd_in_x"] = common
        roots = []
        for x in range(p):
            if evaluate(common, x, p):
                continue
            assert x not in (0, 1)
            assert evaluate(G, x, p) == evaluate(L, x, p) == 0
            # Verify the original truncated binomial at the same mark.
            original = sum(math.comb(m, j) * pow(x-1, j, p) for j in range(n+1)) % p
            assert original == 0
            A = pow(pow(x-1, -1, p), pow(3, -1, p-1), p)
            y2 = (pow(A, 3, p) + 1) % p
            assert (1 + pow(pow(A, 3, p), -1, p)) % p == x
            roots.append({"t_squared": x, "A_mod_p": A,
                          "Y_squared": y2,
                          "point_over_Fp": pow(y2, (p-1)//2, p) == 1,
                          "fixed_A_matches": [a for a in (8, 80, 440, 53360) if a % p == A]})
        row["roots_with_t_squared_in_Fp"] = roots
    return row

def main():
    if os.environ.get("GITHUB_ACTIONS") != "true":
        raise SystemExit("Mathematical execution is restricted to public GitHub Actions.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--bound", type=int, default=2000)
    parser.add_argument("--stop-after", type=int, default=1)
    args = parser.parse_args()
    started = time.monotonic()
    rows = []
    witnesses = []
    stopped_early = False
    for p in range(47, args.bound+1, 12):
        if any(p % d == 0 for d in range(2, math.isqrt(p)+1)):
            continue
        row = one_prime(p)
        rows.append(row)
        if row["gcd_degree"]:
            print("NONCOPRIME " + json.dumps(row, sort_keys=True), flush=True)
        if any(w["point_over_Fp"] for w in row.get("roots_with_t_squared_in_Fp", [])):
            witnesses.append(row)
            if args.stop_after and len(witnesses) >= args.stop_after:
                stopped_early = True
                break
    body = json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
    report = {"status": "finite-probe-only", "requested_bound": args.bound,
              "prime_class": "p >= 47, p == 11 mod 12", "tested": len(rows),
              "last_prime": rows[-1]["p"] if rows else None,
              "stopped_after_requested_witnesses": stopped_early,
              "noncoprime_primes": [r["p"] for r in rows if r["gcd_degree"]],
              "Fp_point_witnesses": witnesses,
              "all_rows_sha256": hashlib.sha256(body).hexdigest()}
    encoded = json.dumps(report, sort_keys=True, separators=(",", ":")).encode()
    print("PRIMITIVE_LEGENDRE_GCD " + encoded.decode(), flush=True)
    print("PRIMITIVE_LEGENDRE_GCD_SHA256 " + hashlib.sha256(encoded).hexdigest(), flush=True)
    print("ELAPSED_SECONDS " + str(time.monotonic()-started), flush=True)

if __name__ == "__main__":
    main()

