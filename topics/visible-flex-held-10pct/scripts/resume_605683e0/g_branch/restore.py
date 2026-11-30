"""Read the intact final accepted field and the pending, unaccepted pre-J state."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

CASES = {
    "g": (15335806666, "a088ea533c27f1741cd3b130226e99e088933ecdbf2caee76c706b33880475fd",
          "4519a1eebe0a4e5741f6b41671cafd5929cd2f8d43890da68241deeee7137ab2",
          "455f706851948ca12b4441aa5e05c38f762db08b56ebd216f3d731b18b88dd83",
          "gauge_design", "gauge", 24),
    "s36": (15334753534, "9e95527f3ca8faea693e1847347e06b02248c0185a18a35cab4f1caf3fd66fe0",
            "9bfa5db4a4173d1b887f300156f425904053fa85a25d602758e4a15e37cdb0ae",
            "b5121659e45907256e7a1bb90e502218eba6c4742eccf86b80010816f40eabba",
            "homotopy", "target", 48),
}


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def option(command, key):
    return Path(command[command.index("--" + key) + 1])


def restore(case, archive, repo, *, work=None, port=None, profile=None, chart=None):
    scripts = repo / "topics/visible-flex-held-10pct/scripts"
    sys.path.insert(0, str(scripts / "resume_20261126"))
    from material_design_continue import complete_initializer, original_finite_checks

    artifact, receipt_hash, pointer_hash, pending_hash, parameter, row_key, modes = CASES[case]
    archive = archive.resolve()
    accepted = archive / "accepted"
    interrupted = archive / "last-full-Newton-input"
    receipt = archive / "receipt.json"
    pointer_path = interrupted / "latest-unaccepted-nodal-checkpoint.json"
    if (digest(receipt), digest(pointer_path), digest(interrupted / "run.json")) != (
            receipt_hash, pointer_hash, pending_hash):
        raise ValueError("The archive differs from the recorded producer")
    prior = read(receipt)
    row = prior["accepted" if case == "g" else "accepted_prefixes"][-1]
    pending = prior["attempts"][-1]
    anchor, target = row[row_key], pending[row_key]
    original_file = accepted / "run.json"
    original = read(original_file)
    raw = original["raw_return"]
    if (digest(original_file) != row["run_sha256"] or row["accepted"] is not True
            or original["modes"] != modes or original["core_settings"][parameter] != anchor
            or raw["sha256"] != row["raw_sha256" if case == "g" else "field_sha256"]
            or not original_finite_checks(original)["solver_and_boundary_pass"]
            or not complete_initializer(original_file, original)
            or not 0 <= original["prefix_audit"]["metric_l1"] <= 1e-6):
        raise ValueError("The purported accepted source fails its original gates or field hashes")
    pending_run = read(interrupted / "run.json")
    ptr = read(pointer_path)
    field = interrupted / ptr["file"]
    if (pending["accepted"] is not False or not anchor < target
            or pending_run["core_settings"] != dict(original["core_settings"], **{parameter: target})
            or ptr["accepted_bvp"] is not False or ptr["before_full_J_assembly"] is not True
            or ptr["kind"] != "unaccepted_complete_nodal_restart"
            or Path(ptr["file"]).name != ptr["file"] or digest(field) != ptr["sha256"]):
        raise ValueError("The pending stage differs from the recorded pre-J field")
    old_opts = pending_run["command"]
    old_solver = original["command"]
    physical_inputs = {}
    for key in ("chart", "profile", "port"):
        name = option(old_opts, key)
        data = accepted / name.name
        if not (digest(data) == pending_run["inputs"][str(name)]
                == original["inputs"][str(option(old_solver, key))]):
            raise ValueError("Different physical " + key)
        physical_inputs[key] = data

    for key in ("physical_profile", "angular_chart", "physical_tail_parameters", "physical_tail_cut",
                "parameter_scales", "gauge_q", "warp_reference", "gates", "modes", "angular"):
        if pending_run[key] != original[key]:
            raise ValueError("The pending stage changed " + key)
    if (pending_run["solver_success"] or pending_run["actual_tail_requested"]
            or pending_run["fixed_metric_refinement"] or original["gates"]["tol"] != 2e-7
            or original["angular"] != 32 * modes or original["prefix_audit"]["samples_psi"] < 16*(3*modes+1)):
        raise ValueError("Changed stage contract")
    old_raw = str(option(old_opts, "raw-restart"))
    seed_hash = pending["initial_sha256" if case == "g" else "initializer_sha256"]
    if ptr["original_source_hashes"][old_raw] != seed_hash or pending_run["inputs"][old_raw] != seed_hash:
        raise ValueError("Pending raw input did not belong to the interrupted stage")
    if case == "s36" and seed_hash != raw["sha256"]:
        raise ValueError("S36 J9 did not originate at the accepted predecessor")
    new_core = interrupted / ("core.json" if case == "g" else pending["stage"] + "-core.json")
    if (read(new_core) != pending_run["core_settings"]
            or digest(new_core) != pending_run["inputs"][str(option(old_opts, "core-config"))]):
        raise ValueError("Pending core mismatch")
    old_source = option(old_opts, "source-topic").parent
    repo_prefix = Path("/home/runner/work/math-research-public/math-research-public")
    for path, expected in {**original["source_hashes"], **pending_run["source_hashes"],
                           **ptr["original_source_hashes"]}.items():
        old_path = Path(path)
        if old_path.is_relative_to(repo_prefix):
            if digest(repo / old_path.relative_to(repo_prefix)) != expected:
                raise ValueError("Original mathematical source changed: " + path)
        elif (work is not None and old_path.is_relative_to(old_source)
              and (old_path.relative_to(old_source).parts[0] in {"multistage-source", "runtime-source"})):
            if digest(work / old_path.relative_to(old_source)) != expected:
                raise ValueError("Reconstructed scientific source differs: " + path)

    if work is not None:
        if (digest(port) != digest(physical_inputs["port"])
                or read(physical_inputs["profile"]) != profile
                or (chart is not None and digest(chart) != digest(physical_inputs["chart"]))):
            raise ValueError("New solve has different physical inputs")
    with np.load(accepted / raw["file"], allow_pickle=False) as z:
        arrays = {k: z[k].copy() for k in ("x", "y", "p", "pscale", "cubic_x", "cubic_c", "rms")}
    x = arrays["x"]
    if not (arrays["y"].shape == (3*modes+1,len(x)) and len(x) == raw["nodes"]
            and arrays["cubic_c"].shape == (4,len(x)-1,3*modes+1)
            and np.array_equal(x, arrays["cubic_x"]) and np.array_equal(arrays["p"], raw["parameters"])
            and np.max(arrays["rms"]) == raw["rms"]):
        raise ValueError("Incomplete accepted spline")
    with np.load(field, allow_pickle=False) as z:
        xx, yy, pp, scale = (z[k] for k in ("x", "y", "p", "pscale"))
        if not (xx.shape == (ptr["nodes"],) and xx[0] == 0 and xx[-1] == 1 and np.all(np.diff(xx)>0)
                and yy.shape == (3*modes+1,len(xx)) and pp.shape == (modes,) and ptr["parameters"] == modes
                and np.array_equal(scale, arrays["pscale"]) and np.array_equal(scale, pending_run["parameter_scales"])
                and all(np.isfinite(v).all() for v in (xx, yy, pp, scale))):
            raise ValueError("Incomplete pending nodal state")
    detail = dict(original_artifact=artifact, original_receipt=receipt_hash, anchor=anchor,
                  original_run=digest(original_file), original_field=raw["sha256"],
                  physical_field=original["physical_sha256"], pending=target,
                  pending_nodes=ptr["nodes"], pending_ordinal=ptr["checkpoint_ordinal"],
                  pending_field=ptr["sha256"], pending_accepted=False)
    return (anchor, original_file, arrays), field, target, physical_inputs["chart"], detail


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CASES)
    parser.add_argument("archive", type=Path)
    parser.add_argument("repo", type=Path)
    args = parser.parse_args()
    print(json.dumps(restore(args.case, args.archive, args.repo.resolve())[-1], allow_nan=False))
