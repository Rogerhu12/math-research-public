#!/usr/bin/env python3
"""New balanced odd natural-character critical coefficients; public Actions only."""
import argparse
import hashlib
import json
import os
import sys
import time

if os.environ.get("GITHUB_ACTIONS") != "true":
    raise SystemExit("Mathematical execution is restricted to public GitHub Actions.")
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True

def factorial_unit(j, p, precision):
    unit = 1
    valuation = 0
    modulus = p ** precision
    for n in range(1, j + 1):
        u = n
        while u % p == 0:
            u //= p
            valuation += 1
        unit = unit * u % modulus
    return valuation, unit

def valuation_residue(value, p, precision):
    if value == 0:
        return {"at_least": precision}
    v = 0
    while value % p == 0:
        value //= p
        v += 1
    return {"exact": v}

def horner(coeffs, value, modulus):
    result = 0
    for c in reversed(coeffs):
        result = (result * value + c) % modulus
    return result

def critical_rows(p, t_values, progress_every):
    if not is_prime(p) or p <= 37 or p % 12 != 11:
        raise ValueError(("outside_original_range", p))
    if any((6 * t * (t * t - 1)) % p == 0 for t in t_values):
        raise ValueError(("fixed_bad_parameter", p))
    j_values = [p, p * p, p * p + p - 1]
    expected_v = [1, p + 1, p + 1]
    factorials = {}
    for j, expected in zip(j_values, expected_v):
        v, u = factorial_unit(j, p, 2)
        assert v == expected, ("factorial_valuation", p, j, v, expected)
        factorials[j] = (v, u)
    precision = max(expected_v) + 2
    modulus = p ** precision
    last_i = (j_values[-1] - 1) // 2
    # Q_i(x)=x R_i(x^2). L Q_i=Q_(i+1), with
    # L=4(x^4-3x^2+3)d^2+(8x^3-12x)d.
    up = [8 * j * (2 * j - 1) for j in range(last_i + 2)]
    diag = [-12 * (2 * j + 1) ** 2 for j in range(last_i + 2)]
    down = [24 * (j + 1) * (2 * j + 3) for j in range(last_i + 2)]
    needed = {(j - 1) // 2: j for j in j_values}
    values = {t: {} for t in t_values}
    r = [1]
    started = time.monotonic()
    low_identity = None
    for i in range(last_i + 1):
        if i in needed:
            j = needed[i]
            # Full polynomial check: D^(p-1)(D log g)=-(D log g)^p.
            if j == p:
                low_identity = all(c % p == (p - 1 if d == i else 0)
                                   for d, c in enumerate(r))
                assert low_identity, ("supersingular_log_derivative_identity", p)
            r_one = sum(r) % modulus
            fac_v, fac_unit = factorials[j]
            shift = 1 if j == p * p else 0
            denominator_v = fac_v - shift
            denominator_p = p ** denominator_v
            for t in t_values:
                numerator = (2 * t * (horner(r, t * t, modulus) - r_one)) % modulus
                integral = numerator % denominator_p == 0
                datum = {
                    "coefficient": "p_B_p_squared" if shift else "B_" + str(j),
                    "factorial_p_valuation": fac_v,
                    "numerator_p_valuation": valuation_residue(numerator, p, precision),
                    "integral": integral,
                }
                if integral:
                    datum["mod_p_squared"] = (
                        (numerator // denominator_p) * pow(fac_unit, -1, p * p)
                    ) % (p * p)
                values[t][j] = datum
            print("COEFFICIENT_DONE=" + canonical({"p": p, "j": j, "degree_R": i}), flush=True)
        if i == last_i:
            break
        pad = [0] + r + [0, 0]
        r = [(up[j] * pad[j] + diag[j] * pad[j + 1] + down[j] * pad[j + 2]) % modulus
             for j in range(len(r) + 1)]
        if progress_every and (i + 1) % progress_every == 0:
            print("PROGRESS=" + canonical({"p": p, "iteration": i + 1, "target": last_i}), flush=True)
    rows = []
    original_d = {3: 19, 9: 43, 21: 67, 231: 163}
    for t in t_values:
        coefficients = [values[t][j] for j in j_values]
        integral = all(c["integral"] for c in coefficients)
        d = original_d.get(t)
        legendre = pow((-d) % p, (p - 1) // 2, p) if d is not None else None
        row = {"t": t, "A": t * t - 1, "d": d,
               "original_inert_condition": legendre == p - 1 if d is not None else None,
               "legendre_minus_d": -1 if legendre == p - 1 else legendre,
               "coefficients": coefficients,
               "all_required_integral": integral}
        if integral:
            low, middle, high = [c["mod_p_squared"] for c in coefficients]
            obstruction = (middle - low - p * high) % (p * p)
            row["critical_residue_mod_p_squared"] = obstruction
            row["first_p_digit_zero"] = obstruction % p == 0
            row["second_p_digit_if_integral"] = obstruction // p if obstruction % p == 0 else None
            row["necessary_congruence_satisfied"] = obstruction == 0
        rows.append(row)
    return {"p": p, "indices": j_values, "working_p_precision": precision,
            "mod_p_full_polynomial_identity": low_identity, "rows": rows,
            "elapsed_seconds": round(time.monotonic() - started, 3)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--primes", required=True)
    ap.add_argument("--t-values", default="3,9,21,231")
    ap.add_argument("--progress-every", type=int, default=1000)
    args = ap.parse_args()
    primes = [int(s) for s in args.primes.split(",")]
    ts = [int(s) for s in args.t_values.split(",")]
    if len(primes) != len(set(primes)) or len(ts) != len(set(ts)):
        raise ValueError("Duplicate inputs.")
    reports = []
    for p in primes:
        report = critical_rows(p, ts, args.progress_every)
        reports.append(report)
        print("PRIME_REPORT=" + canonical(report), flush=True)
    # Exclude timing from the reproducible mathematical digest.
    exact_reports = [{k: v for k, v in report.items() if k != "elapsed_seconds"}
                     for report in reports]
    payload = "".join(canonical(report) + "\n" for report in exact_reports)
    print("MATHEMATICAL_REPORT_SHA256=" + hashlib.sha256(payload.encode()).hexdigest(), flush=True)
    print("COMPLETE=" + canonical({"primes": primes, "t_values": ts, "count": len(reports)}), flush=True)

if __name__ == "__main__":
    main()
