"""Read the D150 zero-amplitude correction, complete spectra and physical control replay."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import receive_actual_outgoing_zero_face_event_4f20805d as reception


def read_event(base, plan, zip_path):
    require = reception.require
    manifest = reception.registered_file(base / plan["event_manifest_path"], plan["event_manifest_sha256"])
    require(manifest["run_id"] == plan["run_id"] and manifest["source_sha"] == plan["source_revision"]
            and manifest["solver_step"] == "success" and manifest["script_sha256"] == plan["entry_sha256"],
            "D150 event producer")
    require(zip_path.stat().st_size == plan["archive_bytes"], "D150 archive length")
    with zip_path.open("rb") as stream:
        require(hashlib.file_digest(stream, "sha256").hexdigest() == plan["archive_sha256"], "D150 archive hash")
    outputs = manifest["outputs"]
    with ZipFile(zip_path) as archive:
        def document(name):
            return json.loads(reception.signed_member(archive, outputs, name))

        event = document("boundary_event.json")
        identity = document("boundary_identity.json")
        progress = document("event/progress.json")
        model = document("D150_parent_source.json")
        control = document("D150_complete_control_replay.json")
        previous_replay = document("D150_original_40_45_control_replay.json")
        require(model["own_D150_natural_A_ancestry"] and model["size"] == event["body_size"] == identity["size"] == "D150"
                and model["h_mm"] == event["h_mm"] == identity["h_mm"] == 0.6
                and model["scale"] == identity["scale"] and 0 < model["scale"] < 1
                and identity["target_reference_contract"] == model["target_reference_contract"]
                and identity["natural_reference_sha256"] == model["target_thickness_references"]["full"]["assessment"]["complete_natural_reference_sha256"],
                "D150 geometry and natural tensor")
        require(event["degree"] == 45 and event["processing_complete"] and event["both_source_sections_positive"]
                and not event["complete_history_advanced"] and not event["exact_location_at_boundary_certified"]
                and not event["adjacent_phase_evolution_or_hysteresis_inferred"], "D150 event scope")
        require(control["complete_control_replay_passed"] and not control["original_historical_mapping_overwritten"]
                and control["reconstruction_maximum_abs_column_difference"] <= control["physical_control_row_gate"]
                and (control["full_columns"],control["retained_columns"]) == (3009,2985)
                and [s["degree"] for s in control["signed_historical_rows"]] == [5,45]
                and control["new_source_integrations"] == control["new_natural_factorizations"] == 0,
                "material control replay")
        chart = reception.signed_arrays(archive, outputs, control["array_member"], control["array_sha256"])
        for key, dim in (("full",3009),("retained",2985)):
            rows = chart["current_" + key]
            reference = control["contractions"]["D_" + key]
            require(rows.shape == (2,dim) and reception.sha(rows.tobytes()) == reference["current_control_sha256"]
                    and np.max(abs(chart["independent_" + key] - rows)) <= control["physical_control_row_gate"],
                    "complete D150 material columns")
        prior = reception.check_prior(base, plan, event)
        require(progress["contract"] == event["event_contract"]
                and identity["input_field"] == event["incoming_stopped_field"]
                and progress["initial_projected_start_sha256"] == prior["stopped_field"]["x_sha256"]
                and progress["actual_previous_parent"] == prior["accepted_previous"]
                and identity["parent_node"] == progress["original"]["incoming"], "original D history")
        old_manifest = reception.registered_file(base / plan["prior_manifest_path"], plan["prior_manifest_sha256"])
        old_folder = (base / plan["prior_manifest_path"]).parent / "output"
        doc40 = reception.registered_file(old_folder / "points/cycle_008/point_result.json",
                                          prior["accepted_previous"]["document_sha256"])
        degree35 = doc40["actual_previous_parent"]
        src35 = "points/cycle_007/point_result.json"
        require(degree35["degree"] == 35 and degree35["index"] == 7
                and old_manifest["outputs"][src35]["sha256"] == degree35["document_sha256"], "D150 at 35 degrees")
        doc35 = reception.registered_file(old_folder / src35, degree35["document_sha256"])
        require(doc35["source_stationarity_both"] and doc35["field"] == degree35["field"]
                and doc35["node_contract"] == degree35["node_contract"], "previous converged field")
        require(previous_replay["manifest_sha256"] == plan["prior_manifest_sha256"]
                and previous_replay["new_source_integrations"] == previous_replay["new_equilibrium_steps"] == 0,
                "actual D control replay")
        for row, deg, field, stationary in zip(previous_replay["states"], [40,45],
                [prior["accepted_previous"]["field"],prior["stopped_field"]], [True,False], strict=True):
            require(row["degree"] == deg and row["field"] == field
                    and all(s["stationarity_pass"] == stationary for s in row["readings"].values()),
                    "actual force and row replay")
            for reading in row["readings"].values():
                for value in reading["values"].values():
                    if value.get("not_applicable"):
                        require(value["current"] is None and value["original"] is None, "free control")
                    else:
                        require(value["absolute_difference"] <= value["original_absolute_gate"], "old physical quantity")
        field = event["corrected_field"]
        witness = event["corrected_witness"]
        state = reception.signed_arrays(archive, outputs, field["member"], field["npz_sha256"])
        measured = reception.signed_arrays(archive, outputs, witness["file"], witness["sha256"])
        require(field == progress["field"] and witness == progress["sample_witness"]
                and field["x_sha256"] == witness["x_sha256"] == reception.sha(state["x"].tobytes())
                and state["x"].shape == (event["physical_coefficients"],)
                and str(state["contract"].item()) == event["event_contract"]
                and int(state["iteration"].item()) == event["correction_steps"] == field["iteration"]
                and measured["jets"].shape[0] == 6 and measured["pose"].shape == (6,), "corrected field")
        rules = {rule: reception.read_rule(archive, outputs, event, identity, rule, field["x_sha256"])
                 for rule in ("G3","G5")}
        comparisons = {kind: event["source_quadrature_" + kind] for kind in ("fixed","phase")}
        for result in comparisons.values():
            require(all(v["passes_fine_2pct"] for v in result["all_observables"].values())
                    and result["each_physical_face_2pct"] and result["energy_force_amplitude_2pct"],
                    "two-source face and response comparison")
    return dict(registration=plan, prior_35=degree35, prior=prior, corrected_field=field,
                corrected_witness=witness, physical_ancestry=dict(size=model["size"],h_mm=model["h_mm"],
                scale=model["scale"],target_reference_contract=model["target_reference_contract"],
                full_natural_tensor_sha256=identity["natural_reference_sha256"]),
                old_40_45_replay_sha256=outputs["D150_original_40_45_control_replay.json"]["sha256"],
                control_rows_sha256=control["array_sha256"], maximum_material_column_reconstruction_error=
                control["reconstruction_maximum_abs_column_difference"], event_contract=event["event_contract"],
                rules=rules, source_quadrature=comparisons, status=event["status"],
                exact_location_at_boundary_certified=event["exact_location_at_boundary_certified"],
                history_advanced_by_this_event=event["complete_history_advanced"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("base","plan","archive","out"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    result = read_event(args.base, json.loads(args.plan.read_bytes()), args.archive)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False) + "\n",encoding="utf-8")
