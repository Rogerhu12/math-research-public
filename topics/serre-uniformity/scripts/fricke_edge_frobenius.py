#!/usr/bin/env python3
"""R1752 supersingular Fricke edge zero factors and Frobenius types.

Exact finite arithmetic; evidence only, not a uniformity proof.
Run mathematical code only in public GitHub Actions.
The primary resonant coefficients are the physical R1752 finite H_i sums.
"""
import argparse
import hashlib
import json
import math
import random
from collections import Counter
from pathlib import Path

def prime(p):
    return p >= 2 and all(p % d for d in range(2, math.isqrt(p) + 1))

def trim(f):
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return f or [0]

def add(f, g, p):
    h = [0] * max(len(f), len(g))
    for i, a in enumerate(f):
        h[i] = a
    for i, a in enumerate(g):
        h[i] = (h[i] + a) % p
    return trim(h)

def sub(f, g, p):
    return add(f, [(-a) % p for a in g], p)

def mul(f, g, p):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i+j] = (h[i+j] + a*b) % p
    return trim(h)

def divmod_poly(f, g, p):
    f, g = trim(f[:]), trim(g[:])
    assert g != [0]
    q = [0] * max(1, len(f)-len(g)+1)
    gi = pow(g[-1], -1, p)
    while f != [0] and len(f) >= len(g):
        k = len(f)-len(g)
        a = f[-1]*gi % p
        q[k] = a
        for j, b in enumerate(g):
            f[k+j] = (f[k+j]-a*b) % p
        trim(f)
    return trim(q), f

def monic(f, p):
    f = trim(f[:])
    if f == [0]:
        return f
    u = pow(f[-1], -1, p)
    return [a*u % p for a in f]

def gcd(f, g, p):
    while g != [0]:
        f, g = g, divmod_poly(f, g, p)[1]
    return monic(f, p)

def powmod(f, k, g, p):
    out = [1]
    while k:
        if k & 1:
            out = divmod_poly(mul(out, f, p), g, p)[1]
        f = divmod_poly(mul(f, f, p), g, p)[1]
        k >>= 1
    return out

def scalar_eval(f, x, p):
    v = 0
    for a in reversed(f):
        v = (v*x+a) % p
    return v

def reduce_horner(f, g, p):
    # Monic g; avoids division for each large-polynomial Horner step.
    d = len(g)-1
    assert d > 0 and g[-1] == 1
    v = [0]*d
    for a in reversed(f):
        top = v[-1]
        v = [a]+v[:-1]
        if top:
            v = [(v[i]-top*g[i]) % p for i in range(d)]
        else:
            v[0] %= p
    return trim(v)

def lucas_tools(p):
    fac = [1]*p
    for i in range(1, p):
        fac[i] = fac[i-1]*i % p
    ifac = [1]*p
    ifac[-1] = pow(fac[-1], -1, p)
    for i in range(p-1, 0, -1):
        ifac[i-1] = ifac[i]*i % p
    inv = [0]+[fac[i-1]*ifac[i] % p for i in range(1, p)]
    def choose(n, k):
        if k < 0 or k > n:
            return 0
        out = 1
        while n or k:
            a, b = n % p, k % p
            if b > a:
                return 0
            out = out*fac[a]*ifac[b]*ifac[a-b] % p
            n //= p
            k //= p
        return out
    return choose, inv

def physical_s(p, choose, inv):
    h = (p+1)//12
    N = (p*p-1)//12
    m, b, r = (p-1)//2, 4*h-1, 3*h-1
    H = [0]*(m+1)
    for i in range(1, m+1):
        H[i] = sum(choose(b, q)*((-1)**(i-q-1))*inv[i-q]
                   for q in range(min(b, i-1)+1)) % p
    P = [0]*(m+1)
    for i in range(1, m):
        P[i] = (P[i]+2*H[i]) % p
        P[i+1] = (P[i+1]+H[i]) % p
    P[m] = (P[m]+2*H[m]) % p
    out = [0]*N
    for j in range(N):
        den = (4*j+3) % p
        if den:
            out[j] = 4*choose(N+j, 2*j+1)*inv[den] % p
    resonances = []
    C = choose(m, b)
    assert C
    for ell in range(h):
        j = r+ell*p
        cutoff = m+2*ell
        row = [1]
        for q in range(1, cutoff+1):
            row.append(row[-1]*(ell-h-q+1)*inv[q] % p)
        value = -sum(P[i]*row[m+2*ell+1-i]
                     for i in range(1, m+1)) % p
        out[j] = value
        # Independent proposed R1754 closed form, checked against physical H_i.
        closed = (-24*pow(C, -1, p)*(2*ell+1)
                  *pow(4*ell+1, -1, p)*choose(h+ell, 2*ell+1)) % p
        assert value == closed, ("resonance_closed_form", p, ell, value, closed)
        resonances.append(value)
    assert out[-1] == (-3) % p
    return out, resonances

def pi_polynomial(p, choose):
    h = (p+1)//12
    r = 3*h-1
    d = r//2
    f = [1]
    for j in range(1, d+1):
        f = mul(f, [4, 1], p)
        f[0] = (f[0]+choose(r, 2*j)*choose(2*j, j)) % p
    return trim(f)

def factor_degrees_one_two(f, p):
    derivative = [(i*f[i]) % p for i in range(1, len(f))]
    assert gcd(f, trim(derivative), p) == [1], ("not_squarefree", p)
    xp = powmod([0, 1], p, f, p)
    xpp = powmod(xp, p, f, p)
    assert divmod_poly(sub(xpp, [0, 1], p), f, p)[1] == [0], ("degree_above_two", p)
    rem, factors = f[:], []
    for y in range(p):
        if scalar_eval(rem, y, p) == 0:
            lin = [(-y) % p, 1]
            rem, residue = divmod_poly(rem, lin, p)
            assert residue == [0]
            factors.append(lin)
    rng = random.Random(1752000+p)
    def split(g):
        degree = len(g)-1
        if degree == 0:
            return []
        if degree == 2:
            return [monic(g, p)]
        assert degree % 2 == 0
        for attempt in range(2000):
            a = ([attempt, 1] if attempt < p
                 else [rng.randrange(p) for _ in range(degree)])
            # Also handle an accidental factor in a itself.
            z = gcd(g, a, p)
            if 1 < len(z) < len(g):
                other, residue = divmod_poly(g, z, p)
                assert residue == [0]
                return split(z)+split(other)
            z = gcd(g, sub(powmod(a, (p*p-1)//2, g, p), [1], p), p)
            if 1 < len(z) < len(g):
                other, residue = divmod_poly(g, z, p)
                assert residue == [0]
                return split(z)+split(other)
        raise AssertionError(("factor_split_exhausted", p, degree))
    factors += split(rem)
    product = [1]
    for factor in factors:
        product = mul(product, factor, p)
    assert product == f
    return sorted(factors, key=lambda g: (len(g), g))

class Field2:
    """F_p[e]/(e^2+u e+v), for an irreducible quadratic."""
    def __init__(self, p, u, v):
        self.p, self.u, self.v = p, u % p, v % p
        self.zero, self.one = (0, 0), (1, 0)
        self.order = p*p
    def add(self, x, y):
        return ((x[0]+y[0]) % self.p, (x[1]+y[1]) % self.p)
    def neg(self, x):
        return ((-x[0]) % self.p, (-x[1]) % self.p)
    def sub(self, x, y):
        return self.add(x, self.neg(y))
    def scale(self, x, a):
        return (x[0]*a % self.p, x[1]*a % self.p)
    def mul(self, x, y):
        a, b, c, d = x[0], x[1], y[0], y[1]
        return ((a*c-self.v*b*d) % self.p,
                (a*d+b*c-self.u*b*d) % self.p)
    def power(self, x, n):
        out = self.one
        while n:
            if n & 1:
                out = self.mul(out, x)
            x = self.mul(x, x)
            n >>= 1
        return out
    def inverse(self, x):
        assert x != self.zero
        return self.power(x, self.order-2)
    def evaluate(self, coeff, x):
        value = self.zero
        for a in reversed(coeff):
            value = self.add(self.mul(value, x), (a, 0))
        return value
    def sqrt(self, a):
        if a == self.zero:
            return a
        if self.power(a, (self.order-1)//2) != self.one:
            return None
        odd, s = self.order-1, 0
        while odd % 2 == 0:
            odd //= 2
            s += 1
        z = None
        for b in range(1, self.p):
            for c in range(self.p):
                candidate = (c, b)
                if self.power(candidate, (self.order-1)//2) != self.one:
                    z = candidate
                    break
            if z is not None:
                break
        assert z is not None
        c = self.power(z, odd)
        x = self.power(a, (odd+1)//2)
        t, m = self.power(a, odd), s
        while t != self.one:
            q, i = t, 0
            while q != self.one and i < m:
                q = self.mul(q, q)
                i += 1
            assert i < m
            b = self.power(c, 1 << (m-i-1))
            x = self.mul(x, b)
            c = self.mul(b, b)
            t = self.mul(t, c)
            m = i
        assert self.mul(x, x) == a
        return min(x, self.neg(x))

def independent_original_check(p, S, choose, inv):
    """One full comparison with the original truncated c_p, not its ODE."""
    n, N = (p*p-1)//6, (p*p-1)//12
    bound = 3*n
    Q = [0]*(bound+1)
    row = [choose(2*n, j) for j in range(2*n+1)]
    for i in range(1, bound//p+1):
        coeff = ((-1)**(i+1))*inv[i] % p
        for j in range(min(2*n, bound-i*p)+1):
            Q[i*p+j] = (Q[i*p+j]+coeff*row[j]) % p
    shifted = [0]
    for a in reversed(Q):
        shifted = mul(shifted, [p-1, 1], p)
        shifted[0] = (shifted[0]+a) % p
    c = [0]*(4*n+1)+[(-a) % p for a in shifted]
    c = trim(c)
    B = [0]*(2*p*p+1)
    for j, a in enumerate(c):
        B[j] = (B[j]+a) % p
        B[2*p*p-j] = (B[2*p*p-j]+a) % p
    B = trim(B)
    assert all(a == 0 for a in B[:4*n+1])
    denominator = [choose(3*n+2, j)*((-1)**(3*n+2-j)) % p
                   for j in range(3*n+3)]
    original_R, residue = divmod_poly(B[4*n+1:], denominator, p)
    assert residue == [0]
    reconstructed_R = [0]*(2*N-1)
    for j, a in enumerate(S):
        for k in range(2*j+1):
            pos = N-1-j+k
            reconstructed_R[pos] = (reconstructed_R[pos]
                +a*choose(2*j, k)*((-1)**k)) % p
    assert trim(reconstructed_R) == original_R, ("original_c_p_disagrees", p)
    return {"p":p, "c_degree":len(c)-1, "B_degree":len(B)-1,
            "R_degree":len(original_R)-1, "all_coefficients_equal":True}

def one_edge(factor, Smod, Pi, p, choose, inv):
    h, k = (p+1)//12, (p-3)//4
    n, N = (p*p-1)//6, (p*p-1)//12
    degree = len(factor)-1
    if degree == 1:
        d = next(a for a in range(2, p) if pow(a, (p-1)//2, p) == p-1)
        F = Field2(p, 0, -d)
        Y = ((-factor[0]) % p, 0)
    else:
        F = Field2(p, factor[1], factor[0])
        Y = (0, 1)
    zero, one = F.zero, F.one
    Z = F.add(Y, (2, 0))
    disc_t = F.mul(Y, F.add(Y, (4, 0)))
    rt = F.sqrt(disc_t)
    assert rt is not None and rt != zero, ("t_outside_Fp2_or_ramified", p, factor)
    t = F.scale(F.add(Z, rt), inv[2])
    assert F.add(t, F.inverse(t)) == Z
    # Check Legendre Hasse factor from its independent binomial coefficients.
    Pk = [choose(k, j)**2 % p for j in range(k+1)]
    assert F.evaluate(Pk, t) == zero
    tn, epsilon = F.power(t, n), F.power(t, N)
    eps_label = "+" if epsilon == one else "-" if epsilon == (p-1, 0) else "other"
    J = F.scale(F.mul(F.power(F.sub((4, 0), t), 3),
                      F.inverse(F.mul(t, t))), inv[27 % p])
    Jother = F.scale(F.mul(F.power(F.sub(F.scale(t, 4), one), 3),
                           F.inverse(t)), inv[27 % p])
    jsum = F.scale(F.sub(F.sub(F.scale(F.mul(Z, Z), 64),
                               F.scale(Z, 49)), (104 % p, 0)), inv[27 % p])
    jprod = F.scale(F.power(F.sub((17 % p, 0), F.scale(Z, 4)), 3),
                   inv[729 % p])
    assert F.add(J, Jother) == jsum and F.mul(J, Jother) == jprod
    disc_end = F.sub(F.mul(jsum, jsum), F.scale(jprod, 4))
    disc_identity = F.scale(F.mul(disc_t,
        F.power(F.sub(F.scale(Z, 64), (47 % p, 0)), 2)), inv[729 % p])
    assert disc_end == disc_identity
    degrees = sorted([1 if J[1] == 0 else 2, 1 if Jother[1] == 0 else 2])
    if J == Jother:
        edge_type = "self_loop_"+str(degrees[0])
    elif degree == 1:
        if degrees == [1, 1]:
            edge_type = "rational_edge_fixed_endpoints"
        else:
            assert degrees == [2, 2] and F.power(J, p) == Jother
            edge_type = "rational_edge_exchanged_endpoints"
    elif degrees == [1, 1]:
        edge_type = "quadratic_edge_two_rational_endpoints"
    elif degrees == [1, 2]:
        edge_type = "quadratic_edge_one_rational_endpoint"
    elif F.power(J, p) == Jother:
        edge_type = "quadratic_edge_exchanged_endpoint_pair"
    else:
        edge_type = "quadratic_edge_moving_endpoint_pair"
    Svalue = F.evaluate(Smod, Y)
    is_zero = Svalue == zero
    tags = []
    if J == zero or Jother == zero:
        tags.append("incident_J0")
    if J == one or Jother == one:
        tags.append("incident_J1")
    if Z == (47*inv[64 % p] % p, 0):
        assert J == Jother == ((-125)*inv[64 % p] % p, 0)
        tags.append("CM_minus7_self_loop")
    derivative = [(i*Pi[i]) % p for i in range(1, len(Pi))]
    denom = F.mul(F.mul(F.power(Y, 2),
                        F.power(F.add(Y, (4, 0)), 1+(k % 2))),
                  F.power(F.evaluate(derivative, Y), 2))
    assert denom != zero
    TP = F.inverse(denom)
    tp_frob_ok = F.power(TP, p) == F.mul(epsilon, TP)
    separated_ok = None
    if tn == one:
        b = [1]
        for j in range(1, k+1):
            b.append(b[-1]*(4*j-1)*inv[(4*j-3) % p] % p)
        cheb = [(2, 0), Z]
        for j in range(2, 2*h):
            cheb.append(F.sub(F.mul(Z, cheb[-1]), cheb[-2]))
        HH = one
        for j in range(1, h):
            HH = F.add(HH, F.scale(cheb[j], pow(b[j], -1, p)))
        TT = (b[h], 0)
        for j in range(1, 2*h):
            TT = F.add(TT, F.scale(cheb[j], b[h+j]))
        LL = F.scale(F.power(F.neg(Y), k), pow(choose(2*k, k), -1, p))
        rhs = F.scale(F.add(F.mul(LL, F.power(HH, p)),
                           F.scale(F.mul(epsilon, TT), pow(b[h], -1, p))), -2)
        separated_ok = Svalue == rhs
    return {"factor":factor, "degree":degree, "zero":is_zero, "type":edge_type,
            "epsilon":eps_label, "t_to_n_is_one":tn == one,
            "TP_frobenius_ok":tp_frob_ok, "separated_S_ok":separated_ok,
            "tags":tags, "J":list(J), "J_other":list(Jother),
            "field_quadratic":[F.v, F.u, 1]}

def one_prime(p, original_check_primes):
    assert prime(p) and p % 12 == 11 and p > 37
    choose, inv = lucas_tools(p)
    S, resonances = physical_s(p, choose, inv)
    Pi = pi_polynomial(p, choose)
    Smod = reduce_horner(S, Pi, p)
    G = gcd(Pi, Smod, p)
    factors = factor_degrees_one_two(Pi, p)
    edges = [one_edge(f, Smod, Pi, p, choose, inv) for f in factors]
    zero_product = [1]
    all_counts, zero_counts = Counter(), Counter()
    for edge in edges:
        label = edge["type"]+"/"+edge["epsilon"]
        all_counts[label] += edge["degree"]
        if edge["zero"]:
            zero_counts[label] += edge["degree"]
            zero_product = mul(zero_product, edge["factor"], p)
    assert zero_product == G
    original_check = (independent_original_check(p, S, choose, inv)
                      if p in original_check_primes else None)
    h = (p+1)//12
    branches = [
      {"t":1, "Y":0, "J":1, "supersingular":True,
       "raw_B_zero":True, "normalized_S_value":S[0],
       "reason":"actual_2_torsion; excluded_from_Pi"},
      {"t":p-1, "Y":p-4, "J":125*inv[27 % p] % p,
       "supersingular":h % 2 == 0,
       "raw_B_zero":scalar_eval(S, p-4, p) == 0,
       "normalized_S_value":scalar_eval(S, p-4, p),
       "reason":"ramified_reciprocal_loop; excluded_from_Pi"}]
    bad = [e for e in edges if not e["t_to_n_is_one"]
           or not e["TP_frobenius_ok"] or e["separated_S_ok"] is not True]
    return {"p":p, "Pi_degree":len(Pi)-1, "S_degree":len(S)-1,
            "gcd_degree":len(G)-1, "gcd_coefficients":G,
            "factor_counts":{"linear":sum(e["degree"] == 1 for e in edges),
                             "quadratic":sum(e["degree"] == 2 for e in edges)},
            "geometric_edge_counts":dict(sorted(all_counts.items())),
            "zero_geometric_edge_counts":dict(sorted(zero_counts.items())),
            "zero_factor_orbits":[e for e in edges if e["zero"]],
            "special_factor_orbits":[e for e in edges if e["tags"]],
            "ramified_branches":branches,
            "resonant_closed_form_all_equal":True,
            "all_t_to_n_one":all(e["t_to_n_is_one"] for e in edges),
            "all_TP_frobenius_equal":all(e["TP_frobenius_ok"] for e in edges),
            "all_separated_S_equal":all(e["separated_S_ok"] is True for e in edges),
            "diagnostic_failures":bad,
            "independent_original_check":original_check}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--params", required=True)
    parser.add_argument("--source-commit", required=True)
    args = parser.parse_args()
    raw = Path(args.params).read_bytes()
    params = json.loads(raw)
    primes = params["primes"]
    assert len(primes) == len(set(primes))
    rows = []
    print("SERRE_EDGE_SOURCE " + json.dumps({
        "source_commit":args.source_commit,
        "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "params_sha256":hashlib.sha256(raw).hexdigest(),
        "request_id":params["request_id"],
        "purpose":params["purpose"]}, sort_keys=True), flush=True)
    for p in primes:
        row = one_prime(p, set(params["independent_original_check_primes"]))
        rows.append(row)
        print("SERRE_EDGE_ROW " + json.dumps(row, sort_keys=True, separators=(",", ":")),
              flush=True)
    encoded = json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
    summary = {"prime_count":len(rows), "min_p":min(primes), "max_p":max(primes),
               "total_Pi_degree":sum(x["Pi_degree"] for x in rows),
               "total_gcd_degree":sum(x["gcd_degree"] for x in rows),
               "diagnostic_failure_orbits":sum(len(x["diagnostic_failures"]) for x in rows),
               "results_sha256":hashlib.sha256(encoded).hexdigest(),
               "scope":"finite single-edge factors and Frobenius types only; no uniform conclusion"}
    print("SERRE_EDGE_SUMMARY " + json.dumps(summary, sort_keys=True), flush=True)

if __name__ == "__main__":
    main()
