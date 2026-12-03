"""Replay the real sealed trajectory import and measure the manufactured KKT predictor order."""
import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_tool(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_order(angle):
    from check_amplitude_phase_predictor_c813950b import EqualitySystem, model, phase, raw, stationary

    material, H, z = model()
    x, C, multiplier = stationary(material, H, z, angle)
    v, bordered = phase.derivative(material, H, angle, C, multiplier)
    rows = []
    for step in (1., .5, .25, .125, .0625):
        alpha = angle + step
        e, s = phase.directions(alpha)
        B = np.vstack((material.G, s @ material.A))
        target = np.r_[np.zeros(len(material.G)), -s @ material.q0]
        ray = EqualitySystem(material, B)
        row = {"step_deg": step}
        for name, trial in (("projection", x), ("phase_tangent", x + np.deg2rad(step)*v)):
            field = ray.fix(trial, target)
            error = float(np.max(np.abs(B @ field - target)))
            q = raw(material, H, z, field, alpha)
            assert q["control_C_mm"] > 0 and error < 1.e-12
            row[name] = dict(dual=q["orientation_kkt_dual_residual"], max_constraint_error=error)
            if rows:
                row[name]["observed_order"] = float(np.log2(rows[-1][name]["dual"]/row[name]["dual"]))
        rows.append(row)
    assert bordered < 1.e-10
    assert all(.9 < r["projection"]["observed_order"] < 1.1 and
               1.9 < r["phase_tangent"]["observed_order"] < 2.1 for r in rows[1:])
    return dict(kind="manufactured_open_ray", angle_deg=angle, bordered_relative_residual=bordered, rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("project", "frozen", "request", "parent-zip", "artifact-metadata", "out"):
        parser.add_argument("--"+name, required=True, type=Path)
    a = parser.parse_args()
    project, frozen, path = a.project.resolve(), a.frozen.resolve(), a.request.resolve()
    req = read(path)
    transition = read(project / req["phase_migration_path"])
    assert transition["schema"] == 1 and req["options"]["strict_zero_alias"] is True
    assert req["options"]["phase_tangent"] == "refresh"
    guard = load_tool("outer_artifact_guard", project/"scripts/amplitude_cycle_parent_artifact_c813950b.py")
    controller = load_tool("active_segment_controller", project/"scripts/amplitude_cycle_segment_c813950b.py")
    sys.path.insert(0, str(frozen/"scripts"))
    import amplitude_phase_migration_c813950b as migration
    from amplitude_exact_axes_bridge_c813950b import expected_metadata, identity
    for relative in (req["software_check_receipt"], req["strict_zero_qa_receipt"]):
        qa = read(project/relative)
        assert qa["status"] == "passed" and qa["test_source_commit"] == req["source_ref"]
        for record in qa["checks"]:
            assert record["passed"] and record["exit_code"] == 0
            assert record["entrypoint_sha256"] == digest(frozen/"scripts"/record["entrypoint"])
        for name, checksum in qa["script_sha256"].items():
            if (frozen/"scripts"/name).is_file():
                assert digest(frozen/"scripts"/name) == checksum
    with TemporaryDirectory() as tmp:
        root = Path(tmp)/"bundle"
        metadata = read(a.artifact_metadata)
        verification = guard.verify_extract(a.parent_zip, metadata.get("artifact", metadata), req, project, root)
        os.environ.update(TASK=str(project), CYCLE_CASE=req["case_id"], CYCLE_LEVEL=req["level"],
                          CYCLE_STEP=str(req["step_deg"]), CYCLE_OPTIONS=json.dumps(req["options"]),
                          RESUME_ID=req["resume_run_id"], SOURCE_REF=req["source_ref"],
                          Q151_LAUNCH_PARAMETER_PATH=str(path))
        os.environ.pop("GITHUB_ENV", None)
        controller.prepare(root)
        argv = controller.command(root, frozen, Path(tmp)/"cache")
        assert argv[argv.index("--phase-tangent")+1] == "refresh" and "--strict-zero-alias" in argv
        assert "--phase-parent-bundle" in argv and "--phase-migration-manifest" in argv
        parent = Path(argv[argv.index("--phase-parent-bundle")+1])
        original = read(parent/transition["parent_journal"])
        grid = expected_metadata(original)
        donor = project/req["grid_donor"]
        assert digest(donor) == req["grid_donor_sha256"]
        assert identity(grid) == transition["original_grid"] == identity(read(donor)["archived_metadata"])
        new_recipe = copy.deepcopy(original["recipe"])
        assert new_recipe["strict_zero_alias"] is True
        new_recipe.update(numerical_source_commit=req["source_ref"], phase_predictor=migration.descriptor("refresh"))
        for name in set(new_recipe["script_sha256"]) | set(migration.ADDED):
            new_recipe["script_sha256"][name] = digest(frozen/name)
        restored = migration.import_prefix(parent, root/"phase_migration.json", frozen, req["source_ref"], "refresh",
                                            new_recipe, migration.fingerprint(new_recipe), grid, root/"states")
        assert restored["steps"] == original["steps"] and restored["events"] == original["events"]
        assert restored["cursor"] == original["cursor"] and restored["numerical_source_transitions"][-1] == transition
        states = []
        for event in restored["steps"]:
            r = event["record"]
            field = root/"states"/r["state"]["file"]
            coefficients = np.load(field, allow_pickle=False)
            assert field.read_bytes() == (parent/"states"/field.name).read_bytes()
            assert digest(field) == r["state"]["sha256"] and coefficients.shape == (r["state"]["coefficients"],)
            assert np.isfinite(coefficients).all() and r["frame_proper"] and r["rigid_orbit_rank"] == 6
            polish = r["native_polish"]
            archived_S = float(r["native_readback"]["control_S_mm"])
            assert abs(archived_S) < 1.e-8 and r["constraint_inf"] < 1.e-8
            assert polish["native_stationarity_pass"] and r["native_readback"]["orientation_kkt_pass"]
            states.append(dict(alpha_deg=r["alpha_deg"], state_sha256=digest(field), coefficients=int(coefficients.size),
                               archived_S_mm=archived_S, archived_constraint_inf=r["constraint_inf"],
                               archived_initial_dual=polish["initial_native_dual"], archived_final_dual=polish["final_native_dual"],
                               correction_steps=len(polish["history"]), native_newton_directions=polish["native_newton_directions"]))
        verdict = dict(status="passed", request_sha256=digest(path), archive_sha256=digest(a.parent_zip),
                       parent_run_id=req["resume_run_id"], artifact_id=req["parent_artifact_id"],
                       original_segment_sha256=verification["segment_sha256"], old_source=transition["old_source"],
                       new_source=transition["new_source"], old_fingerprint=transition["old_fingerprint"],
                       new_fingerprint=restored["fingerprint"], prior_last_entry_sha256=transition["prior_last_entry_sha256"],
                       prior_last_state_sha256=transition["prior_last_state_sha256"], imported_states=states,
                       original_rule=identity(grid), actual_new_shell_step_computed=False,
                       predictor_order=check_order(states[-1]["alpha_deg"]))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(verdict, indent=2, allow_nan=False)+"\n")


if __name__=="__main__":
    main()
