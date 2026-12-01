#!/usr/bin/env python3
"""New R1745 three normalized CM Cartier readers; exact F_p^2 arithmetic only.

This probes the new simultaneous-zero formulation, not the previously completed
Gauss, Abel, or whole-matrix probes. It is evidence, not a uniformity proof.
Run only in the public repository's GitHub Actions.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))

def add(x, y, p):
    return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)

def sub(x, y, p):
    return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)

def scale(x, a, p):
    return (x[0] * a % p, x[1] * a % p)

def mul(x, y, p, norm):
    # The distinguished s satisfies s^2-s+norm=0.
    return ((x[0]*y[0] - norm*x[1]*y[1]) % p,
            (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % p)

def power(x, n, p, norm):
    out = (1, 0)
    while n:
        if n & 1:
            out = mul(out, x, p, norm)
        x = mul(x, x, p, norm)
        n >>= 1
    return out

def ev(coeff, x, p, norm):
    out = (0, 0)
    for a in reversed(coeff):
        out = add(mul(out, x, p, norm), (a, 0), p)
    return out

def binomial_row(n, p, inverses):
    row, value = [], 1
    for j in range(n + 1):
        row.append(value)
        if j < n:
            value = value * (n-j) * inverses[j+1] % p
    return row

def input_polynomials(p, k, a, b, inverses):
    r, z = p-k*a, p-k*b
    assert r >= 0 and z >= 0 and r+z < p-1
    row = binomial_row(z, p, inverses)
    f = [0] * r + [c if j % 2 == 0 else (-c) % p
                       for j, c in enumerate(row)]
    integ = [0] + [c * inverses[j+1] % p for j, c in enumerate(f)]
    finite = [0] * (len(f)-1)
    # Pol_infinity f(u)*log(1-1/u), with the literal negative sign.
    for d, c in enumerate(f):
        if c:
            for ell in range(1, d+1):
                finite[d-ell] = (finite[d-ell] - c*inverses[ell]) % p
    return f, integ, finite, sum(integ) % p

def probe_prime(p, cm_x):
    assert is_prime(p) and p > 37 and p % 12 == 11
    k, h, m = (p+1)//6, (p+1)//2, (p-1)//2
    inv = [0] + [pow(j, -1, p) for j in range(1, p)]
    rows = binomial_row(m, p, inv)
    hasse = [v*v % p for v in rows]
    data = {label: input_polynomials(p, k, a, b, inv)
            for label, a, b in (("55",5,5), ("25",2,5), ("52",5,2), ("44",4,4))}
    ss_norms, common, real_zero = [], [], []
    fixed = {str(d): {"j_mod_p": (-(12*x)**3) % p, "points": [],
                     "inert_in_K": pow((-int(d)) % p, (p-1)//2, p) == p-1}
             for d, x in cm_x.items()}
    for norm in range(1, p):
        disc = (1-4*norm) % p
        leg = pow(disc, (p-1)//2, p) if disc else 0
        if leg == p-1:
            s = (0, 1)
        elif disc == 0:
            # The single F_p point s=1/2 also satisfies s^p=1-s.
            s = (inv[2], 0)
        else:
            continue
        if ev(hasse, s, p, norm) != (0, 0):
            continue
        one_minus_s = sub((1,0), s, p)
        assert power(s, p, p, norm) == one_minus_s
        assert ev(hasse, one_minus_s, p, norm) == (0,0)
        q = {"55":(1,0), "25":power(s,h,p,norm),
             "52":power(one_minus_s,h,p,norm), "44":(pow(norm,k,p),0)}
        assert all(v[1] == 0 and v[0] for v in q.values()), ("non-prime-field weight",p,norm,q)
        assert q["25"] == q["52"]
        f55 = ev(data["55"][0],s,p,norm)
        vals = {}
        for label, (f, integ, finite, total) in data.items():
            assert ev(f,s,p,norm) == mul(q[label],f55,p,norm)
            endpoint = sub(scale(s,total,p), ev(integ,one_minus_s,p,norm), p)
            vals[label] = add(ev(finite,s,p,norm), scale(endpoint,inv[norm],p), p)
        defects = {label: sub(vals[label],mul(q[label],vals["55"],p,norm),p)
                   for label in ("25","52","44")}
        jval = 256 * pow((1-norm) % p,3,p) * inv[norm]**2 % p
        item = {"norm":norm,"j":jval,"defects":defects}
        ss_norms.append(norm)
        if all(v == (0,0) for v in defects.values()):
            common.append({"norm":norm,"j":jval})
        if sub(vals["25"],vals["52"],p) == (0,0):
            real_zero.append({"norm":norm,"j":jval})
        for d, row in fixed.items():
            if jval == row["j_mod_p"]:
                row["points"].append({"norm":norm,"defects":defects,
                    "all_three_zero":all(v == (0,0) for v in defects.values())})
    return {"p":p, "transposition_ss_norm_count":len(ss_norms),
            "common_zero_norms":common,
            "common_zero_j":sorted({x["j"] for x in common}),
            "conjugate_real_difference_zero_count":len(real_zero),
            "fixed_cm":fixed}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--params",required=True)
    ap.add_argument("--source-commit",required=True)
    args = ap.parse_args()
    parameter_bytes = Path(args.params).read_bytes()
    params = json.loads(parameter_bytes)
    primes = [p for p in range(params["p_min"],params["p_max"]+1)
              if p % 12 == 11 and is_prime(p)]
    results = []
    for p in primes:
        row = probe_prime(p, params["cm_x"])
        results.append(row)
        print("SERRE_THREE_CARTIER_PRIME " + json.dumps(row,sort_keys=True,separators=(",",":")),flush=True)
    canonical = json.dumps(results,sort_keys=True,separators=(",",":")).encode()
    meta = {"kind":"serre_R1745_new_three_Cartier_common_zero_probe",
            "status":"finite evidence only", "source_commit":args.source_commit,
            "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "params_sha256":hashlib.sha256(parameter_bytes).hexdigest(),
            "results_sha256":hashlib.sha256(canonical).hexdigest(),
            "prime_count":len(primes),"primes":primes,
            "common_nonexceptional":[{"p":r["p"],"j":[j for j in r["common_zero_j"] if j not in {0,1728 % r["p"]}]} for r in results if any(j not in {0,1728 % r["p"]} for j in r["common_zero_j"])],
            "fixed_cm_all_three_zero":[{"p":r["p"],"d":d,"norm":x["norm"]}
                 for r in results for d,v in r["fixed_cm"].items()
                 for x in v["points"] if x["all_three_zero"]]}
    print("SERRE_THREE_CARTIER_SUMMARY " + json.dumps(meta,sort_keys=True,separators=(",",":")),flush=True)

if __name__ == "__main__":
    main()
