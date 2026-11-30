#!/usr/bin/env python3
"""R1499 new twisted trace at the recorded natural zero; public Actions only."""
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

# Pairs represent a+b*zeta, zeta^2+zeta+1=0. No square root of u is chosen.
def qadd(x, y, mod):
    return ((x[0] + y[0]) % mod, (x[1] + y[1]) % mod)

def qsub(x, y, mod):
    return ((x[0] - y[0]) % mod, (x[1] - y[1]) % mod)

def qscale(x, scalar, mod):
    return (x[0] * scalar % mod, x[1] * scalar % mod)

def qmul(x, y, mod):
    a, b = x
    c, d = y
    return ((a*c - b*d) % mod, (a*d + b*c - b*d) % mod)

def qpow(x, n, mod):
    result = (1, 0)
    while n:
        if n & 1:
            result = qmul(result, x, mod)
        x = qmul(x, x, mod)
        n >>= 1
    return result

def qtrace(x, mod):
    return (2*x[0] - x[1]) % mod

def qhorner(coeffs, x, mod):
    result = (0, 0)
    for c in reversed(coeffs):
        result = qadd(qmul(result, x, mod), (c, 0), mod)
    return result

def factorial_unit(j, p):
    unit, valuation = 1, 0
    for n in range(1, j + 1):
        while n % p == 0:
            n //= p
            valuation += 1
        unit = unit * n % (p*p)
    return valuation, unit

def val_residue(value, p, precision):
    if value == 0:
        return {"at_least": precision}
    v = 0
    while value % p == 0:
        value //= p
        v += 1
    return {"exact": v}

def run_probe(p, t, progress_every):
    # This is one genuinely new input, not a repeated or enlarged old window.
    if (p, t) != (131, 9):
        raise ValueError("Only the recorded original inert natural zero (131,9) is authorized.")
    d = 43
    A = t*t - 1
    assert p % 12 == 11 and pow((-d) % p, (p-1)//2, p) == p-1
    p2 = p*p
    precision = p+3
    modulus = p**precision
    js = [p, p2, p2+p-1]
    factorials = {j: factorial_unit(j, p) for j in js}
    assert [factorials[j][0] for j in js] == [1, p+1, p+1]
    targets = {(j-1)//2: j for j in js}
    end_i = (js[-1]-1)//2
    # z=1+zeta^2*A. Keeping its integer coefficients small speeds exact Horner.
    z = (1-A, -A)
    u = (A, 1)
    # The norm sign is fixed by actual residue Frobenius, not an arbitrary sqrt.
    n0_pair = qpow(u, (p+1)//2, p)
    assert n0_pair[1] == 0, ("norm_not_in_prime_field", n0_pair)
    n0 = n0_pair[0]
    norm_u = A*A-A+1
    assert n0 and (n0*n0-norm_u) % p == 0
    n_lift = (n0 + p * (((norm_u-n0*n0)//p) * pow(2*n0, -1, p) % p)) % p2
    assert (n_lift*n_lift-norm_u) % p2 == 0
    up = [8*j*(2*j-1) for j in range(end_i+2)]
    diag = [-12*(2*j+1)**2 for j in range(end_i+2)]
    down = [24*(j+1)*(2*j+3) for j in range(end_i+2)]
    coeffs = [1]
    data = []
    slopes = None
    started = time.monotonic()
    for i in range(end_i+1):
        if i in targets:
            j = targets[i]
            fac_v, fac_u = factorials[j]
            scaled_middle = j == p2
            divide_v = fac_v - int(scaled_middle)
            divide_p = p**divide_v
            r_at_one = sum(coeffs) % modulus
            numerator = qscale(
                qmul(qpow((0, 1), i, modulus),
                     qsub(qhorner(coeffs, z, modulus),
                          qscale(qpow(z, i, modulus), r_at_one, modulus),
                          modulus),
                     modulus),
                2, modulus)
            is_integral = all(c % divide_p == 0 for c in numerator)
            row = {
                "s": j,
                "coefficient": "p_B_p_squared" if scaled_middle else "B_"+str(j),
                "factorial_p_valuation": fac_v,
                "numerator_component_valuations": [
                    val_residue(c, p, precision) for c in numerator],
                "integral": is_integral,
            }
            if is_integral:
                row["a_plus_b_zeta_mod_p_squared"] = [
                    (c//divide_p) * pow(fac_u, -1, p2) % p2 for c in numerator]
            data.append(row)
            if j == p:
                full_identity = all(c % p == (p-1 if k == i else 0)
                                    for k, c in enumerate(coeffs))
                assert full_identity, "Q_m is not -x^p modulo p"
                derivative = [(2*k+1)*c % modulus for k, c in enumerate(coeffs)]
                at_tw = qhorner(derivative, z, modulus)
                at_nat = qhorner(derivative, (t*t, 0), modulus)
                assert all(c % p == 0 for c in at_tw + at_nat)
                inv_fac = pow(fac_u, -1, p)
                s_tw = tuple((c//p)*inv_fac % p for c in at_tw)
                s_nat = tuple((c//p)*inv_fac % p for c in at_nat)
                assert s_nat[1] == 0
                rho_tw = qmul((-1, -1), s_tw, p)
                j_tw = ((2*A-1)*pow(n0, -1, p) - qtrace(rho_tw, p)) % p
                slopes = {
                    "S_p_A": s_nat[0],
                    "J_natural": (1-s_nat[0]) % p,
                    "S_p_zeta_squared_A_a_plus_b_zeta": list(s_tw),
                    "rho_twisted_a_plus_b_zeta": list(rho_tw),
                    "J_twisted": j_tw,
                    "mod_p_full_polynomial_identity": full_identity,
                }
            print("COEFFICIENT_DONE="+canonical({"p":p,"s":j,"degree_R":i}), flush=True)
        if i == end_i:
            break
        pad = [0]+coeffs+[0, 0]
        coeffs = [(up[j]*pad[j]+diag[j]*pad[j+1]+down[j]*pad[j+2]) % modulus
                  for j in range(len(coeffs)+1)]
        if progress_every and (i+1) % progress_every == 0:
            print("PROGRESS="+canonical({"iteration":i+1,"target":end_i}), flush=True)
    report = {
        "p": p, "t": t, "A": A, "d": d,
        "original_inert_condition": True,
        "known_natural_critical_second_digit": 0,
        "known_natural_value_source_run": 46390444755,
        "known_natural_value_recomputed": False,
        "working_p_precision": precision,
        "oriented_norm_residue": n0,
        "oriented_norm_mod_p_squared": n_lift,
        "coefficients": data,
        "slopes": slopes,
        "all_required_integral": all(r["integral"] for r in data),
        "elapsed_seconds": round(time.monotonic()-started, 3),
    }
    if report["all_required_integral"]:
        low, mid, high = [tuple(r["a_plus_b_zeta_mod_p_squared"]) for r in data]
        left = n_lift*qtrace(mid, p2) % p2
        right = qtrace(qmul(u, qadd(low, qscale(high, p, p2), p2), p2), p2)
        residue = (left-right) % p2
        report.update({
            "norm_times_middle_trace_mod_p_squared": left,
            "u_times_low_plus_high_trace_mod_p_squared": right,
            "twisted_critical_residue_mod_p_squared": residue,
            "first_p_digit_zero": residue % p == 0,
            "second_p_digit_if_integral": residue//p if residue % p == 0 else None,
            "necessary_twisted_congruence_satisfied": residue == 0,
        })
    return report

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--t", type=int, required=True)
    ap.add_argument("--progress-every", type=int, default=1000)
    args = ap.parse_args()
    report = run_probe(args.p, args.t, args.progress_every)
    print("TWISTED_REPORT="+canonical(report), flush=True)
    exact = {k:v for k,v in report.items() if k != "elapsed_seconds"}
    payload = canonical(exact)+"\n"
    print("MATHEMATICAL_REPORT_SHA256="+hashlib.sha256(payload.encode()).hexdigest(), flush=True)
    print("COMPLETE="+canonical({"p":args.p,"t":args.t,"count":1}), flush=True)

if __name__ == "__main__":
    main()
