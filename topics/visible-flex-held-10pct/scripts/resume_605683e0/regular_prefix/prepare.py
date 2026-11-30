"""Define the new accepted two-turn field by shared Cartesian two-jets.

This is a representation and read-back of an existing accepted fixed-g field;
it does not rerun Newton and does not count as solver refinement.
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
SOFT = SCRIPTS / "geometry_605683e0_cone/soft_turns"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SOFT))

from audit import read_field
from solve import CHART, digest, write
from smallcut_c2_representative import SharedJetQuintic, build_mean, original_coefficient_jumps
from smallcut_center_lift import CenterLift
from cartesian_tensor_prefix import CartesianTensor, audit as tensor_audit


def native_json(value):
    if isinstance(value,dict):return {str(k):native_json(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [native_json(v) for v in value]
    if isinstance(value,np.ndarray):return native_json(value.tolist())
    if isinstance(value,np.floating):return float(value)
    if isinstance(value,np.integer):return int(value)
    if isinstance(value,np.bool_):return bool(value)
    return value

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("source", "packet", "out"):
        p.add_argument("--" + key, type=Path, required=True)
    p.add_argument("--max-frequency", type=int, default=63)
    p.add_argument("--angular", type=int, default=1536)
    p.add_argument("--radial", type=int, default=2049)
    p.add_argument("--lift-width", type=float, default=.04)
    args = p.parse_args()
    started = time.monotonic()
    args.out.mkdir(parents=True, exist_ok=False)
    meta, obj, flow, sol = read_field(args.source.resolve(), args.packet)
    if "central_support" not in meta:
        raise ValueError("An accepted complete analytic support core is required")
    # A design solve is a valid static input: freeze its actual physical
    # meridian here. This is not a claim of a refinement sequence.
    obj.initial(sol.p)
    expected = np.asarray(meta["central_support"], float)
    if not np.array_equal(obj._core.coefficients, expected):
        raise ValueError("The reconstructed complete core differs from the accepted coefficients")
    original = sol.sol
    jumps = original_coefficient_jumps(original)
    sol.sol = SharedJetQuintic.from_ppoly(original)
    sol.y = sol.sol(sol.x)
    sol.mean_spline = build_mean(flow, sol, args.angular, 8)
    lifted = CenterLift(obj, flow, sol, args.lift_width)
    maximum = max(args.max_frequency, 2 * obj.M + 1)
    tensor = CartesianTensor(lifted, SharedJetQuintic, maximum)
    radius_jets = np.asarray(flow.profile(tensor.rep.x), float)[:, None, :]
    data_path = args.out / "tensor.npz"
    np.savez_compressed(
        data_path, knots=tensor.rep.x, jets=tensor.rep.jets,
        odd=tensor.odd, even=tensor.even,
        core_frequencies=tensor.core.frequencies,
        core_coefficients=tensor.core.coefficients,
        chart_E0=tensor.E0, chart_Epp=tensor.Epp,
        lift_width=tensor.width, primary_q=meta["actual_primary"],
        radius_jets=radius_jets, chart_warp=flow.warp_e,
        physical_end=flow.end, physical_peak=meta["peak"],
        turn_caps=np.asarray(meta["turn_caps"], float),
    )
    result = tensor_audit(tensor, args.angular, args.radial)
    end = tensor.rep.x[-1]
    theta = 2 * np.pi * np.arange(4096) / 4096
    X, Xs, Xss, Xt, Xtt, Xst = [a[0] for a in tensor.evaluate(np.array([end]), theta)]
    rate, accel = (float(a[0]) for a in flow.profile(np.array([end]))[1:])
    if max(abs(tensor.flow.geo(np.array([end]), 16)["e"]).ravel()) > 1e-14:
        raise ValueError("The terminal material angle is not the Cartesian Fourier angle")
    Xr = Xs / rate
    Xrr = (Xss - accel * Xr) / rate**2
    np.savez_compressed(args.out / "cut-cartesian.npz",
                        theta=theta, X=X, Xr=Xr, Xt=Xt, Xrr=Xrr,
                        Xrt=Xst/rate, Xtt=Xtt)
    provenance = dict(
        raw_sha256=meta["raw_sha256"], physical_sha256=meta["quintic_sha256"],
        metadata_sha256=digest(args.packet / "summary.json"),
        metric_sha256=meta["config_sha256"], port_sha256=meta["port_file_sha256"],
        actual_primary=meta["actual_primary"], requested_q=meta["requested_q"],
        frozen_peak=meta["peak"], turn_caps=meta["turn_caps"],
        physical_end=float(flow.end), chart=CHART, chart_warp=float(flow.warp_e),
        physical_cut=obj.port["cut"], physical_source_meta=meta,
        exact_model="Stored binary64 jets define shared endpoint quintics; exact analytic core restored by fixed-width Cartesian two-jet lift.",
        representation_only=True, newton_rerun=False,
        original_solver_fixed_flag=bool(meta["fixed"]),
        target_frozen_from_actual_physical_meridian=True,
    )
    provenance=native_json(provenance)
    write(args.out / "provenance.json", provenance)
    result.update(
        tensor_sha256=digest(data_path),
        cut_sha256=digest(args.out / "cut-cartesian.npz"),
        source_metadata_sha256=provenance["metadata_sha256"],
        source_raw_sha256=meta["raw_sha256"],
        source_physical_sha256=meta["quintic_sha256"],
        physical_metric_sha256=meta["config_sha256"],
        state_count=tensor.n, knots=len(tensor.rep.x),
        maximum_frequency=maximum, inserted_knots=tensor.inserted_knots,
        original_expanded_join_roundoff_max=np.asarray(jumps.max(axis=1),float).tolist(),
        center_shared_twojet_exact=True, profile=provenance,
        sources_sha256={str(p.relative_to(SCRIPTS)):digest(p) for p in [
            Path(__file__), SOFT/"audit.py", SOFT/"turn_profile.py",
            SCRIPTS/"cartesian_tensor_prefix.py", SCRIPTS/"smallcut_c2_representative.py",
            SCRIPTS/"smallcut_center_lift.py"]},
        seconds=time.monotonic()-started,
    )
    result=native_json(result)
    write(args.out / "representation.json", result)
    print(json.dumps({k:result[k] for k in [
        "maxima", "minima", "position_and_twojet_changes", "center",
        "tensor_sha256", "cut_sha256", "knots", "seconds"]}), flush=True)


if __name__ == "__main__":
    main()
