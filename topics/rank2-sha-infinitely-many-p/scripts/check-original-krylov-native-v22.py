"""Compare native full polynomials to independent Sage operations and all old graph gates."""
import os
if (os.environ.get("GITHUB_ACTIONS") != "true" or
        os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public"):
    raise SystemExit("Run mathematical checks only in the named public Actions.")

import hashlib
import json
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
from pathlib import Path
import runpy
from sage.all import GF, PolynomialRing, matrix, vector
import original_krylov_boundary_native_binding_v22 as native
import original_krylov_boundary_rows as boundary


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def direct_check(k):
    R = PolynomialRing(k, "t")
    t = R.gen()
    c = k.gen() if k.degree() == 2 else k(3)
    original = matrix(R, [[t**3, c*t+1, c+1],
                           [c*t**2, t**2, c*t+1],
                           [0, c, t**2]])
    H, _, plan = boundary.certified_hermite(original, degree_bound=7, block_size=2)
    independent = native.LEGACY_PLAN(R, plan.degrees, plan.eta, plan.rows)
    sources = list(H.rows())
    sources.append(vector(R, [sum((c+R.base_ring()(j+1))*t**j for j in range(e+1))
                               for e in plan.eta]))
    products = native.NativeProducts(original)
    for source in sources:
        answer = plan.coordinates(source)
        if answer != independent.coordinates(source):
            raise ArithmeticError("A native exact monomial quotient changed an original coefficient.")
        if products(answer) != answer*original:
            raise ArithmeticError("A native original-domain full polynomial product changed.")
    high = vector(R, [t**5+c, c*t**2+t, c])
    if products(high) != high*original:
        raise ArithmeticError("The unrestricted full product discarded a high coefficient.")
    other = matrix(R, [[c, t+1, c*t], [t**2, c+1, 1], [c*t+1, 0, t**3]])
    if native.NativeProducts(other)(high) != high*other:
        raise ArithmeticError("A distinct actual immutable right view was confused.")
    return dict(field_degree=int(k.degree()),
                modulus=[int(a) for a in k.modulus().list()] if k.degree()==2 else None,
                exact_boundary_rows=len(sources), independent_boundary_formula_returned=True,
                independent_full_Sage_products_returned=True,
                high_degree_product_returned=True, second_actual_right_view_returned=True)


def main():
    binding = native.install_kernels()
    prime = GF(29)
    P = PolynomialRing(prime, "z")
    z = P.gen()
    fields = [prime, GF(29**2, "native_z"), GF(29**2, "native_w", modulus=z**2-z-22)]
    direct = [direct_check(k) for k in fields]
    stream = StringIO()
    with redirect_stdout(stream), redirect_stderr(stream):
        runpy.run_path(str(Path(__file__).with_name("check-original-krylov-boundary-rows.py")),
                       run_name="__main__")
    raw = stream.getvalue()
    print(raw, end="", flush=True)
    def one(prefix):
        rows = [line[len(prefix):] for line in raw.splitlines() if line.startswith(prefix)]
        if len(rows) != 1:
            raise ArithmeticError("Missing or duplicate actual unchanged legacy receipt.")
        return rows[0]
    old = one("RANK2_KRYLOV_BOUNDARY_SOFTWARE_RESULT ")
    old_sha = one("RANK2_KRYLOV_BOUNDARY_SOFTWARE_SHA256 ")
    if hashlib.sha256(old.encode()).hexdigest() != old_sha:
        raise ArithmeticError("The same-run complete legacy graph receipt was altered.")
    usage = native.audit()
    if not all(usage[key] > 0 for key in usage):
        raise ArithmeticError("One of the actual native fields or kernels was not exercised.")
    result = dict(kind="exact_native_krylov_boundary_software_only",
                  direct=direct, binding=binding, actual_native_usage=usage,
                  legacy_boundary=json.loads(old), legacy_boundary_sha256=old_sha,
                  original_rank306_geometry_executed=False)
    data = encode(result)
    print("RANK2_KRYLOV_NATIVE_V22_SOFTWARE_RESULT "+data, flush=True)
    print("RANK2_KRYLOV_NATIVE_V22_SOFTWARE_SHA256 "+hashlib.sha256(data.encode()).hexdigest(), flush=True)


if __name__ == "__main__":
    main()
