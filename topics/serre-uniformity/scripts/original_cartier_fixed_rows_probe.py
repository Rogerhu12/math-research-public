#!/usr/bin/env python3
"""New R1478 necessary fixed-Frobenius rows, executed only in public Actions."""
import argparse
import hashlib
import json
import math
import os

if os.environ.get("GITHUB_ACTIONS") != "true":
    raise SystemExit("Mathematical execution is restricted to public GitHub Actions.")

class Fp:
    def __init__(self, p):
        self.p = p

    def trim(self, f):
        f = [x % self.p for x in f]
        while f and not f[-1]:
            f.pop()
        return f

    def add(self, f, g):
        return self.trim([(f[i] if i < len(f) else 0) +
                          (g[i] if i < len(g) else 0)
                          for i in range(max(len(f), len(g)))])

    def scale(self, f, c):
        return self.trim([c * x for x in f])

    def sub(self, f, g):
        return self.add(f, self.scale(g, -1))

    def mul(self, f, g, limit=None):
        if not f or not g:
            return []
        size = len(f) + len(g) - 1
        if limit is not None:
            size = min(size, limit)
        out = [0] * size
        for i, x in enumerate(f[:size]):
            if x:
                for j, y in enumerate(g[:size-i]):
                    out[i+j] = (out[i+j] + x*y) % self.p
        return self.trim(out)

    def divmod(self, f, g):
        f, g = self.trim(f), self.trim(g)
        if not g:
            raise ZeroDivisionError("zero polynomial")
        q = [0] * max(0, len(f)-len(g)+1)
        inv = pow(g[-1], -1, self.p)
        while len(f) >= len(g):
            shift = len(f)-len(g)
            c = f[-1]*inv % self.p
            q[shift] = c
            for i, x in enumerate(g):
                f[shift+i] = (f[shift+i]-c*x) % self.p
            f = self.trim(f)
        return self.trim(q), f

    def mod(self, f, g):
        return self.divmod(f, g)[1]

    def powmod(self, f, exponent, modulus):
        out = [1]
        f = self.mod(f, modulus)
        while exponent:
            if exponent & 1:
                out = self.mod(self.mul(out, f), modulus)
            exponent >>= 1
            if exponent:
                f = self.mod(self.mul(f, f), modulus)
        return out

    def invmod(self, f, modulus):
        r0, r1, t0, t1 = modulus[:], self.mod(f, modulus), [], [1]
        while r1:
            q, r2 = self.divmod(r0, r1)
            r0, r1 = r1, r2
            t0, t1 = t1, self.sub(t0, self.mul(q, t1))
        assert len(r0) == 1 and r0[0]
        return self.mod(self.scale(t0, pow(r0[0], -1, self.p)), modulus)

    def series_inverse(self, f, size):
        c = pow(f[0], -1, self.p)
        g = [c]
        for i in range(1, size):
            g.append(-c*sum(f[j]*g[i-j] for j in range(1, min(i+1, len(f)))) % self.p)
        return g

    def hyp2(self, u, v, w, degree):
        out = [1]
        for i in range(degree):
            out.append(out[-1]*(u+i)*(v+i)*pow((w+i)*(i+1) % self.p, -1, self.p) % self.p)
        return out

def coefficient(f, i):
    return f[i] if i < len(f) else 0

def rref_report(rows, p):
    """Track the original-row combination, including every affine constant."""
    size = len(rows)
    mat = [[x % p for x in row["coefficients"]] for row in rows]
    transform = [[int(i == j) for j in range(size)] for i in range(size)]
    pivots = []
    rank = 0
    for col in range(3):
        pivot = next((i for i in range(rank, size) if mat[i][col]), None)
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        transform[rank], transform[pivot] = transform[pivot], transform[rank]
        inv = pow(mat[rank][col], -1, p)
        mat[rank] = [x*inv % p for x in mat[rank]]
        transform[rank] = [x*inv % p for x in transform[rank]]
        for i in range(size):
            if i == rank or not mat[i][col]:
                continue
            c = mat[i][col]
            mat[i] = [(x-c*y) % p for x, y in zip(mat[i], mat[rank])]
            transform[i] = [(x-c*y) % p for x, y in zip(transform[i], transform[rank])]
        pivots.append(col)
        rank += 1
    bad = next((i for i in range(size) if not any(mat[i][:3]) and mat[i][3]), None)
    if bad is not None:
        inv = pow(mat[bad][3], -1, p)
        weights = [x*inv % p for x in transform[bad]]
        assert [sum(weights[i]*rows[i]["coefficients"][j] for i in range(size)) % p
                for j in range(4)] == [0, 0, 0, 1]
        return {"rank": rank, "augmented_rank": rank+1,
                "contradiction": [[rows[i]["name"], weights[i]] for i in range(size) if weights[i]]}
    result = {"rank": rank, "augmented_rank": rank}
    if rank == 3:
        solution = [0, 0, 0]
        for i, col in enumerate(pivots):
            solution[col] = mat[i][3]
        assert all((sum(row["coefficients"][j]*solution[j] for j in range(3))
                    - row["coefficients"][3]) % p == 0 for row in rows)
        result["unique_rho_sigma_Lambda"] = solution
        result["Lambda_nonzero"] = bool(solution[2])
    return result

def one_prime(p):
    assert p > 37 and p % 12 == 11
    assert all(p % d for d in range(2, math.isqrt(p)+1))
    F = Fp(p)
    k, a = (p+1)//6, (p+1)//3
    N, n = k-1, a-1
    Q = F.hyp2(-N, N+a+1, a+1, N)
    q_normalized = F.hyp2(-N, -N, a+1, N)
    # Q_old is monic; q(X)=Q_old(1-X) has leading (-1)^N=-1.
    A1 = -pow(q_normalized[-1], -1, p) % p
    invQ = F.series_inverse(Q, a+1)
    invQ2 = F.mul(invQ, invQ, a+1)
    invQ3 = F.mul(invQ2, invQ, k)
    minus_a = [1]
    for i in range(1, a+1):
        minus_a.append(minus_a[-1]*(a+i-1)*pow(i, -1, p) % p)
    R0 = F.mul(minus_a, invQ3, k)
    U = [F.mul(Q, R0), [0]*k + Q, [0]*(k+1) + Q]
    M = [F.mul(minus_a, u, a+1) for u in U]
    assert coefficient(U[0], 0) == coefficient(M[0], 0) == 1
    lhs_weight = [1]
    for i in range(1, n+1):
        lhs_weight.append(-lhs_weight[-1]*(n-i+1)*pow(i, -1, p) % p)
    p2 = [coefficient(F.mul(lhs_weight, u, a+1), a) for u in U]
    rhs_p2 = (sum(invQ2)-A1*A1) % p
    Q2 = F.mul(Q, Q)
    D = []
    for i in range(2*N+1):
        previous = D[-1] if D else 0
        D.append((coefficient(Q2, i)*pow(3, -1, p)+(2*a+i)*previous)
                 *pow(a+1+i, -1, p) % p)
    # Check the complete defining polynomial, including its zero top coefficient.
    z, one_minus_z = [0, 1], [1, -1]
    Dprime = [i*D[i] % p for i in range(1, len(D))]
    differential = F.add(F.mul(F.mul(z, one_minus_z), Dprime),
                        F.mul([a+1, -(2*a+1)], D))
    assert differential == F.scale(Q2, pow(3, -1, p))
    assert sum(D) % p == -sum(Q)**2*pow(3*a, -1, p) % p
    rows = [
        {"name": "P2_original_constant", "coefficients":
         [p2[1], p2[2], 0, (rhs_p2-p2[0]) % p]},
        {"name": "infinity_original_B0", "coefficients":
         [coefficient(M[1], a), coefficient(M[2], a), D[-1],
          -coefficient(M[0], a) % p]}
    ]
    inv_z = F.invmod(z, Q)
    Lbase = F.powmod(inv_z, 2*a+1, Q)
    L = [F.mod(F.mul(m, Lbase), Q) for m in M]
    R = F.mod(F.mul(F.powmod(one_minus_z, a-1, Q), D), Q)
    Z = F.powmod(z, a, Q)
    B = F.powmod(one_minus_z, a, Q)
    # These are exactly the geometric Fp-fixed weights in R1478, not arbitrary z.
    assert F.powmod(Z, p, Q) == Z and F.powmod(B, p, Q) == B
    def product(f, g):
        return F.mod(F.mul(f, g), Q)
    def gaussian(f):
        remainder = F.mod(f, Q)
        return sum(c*pow(a+i+1, -1, p) for i, c in enumerate(remainder)) % p
    Zi, Bi = F.invmod(Z, Q), F.invmod(B, Q)
    tests = [
        ("one", [1]), ("z_a", Z), ("one_minus_z_a", B),
        ("z_2a", product(Z, Z)), ("z_a_times_one_minus_z_a", product(Z, B)),
        ("one_minus_z_2a", product(B, B)),
        ("z_3a", product(product(Z, Z), Z)),
        ("z_2a_times_one_minus_z_a", product(product(Z, Z), B)),
        ("z_a_times_one_minus_z_2a", product(Z, product(B, B))),
        ("one_minus_z_3a", product(product(B, B), B)),
        ("z_minus_a", Zi), ("one_minus_z_minus_a", Bi),
        ("z_a_over_one_minus_z_a", product(Z, Bi)),
        ("one_minus_z_a_over_z_a", product(B, Zi))
    ]
    prefixes = []
    first_bad = None
    for name, T in tests:
        row = {"name": "G_"+name,
               "coefficients": [gaussian(product(T, L[1])),
                                gaussian(product(T, L[2])),
                                -gaussian(product(T, R)) % p,
                                -gaussian(product(T, L[0])) % p]}
        rows.append(row)
        status = rref_report(rows, p)
        prefixes.append({"last_row": row["name"], **status})
        if first_bad is None and status["augmented_rank"] > status["rank"]:
            first_bad = prefixes[-1]
    # Reproduce the two previously proved scalar rows within this NEW larger row problem.
    chosen = [rows[0], rows[1]] + [r for r in rows if r["name"] in
                                 ("G_z_2a", "G_one_minus_z_minus_a")]
    report = {"p": p, "k": k, "N": N, "A1": A1, "V_p": D[-1],
              "rows": rows, "prefixes": prefixes, "first_inconsistent_prefix": first_bad,
              "two_designated_rows_with_P2_and_infinity": rref_report(chosen, p),
              "all_fixed_rows": rref_report(rows, p)}
    encoded = json.dumps(report, sort_keys=True, separators=(",", ":")).encode()
    return report, hashlib.sha256(encoded).hexdigest()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--primes", required=True)
    args = parser.parse_args()
    primes = [int(x) for x in args.primes.split(",")]
    assert len(set(primes)) == len(primes)
    digest = hashlib.sha256()
    outcomes = []
    for p in primes:
        report, sha = one_prime(p)
        encoded = json.dumps(report, sort_keys=True, separators=(",", ":"))
        print("PRIME_REPORT="+encoded, flush=True)
        print("PRIME_SHA256="+sha, flush=True)
        digest.update(encoded.encode()+b"\n")
        outcomes.append({"p": p, "first_inconsistent_prefix": report["first_inconsistent_prefix"],
                         "all_fixed_rows": report["all_fixed_rows"]})
    print("FINAL="+json.dumps({"primes": primes, "outcomes": outcomes,
                              "all_rows_sha256": digest.hexdigest(),
                              "scope": "finite necessary-row probe only; no all-prime or Serre conclusion"},
                             sort_keys=True), flush=True)

if __name__ == "__main__":
    main()

