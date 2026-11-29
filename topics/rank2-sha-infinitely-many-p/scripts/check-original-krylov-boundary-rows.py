"""Public Actions software check for zero-pivot, zero-chain, and noncyclic inputs."""
import os
from pathlib import Path
import runpy
import hashlib, json
from io import StringIO
from contextlib import redirect_stdout, redirect_stderr
if (os.environ.get("GITHUB_ACTIONS") != "true" or
        os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public"):
    raise SystemExit("Only the named public research Actions may execute this check.")

from sage.all import GF, PolynomialRing, identity_matrix, matrix, vector
from original_short_graph_multichain import multichain_hermite
from original_short_graph_popov import PackedRow, change_coefficients, divide_into_rows
from original_short_graph_field import PackedField
from original_krylov_boundary_rows import certified_hermite, CompleteRowProducts, bind


def check(k, extended=None):
    R = PolynomialRing(k, "t")
    t = R.gen()
    c = k.gen() if k.degree() > 1 else k(3)
    # Row 2 has pivot degree zero, but its standard unit representative is -c*e0.
    # The reversed ordered chains are e2(length 2), e1(length 1), e0(length 0).
    B = matrix(R, [[t**2, 0, 0], [0, t, 0], [c, 0, 1]])
    side = matrix(R, [[1+t, c, 0], [c*t, 1, c+1], [0, t+1, c*t+1]])
    H, receipt, plan = certified_hermite(B, degree_bound=3, block_size=2)
    old, old_receipt = multichain_hermite(B, degree_bound=3, block_size=2)
    if (H != old or receipt != old_receipt or plan.eta != (0, 1, 2) or
            plan.degrees != (2, 1, 0)):
        raise ArithmeticError("Ordered noncyclic or zero-degree source changed")
    fields = [(R, H, B, side, plan)]
    if extended is not None:
        ext = PolynomialRing(extended, "t")
        fields.append((ext, change_coefficients(H, ext), change_coefficients(B, ext),
                       change_coefficients(side, ext), plan.in_ring(ext)))
    for ring, hermite, original, paired, view in fields:
        packed = [PackedRow(ring, PackedField(ring.base_ring()), r) for r in original.rows()]
        times_B, times_C = CompleteRowProducts(original), CompleteRowProducts(paired)
        for source in hermite.rows():
            r = view.coordinates(source)
            independent = divide_into_rows(source, packed, view.degrees)
            if r != independent or times_B(r) != source or times_C(r) != independent*paired:
                raise ArithmeticError("A complete actual boundary or paired polynomial product changed")
        # Exercise an actual non-member within the degree window. Raw coordinates
        # alone do not certify membership; the complete rB gate must reject it.
        nonmember = vector(ring, [1, 0, 0])
        if times_B(view.coordinates(nonmember)) == nonmember:
            raise ArithmeticError("A wrong thick-quotient residue passed the full product")
        try:
            view.coordinates(vector(ring, [ring.gen(), 0, 0]))
        except ArithmeticError:
            pass
        else:
            raise ArithmeticError("An out-of-range original source degree was accepted")
    unit = identity_matrix(R, 3)
    zero_H, _, zero_plan = certified_hermite(unit, degree_bound=0)
    if zero_H != unit or any(zero_plan.coordinates(r) != r for r in unit.rows()):
        raise ArithmeticError("A zero-length unit projection was lost")
    return dict(field_degree=int(k.degree()), original_pivot_degrees=list(plan.degrees),
                actual_chain_lengths=list(plan.eta), complete_H_sha256=receipt["full_hermite_sha256"],
                actual_constant_field_views=len(fields), complete_original_B_and_C_returned=True,
                zero_length_unit_returned=True, in_range_nonmember_rejected=True,
                out_of_range_degree_rejected=True)


if __name__ == "__main__":
    prime = GF(29)
    quadratic = GF(29**2, "boundary_z")
    manual = [check(prime, quadratic), check(quadratic)]
    import original_complete_quadratic_returns as original_quadratic
    original_quadratic.bind_original_returns()
    binding = bind()
    original_suite = Path(__file__).with_name("check-original-short-graph-multichain.py")
    captured = StringIO()
    with redirect_stdout(captured), redirect_stderr(captured):
        runpy.run_path(str(original_suite))["main"]()
    raw = captured.getvalue()
    print(raw, end="", flush=True)
    def one(prefix):
        lines = [line[len(prefix):] for line in raw.splitlines() if line.startswith(prefix)]
        if len(lines) != 1:
            raise ArithmeticError("Missing actual old complete software receipt")
        return lines[0]
    original_result = one("RANK2_SHORT_GRAPH_MULTICHAIN_SOFTWARE_RESULT ")
    original_digest = one("RANK2_SHORT_GRAPH_MULTICHAIN_SOFTWARE_SHA256 ")
    if hashlib.sha256(original_result.encode()).hexdigest() != original_digest:
        raise ArithmeticError("Changed original software receipt")
    result = dict(kind="complete_krylov_boundary_software_only", manual=manual, binding=binding,
                  complete_old_graph=json.loads(original_result),
                  original_complete_graph_result_sha256=original_digest,
                  original_rank306_geometry_executed=False)
    data = json.dumps(result,sort_keys=True,separators=(",",":"),ensure_ascii=True)
    print("RANK2_KRYLOV_BOUNDARY_SOFTWARE_RESULT "+data,flush=True)
    print("RANK2_KRYLOV_BOUNDARY_SOFTWARE_SHA256 "+hashlib.sha256(data.encode()).hexdigest(),flush=True)
