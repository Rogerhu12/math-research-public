"""Read ten stored terminal gradients at their original, independently signed fields."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

import numpy as np

from amplitude_H060_fixed_curve_archived_source_fields_4f20805d import (
    OriginalCase, archive_download, array_digest, content, field, file_digest, require)
from amplitude_fixed_curve_registered_source_gradients_4f20805d import signature, source_block


def read_json(base, path, digest):
    data = (base / path).read_bytes()
    require(sha256(data).hexdigest() == digest, "Different source: " + path)
    return json.loads(data)


def collect(base, archive, spec, summary):
    manifest = read_json(base, spec["original_manifest"], spec["manifest_sha256"])
    require(manifest["run_id"] == str(spec["run_id"]) and manifest["case"] == spec["case"]
            and manifest["source_sha"] == spec["source_commit"] and manifest["solver_step"] == "success",
            "Wrong original terminal producer")
    case = OriginalCase(archive, base, dict(run=spec["run_id"], case=spec["case"], manifest_sha256=spec["manifest_sha256"]))
    case.outputs = manifest["outputs"]
    source = json.loads(content(case, "source.json", spec["source_sha256"]))
    cal = spec["calibration_member"]
    content(case, cal, spec["calibration_sha256"])
    require(cal == "G5/calibration/" + spec["source_identity"] + "/first_block_validation.json" and
            case.outputs[cal]["sha256"] == spec["calibration_sha256"], "Different original G5 calibration")
    archive_record = next(v for v in summary["archives"] if v["archive"] == spec["archive_id"])
    shard = archive_record["shard"]
    require(archive_record["case"] == spec["case"] and archive_record["run"] == spec["run_id"] and
            archive_record["original_manifest_sha256"] == spec["manifest_sha256"] and
            archive_record["original_zip_sha256"] == spec["archive_sha256"] and
            shard["stored_complete_gradients"] == {"G3": 5, "G5": 0} and shard["fields"] == 5, "Different preserved fields")
    provenance, gradients = [], []
    for item in spec["fields"]:
        deg = item["degree"]
        idx = next(q for q in shard["source_indices"] if q["body"] == spec["body"] and q["degree"] == deg)
        path, sha = item["retained_index"]
        require(path.endswith("/" + idx["path"]) and sha == idx["sha256"], "Different retained field registration")
        registered = read_json(base, path, sha)
        require(len(registered) == 1, "Expected the original terminal field only")
        row = registered[0]
        member = "points/a" + str(deg) + "/connection.json"
        point = json.loads(content(case, member, item["connection_sha256"]))
        state = point["actual_corrected_state"]
        require(point["degree"] == deg and point["dual_source_stationarity"] and row["body"] == spec["body"]
                and row["i"] == 24 and row["degree"] == deg and row["G5"] is None and row["G3"] is not None
                and row["x_sha256"] == state["x_sha256"] == item["x_sha256"] and row["point_member"] == member
                and row["point_sha256"] == item["connection_sha256"]
                and point["original_i23"]["x_sha256"] == row["preceding_csv_x_sha256"]
                and point["state_storage_contract"] == row["contract"] and row["state_member"] == state["member"]
                and row["state_member_sha256"] == state["npz_sha256"], "Different measured field or parent")
        field(case, state["member"], state["npz_sha256"], row["x_sha256"], row["contract"], 2985)
        token = signature(dict(source=spec["source_identity"], recovered_x=row["x_sha256"], new_energy=True))
        block = "G5/" + token + "/source_block_556.npz"
        require(block == item["block_member"], "Wrong same-field source binding")
        old = case.outputs[block]
        raw_sha = old["npy_raw_payload_sha256"]
        require(old["bytes"] == item["block_bytes"] and old["sha256"] == item["block_sha256"] and
                raw_sha["gradient.npy"] == item["gradient_sha256"] and raw_sha["energy.npy"] == item["energy_payload_sha256"],
                "Different original source member")
        observed = point["source_G5"]
        signed_energy = np.array([observed["membrane_J"], observed["bending_J"]], dtype="<f8")
        require(array_digest(signed_energy) == raw_sha["energy.npy"], "Different signed terminal energy")
        found = source_block(case, "G5", token, 556, observed)
        require(found is not None, "Original complete G5 cursor was not found")
        g, evidence = found
        require(evidence["member"] == block and evidence["member_sha256"] == old["sha256"] and
                evidence["gradient_sha256"] == item["gradient_sha256"] and len(g) == 2985,
                "The recovered G5 vector differs from the original registration")
        gradients.append(g)
        provenance.append(dict(body=spec["body"], degree=deg, control_index=24, x_sha256=row["x_sha256"],
            retained_shard=shard["numerical"], retained_shard_sha256=shard["sha256"], retained_shard_row=row["shard_row"],
            measured_i23_parent_sha256=row["preceding_csv_x_sha256"], connection_sha256=item["connection_sha256"],
            common_zero_x_sha256=source["actual_common"]["common_field"]["x_sha256"], source_identity=spec["source_identity"],
            projected_inf=observed["projected_inf"], membrane_J=observed["membrane_J"], bending_J=observed["bending_J"],
            source=evidence, original_archive_id=spec["archive_id"]))
    return provenance, gradients


def run(a):
    plan = read_json(a.base, a.plan, a.sha256)
    summary = read_json(a.base, *plan["preserved_state_summary"])
    require(summary["actual_fields"] == 625 and summary["complete"] is False and len(summary["issues"]) == 10,
            "Different original array-preservation run")
    for relative, digest in plan["readers"].items():
        require(file_digest(a.base / relative) == digest, "Different original source reader")
    provenance, gradients = [], []
    a.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for spec in plan["archives"]:
            z = Path(tmp) / (str(spec["archive_id"]) + ".zip")
            archive_download(spec, z)
            with ZipFile(z) as original:
                rows, forces = collect(a.base, original, spec, summary)
            provenance.extend(rows)
            gradients.extend(forces)
            z.unlink()
    require(len(provenance) == 10 and len({(r["body"], r["degree"]) for r in provenance}) == 10,
            "Different ten endpoints")
    binary = a.out / "ten_original_terminal_G5_gradients.npz"
    np.savez_compressed(binary, G5=np.stack(gradients), body=np.array([v["body"] for v in provenance]),
                        degree=np.array([v["degree"] for v in provenance]),
                        x_sha256=np.array([v["x_sha256"] for v in provenance]))
    result = dict(schema="q151-ten-original-terminal-G5-gradients-v1", original_numerical_archive=plan["prior_numerical_archive"],
                  original_G5_before=610, additional_same_x_G5=10, original_G5_total=620, original_G3_total=25,
                  original_coefficient_controls=625, analytic_natural_A=5, new_equilibria=0, new_source_integrations=0,
                  numerical_member=binary.name, numerical_bytes=binary.stat().st_size, numerical_sha256=file_digest(binary),
                  fields=provenance)
    (a.out / "measured_ten_terminal_G5_source_gradients.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--plan", required=True)
    p.add_argument("--sha256", required=True)
    p.add_argument("--out", required=True, type=Path)
    run(p.parse_args())
