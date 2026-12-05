"""Follow the measured 45-degree well/saddle pair with its own 48-ring material model."""
import inspect
import json
import zipfile
from pathlib import Path
from types import SimpleNamespace

import fold_a45_h00285_connected_root_inputs_4f20805d as inputs
import fold_a90_connected_pair_actual_center_4f20805d as center
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive_reader

section, branch, radial, require = inputs.section, inputs.branch, inputs.radial, inputs.require


def paired_evidence(a, plan, temporary):
    formal = inputs.checked(a, plan["pair"])
    registration = formal["readback"]
    require(registration["source_commit"] == plan["readback_source_commit"]
            and registration["archive_sha256"] == plan["readback_archive_sha256"]
            and radial.sha(a.base / registration["entry"]) == registration["entry_sha256"]
            and radial.sha(a.base / registration["plan"]) == registration["plan_sha256"],
            "Different numerical archive reader or source registration")
    path = temporary / "accepted-pair.zip"
    archive_reader.archive_download(registration, path)
    with zipfile.ZipFile(path) as archive:
        data = archive.read(registration["member"])
        actual = json.loads(data)
        require(actual["source_status"] == formal["source_status"]
                and actual["paired_barrier"] == formal["paired_barrier"]
                and len(actual["steps"]) == formal["number_of_continuation_records"]
                and actual["archive_sha256"] == formal["archive_sha256"]
                and actual["common_middle_field"] == formal["common_middle_field"]
                and actual["h_mm"] == formal["h_mm"] and actual["angle_deg"] == formal["angle_deg"]
                and actual["well_receipt"] == formal["minimum_document"],
                "Changed published pair or common middle field")
        for name, expected in actual["members"].items():
            member = archive.read("original_" + name)
            require(len(member) == expected["bytes"] and archive_reader.digest(member) == expected["sha256"],
                    "Changed source member recovered from the original 45-degree calculation")
        root = json.loads(archive.read("original_connected_root.json"))
        seed = json.loads(archive.read("original_connected_seed.json"))
        require(root["qualified_root"]["actual_G5_checkpoint"] in
                {s.get("G5_state_sha256") for s in actual["steps"] if s.get("accepted")}
                and seed["prior_h_C"]["G5"]["state_sha256"] == plan["seed_state"]
                and seed["actual_G5_full_tangent"]["H_sha256"] == plan["seed_H_sha256"],
                "Different stationary saddle or interior tangent")
    radial.save(a.out / "paired_source_replay.json", dict(
        archive_sha256=registration["archive_sha256"], member=registration["member"],
        member_sha256=archive_reader.digest(data), original_numerical_archive=actual["archive_sha256"],
        actual_middle=seed["prior_h_C"]["G5"], actual_bracket_mm=actual["same_branch_opposite_sign_bracket_mm"],
        original_source_members=actual["members"], measured_barrier=actual["paired_barrier"]))
    return actual


def source_frame(a, plan, temporary):
    reported = paired_evidence(a, plan, temporary)
    pair = reported.get("paired_barrier")
    require(reported["source_status"] == "solved_on_traced_finite_material_branch"
            and reported["angle_deg"] == 45 and reported["h_mm"] == .00285
            and reported["archive_sha256"] == plan["saddle_zip_sha256"]
            and pair is not None and pair["saddle_C_mm"] < plan["seed_C_mm"] < pair["minimum_C_mm"]
            and all(rule["delta_U_J"] > 0 and rule["saddle_k_N_per_mm"] < 0 < rule["minimum_k_N_per_mm"]
                    for rule in pair["by_rule"].values()),
            "The measured local pair does not bracket this registered middle field")
    original = inputs.checked(a, plan["connected_minimum_plan"])
    require(original["role"] == "minimum"
            and all(radial.sha(a.base / k) == v for k,v in original["operators"].items()),
            "Changed finite material operator")
    collected = {}
    def direction(index, state, setup):
        observation = state["m"]["latest_observation"]
        require(state["m"]["order"] == 5 and observation["x_sha256"] == radial.digest(state["x"])
                and state["m"]["source_block_coverage"]["full_section"]["completed_blocks"] == 556,
                "Different fixed-amplitude source tangent")
        vectors = center.responses(index, state, setup)
        collected["vectors"] = vectors
        return vectors[0], vectors[2]
    recover = branch.bound(inputs.recover, direction=direction)
    setup, registration, seed, _ = recover(a, original, temporary)
    require(seed["sha"] == plan["seed_state"] and seed["m"]["x_sha256"] == reported["common_middle_field"]
            and seed["m"]["C_mm"] == plan["seed_C_mm"] and seed["m"]["h_mm"] == reported["h_mm"]
            and collected["vectors"][2]["H_sha256"] == plan["seed_H_sha256"]
            and registration["natural_h_mm"] == .034 and a.angle == 45
            and setup[4].shape == (3744,3736), "Changed actual 45-degree center")
    original_seed = dict(source=seed["member"], source_G5_state=seed["sha"],
        field_sha256=seed["m"]["x_sha256"], C_mm=seed["m"]["C_mm"], h_mm=seed["m"]["h_mm"],
        full_tangent=collected["vectors"][2], previously_measured_reaction=seed["summary"]["by_rule"]["G5"],
        field_hessian_recomputed=False)
    a.measured_fold_seed = (seed, collected["vectors"], original_seed)
    return setup, registration


def restored_seed(a, plan, temporary, setup):
    value = a.measured_fold_seed
    del a.measured_fold_seed
    return value


def main():
    original = inspect.getsource(center.run)
    fixed_angle = "K=65,M=9,angle_deg=90,native_grid=raw"
    require(original.count(fixed_angle) == 1, "The registered fixed-angle source has changed")
    configured = original.replace(fixed_angle, "K=65,M=9,angle_deg=a.angle,native_grid=raw")
    solver = branch.bound(center.roots.make_section_solver, section=section, branch=branch)
    source = dict(center.run.__globals__, __file__=__file__, frame=source_frame, seed=restored_seed,
                  roots=SimpleNamespace(make_section_solver=solver), section=section, branch=branch)
    exec(compile(configured, __file__+"::measured_fold", "exec"), source)
    solve = source["run"]

    def solve_with_readback(a, plan, temporary):
        try:
            return solve(a, plan, temporary)
        finally:
            result = a.out / "connected_fold.json"
            if result.is_file():
                raw = result.read_bytes()
                record = json.loads(raw)
                keys = ("order","h_mm","C_mm","r_N","relaxed_r_N","k_N_per_mm","dr_dh_N_per_mm",
                        "dk_dC_N_per_mm2","dk_dh_N_per_mm2","fixed_lambda_min","section_g_inf",
                        "source_force_error_N","linear_h_C_resolution_mm","npz_sha256","x_sha256")
                def public(row):
                    return {k: row[k] for k in keys if k in row}
                report = {k: record[k] for k in ("status","local_fold_h_mm","local_source_linear_h_envelope_mm",
                          "source_h_relative_difference","source_h_pass_2pct","converged_critical_h_mm",
                          "displacement_space_convergence_verified","side_validation_complete") if k in record}
                report.update(connected_fold_sha256=archive_reader.digest(raw), connected_fold_bytes=len(raw),
                              centers={k: public(row) for k,row in record["measured_centers"].items()},
                              last_trial=public(record["trials"][-1]) if record["trials"] else None)
                print("measured_fold_summary " + json.dumps(report, separators=(",",":"), allow_nan=False),flush=True)
    branch.bound(branch.main, __file__=__file__, run=solve_with_readback)()


if __name__ == "__main__":
    main()
