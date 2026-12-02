"""Solve the original 1152-stage native problem and all 32 exterior columns at one accepted affine field."""
import argparse
import fcntl
import os
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "resume_a1252693"
TAIL = OLD / "tail"
sys.path[:0] = [str(OLD / "twofold"), str(TAIL)]
from e459_feedback import copy_file, current_field, digest, displaced, fresh_gate, read, run, write
from q151_affine_deep_warm import first_binding, wire_signature
from q151_bound_native import bound_batch
from q151_deep_qr import solve_graph


def source_files(directory):
    return {str(p.relative_to(directory)): digest(p) for p in sorted(directory.rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}


def original_predictor(native, prior, output, ledger, workers, span, quad=None):
    """Different native build: warm state only, compute every Newton matrix using the current executable."""
    root = output / "root"
    trial = output / "trials"
    root.mkdir(exist_ok=True)
    trial.mkdir(exist_ok=True)
    batch = bound_batch(native, root, trial)
    assert batch.n == 1152 and batch.m == 32
    first = first_binding(native, batch)
    saved = prior / "root"
    prior_native = prior / ("native" if quad is not None else "portable-native")
    before = read(prior_native / "binding.json")
    now = read(native / "binding.json")
    for key in ("h", "physical_ri", "physical_w", "actual_graph", "angular_modes", "template", "graph"):
        assert before[key] == now[key], key
    assert read(native / "ready.json")["cut"] == read(prior_native / "ready.json")["cut"]
    if quad is None:
        record = read(saved / "warm-return.json")
        prior_input, prior_state, prior_tangent = record["final_input"], record["saved_root"], record["all_node_tangents"]
    else:
        prior_input, prior_state, prior_tangent = quad["input"], quad["root"], quad["tangents"]
    with np.load(saved / "verified-state.npz") as z, np.load(saved / "node-tangents.npz") as tz:
        old = z["states"]
        tangent = tz["state_tangent"]
        assert old.shape == (1153, 64) and tangent.shape == (1153, 64, 32)
        assert tz["columns"].item() == "cut_height_divided_by_working_radius_fourth_power"
        assert tz["computational_radius"].item() == batch.zero and np.isfinite(tangent).all()
        assert np.array_equal(tangent[0,32:], z["graph"]) and float(z["linear_backward_error"]) < 1e-11
        old_wire, token = wire_signature(batch, old)
        assert old_wire == prior_input and token == tz["input_fingerprint"].item()
        old_q = np.asarray(before["computational_H"]) / batch.zero**4
        states = old + np.einsum("nki,i->nk", tangent, batch.q - old_q)
        states[0,:32] = batch.q
    write(root / "predictor.json", dict(verified_prior_state=prior_state,
          prior_tangent=prior_tangent, archived_input_reconstructed=old_wire,
          current_initial_factory_input=first, new_binding=digest(native / "binding.json"),
          original_J_source="recomputed at current field with this executable when a correction is required"))
    history = []
    for index in range(12):
        result = batch.run(states, False)
        assert min(result["A"], result["D"]) > 0 and np.isfinite(result["norm"])
        history.append({k: v for k, v in result.items() if k not in ("r", "cut", "end", "J")})
        write(root / "history.json", history)
        print("Original state residual", index, result["blocks"], flush=True)
        if result["norm"] < 1e-9:
            expected, _ = wire_signature(batch, states)
            accepted = root / "accepted.npz"
            np.savez_compressed(accepted, states=states)
            run(ledger, "all original stages and 32 final derivatives", TAIL / "q151_bound_native.py",
                "--work", native, "--root", root, "--state", accepted, "--wire", output / "final-wire",
                "--blocks", output / "final-blocks", "--expected-input-sha", expected,
                "--workers", workers, "--span", span)
            break
        full = batch.run(states, True)
        assert full["blocks"] == result["blocks"] and min(full["A"], full["D"]) > 0
        correction, _ = solve_graph(batch, full.pop("J"), full)
        for back in range(12):
            candidate = states + 2.**(-back) * correction
            step = batch.run(candidate, False)
            if min(step["A"], step["D"]) > 0 and step["norm"] < result["norm"]:
                states = candidate
                break
        else:
            raise ArithmeticError("Fresh original Jacobian had no decreasing positive-domain step")
    else:
        raise ArithmeticError("Original Newton iteration limit")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("ring", "target", "base-field", "anchor-field", "port", "prior", "template", "factory", "chord", "out"):
        p.add_argument("--" + key, type=Path, required=True)
    p.add_argument("--quad-prior-sha256", help="Digest of the actual archived binary128 prior result.json; all original F/J evaluations at the new field are fresh")
    p.add_argument("--workers", type=int, default=3)
    p.add_argument("--span", type=int, default=12)
    p.add_argument("--root-only", action="store_true", help="Stop after the complete original root and final F/J; a separate high precision driver evaluates the physical endpoint.")
    p.add_argument('--earned-selector',type=Path)
    p.add_argument('--earned-case')
    a = p.parse_args()
    assert 1 <= a.workers <= 32 and 1 <= a.span <= 1152
    if bool(a.earned_selector)!=bool(a.earned_case):
        p.error('A fractional source requires both its signed selector and its case')
    if a.earned_selector:
        from earned_shoulder import select
        row,field,geometry=select(a.ring,a.target,a.earned_selector,a.earned_case)
    else:
        row, field, geometry = current_field(a.ring, a.target)
    prior = a.prior.resolve()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    lock = (out / ".lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    ledger = out / "commands.jsonl"
    anchor = prior / "independent-cut/boundary.npz"
    quad = None
    if a.quad_prior_sha256:
        from quad_native_prior import verify_quad_prior
        quad, previous = verify_quad_prior(prior, a.quad_prior_sha256)
        bdir = prior / "native"
        assert quad["field"] == row["anchor_field_sha256"] == digest(a.anchor_field)
    else:
        previous = read(prior / "science-manifest.json")
        required = ("root/verified-state.npz", "root/node-tangents.npz", "root/history.json", "root/warm-return.json",
                    "final-wire/004.input", "final-wire/004.output", "final-wire/004.output.parallel.json",
                    "independent-cut/boundary.npz", "independent-cut/return.json", "portable-native/binding.json",
                    "portable-native/runtime.json", "portable-native/ready.json", "portable-native/native/native-manifest.json")
        for name in required:
            assert digest(prior / name) == previous[name], name
        bdir = prior / "portable-native"
        prev_state = read(prior / "root/warm-return.json")
        receipt = read(prior / "final-wire/004.output.parallel.json")
        assert prev_state["verified"] and prev_state["saved_root"] == previous["root/verified-state.npz"]
        assert prev_state["all_node_tangents"] == previous["root/node-tangents.npz"]
        assert prev_state["original_complete_FJ"] == previous["final-wire/004.output"] == receipt["complete_output"]["sha256"]
        assert prev_state["final_input"] == previous["final-wire/004.input"] == receipt["original_input"]["sha256"]
        assert receipt["with_jacobian"] and receipt["all_original_stage_payloads_verified"] and receipt["success"]
        assert prev_state["field"] == row["anchor_field_sha256"] == digest(a.anchor_field)
    assert digest(anchor) == row["native_boundary_sha256"]
    assert digest(a.base_field) == row["base_field_sha256"] and digest(a.port) == row["port_sha256"]
    sources = dict(driver=digest(Path(__file__)), files={p.name:digest(p) for p in [
        OLD / "twofold/e459_feedback.py", TAIL / "q151_native_dn.py", TAIL / "q151_affine_deep_warm.py",
        TAIL / "q151_bound_native.py", TAIL / "q151_binary_shooting.py", TAIL / "q151_deep_qr.py",
        TAIL / "q151_resume_batch.py", TAIL / "q151_binary_jets.py", TAIL / "q151_bound_cut.py",
        TAIL / "q151_outer_implicit_dn.py"]}, factory=source_files(a.factory), chord=source_files(a.chord),
        template=source_files(a.template))
    if quad is not None:
        sources["files"]["quad_native_prior.py"] = digest(HERE / "quad_native_prior.py")
    request = dict(field=digest(field), geometry=digest(geometry), history=digest(a.ring / "history.json"),
                   metric=row["metric"], target=digest(a.target), base=digest(a.base_field), port=digest(a.port),
                   anchor_field=digest(a.anchor_field), prior=previous if quad is not None else {k:previous[k] for k in required}, sources=sources)
    desc = out / "inputs.json"
    if desc.exists():
        assert read(desc) == request, "The destination belongs to different scientific inputs"
    else:
        write(desc, request)
    native = out / "native"
    if not (native / "initial-export.json").is_file():
        displaced(native)
        run(ledger, "original native input at this metric and U", TAIL / "q151_native_dn.py",
            "--work", native, "--chord", a.chord.resolve(), "--factory", a.factory.resolve(),
            "--template", a.template.resolve(), "--annulus", field.resolve(), "--geometry", geometry.resolve(),
            "--history", (a.ring / "history.json").resolve(), "--angular-port", a.port.resolve(),
            "--affine-base-field", a.base_field.resolve(), "--affine-target", a.target.resolve(),
            "--affine-anchor-field", a.anchor_field.resolve(), "--affine-anchor-boundary", anchor,
            "--affine-anchor-binding", bdir / "binding.json", "--workers", a.workers, "--export-input-only")
    binding = read(native / "binding.json")
    assert binding["annulus_sha256"] == request["field"] and binding["annulus_geometry"] == row["metric"]
    assert binding["affine_validation"]["anchor_native_boundary"] == digest(anchor)
    assert read(native / "initial-export.json")["binding"] == digest(native / "binding.json")
    root = out / "root"
    final = out / "final-wire"
    same_binary = quad is None and digest(native / "batch") == receipt["native_cli"]["sha256"]
    if not (root / "verified-state.npz").exists():
        if same_binary:
            displaced(root)
            work = out / "warm-wire"
            displaced(work)
            run(ledger, "original 1152 stages at changed U", TAIL / "q151_affine_deep_warm.py",
                "--work", native, "--prior-work", bdir, "--prior-root", prior / "root",
                "--prior-output", prior / "final-wire/004.output", "--prior-boundary", anchor,
                "--out", root, "--wire", work, "--workers", a.workers, "--span", a.span)
        else:
            displaced(root)
            displaced(out / "trials")
            original_predictor(native, prior, out, ledger, a.workers, a.span, quad=quad)
    if same_binary:
        for name in ("004.input", "004.output", "004.output.parallel.json"):
            copy_file(out / "warm-wire/final" / name, final / name)
    full = read(final / "004.output.parallel.json")
    last = read(root / "history.json")[-1]
    assert full["with_jacobian"] and full["all_original_stage_payloads_verified"] and full["stages"] == 1152
    assert full["native_cli"]["sha256"] == digest(native / "batch") and full["success"]
    assert full["complete_output"]["sha256"] == digest(final / "004.output") == last["output_sha256"]
    assert full["original_input"]["sha256"] == digest(final / "004.input")
    assert last["fresh_jacobian"] and max(last["blocks"].values()) < 1e-9 and min(last["A"],last["D"]) > 0
    if a.root_only:
        write(out / "original-root.json", dict(field=request["field"], metric=row["metric"],
              geometry=request["geometry"], input=digest(final / "004.input"), output=digest(final / "004.output"),
              root=digest(root / "verified-state.npz"), tangents=digest(root / "node-tangents.npz"),
              FJ_receipt=digest(final / "004.output.parallel.json"), original_blocks=last["blocks"],
              physical_endpoint_status="Pending separate high precision full tangent and physical evaluation"))
        return
    jets = out / "jets"
    cut = out / "independent-cut"
    if not (jets / "return.json").is_file():
        run(ledger, "all measured original jets", TAIL / "q151_binary_jets.py", "--work", native, "--root", root,
            "--out", jets, "--audit-block", 32)
    if not (cut / "return.json").is_file():
        run(ledger, "independent physical cut", TAIL / "q151_bound_cut.py", "--work", native, "--root", root,
            "--jets", jets, "--out", cut)
    cr = read(cut / "return.json")
    assert cr["verified_nonlinear_deep"] and cr["saved_root"] == digest(root / "verified-state.npz")
    assert cr["boundary_sha256"] == digest(jets / "boundary.npz") == digest(cut / "boundary.npz")
    gate = fresh_gate(field, geometry, row, cut, native / "binding.json")
    status = dict(field=request["field"], metric=row["metric"], geometry=request["geometry"],
                  input=digest(final / "004.input"), output=digest(final / "004.output"),
                  source_native=digest(native / "native/native-manifest.json"), binary=digest(native / "batch"),
                  root=cr["saved_root"], cut=cr["boundary_sha256"], tangents=digest(root / "node-tangents.npz"),
                  FJ_receipt=digest(final / "004.output.parallel.json"), original_blocks=last["blocks"],
                  reentry=gate)
    write(out / "result.json", status)
    if gate["accepted"]:
        outer = out / "outer"
        if not (outer / "outer-dn.json").is_file():
            run(ledger, "all exterior original derivatives at the measured cut", TAIL / "q151_outer_implicit_dn.py",
                "--field", field, "--geometry", geometry, "--history", a.ring / "history.json",
                "--boundary", cut / "boundary.npz", "--angles", row["angles"], "--node-nullspace",
                "--dn-batch", 8, "--affine-native-binding", native / "binding.json", "--out", outer)
        od = read(outer / "outer-dn.json")
        assert od["verified_nonlinear_deep"] and od["source_field"] == status["field"]
        assert od["metric"] == status["metric"] and od["endpoint_source"] == status["cut"]
        assert od["packet"] == digest(outer / "outer-dn.npz") and od["J_shape"] == [98,32]
        assert od["root_original_determinant_max"] < 3e-9 and od["relative_backward_error"] < 1e-11
        status.update(outer=od["packet"], outer_report=digest(outer / "outer-dn.json"),
                      original_outer_rows=od["root_original_determinant_max"], exterior_backward=od["relative_backward_error"])
        write(out / "result.json", status)
    print("MEASURED_NEW_AFFINE_NATIVE", status, flush=True)


if __name__ == "__main__":
    for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(variable, "1")
    main()
