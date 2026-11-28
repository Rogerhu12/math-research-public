#!/usr/bin/env sage-python
"""Verify the block compressor in the current process and bind its single physical call."""
import hashlib
import inspect
import os
from pathlib import Path

if (os.environ.get("GITHUB_ACTIONS") != "true" or
        os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public"):
    raise SystemExit("Run only in the named public research Actions.")

from sage.all import GF, PolynomialRing, matrix
import original_degree_block_rectangular as block
import original_descended_pencil_binding as pencil
import original_descended_pencil_returns as original
from original_descended_pencil_sections import require
from original_ys_divisor_ideal_tools import canonical, digest, polynomial_matrix_digest


HERE = Path(__file__).resolve().parent
BLOCK_SHA = "6ba97f3649d9080ddae879fd59f272fa595bff41b5fbe13165dd4ef9837753fc"
OLD_SHA = "f8161751974b7077e7b9b739062a7b8478472faf6955965fafbea56621f412f3"
ORIGINAL = original.pencil_ideals
GENERATED = None


def file_sha(name):
    return hashlib.sha256((HERE/name).read_bytes()).hexdigest()


def refused(fn):
    try:
        fn()
    except ArithmeticError:
        return True
    raise ArithmeticError("A damaged physical block was accepted")


def fixture(k):
    R = PolynomialRing(k, "u_degree_block")
    t = R.gen()
    a = k(2) if int(k.degree()) == 1 else k.gen()
    shear = matrix(R, [[1,1],[1,a]])
    Y = matrix(R, [[t,0],[t,1],[t*t+t,a*t],[t*t,t],[0,0]])*shear
    X = t*Y
    stages = []
    def progress(stage, **data):
        stages.append(dict(stage=stage, **data))
    B,C,rec = block.compress_rectangular(Y,X,[0,1],1,progress=progress)
    # Independent module is (t R, R)*shear. Use the adjugate to avoid changing rings.
    adj = matrix(R, [[a,-1],[-1,1]])
    back = B*adj
    require(all((back[i,0] % t).is_zero() for i in range(2)) and B.det().degree() == 1 and C == t*B,
            "The independent degree-one module or attached image changed")
    require(rec["all_original_rows_roundtripped"], "Whole rectangular source was not returned")
    require(rec["complete_degree_rounds"] >= 2 and len(rec["actual_zero_rows"]) == 3 and
            4 in rec["actual_zero_rows"] and rec["every_discarded_attached_row_zero"],
            "The fixture missed a degree drop or an original zero row")
    require(sum(q["stage"] == "complete physical rectangular degree round" for q in stages) ==
            rec["complete_degree_rounds"] and
            [q["original_power"] for q in stages if "original_power" in q] == [2,1,0],
            "The full forward and reverse progress checkpoints changed")
    def changed(row, col, perturbation):
        bad = matrix(R, X)
        bad[row,col] += perturbation
        return refused(lambda: block.compress_rectangular(Y,bad,[0,1],1))
    rejected = [changed(4,0,1), changed(3,1,1), changed(1,1,t**3)]
    dependent = matrix(R, [list(Y.row(0)),list(t*Y.row(0)),[0,0]])
    rejected.append(refused(lambda: block.compress_rectangular(dependent,t*dependent,[0,1],1)))
    one = matrix(R, [[t],[t*t],[0]])
    first, image, one_rec = block.compress_rectangular(one,t**3*one,[0],3)
    require(first[0,0].monic() == t and image == t**3*first and one_rec["all_original_rows_roundtripped"],
            "The reciprocal cap-three whole pair did not return")
    return dict(field_degree=int(k.degree()),input_rows=[5,3],source_ranks=[2,1],
                independent_determinant_degrees=[1,1],exact_attached_multipliers=[1,3],
                refusals=rejected,actual_degree_rounds=rec["complete_degree_rounds"],
                all_paired_rows_returned=True,actual_source_sha256=[polynomial_matrix_digest(Y),
                polynomial_matrix_digest(X)],actual_square_pair_sha256=rec["square_pair_sha256"],
                actual_reciprocal_pair_sha256=one_rec["square_pair_sha256"])


def g14(runtime_sha):
    require(file_sha("original_degree_block_rectangular.py") == BLOCK_SHA and
            file_sha("original_descended_pencil_returns.py") == OLD_SHA,
            "Wrong physical source or degree-block implementation")
    fp = GF(29)
    A = PolynomialRing(fp,"u_modulus")
    polynomial = A.gen()**2-A.gen()-fp.one()/4
    require(polynomial.is_irreducible(), "Changed genuine quadratic test field")
    cases = [fixture(fp), fixture(GF(29**2,"a_degree_block",modulus=polynomial))]
    result = dict(stage="whole paired physical software returned",source=os.environ["RANK2_SOURCE_SHA"],
                  run_id=os.environ["RANK2_RUN_ID"],run_attempt=os.environ["RANK2_RUN_ATTEMPT"],
                  actual_runtime_sha256=runtime_sha,block_sha256=BLOCK_SHA,original_returns_sha256=OLD_SHA,
                  actual_binder_sha256=file_sha(Path(__file__).name),cases=cases,
                  original_rank306_computed_by_fixture=False)
    print("RANK2_DEGREE_BLOCK_G14_RESULT "+canonical(result),flush=True)
    print("RANK2_DEGREE_BLOCK_G14_SHA256 "+digest(result),flush=True)
    return digest(result)


def bind():
    global GENERATED
    require(GENERATED is None and pencil.pencil_ideals is ORIGINAL and not pencil.SESSIONS and
            ORIGINAL.__globals__["compress_rectangular"] is original.compress_rectangular,
            "The original physical pencil call or session changed")
    old = "compress_rectangular(Y, X, weights, 3 if engine.infinity_chart else 1)"
    new = "degree_block(Y, X, weights, 3 if engine.infinity_chart else 1, progress=engine.progress)"
    source = inspect.getsource(ORIGINAL)
    require(source.count(old) == 1 and new not in source, "Missing unique physical compression call")
    body = source.replace(old,new)
    require(body.replace(new,old) == source, "Irreversible physical call substitution")
    env = dict(ORIGINAL.__globals__)
    env["degree_block"] = block.compress_rectangular
    exec(compile(body, str(HERE/"original_descended_pencil_returns.py")+":degree-block", "exec"),env)
    GENERATED = env["pencil_ideals"]
    require(GENERATED.__globals__["projected_pair_after_proof"] is original.projected_pair_after_proof,
            "The original two ideals or post-ideal outer changed")
    pencil.pencil_ideals = GENERATED
    return dict(exact_original_returns_sha256=OLD_SHA,degree_block_sha256=BLOCK_SHA,
                exact_generated_body_sha256=hashlib.sha256(body.encode()).hexdigest(),changed_calls=1)


def usage(context):
    require(context["certificate"]["status"] == "all_requested_original_acceptance_gates_completed" and
            pencil.pencil_ideals is GENERATED and len(pencil.SESSIONS) == 1,
            "Missing complete production degree-block owner")
    session, = pencil.SESSIONS
    require(set(session.entries) == {(i,f) for i in (0,1) for f in (False,True)},
            "Missing a real endpoint chart")
    rows = []
    for (i,flag),(_,_,_,_,_,ret) in sorted(session.entries.items()):
        proof = ret["kernel"]["complete_low_graph"]["actual_rectangular_graph"]
        require(proof["actual_input_rows"] == 612 and proof["source_rank"] == 306 and
                proof["complete_degree_rounds"] >= 1 and len(proof["actual_zero_rows"]) == 306 and
                proof["all_original_rows_roundtripped"] and proof["every_discarded_attached_row_zero"] and
                ret["post_ideal_outer"]["source_row_count_verified_after_both_ideals"] == 306,
                "A production rectangular instance did not pay every paired and post-ideal row")
        rows.append([i,flag,digest(proof),proof["complete_degree_rounds"]])
    return rows
