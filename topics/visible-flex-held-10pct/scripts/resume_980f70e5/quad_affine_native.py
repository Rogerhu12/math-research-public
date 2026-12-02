"""Evaluate the original exterior response at a certified binary128 all-node tangent and expose its SHA-bound input view."""
import argparse
from pathlib import Path
import os
import sys
import tempfile

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "resume_a1252693"
sys.path.insert(0, str(OLD / "twofold"))
from e459_feedback import current_field, digest, fresh_gate, read, run, write


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("ring", "target", "native", "out"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument('--earned-selector',type=Path)
    parser.add_argument('--earned-case')
    args = parser.parse_args()
    stage = args.native.resolve()
    view = args.out.resolve()
    if bool(args.earned_selector)!=bool(args.earned_case):
        parser.error('A fractional source requires both its signed selector and its case')
    if args.earned_selector:
        from earned_shoulder import select
        row,field,geometry=select(args.ring,args.target,args.earned_selector,args.earned_case)
    else:
        row, field, geometry = current_field(args.ring, args.target)
    native, coarse, quad = stage / "native", stage / "root", stage / "root-quad"
    wire = stage / "final-wire/004.output"
    tail, ledger = OLD / "tail", stage / "quad-commands.jsonl"
    if not (quad / "return.json").exists():
        run(ledger, "binary128 original all-node transfer", HERE / "native_grassmann.py", "--native", native,
            "--root", coarse, "--wire", wire, "--out", quad, "--precision", 128)
    qr = read(quad / "return.json")
    assert qr["verified"] and qr["mantissa_precision_bits"] == 113 and qr["original_root_unchanged_nodal_states"]
    assert qr["modes"] == 32 and qr["stages"] == 1152 and qr["source_root"] == digest(coarse / "verified-state.npz")
    assert qr["field"] == row["field_sha256"] and qr["metric"] == row["metric"]
    assert qr["native_binding"] == digest(native / "binding.json") and qr["root"] == digest(quad / "verified-state.npz")
    assert qr["all_node_tangents"] == digest(quad / "node-tangents.npz")
    assert qr["final_original_input"] == digest(wire.with_suffix(".input")) and qr["final_original_output"] == digest(wire)
    receipt = read(wire.with_suffix(".output.parallel.json"))
    assert receipt["all_original_stage_payloads_verified"] and receipt["with_jacobian"] and receipt["success"]
    assert receipt["original_input"]["sha256"] == qr["final_original_input"] and receipt["complete_output"]["sha256"] == qr["final_original_output"]
    with np.load(coarse / "verified-state.npz") as z, np.load(quad / "verified-state.npz") as h:
        assert np.array_equal(z["states"], h["states"])
    jets, cut, outer = stage / "jets-quad", stage / "cut-quad", stage / "outer-quad"
    if not (jets / "return.json").is_file():
        run(ledger, "original physical trajectory and jets using the corrected graph", tail / "q151_binary_jets.py",
            "--work", native, "--root", quad, "--out", jets, "--audit-block", 32)
    if not (cut / "return.json").is_file():
        run(ledger, "independent original physical cut", tail / "q151_bound_cut.py",
            "--work", native, "--root", quad, "--jets", jets, "--out", cut)
    cf = cut / "boundary.npz"
    cr = read(cut / "return.json")
    assert cr["verified_nonlinear_deep"] and cr["saved_root"] == qr["root"]
    assert cr["boundary_sha256"] == digest(cf) == digest(jets / "boundary.npz")
    assert cr["bound_native_J"] == digest(jets / "jets.json") and cr["source_input"] == digest(jets / "state.json")
    assert cr["verified_source"] == digest(native / "native/scripts/q151-verified-cut.mjs")
    gate = fresh_gate(field, geometry, row, cut, native / "binding.json")
    status = dict(field=qr["field"], geometry=digest(geometry), metric=qr["metric"], root=qr["root"],
                  tangents=qr["all_node_tangents"], original_state_bundle=qr["source_root"],
                  original_blocks=qr["original_blocks"], input=qr["final_original_input"], output=qr["final_original_output"],
                  FJ_receipt=digest(wire.with_suffix(".output.parallel.json")), binding=qr["native_binding"],
                  source_native=digest(native / "native/native-manifest.json"), binary=receipt["native_cli"]["sha256"],
                  quad_return=digest(quad / "return.json"), quad_source=qr["source"], quad_driver=digest(HERE / "native_grassmann.py"),
                  cut=cr["boundary_sha256"], reentry=gate)
    write(stage / "quad-reentry.json", status)
    if not gate["accepted"]:
        print("Fresh physical reentry failed", gate, flush=True)
        return
    if not (outer / "outer-dn.json").is_file():
        run(ledger, "all original exterior columns at binary128 cut", tail / "q151_outer_implicit_dn.py",
            "--field", field, "--geometry", geometry, "--history", args.ring / "history.json", "--boundary", cf,
            "--angles", row["angles"], "--node-nullspace", "--dn-batch", 8,
            "--affine-native-binding", native / "binding.json", "--out", outer)
    od = read(outer / "outer-dn.json")
    assert od["verified_nonlinear_deep"] and od["source_field"] == status["field"] and od["metric"] == status["metric"]
    assert od["endpoint_source"] == status["cut"] and od["J_shape"] == [98,32]
    assert od["packet"] == digest(outer / "outer-dn.npz") and od["root_original_determinant_max"] < 3e-9 and od["relative_backward_error"] < 1e-11
    status.update(outer=od["packet"], outer_report=digest(outer / "outer-dn.json"),
                  original_outer_rows=od["root_original_determinant_max"], exterior_backward=od["relative_backward_error"])
    links = {"native":native, "root":quad, "jets":jets, "independent-cut":cut, "outer":outer, "final-wire":wire.parent}
    if not view.exists():
        view.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=view.parent, prefix="quad-view-") as staging:
            ready = Path(staging) / "view"
            ready.mkdir()
            for name, dest in links.items():
                (ready / name).symlink_to(os.path.relpath(dest, view), target_is_directory=True)
            write(ready / "result.json", status)
            ready.rename(view)
    assert read(view / "result.json") == status
    for name, dest in links.items():
        assert (view / name).resolve(strict=True) == dest.resolve(strict=True)
    for name, key in {"root/verified-state.npz":"root","root/node-tangents.npz":"tangents","root/return.json":"quad_return",
                      "independent-cut/boundary.npz":"cut","outer/outer-dn.npz":"outer",
                      "final-wire/004.input":"input","final-wire/004.output":"output"}.items():
        assert digest(view / name) == status[key]
    print("QUAD_NATIVE_VIEW", digest(view / "result.json"), status, flush=True)


if __name__ == "__main__":
    main()
