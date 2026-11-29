#!/usr/bin/env python3
"""Bind the recovered mode-two q20 field to the complete Cartesian open-prefix geometry."""
import argparse
import gzip
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np


SCRIPTS = Path(__file__).resolve().parent
OLD_CHECKPOINT = "596312b90989255c9b51ee979cf0d228b6835457ab222adc7f6bc42f0cdc23e6"
OLD_TENSOR = "e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315"
PRODUCER = "c6779b0b147cb299c7a979ec506358369ed0e97526de5fbd375f61447442ef9d"
EXPECTED_RAW = {
    "fixed.json.gz": "8281b52b7fb6e6ee690a71421c0da92e4a575ffec6d5c96e0131bee32eac5252",
    "fixed_coeff_00.npy.gz": "55ed9bdce05b06a14309948f43b641bc518481eb3d503e3bdfd1890271178186",
    "fixed_coeff_01.npy.gz": "2427aac8ca0414393a13815f90d0a3246eb234fb6d07ab50d1734b34770587ad",
}
FIELDS = ("knots", "jets", "core_frequencies", "core_coefficients", "odd", "even",
          "chart_E0", "chart_Epp", "lift_width", "primary_q")


def read(path):
    return json.loads(path.read_text())


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def run(*args):
    subprocess.run([str(arg) for arg in args], check=True)


def array_record(array):
    return {"dtype": array.dtype.str, "shape": list(array.shape),
            "c_order_data_sha256": hashlib.sha256(array.tobytes(order="C")).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--r11-archive", type=Path, help="Optional original NPZ. Its published digest is checked before use.")
    parser.add_argument("--reference-chart", type=Path, required=True, help="Original q20 independent --linear-only recovery")
    parser.add_argument("--recovery", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    args = parser.parse_args()
    work = args.work.resolve()
    require(not work.is_relative_to(SCRIPTS.parents[2]), "Keep generated fields outside Git")
    work.mkdir(parents=True, exist_ok=True)
    checkpoint = args.checkpoint.resolve()
    require(checkpoint.name == "fixed.json.gz", "Unexpected checkpoint")
    for name, expected in EXPECTED_RAW.items():
        require(sha(checkpoint.with_name(name)) == expected, "Wrong full-field source " + name)

    with gzip.open(checkpoint, "rt") as stream:
        raw = json.load(stream)
    chart = raw["chart"]
    reference_chart = read(args.reference_chart)
    # JSON reports the exact binary64 values round-tripped by the physical producer.
    # This comparison includes every knot and chart value, the terminal first jet,
    # and the calibration profile. Record a difference even if geometry still passes.
    canonical = lambda data: json.dumps(data, allow_nan=False, sort_keys=True, separators=(",", ":")).encode()
    chart_same = canonical(chart) == canonical(reference_chart)
    cfg = raw["config"]
    port = args.recovery / "bundle/topics/visible-flex-larger-amplitude/computations/numerical-m2-tail-smallcut-30-port32-r2048.json"
    require(sha(port) == "fd2bdd92b8e76ef9746c60a9d2d66213ae796bb29fc96e1c111bac4ccbbb84c9",
            "Unexpected physical port")
    physical = read(port)
    old_manifest = read(SCRIPTS / "cartesian_tensor_prefix_manifest.json")
    old = next(row for row in old_manifest["runs"] if row["data_sha256"] == OLD_TENSOR)
    cert_manifest = read(SCRIPTS / "tensor_interval_certificate_manifest.json")
    require(old["checkpoint_sha256"] == cert_manifest["source_checkpoint_sha256"] == OLD_CHECKPOINT
            and OLD_TENSOR == cert_manifest["data_sha256"] and old["source_sha256"] == PRODUCER,
            "Wrong R11 binding")
    require(sha(SCRIPTS / "cartesian_tensor_prefix.py") == PRODUCER, "Different Cartesian producer")
    for name, expected_blob in (("smallcut_c2_representative.py", "9aa0fbc7e74a2cc2b28317f2a5c0e65c8c401f46"),
                                ("smallcut_center_lift.py", "90da429ae37d835056d42ac469dd128c307902a4")):
        content = (SCRIPTS / name).read_bytes()
        git_header = ("blob %d" % len(content)).encode() + bytes([0])
        require(hashlib.sha1(git_header + content).hexdigest() == expected_blob, "Different helper " + name)
    for name in ("tensor_interval_geometry.py", "tensor_interval_center.py", "q20_tensor_full_interval_v2.json"):
        require(sha(SCRIPTS / name) == cert_manifest["files"]["scripts/" + name]["sha256"],
                "Different R11 source or certificate " + name)
    require(raw["solver_success"] is True and cfg["modes"] == 24 and cfg["base_mode"] == 2
            and cfg["fixed_metric"] is True and raw["gauge_amplitude"] == raw["warp_reference_q"] == .2
            and raw["frozen_profile"] == old["fixed_profile"]
            and raw["physical_tail_parameters"] == physical["parameters"]
            and raw["physical_tail_cut"] == dict(physical["cut"], _prefix_bridge=old["fixed_profile"]["prefix_bridge"]),
            "Reconstructed field does not belong to the original q20 metric/physical port")

    # Run the unchanged producer including its finite audit. Every defining tensor field
    # is serialized before the audit, with the exact order and dtype of the old archive.
    producer_json = work / "rebuilt.json"
    run(sys.executable, SCRIPTS / "cartesian_tensor_prefix.py", "--scripts", SCRIPTS,
        "--recovery", args.recovery, "--checkpoint", checkpoint, "--port", port, "--output", producer_json,
        "--max-frequency", 63, "--angular", 1536, "--radial", 2049)
    data = producer_json.with_suffix(".npz")
    data_sha = sha(data)
    produced = read(producer_json)
    require(produced["source_sha256"] == PRODUCER and produced["data_sha256"] == data_sha
            and produced["checkpoint_sha256"] == EXPECTED_RAW[checkpoint.name]
            and produced["fixed_profile"] == old["fixed_profile"], "Producer binding failed")
    # The original solver recorded all physical coefficients in the completion log.
    # Reconstruct the original measured core from the actual parameter-coordinate scales,
    # independently of the current runner's SIMD/power implementation.
    log_path = SCRIPTS.parent / "notes/2026-11-29-f9f458c8-q20-original-physical-core.json"
    log_bytes = log_path.read_bytes()
    require(hashlib.sha1(("blob %d" % len(log_bytes)).encode() + bytes([0]) + log_bytes).hexdigest()
            == "9f79b776e2be76234d941122f65c69482107c7e6", "Wrong original native completion log")
    logged = read(log_path)
    require(logged["job"] == 141370802080 and logged["run"] == 46270725167
            and logged["checkpoint_sha256"] == EXPECTED_RAW[checkpoint.name], "Wrong native physical core source")
    expected_physical = np.asarray(logged["source_stdout"]["core"]["coefficients"], dtype=float)
    from smallcut_c2_representative import load_model, build_mean, SharedJetQuintic
    from smallcut_center_lift import CenterLift
    from cartesian_tensor_prefix import CartesianTensor, audit
    r,obj,flow,sol,_,_ = load_model(args.recovery,checkpoint,port,1536)
    p = np.asarray(r["parameters"],dtype=float)
    scales = np.asarray(r["central_correction_scales"],dtype=float)
    require(p.shape == (24,) and scales.shape == (23,) and np.all(np.isfinite(scales)) and np.all(scales>0), "Invalid native parameter scales")
    actual_coefficients = np.r_[r["actual_primary_amplitude"],p[1:]*scales]
    require(actual_coefficients.tobytes() == expected_physical.tobytes()
            and np.array_equal(logged["source_stdout"]["core"]["frequencies"],2*np.arange(1,25)), "Raw native p*pscale differs from original solver's own printed core")
    local_scales = obj.pscale.copy()
    replay_coefficients = obj._core.coefficients.copy()
    require(replay_coefficients[1:].tobytes() == (p[1:]*local_scales).tobytes(),
            "Legacy producer does not use the scales of its loaded original model")
    before = data
    legacy_data_sha = data_sha
    finite_metric = produced["maxima"]["metric_l1"]
    with np.load(before,allow_pickle=False) as replay:
        require(replay["core_coefficients"].tobytes() == replay_coefficients.tobytes(), "Legacy producer disagrees with its own runtime core")
    # Only the analytic core of CenterLift depends on these modal corrections.
    # Rebuild the actual tensor with the native original physical core, then verify
    # every one of the nine other defining arrays independently and without a tolerance.
    if replay_coefficients.tobytes() != actual_coefficients.tobytes():
        obj._core = type(obj._core)(actual_coefficients[0], actual_coefficients[1:], 2)
        require(obj._core.coefficients.tobytes() == expected_physical.tobytes(), "New core binding failed")
        sol.mean_spline=build_mean(flow,sol,1536,8)
        tensor=CartesianTensor(CenterLift(obj,flow,sol),SharedJetQuintic,63)
        data=work/"native-physical-core.npz"
        np.savez_compressed(data,knots=tensor.rep.x,jets=tensor.rep.jets,
            core_frequencies=tensor.core.frequencies,core_coefficients=tensor.core.coefficients,
            odd=tensor.odd,even=tensor.even,chart_E0=tensor.E0,chart_Epp=tensor.Epp,
            lift_width=tensor.width,primary_q=r["actual_primary_amplitude"])
        data_sha=sha(data)
        native_audit=audit(tensor,1536,2049)
        finite_metric=native_audit["maxima"]["metric_l1"]
        (work/"native-finite.json").write_text(json.dumps(native_audit,indent=2,allow_nan=False)+"\n")
    scale_diff = [dict(harmonic=2*(j+2), stored=float(a).hex(), replay=float(b).hex(),
                       absolute=float(abs(a-b)), ulps=abs(int(a.view(np.uint64))-int(b.view(np.uint64))))
                  for j,(a,b) in enumerate(zip(scales,local_scales)) if a.tobytes()!=b.tobytes()]
    physical_diff = [dict(harmonic=2*(j+1), stored=float(a).hex(), replay=float(b).hex(),
                         absolute=float(abs(a-b)))
                     for j,(a,b) in enumerate(zip(actual_coefficients,replay_coefficients)) if a.tobytes()!=b.tobytes()]
    with np.load(before,allow_pickle=False) as legacy, np.load(data,allow_pickle=False) as selected:
        vs_legacy = {key: array_record(legacy[key]) == array_record(selected[key])
                     and legacy[key].tobytes(order="C") == selected[key].tobytes(order="C") for key in FIELDS}
    require(all(v for k,v in vs_legacy.items() if k != "core_coefficients"), "A noncore defining field changed")
    replay_info = dict(original_native_source_log_sha256=sha(log_path), legacy_producer_npz_sha256=legacy_data_sha,
        original_npz_vs_selected_ten_arrays=vs_legacy, stored_scales_vs_current_model=scale_diff,
        original_physical_vs_current_model=physical_diff, stored_scales=scales.tolist(),
        replay_scales=local_scales.tolist(), native_physical_coefficients=actual_coefficients.tolist(),
        current_model_physical_coefficients=replay_coefficients.tolist(),
        current_model_scales_equal_local_numpy_gauge_power=np.array_equal(local_scales,np.maximum(r["gauge_amplitude"]**np.arange(2,25),1e-9)),
        original_raw_p_times_stored_scales_equals_original_solver_log=True,
        nominal_formula="WarpedBVP.__init__ uses maximum(gauge_q**arange(2,M+1),1e-9). This output reports measured bit differences; their CPU/library cause is not assumed.")
    (work/"scale-comparison.json").write_text(json.dumps(replay_info,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"event":"native_core_binding","current_model_npz":legacy_data_sha,"selected_npz":data_sha,
                      "scales":scale_diff,"physical":physical_diff,"nine_other_fields_identical":True}),flush=True)
    with np.load(data, allow_pickle=False) as archive:
        require(tuple(archive.files) == FIELDS, "Incomplete Cartesian tensor")
        fields = {key: array_record(archive[key]) for key in FIELDS}
        knots, jets = archive["knots"], archive["jets"]
        require(jets.shape == (3, 89, len(knots)) and np.all(np.diff(knots) > 0)
                and all(np.all(np.isfinite(archive[key])) for key in FIELDS), "Invalid finite representation")
        y_d_q = [array_record(jet) for jet in jets]
        from scipy.interpolate import CubicSpline
        p = np.asarray(raw["parameters"], dtype=float)
        scales = np.asarray(raw["central_correction_scales"], dtype=float)
        actual_coefficients = np.r_[raw["actual_primary_amplitude"], p[1:] * scales]
        spline = CubicSpline(chart["knots"], chart["values"], bc_type=((1, 0.), (1, chart["final_derivative"])))
        warp = 3 * raw["warp_reference_q"]
        physical_end = raw["meridian_length"]
        source_comparison = dict(
            source_scales_mapped_to_original_log=actual_coefficients.tobytes() == expected_physical.tobytes(),
            core_frequency_bits=np.array_equal(archive["core_frequencies"], 2 * np.arange(1, 25)),
            physical_core_bits=archive["core_coefficients"].tobytes() == actual_coefficients.tobytes(),
            gauge_and_primary=float(archive["primary_q"]) == raw["actual_primary_amplitude"],
            E0=float(archive["chart_E0"]) == float(warp * spline(0.)),
            Epp=float(archive["chart_Epp"]) == float(warp * spline(0., 2) / physical_end**2),
            center_width=float(archive["lift_width"]) == .04,
            physical_s=float(knots[0]) == 0 and float(knots[-1]) == physical_end)
        require(all(source_comparison.values()), "Native/Cartesian core, scale or physical chart mismatch: " + str(source_comparison))
        count = len(knots)
        radial_end = float(knots[-1])
        vs_reference = None
        if args.r11_archive:
            require(sha(args.r11_archive) == OLD_TENSOR, "Supplied old archive is not R11")
            with np.load(args.r11_archive, allow_pickle=False) as ref:
                require(set(ref.files) == set(FIELDS), "Incomplete R11 array set")
                vs_reference = {key: {"dtype": archive[key].dtype.str == ref[key].dtype.str,
                                      "shape": archive[key].shape == ref[key].shape,
                                      "value_bits": archive[key].tobytes(order="C") == ref[key].tobytes(order="C")}
                                for key in FIELDS}
    original = read(SCRIPTS / "q20_tensor_full_interval_v2.json")
    identical = data_sha == OLD_TENSOR
    arrays_equal = (all(all(row.values()) for row in vs_reference.values()) if vs_reference is not None
                    else True if identical else None)
    if identical or arrays_equal is True:
        cert = original
        method = "exact_R11_archive_identity" if identical else "all_ten_R11_arrays_bitwise_identical"
    else:
        fresh = work / "rebuilt-full-interval.json"
        run(sys.executable, SCRIPTS / "tensor_interval_geometry.py", "--data", data,
            "--out", fresh, "--angular-quadrant", 512, "--batch", 16, "--include-center")
        cert = read(fresh)
        method = "original_interval_verifier_on_reconstructed_tensor"
    certificate_data = OLD_TENSOR if arrays_equal is True else data_sha
    require(cert["data_sha256"] == certificate_data and cert["source_sha256"] == original["source_sha256"]
            and cert["center_source_sha256"] == original["center_source_sha256"]
            and cert["covered_radial_min"] == 0 and cert["covered_radial_max"] == radial_end
            and cert["excluded_center_width"] == 0 and cert["boxes"] == (count - 1) * 512
            and cert["center_diagnostics"]["validated_inverse_brackets"] == 1536
            and cert["thresholds"] == original["thresholds"], "Incomplete geometry result")
    bounds = cert["bounds"]
    geometry = (cert["success"] is True and cert["failed_boxes"] == 0
                and bounds["support_lower"] > .349 and bounds["radius_upper"] < 1.509
                and bounds["witness_lower"] > .325
                and all(bounds[key] > 0 for key in ("area_lower", "curvature_psd_diagonal_lower",
                        "curvature_psd_det_lower", "planar_radial_projection_lower", "azimuth_numerator_lower")))
    report = dict(scope="Full reconstructed linear-port open-prefix tensor only", method=method,
                  complete_npz_identical_to_R11=identical, original_data_sha256=OLD_TENSOR,
                  all_ten_arrays_identical_to_R11=arrays_equal, original_archive_comparison=vs_reference,
                  original_interval_data_sha256=certificate_data, calibrated_chart_equal=chart_same,
                  actual_chart_json_sha256=hashlib.sha256(canonical(chart)).hexdigest(),
                  independently_recovered_chart_json_sha256=hashlib.sha256(canonical(reference_chart)).hexdigest(),
                  actual_physical_to_tensor=source_comparison, correction_scales=scales.tolist(),
                  physical_core_coefficients=actual_coefficients.tolist(),
                  gauge_amplitude=raw["gauge_amplitude"], warp_reference_q=raw["warp_reference_q"],
                  actual_primary_amplitude=raw["actual_primary_amplitude"], raw_parameters=raw["parameters"],
                  reconstructed_data_sha256=data_sha, source_checkpoints=dict(old=OLD_CHECKPOINT, new=EXPECTED_RAW),
                  legacy_producer_sha256=PRODUCER, actual_binding_source_sha256=sha(Path(__file__)), port_sha256=sha(port), current_tensor_fields=fields,
                  radial_jet_Y_D_Q=y_d_q, profile=raw["frozen_profile"], radial_end=radial_end,
                  finite_metric_l1=finite_metric, native_and_replay=replay_info, complete_geometry=geometry,
                  interval=cert, original_R115_witness_floor_verified=bounds["witness_lower"] > .3254827175,
                  note="An archive mismatch alone cannot distinguish serialization from different tensor values. "
                       "A strictly new geometric certificate binds to the new tensor without assuming equivalence.")
    (work / "identity.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(json.dumps(report, allow_nan=False), flush=True)
    require(geometry, "New geometry does not satisfy all R11 open-prefix bounds")


if __name__ == "__main__":
    main()
