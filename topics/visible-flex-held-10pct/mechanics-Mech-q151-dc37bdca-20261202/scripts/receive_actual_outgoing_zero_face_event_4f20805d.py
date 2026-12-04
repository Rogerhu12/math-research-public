"""Read a signed fixed-amplitude correction and its two one-sided stability assessments."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np


def require(value, name):
    if not value:
        raise ValueError(name)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def registered_file(path, digest):
    data = path.read_bytes()
    require(sha(data) == digest, path)
    return json.loads(data)


def signed_member(archive, outputs, name):
    record = outputs[name]
    data = archive.read(name)
    require(len(data) == record["bytes"] and sha(data) == record["sha256"], name)
    return data


def signed_arrays(archive, outputs, name, digest):
    require(outputs[name]["sha256"] == digest, name)
    expected = outputs[name]["npy_raw_payload_sha256"]
    with np.load(io.BytesIO(signed_member(archive, outputs, name)), allow_pickle=False) as bundle:
        arrays = {key: bundle[key] for key in bundle.files}
    require({key + ".npy": sha(value.tobytes(order="C")) for key, value in arrays.items()} == expected, name)
    return arrays


def check_prior(base, registration, event):
    path = Path(registration["prior_manifest_path"])
    run = registered_file(base / path, registration["prior_manifest_sha256"])
    src = event["source_ancestry"]["stopped_point"]
    require(run["source_sha"] == src["producer_revision"] and
            registration["prior_manifest_sha256"] == src["manifest_sha256"], "previous source")
    require(src["producer"].split("/")[:3] == [str(run["run_id"]), str(run["attempt"]), run["case"]], "previous producer")
    docs = []
    for key in ("prior", "document", "progress"):
        name = src[key]
        digest = src["signed_inputs"][name]
        require(run["outputs"][name]["sha256"] == digest, name)
        docs.append(registered_file(base / path.parent / "output" / name, digest))
    previous, stopped, progress = docs
    require(previous["source_stationarity_both"] and not stopped["source_stationarity_both"], "source history")
    parent = event["source_ancestry"]["accepted_previous"]
    require(parent == stopped["actual_previous_parent"] == progress["actual_previous_parent"], "previous state")
    require(parent["field"] == previous["field"] and previous["node_contract"] == parent["node_contract"], "parent field")
    require(parent["degree"] == previous["degree"] and parent["document_sha256"] == src["signed_inputs"][src["prior"]], "parent control")
    require(stopped["field"] == progress["field"] == event["incoming_stopped_field"], "stopped field")
    require(stopped["contract"] == previous["contract"] == event["old_path_contract"] and
            stopped["degree"] == event["degree"], "incoming history")
    return {"accepted_previous": parent, "initial_point_document": src,
            "stopped_field": stopped["field"], "initial_G3_projected_inf": stopped["G3"]["projected_inf"],
            "initial_G5_projected_inf": stopped["G5"]["projected_inf"], "initial_status": stopped["G3_status"]}


def read_rule(archive, outputs, event, identity, label, x_sha):
    row = event["source"][label]
    ref = row["gradient"]
    require(ref["x_sha256"] == x_sha and ref["contract"] == event["event_contract"], label + " source field")
    require(ref == json.loads(signed_member(archive, outputs, ref["member"][:-4] + ".json")), label + " source record")
    g = signed_arrays(archive, outputs, ref["member"], ref["npz_sha256"])["g"]
    require(g.shape == (event["physical_coefficients"],) and sha(g.tobytes()) == ref["g_payload_sha256"] and
            np.isfinite(g).all(), label + " source gradient")
    fixed, phase = row["fixed"], row["phase_only"]
    require(row["face_pass"] and row["one_sided_KKT_pass"] and fixed["stationarity_pass"] and phase["stationarity_pass"] and
            row["radial"]["phase_projected_KKT_inf"] <= phase["stationarity_gate"], label + " equilibrium")
    detail = event["tangents"][label]
    name = detail["document"]
    require(outputs[name]["sha256"] == detail["sha256"], name)
    tangent = json.loads(signed_member(archive, outputs, name))
    base = str(Path(name).parent) + "/"
    npz_name = base + "complete_spectrum.npz"
    spectrum = json.loads(signed_member(archive, outputs, base + "complete_spectrum.json"))
    require(all(tangent["spectrum"].get(k) == v for k, v in spectrum.items()), label + " spectrum record")
    binding = spectrum["binding"]
    require(tangent["complete"] and spectrum["all_modes"] and binding["x_sha256"] == tangent["x_sha256"] == x_sha and
            binding["H0_sha256"] == identity["natural_reference_sha256"] and
            binding["H_sha256"] == tangent["assembly"]["symmetric_H_sha256"] and
            binding["case"] == tangent["section"] == "fixed_S_free_C_linear_span", label + " operator binding")
    block = tangent["source_blocks"]["full_section"]
    idx_name = base + "states/blocks/full_section/index.json"
    idx = json.loads(signed_member(archive, outputs, idx_name))
    require(outputs[idx_name]["sha256"] == block["index_sha256"] and idx["contract_sha256"] == block["contract_sha256"] and
            idx["completed"] == idx["total"] == block["completed_blocks"] == tangent["assembly"]["source_blocks"], label + " source cursor")
    arrays = signed_arrays(archive, outputs, npz_name, spectrum["npz_sha256"])
    eig = arrays["eigenvalues"]
    n = event["physical_coefficients"]
    require(eig.shape == (binding["dimension"],) and eig.size == n - 7 and
            arrays["gauge"].shape == (6, n) and arrays["control"].shape == (1, n) and
            arrays["lowest_physical_dx"].shape == (n,), label + " section dimension")
    require(np.isfinite(eig).all() and np.all(np.diff(eig) >= 0) and eig[0] > 0 and
            eig[0] == tangent["lambda_min"] == detail["lambda_min"] and eig[-1] == tangent["lambda_max"] and
            detail["classification"] == tangent["inertia_class"] == "positive" and
            tangent["negative_count"] == tangent["unresolved_count"] == 0, label + " eigenvalues")
    require(detail["released_C"] == tangent["released_C"] and identity["rules"][0 if label == "G3" else 1] == tangent["rule"], label + " release")
    return {"fixed_C_and_S": fixed, "fixed_S_one_sided_C": phase, "radial_virtual_work": row["radial"],
            "gradient": ref, "complete_section_spectrum": {"dimension": int(eig.size), "lambda_min": float(eig[0]),
            "lambda_max": float(eig[-1]), "completed_source_blocks": idx["completed"], "index_sha256": block["index_sha256"],
            "spectrum": spectrum, "tangent_document": name, "tangent_document_sha256": detail["sha256"],
            "released_C": tangent["released_C"]}}


def receive(base, registration, zip_path):
    run = registered_file(base / registration["event_manifest_path"], registration["event_manifest_sha256"])
    require(run["source_sha"] == registration["source_revision"] and run["solver_step"] == "success", "event producer")
    require(zip_path.stat().st_size == registration["archive_bytes"], "archive size")
    with zip_path.open("rb") as source:
        require(hashlib.file_digest(source, "sha256").hexdigest() == registration["archive_sha256"], "archive SHA-256")
    outputs = run["outputs"]
    with ZipFile(zip_path) as archive:
        event = json.loads(signed_member(archive, outputs, "boundary_event.json"))
        identity = json.loads(signed_member(archive, outputs, "boundary_identity.json"))
        progress = json.loads(signed_member(archive, outputs, "event/progress.json"))
        require(event["processing_complete"] and not event["complete_history_advanced"] and
                not event["exact_location_at_boundary_certified"] and not event["adjacent_phase_evolution_or_hysteresis_inferred"], "scope")
        require(all(event[k] == registration[k] for k in ("body_size", "h_mm", "degree")) and
                identity["size"] == event["body_size"] and identity["h_mm"] == event["h_mm"], "physical case")
        prior = check_prior(base, registration, event)
        require(identity["input_field"] == event["incoming_stopped_field"] and identity["history_contract"] == event["old_path_contract"] and
                progress["initial_projected_start_sha256"] == prior["stopped_field"]["x_sha256"] and
                progress["actual_previous_parent"] == prior["accepted_previous"], "incoming actual state")
        field = event["corrected_field"]
        x_sha = field["x_sha256"]
        state = signed_arrays(archive, outputs, field["member"], field["npz_sha256"])
        require(field == progress["field"] and x_sha == sha(state["x"].tobytes()) and
                str(state["contract"].item()) == progress["contract"] == event["event_contract"] and
                int(state["iteration"].item()) == field["iteration"] == event["correction_steps"], "corrected field")
        wit = event["corrected_witness"]
        witness = signed_arrays(archive, outputs, wit["file"], wit["sha256"])
        require(wit["x_sha256"] == x_sha and witness["jets"].shape[0] == 6 and witness["pose"].shape == (6,), "corrected witness")
        sources = {rule: read_rule(archive, outputs, event, identity, rule, x_sha) for rule in ("G3", "G5")}
        comparisons = {kind: event["source_quadrature_" + kind] for kind in ("fixed", "phase")}
        for kind, measures in comparisons.items():
            require(all(v["passes_fine_2pct"] for v in measures["all_observables"].values()) and
                    measures["each_physical_face_2pct"] and measures["energy_force_amplitude_2pct"], kind + " quadrature")
    return {"registration": registration, "run_id": run["run_id"], "attempt": run["attempt"], "case": run["case"],
            "prior": prior, "event_contract": event["event_contract"], "constraint": event["constraint"],
            "released_constraint": event["released_phase_constraint"], "corrected_field": field, "corrected_witness": wit,
            "dimensions_full_and_retained": event["full_and_retained_dimensions"], "sources": sources, "source_quadrature": comparisons,
            "event_status": event["status"], "boundary_position_exact": event["exact_location_at_boundary_certified"],
            "chronology_advanced_by_this_event": event["complete_history_advanced"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, required=True, help="engineering directory with the archived run manifests and earlier points")
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result = receive(args.base, json.loads(args.plan.read_bytes()), args.archive)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
