#!/usr/bin/env python3
"""Original cross-mode secant with a literal completed-reference reuse option.

Only the finite six-jet reference check is reused.  Every new nodal value is
still evaluated by the original saved cubic plus its complete original lift;
the original right cubic and every acceptance requirement remain unchanged.
Without --validated-left-lift, all original reference samples are recomputed
in radial batches of two.  A supplied mismatching receipt is an error, never
a request to silently recompute or to accept an unrelated source.
"""
import os
for _key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_key] = "1"

import argparse
import copy
import hashlib
import importlib.util
import inspect
import json
import math
from pathlib import Path
import sys

import numpy as np


CROSS_SHA256 = "79ebe59d041a4c9f600345890875237f2b222f8301b8c736c586ab0884ecaae9"
COMPLETED_PRODUCER_SHA256 = "6d8e4268416394964e9c1b9af882da46c5fcbaac20c33ee9aa7ee46ef8f5a3b6"


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as source:
        for block in iter(lambda: source.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def write(path, value):
    path = Path(path)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def smaller_reference_source(function):
    original = inspect.getsource(function)
    derived = original
    for before, after in (
        ("for start in range(0, len(sample), 16):", "for start in range(0, len(sample), 2):"),
        ("z = sample[start:start+16]", "z = sample[start:start+2]"),
    ):
        if derived.count(before) != 1:
            raise ValueError("The original finite-reference batch anchor changed")
        derived = derived.replace(before, after, 1)
    return original, derived


def completed_reference_hook(repo, left_path, right_path, receipt_path,
                             original_text, derived_text, execution):
    """Validate one actual completed lift; never use its nodal Y as a cubic."""
    scripts = repo / "topics/visible-flex-held-10pct/scripts"
    receipt_path = receipt_path.resolve()
    receipt_sha = sha(receipt_path)
    receipt = json.loads(receipt_path.read_text())
    files = {
        "producer": scripts / "resume_20261128/design/both_source_lifted_secant_v3.py",
        "cross": scripts / "resume_20261126/material_design_cross_mode_secant_predictor.py",
        "api": scripts / "resume_20261126/material_design_secant_predictor.py",
        "geometry": scripts / "resume_m3/actual_m3_metric_model.py",
        "lift": scripts / "resume_m3/prepare_lifted_mode_restart.py",
    }
    if sha(files["producer"]) != COMPLETED_PRODUCER_SHA256:
        raise ValueError("The completed-reference producer changed")
    expected_sources = {str(path.resolve()): sha(path) for path in files.values()}
    if receipt.get("source_hashes") != expected_sources:
        raise ValueError("The completed reference has different actual source bytes")
    api = module("_held10_completed_reference_original_api", files["api"])
    left, raw = api.accepted_original(left_path, repo)
    right, _ = api.accepted_original(right_path, repo)
    port_path = Path(api.option(right, "--port")).resolve()
    expected = {
        "status": "unaccepted_actual_source_lift_to_target_M_ready",
        "source_run": str(left_path), "source_run_sha256": sha(left_path),
        "raw_source_sha256": left["raw_return"]["sha256"],
        "physical_source_sha256": left["physical_sha256"],
        "original_source_actually_accepted": True,
        "original_modes": left["modes"], "original_angular": left["angular"],
        "modes": right["modes"], "angular": right["angular"],
        "source_lambda": left["core_settings"]["homotopy"],
        "source_actual_delta": left["frozen_profile"]["delta"],
        "original_mean_nodes": left["prefix_audit"]["samples_psi"],
        "preserved_additive_delta": float(raw["p"][0]),
        "target_port_sha256": sha(port_path), "exact_lift_coefficient": 1,
        "new_support_coefficients_zero": True,
        "new_source_cubic_fitted": False, "new_physical_export_created": False,
        "full_J_assembled": False, "nonlinear_solver_invoked": False,
        "accepted_bvp": False, "metric_gate_paid": False, "complete_surface": False,
    }
    if any(receipt.get(key) != value for key, value in expected.items()):
        raise ValueError("The supplied completed reference belongs to a different source or target resolution")
    old_port_path = Path(receipt["target_port"]).resolve()
    if sha(old_port_path) != receipt["target_port_sha256"]:
        raise ValueError("The original completed-reference target port changed")
    if sha(left_path.parent / "physical.npz") != receipt["physical_source_sha256"]:
        raise ValueError("The actual left physical export changed")
    geometry = receipt["reference_check"]
    values = geometry.get("reference_two_jet_checks", {})
    expected_names = {"position", "psi", "psi_psi", "s", "s_psi", "s_s", "rho"}
    if (set(values) != expected_names or geometry.get("threshold") != 1e-7
            or geometry.get("check_angular") != max(2048, 32*(3*right["modes"]+1))
            or geometry.get("meridian_two_jets_checked") is not True
            or not all(isinstance(v, (int, float)) and not isinstance(v, bool)
                       and math.isfinite(v) and 0 <= v <= 1e-7 for v in values.values())
            or geometry.get("mean_height_integral_evaluated") is not False
            or geometry.get("full_cartesian_error_certified") is not False
            or geometry.get("continuous_certificate") is not False
            or geometry.get("accepted_bvp") is not False):
        raise ValueError("The supplied reference lacks the complete original finite six-jet gate")
    expected_execution = dict(
        original_function_sha256=hashlib.sha256(original_text.encode()).hexdigest(),
        executed_function_sha256=hashlib.sha256(derived_text.encode()).hexdigest(),
        original_radial_block=16, executed_radial_block=2,
        all_original_radial_and_angular_samples_retained=True,
        original_six_jet_expressions_and_1e_minus_7_gate_retained=True,
        floating_point_bit_identity_with_larger_batches_not_claimed=True)
    if receipt.get("reference_check_execution") != expected_execution:
        raise ValueError("The completed reference used another check definition")
    output = Path(receipt["output"]).resolve()
    grid = Path(receipt["common_grid"]).resolve()
    if sha(output) != receipt["output_sha256"] or sha(grid) != receipt["common_grid_sha256"]:
        raise ValueError("The completed lift or its original common grid changed")
    with np.load(output, allow_pickle=False) as saved:
        prior_x, prior_p, prior_scale = (saved[key].copy() for key in ("x", "p", "pscale"))
        if saved["y"].shape != (3*right["modes"]+1, len(prior_x)):
            raise ValueError("The completed lift did not contain every original target state")
    if (len(prior_x) != receipt["nodes"] or np.any(np.diff(prior_x) <= 0)
            or not np.array_equal(prior_x, np.load(grid, allow_pickle=False))):
        raise ValueError("The stored completed lift does not reproduce its own complete grid")
    execution.update(completed_reference=str(receipt_path), completed_reference_sha256=receipt_sha,
                     completed_lift_output=str(output), completed_lift_output_sha256=sha(output),
                     completed_grid=str(grid), completed_grid_sha256=sha(grid),
                     completed_target_port=str(old_port_path), actual_target_port=str(port_path),
                     target_port_sha256=sha(port_path), completed_source_hashes=expected_sources,
                     completed_reference_reused=True, old_nodal_values_used_for_new_grid=False,
                     all_new_grid_values_evaluated_by_original_saved_cubic_and_full_lift=True,
                     original_finite_reference_scope_retained=True, reference_hook_calls=0)

    def reuse(old, new, old_p, new_p, source_t, physical_path, difference, lift):
        if execution["reference_hook_calls"]:
            raise ValueError("The completed reference must be consumed once")
        if (sha(receipt_path) != receipt_sha or sha(left_path) != expected["source_run_sha256"]
                or sha(port_path) != expected["target_port_sha256"]
                or Path(physical_path).resolve() != left_path.parent / "physical.npz"
                or sha(physical_path) != receipt["physical_source_sha256"]
                or old.fixed or new.fixed or old.M != left["modes"]
                or old.nt != left["angular"] or new.M != right["modes"]
                or new.nt != right["angular"] or not np.array_equal(old_p, raw["p"])
                or not np.array_equal(source_t, raw["x"])
                or not np.array_equal(old.pscale, raw["pscale"])
                or not np.array_equal(new_p, prior_p)
                or not np.array_equal(new.pscale, prior_scale)):
            raise ValueError("The actual reference call differs from the completed lift")
        f0, f1 = old.flow(old_p[0]), new.flow(new_p[0])
        source_s = old.chart(source_t, old_p[0])[0]
        sample = np.unique(np.r_[np.linspace(0, f0.end, 65),
            f0.prefix_end*np.array([.5, .6, .7, .8, .9]),
            source_s[::max(1, len(source_s)//32)]])
        if (f0.end != f1.end or len(sample) != geometry["check_s"]
                or float(np.max(abs(difference))) != receipt["inlet_projection_change_max"]
                or old._core.homotopy != receipt["source_lambda"]
                or new._core.homotopy != receipt["source_lambda"]):
            raise ValueError("The actual complete lift or its fixed reference samples changed")
        for key in ("chart_join", "chart_reference_prefix", "chart_breaks"):
            if not np.array_equal(np.asarray(getattr(old, key)), np.asarray(getattr(new, key))):
                raise ValueError("The complete lift changed the literal radial chart")
        execution["reference_hook_calls"] += 1
        execution["new_reference_geometric_evaluations"] = 0
        return copy.deepcopy(geometry)

    return reuse


def predict(repo, left_path, right_path, target, outdir, validated_left_lift=None):
    repo, left_path, right_path, out = (Path(value).resolve() for value in
                                      (repo, left_path, right_path, outdir))
    source = repo / "topics/visible-flex-held-10pct/scripts/resume_20261126/material_design_cross_mode_secant_predictor.py"
    if sha(source) != CROSS_SHA256:
        raise ValueError("The original complete cross-mode predictor changed")
    cross = module("_held10_cross_with_explicit_complete_reference", source)
    original, derived = smaller_reference_source(cross.reference_geometry_check)
    execution = dict(kind="original_cross_mode_complete_reference_resource_adapter",
        source=str(Path(__file__).resolve()), source_sha256=sha(__file__),
        original_predictor=str(source), original_predictor_sha256=sha(source),
        original_predict_function_sha256=hashlib.sha256(inspect.getsource(cross.predict).encode()).hexdigest(),
        original_full_lift_function_sha256=hashlib.sha256(inspect.getsource(cross.evaluate_lifted_left).encode()).hexdigest(),
        completed_reference_reused=False, all_original_acceptance_requirements_retained=True,
        initializer_only=True, accepted_bvp=False, full_J_assembled=False,
        nonlinear_solver_invoked=False)
    if validated_left_lift is None:
        exec(compile(derived, str(Path(__file__).resolve())+"::original_reference_radial_block2", "exec"),
             cross.__dict__)
        execution.update(reference_execution="all_original_samples_in_radial_batches2",
                         original_reference_function_sha256=hashlib.sha256(original.encode()).hexdigest(),
                         executed_reference_function_sha256=hashlib.sha256(derived.encode()).hexdigest(),
                         original_radial_block=16, executed_radial_block=2,
                         floating_point_bit_identity_with_larger_batches_not_claimed=True)
    else:
        cross.reference_geometry_check = completed_reference_hook(
            repo, left_path, right_path, Path(validated_left_lift), original, derived, execution)
        execution["reference_execution"] = "explicit_same_source_completed_reference_only"
    try:
        result = cross.predict(repo, left_path, right_path, target, out)
        if validated_left_lift is not None and execution["reference_hook_calls"] != 1:
            raise ValueError("The completed reference was not consumed by the original predictor")
        execution["status"] = "original_cross_mode_initializer_returned"
        result["complete_reference_execution"] = execution
        result["source_hashes"][str(Path(__file__).resolve())] = sha(__file__)
        write(out / "predictor.json", result)
        write(out / "complete-reference-execution.json", execution)
        return result
    except BaseException as error:
        if out.is_dir():
            execution.update(status="original_cross_mode_initializer_not_returned", error=repr(error))
            write(out / "complete-reference-execution.json", execution)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("repo", "left-run", "right-run", "outdir"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--target-lambda", type=float, required=True)
    parser.add_argument("--validated-left-lift", type=Path)
    args = parser.parse_args()
    result = predict(args.repo, args.left_run, args.right_run, args.target_lambda,
                     args.outdir, args.validated_left_lift)
    print(json.dumps({key: result[key] for key in
        ("status", "modes", "nodes", "target_lambda", "secant_beta", "grid_rule", "result")}, allow_nan=False))


if __name__ == "__main__":
    main()
