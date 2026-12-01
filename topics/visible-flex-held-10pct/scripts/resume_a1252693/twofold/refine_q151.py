"""Continue the fixed q151 physical profile and reconstruct each entire C2 stage.

The nonlinear boundary solver uses the ordinary regular cap. The flat-pole
profile is evaluated afterward on every stage with identical material cutoffs.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[2]
CAP = SCRIPTS / "resume_605683e0/q20"
PREFIX = SCRIPTS / "resume_605683e0/regular_prefix"
sys.path.insert(0, str(CAP))
from regular_cap_darboux import METRIC, digest, write
from regular_cap_factory import RegularDiskMetric
from regular_flat_poles import estimates
from regular_large_phase import profile
from regular_lock_large_amplitude import install_parent_disk, regular_joint
from regular_tensor_cap import polynomials
from physical_port import install

PEAK = .5571009564979819
ORIGINAL_M20 = "212635810ca0e5bf33497abdbf85fbca2cb4d95ac25c0121473acba2f47ac6e5"


def verified(packet):
    meta = json.loads((packet / "summary.json").read_text())
    response = json.loads((packet / "response.json").read_text())
    assert meta["solver_success"] and meta["fixed"] and meta["requested_q"] == .151
    assert meta["peak"] == PEAK and meta["turn_caps"] == [1.95, 1.8]
    assert meta["raw_sha256"] == digest(packet / "state.npz")
    assert meta["quintic_sha256"] == digest(packet / "physical.npz")
    assert meta["cap_response_sha256"] == digest(packet / "response.json")
    assert meta["cap_metric_sha256"] == response["metric_sha256"] == METRIC
    assert response["cap_field_sha256"] == digest(packet / "cap-field.npz")
    if meta["modes"] == 20:
        assert meta["raw_sha256"] == ORIGINAL_M20
    return meta


def refine(args):
    seed = verified(args.packet)
    modes = args.modes
    assert seed["modes"] < modes <= 48
    if modes > 24:
        install(args.out.parent / "regular-port-48.json")
    if args.mesh_target is not None:
        from refine_mesh import install as install_mesh
        install_mesh(args.source, args.packet, args.mesh_target, args.out.with_suffix(".mesh.json"), args.physical_breaks)
    if args.pending:
        import solve
        def previous_mesh(cls, port, obj, parent):
            with np.load(args.pending) as z:
                assert z["source"].item() == seed["raw_sha256"] and z["tolerance"].item() == args.tol
                x, y, p = z["x"], z["y"], z["p"]
            assert y.shape == (obj.n, len(x)) and p.shape == (obj.M,)
            assert x[0] == 0 and x[-1] == 1 and np.all(np.diff(x) > 0)
            return x, y, p
        solve.warm = previous_mesh
    if args.paged_storage:
        import paged_collocation
        import solve
        solve0 = solve.solve_bvp

        def paged_solve(fun, bc, x, y, p, **options):
            undo = paged_collocation.install(args.paged_storage, args.out.with_suffix(".pending.npz"),
                                              seed["raw_sha256"], args.tol)
            def bounded_fun(s, state, params):
                return np.column_stack([fun(s[j:j+16], state[:, j:j+16], params)
                                        for j in range(0, len(s), 16)])
            try:
                return solve0(bounded_fun, bc, x, y, p, **options)
            finally:
                undo()

        solve.solve_bvp = paged_solve
    elif args.qr_storage:
        sys.path.insert(0, str(SCRIPTS / "resume_605683e0/g_branch"))
        import reach10_m3_fixed_storage as storage
        import solve
        solve0 = solve.solve_bvp
        args.qr_storage.mkdir(exist_ok=True, parents=True)

        def mapped_solve(fun, bc, x, y, p, **options):
            undo = storage.install(fun, bc, x, y, p, options, args.qr_storage, balanced=True)
            try:
                options["fun_jac"] = storage.mapped(options["fun_jac"], 12, args.qr_storage)
                return solve0(fun, bc, x, y, p, **options)
            finally:
                undo()

        solve.solve_bvp = mapped_solve
    regular_joint.RegularCapDN = install_parent_disk(args.packet)
    options = SimpleNamespace(source=args.source, out=args.out, freeze=args.packet,
                              restart=args.packet, modes=modes, cap_modes=args.cap_modes,
                              radial=args.radial, tol=args.tol, max_nodes=args.max_nodes)
    regular_joint.solve_step(options)
    result = verified(args.out)
    assert result["parent"] == seed["raw_sha256"]
    profile(args.source, args.out, args.out / "sampled-shoulder.json")


def run_script(script, *params):
    subprocess.run([sys.executable, "-u", str(script), *map(str, params)], check=True)


def reconstruct(args):
    meta = verified(args.packet)
    field = args.packet / "cap-field.npz"
    spec = RegularDiskMetric.read(CAP / "regular_cap_config.json", METRIC)
    args.out.mkdir(parents=True, exist_ok=False)
    shoulder = args.out / "shoulder"
    extra = ["--splits", args.splits]
    if args.bounded_development:
        extra.append("--bounded-development")
    if meta["modes"] > 24:
        extra.extend(["--extended-port", args.packet.parent / "regular-port-48.json"])
    tensor = shoulder / "tensor.npz"
    if args.field_only:
        run_script(Path(__file__).with_name("verify_tensor.py"), "--source", args.source,
                   "--packet", args.packet, "--tensor", tensor, "--spectrum", args.spectrum,
                   "--splits", args.splits, "--angular", args.angles)
        provenance_file = shoulder / "bound-provenance.json"
    else:
        run_script(Path(__file__).with_name("prepare_stage.py"), *extra, "--source", args.source, "--packet", args.packet,
                   "--out", shoulder, "--max-frequency", args.spectrum, "--angular", args.angles,
                   "--radial", args.samples)
        provenance_file = shoulder / "provenance.json"
    provenance = json.loads(provenance_file.read_text())
    assert provenance["raw_sha256"] == meta["raw_sha256"]
    assert provenance["physical_sha256"] == meta["quintic_sha256"]
    modes = np.arange(1, args.spectrum + 1, 2)
    with np.load(field) as data:
        assert data["cut"].item() == meta["quintic_sha256"] and data["metric"].item() == METRIC
        if args.bounded_development:
            sys.path.insert(0, str(SCRIPTS))
            from bounded_development import projected
            fit = projected(spec, data["b"], data["H"], args.cap_samples, args.cap_angles, modes)
        else:
            _, _, xyz = spec.cartesian(data["b"], data["H"], args.cap_samples, args.cap_angles)
            transforms = 2 * np.fft.rfft(xyz[:, :, :2], axis=1)[:, modes] / args.cap_angles
            fit = np.stack((transforms[:, :, 0].real, -transforms[:, :, 1].imag))
            del transforms, xyz
    fit_source = args.out / "unjoined-fit.npz"
    np.savez_compressed(fit_source, r=np.linspace(0, spec.radius, args.cap_samples),
                        xy_modes=modes, xy_projected=fit,
                        cap=digest(field), metric=METRIC)
    del fit
    run_script(CAP / "regular_tensor_cap.py", "--tensor", tensor, "--capstate", field,
               "--disk", fit_source, "--angular", args.spectrum, "--radial", args.fit_degree,
               "--order", 8, "--out", args.out)
    basis = args.out / "cartesian-cap-basis.npz"
    cap_check = Path(__file__).with_name("tiled_cap.py") if args.field_only else CAP / "regular_tensor_certificate.py"
    run_script(cap_check, "--tensor", tensor,
               "--capstate", field, "--base", basis, "--out", args.out)
    polys, match = polynomials(tensor, field, basis)
    pole = estimates(polys, spec.radius, spec.slope, Fraction(1, 10**9), Fraction(1, 10**5))
    cap = json.loads((args.out / "continuous-cartesian-cap.json").read_text())
    result = dict(modes=meta["modes"], raw=meta["raw_sha256"], tensor=digest(tensor),
                  cap_basis=digest(basis), exact_twojet=match["exact_common_cartesian_twojet"],
                  cap_continuous=cap["continuous_relative_metric_operator_error"],
                  flattened_pole_continuous=pole["full_local_metric"],
                  pole_detail=pole)
    if args.field_only:
        result["shoulder_field_binding"] = digest(shoulder / "tensor-binding.json")
    else:
        shoulder_rep = json.loads((shoulder / "representation.json").read_text())
        result.update(shoulder_sampled=shoulder_rep["maxima"]["metric_l1"],
                      shoulder_sample_radial=shoulder_rep["radial_samples"],
                      shoulder_sample_angular=shoulder_rep["angular_samples"])
    write(args.out / "whole-stage.json", result)
    print(json.dumps(result), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="operation", required=True)
    solve = modes.add_parser("solve")
    whole = modes.add_parser("reconstruct")
    for sub in (solve, whole):
        for key in ("source", "packet", "out"):
            sub.add_argument("--" + key, type=Path, required=True)
    solve.add_argument("--modes", type=int, required=True)
    solve.add_argument("--cap-modes", type=int, required=True)
    solve.add_argument("--radial", type=int, required=True)
    solve.add_argument("--tol", type=float, required=True)
    solve.add_argument("--max-nodes", type=int, default=2400)
    solve.add_argument("--mesh-target", type=float)
    solve.add_argument("--physical-breaks", action="store_true")
    solve.add_argument("--qr-storage", type=Path)
    solve.add_argument("--paged-storage", type=Path)
    solve.add_argument("--pending", type=Path)
    whole.add_argument("--spectrum", type=int, default=127)
    whole.add_argument("--angles", type=int, default=1536)
    whole.add_argument("--samples", type=int, default=2049)
    whole.add_argument("--cap-samples", type=int, default=1025)
    whole.add_argument("--cap-angles", type=int, default=1024)
    whole.add_argument("--fit-degree", type=int, default=24)
    whole.add_argument("--splits", type=int, default=1)
    whole.add_argument("--bounded-development", action="store_true")
    whole.add_argument("--field-only", action="store_true",
                       help="Bind the complete shoulder field; run the independent phase and interval audits separately.")
    args = parser.parse_args()
    if args.operation == "solve":
        refine(args)
    else:
        reconstruct(args)


if __name__ == "__main__":
    main()
