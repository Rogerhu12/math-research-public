"""Exact E_137 central square classes at an inert prime, using level 32.

Public mathematical execution only: sage -python check_r1086_exact_central_modsym.py 11
Compute first- and second-weight ratios independently in rational modular symbols.
"""
import argparse
import hashlib
import json
import math
import os

if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public":
    raise SystemExit("Mathematical execution is restricted to this public repository Actions workflow")

from sage.all import (
    QQ, ZZ, Cusp, Gamma0, Infinity, ModularSymbols, binomial,
    kronecker_symbol, prime_range, vector,
)


def cm_eigenvalue(ell, n):
    """Trace of psi_1(ell)^(2n+1), using a primary Gaussian generator."""
    if ell % 4 == 3:
        return ZZ.zero()
    for a in range(-math.isqrt(ell), math.isqrt(ell) + 1):
        b2 = ell - a * a
        b = math.isqrt(b2)
        if a % 2 == 0 or b * b != b2 or (a + b - 1) % 4 != 0:
            continue
        trace, next_trace = ZZ(2), ZZ(2*a)
        for _ in range(2*n+1):
            trace, next_trace = next_trace, 2*a*next_trace-ell*trace
        return trace
    raise AssertionError("No primary generator at a split rational prime")


def central_square(n, d):
    weight = 2*n+2
    space = ModularSymbols(Gamma0(32), weight, sign=1, base_ring=QQ)
    dim = space.dimension()
    print(json.dumps({"stage": "ambient", "n": int(n), "weight": int(weight), "dimension": int(dim)}), flush=True)
    # Hecke matrices act on ambient rows on the right, so a period
    # functional, represented here by a row, acts via the transpose.
    candidates = None
    evidence = []
    for ell in prime_range(3, 4*weight+1):
        eig = cm_eigenvalue(int(ell), n)
        op = space.hecke_matrix(ell).transpose()
        if candidates is None:
            candidates = (op-eig).left_kernel().basis_matrix()
        else:
            defect = candidates*op-eig*candidates
            candidates = defect.left_kernel().basis_matrix()*candidates
        remaining = candidates.nrows()
        evidence.append([int(ell), int(eig), int(remaining)])
        print(json.dumps({"stage": "hecke", "n": int(n), "ell": int(ell), "remaining": int(remaining)}), flush=True)
        if remaining == 1:
            break
        if not remaining:
            raise ArithmeticError("The known CM cusp-form line disappeared")
    assert candidates.nrows() == 1
    # Existence of the weight-2n+2 level-32 CM newform with the specified
    # eigenvalues proves the singleton is indeed its plus eigenfunctional.
    period = candidates.row(0)
    inf = Cusp(Infinity)

    def evaluate(i, cusp):
        sym = space.modular_symbol([ZZ(i), cusp, inf], check=False)
        return vector(QQ, sym.list()).dot_product(period)

    denominator = evaluate(n, Cusp(0))
    if not denominator:
        raise ArithmeticError("Untwisted central period vanished")
    def twisted_value(u):
        cusp = Cusp(u, d)
        return sum(
            binomial(n, i)*d**i*(-u)**(n-i)*evaluate(i, cusp)
            for i in range(n+1)
        )

    # For n and chi both even, projection to the plus symbols identifies
    # the two signed representatives: X -> -X, and {u/d, inf} -> {-u/d, inf}.
    # Check a pair without reusing that symmetry, then use it to halve the work.
    assert twisted_value(1) == twisted_value(-1)
    numerator = sum(
        2*kronecker_symbol(u, d)*twisted_value(u) for u in range(1, (d+1)//2)
    )
    ratio = numerator/denominator
    if ratio < 0 or not ratio.numerator().is_square() or not ratio.denominator().is_square():
        raise ArithmeticError(f"Central period ratio at n={n} was not a rational square: {ratio}")
    root = QQ(ratio.numerator().sqrt())/QQ(ratio.denominator().sqrt())
    return root, {"n": n, "weight": weight, "ambient_dimension": int(dim),
                  "checked_Hecke_eigenspaces": evidence, "R_squared": str(ratio)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("prime", nargs="?", type=int, default=11)
    p = parser.parse_args().prime
    assert ZZ(p).is_prime() and p % 4 == 3 and p > 3
    d = 137
    m = p+1
    entries = []
    digits = []
    for j in (1, 2):
        n = j*m
        root, record = central_square(n, d)
        valuation = int(root.valuation(p)) if root else None
        # r_n = d^(-2n) R_n/p, up to the independent sign of R_n.
        r = root / (p*ZZ(d)**(2*n))
        digit = None
        if r.denominator() % p:
            digit = (int(r.numerator() % p)*pow(int(r.denominator() % p), -1, p)) % p
        digits.append(digit)
        record.update(R=str(root), v_p_R=valuation if valuation is not None else "infinity",
                      reduced_normalized_digit=digit)
        entries.append(record)
    # D_d/D_1 = d^(2(h-1)); h=(p-3)/4.  Squaring avoids all sign choices.
    h = (p-3)//4
    d_ratio = pow(d, 2*(h-1), p)
    common_scale = pow(d_ratio, -1, p)
    lhs = (common_scale**2*digits[1])**2 % p if digits[1] is not None else None
    rhs = 4*(common_scale*digits[0])**2 % p if digits[0] is not None else None
    passed = lhs is not None and rhs is not None and lhs == rhs
    report = {"prime": p, "twist": d, "checks": entries, "lhs": lhs,
              "rhs": rhs, "square_congruence_passed": passed}
    encoded = json.dumps(report, sort_keys=True, separators=(",", ":")).encode()
    report["sha256_of_report_without_hash"] = hashlib.sha256(encoded).hexdigest()
    print(json.dumps(report, sort_keys=True, separators=(",", ":")), flush=True)
    if not passed:
        raise SystemExit(1)



if __name__ == "__main__":
    main()
