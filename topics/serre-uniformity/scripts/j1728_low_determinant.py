#!/usr/bin/env python3
"""New low Hurwitz determinant at j=1728; finite evidence only.
All mathematics runs only in public GitHub Actions.
Normalization: wp(z)=z^-2+sum_(d even>=4)(d-1)G_d z^(d-2),
wp''=6wp^2+2a, delta=6b*d/da-(4/3)a^2*d/db.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

def prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n)+1))

def row(p):
    assert p > 37 and p % 4 == 3 and prime(p)
    k = (p-3)//4
    inv = [0]+[pow(j, -1, p) for j in range(1, p)]
    # At a=1,b=0: A_j=[z^(4j-2)]wp, B_j=[z^(4j+4)]d_b wp.
    A, B = [0]*(k+1), [0]*(k-1)
    A[1], B[0] = -inv[5] % p, -inv[7] % p
    for j in range(2, k+1):
        den = (2*j-3)*(4*j+1) % p
        assert den
        A[j] = 3*sum(A[r]*A[j-r] for r in range(1, j))*inv[den] % p
    for j in range(1, k-1):
        den = j*(4*j+7) % p
        assert den
        B[j] = 3*sum(A[r]*B[j-r] for r in range(1, j+1))*inv[den] % p
    G3 = A[k]*inv[(p-4) % p] % p
    G7 = A[k-1]*inv[(p-8) % p] % p
    dG5 = -4*inv[3]*B[k-2]*inv[(p-6) % p] % p
    dG9 = -4*inv[3]*B[k-3]*inv[(p-10) % p] % p
    determinant = (40*G3*dG9+21*G7*dG5) % p
    short = -(16*A[k]*B[k-3]+7*A[k-1]*B[k-2])*inv[12] % p
    assert determinant == short
    # The already-proved weight-4/8 theta identities predict both units.
    assert G3 and G7, ("low_Hurwitz_expected_unit_failed", p, G3, G7)
    ratio1 = 8*inv[15]*dG5*inv[G3] % p
    ratio2 = -64*inv[63 % p]*dG9*inv[G7] % p
    assert (ratio1 == ratio2) == (determinant == 0)
    return {"p":p, "G_p_minus_3":G3, "G_p_minus_7":G7,
            "delta_G_p_minus_5":dG5, "delta_G_p_minus_9":dG9,
            "determinant":determinant,
            "normalized_determinant":determinant*inv[G3]*inv[G7] % p,
            "ratio_1":ratio1, "ratio_2":ratio2, "simultaneous_necessary_zero":determinant == 0}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--params", required=True)
    parser.add_argument("--source-commit", required=True)
    args = parser.parse_args()
    raw = Path(args.params).read_bytes()
    params = json.loads(raw)
    primes = [p for p in range(params["min_p"],params["max_p"]+1)
              if p % 4 == 3 and prime(p)]
    print("SERRE_J1728_SOURCE "+json.dumps({
      "request_id":params["request_id"], "source_commit":args.source_commit,
      "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      "params_sha256":hashlib.sha256(raw).hexdigest(),
      "scope":params["scope"]},sort_keys=True),flush=True)
    rows = []
    for p in primes:
        data = row(p)
        rows.append(data)
        print("SERRE_J1728_ROW "+json.dumps(data,sort_keys=True,separators=(",",":")),flush=True)
    encoded = json.dumps(rows,sort_keys=True,separators=(",",":")).encode()
    print("SERRE_J1728_SUMMARY "+json.dumps({
      "prime_count":len(rows),"min_p":min(primes),"max_p":max(primes),
      "zero_primes":[r["p"] for r in rows if r["simultaneous_necessary_zero"]],
      "results_sha256":hashlib.sha256(encoded).hexdigest(),
      "scope":"Necessary low determinant only; finite values do not prove uniform nonvanishing."},
      sort_keys=True),flush=True)

if __name__ == "__main__":
    main()
