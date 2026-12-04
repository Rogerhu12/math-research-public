"""Reproduce the measured 2.5-degree loading prefix and the one unfinished numerical iterate."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def point_parent(row):
    return {key: row[key] for key in ("index", "degree", "field", "node_contract", "document_sha256")}


def read_prefix(plan, run_path, archive_path, out):
    raw_run = run_path.read_bytes()
    require(sha(raw_run) == plan["manifest_sha256"], "Different Actions manifest")
    run = json.loads(raw_run)
    run_id, attempt, case, artifact, expected_digest = plan["producer"].split("/")
    require((str(run["run_id"]), str(run["attempt"]), run["case"], run["source_sha"]) ==
            (run_id, attempt, case, plan["source_commit"]), "Different producer")
    with archive_path.open("rb") as file:
        require(archive_path.stat().st_size == plan["archive_bytes"] and
                hashlib.file_digest(file, "sha256").hexdigest() == expected_digest, "Different artifact ZIP")
    with ZipFile(archive_path) as archive:
        def member(name):
            raw = archive.read(name)
            signed = run["outputs"][name]
            require(len(raw) == signed["bytes"] and sha(raw) == signed["sha256"], name)
            return raw

        def document(name):
            return json.loads(member(name))

        def field(record, key, payload):
            name = record["member"]
            require(record["npz_sha256"] == run["outputs"][name]["sha256"], name)
            with np.load(io.BytesIO(member(name)), allow_pickle=False) as npz:
                values = npz[key]
            require(values.shape == (3009,) and np.isfinite(values).all() and
                    sha(values.tobytes()) == payload == run["outputs"][name]["npy_raw_payload_sha256"][key + ".npy"], name)

        summary = document("path_summary.json")
        identity = document("history_identity.json")
        step = plan["step_deg"]
        rows = summary["actual_rows"]
        require(rows[0]["field"]["analytic_undeformed_A"] and summary["contract"] == identity["contract"] and
                [row["degree"] for row in rows] == [i * step for i in range(len(rows))] and
                rows[-1]["index"] == plan["last_accepted_index"] and not summary["full_control_history_complete"], "Prefix controls")
        table = []
        no_ratio = []
        outside = []
        largest = {}
        applicable = 0
        maximum_g = {"G3": 0.0, "G5": 0.0}
        for idx, row in enumerate(rows[1:], 1):
            path = row["document"]
            require(run["outputs"][path]["sha256"] == row["document_sha256"], path)
            point = document(path)
            prev = point_parent(rows[idx - 1])
            folder = str(Path(path).parent)
            progress = document(folder + "/progress.json")
            require(point["size"] == "H150" and point["h_mm"] == .6 and point["contract"] == summary["contract"] and
                    point["index"] == idx and point["control"] == {"degree": idx * step, "target_mm": None} and
                    point["actual_previous_parent"] == progress["actual_previous_parent"] == prev and
                    point["node_contract"] == progress["contract"] == row["node_contract"], path + " physical parent")
            state = row["field"]
            require(state == point["field"] == progress["field"], path + " field")
            field(state, "x", state["x_sha256"])
            witness = progress["sample_witness"]
            require(witness["x_sha256"] == state["x_sha256"] and sha(member(witness["file"])) == witness["sha256"], "Witness")
            line = {"index": idx, "degree": row["degree"], "x_sha256": state["x_sha256"],
                    "previous_x_sha256": prev["field"]["x_sha256"], "point_sha256": row["document_sha256"]}
            for rule in ("G3", "G5"):
                force = point[rule + "_force"]
                require(force["x_sha256"] == state["x_sha256"] and force["contract"] == point["node_contract"] and
                        document(str(Path(force["member"]).with_suffix(".json"))) == force, rule + " full source")
                field(force, "g", force["g_payload_sha256"])
                v = point[rule]
                require(v["constraint_pose_pass"] and v["stationarity_pass"] and
                        max(v["projected_inf"], v["old_L1_reference_projected_inf"]) <= v["stationarity_gate"], rule + " stationarity")
                line[rule + "_full_projected_inf"] = v["projected_inf"]
                line[rule + "_retained_projected_inf"] = v["old_L1_reference_projected_inf"]
                line[rule + "_gradient_sha256"] = force["g_payload_sha256"]
                maximum_g[rule] = max(maximum_g[rule], v["projected_inf"])
            require(point["source_stationarity_both"] and row["source_stationarity_both"], "Source point")
            values = point["source_quadrature"]["all_observables"]
            require(len(values) == 10 and values == row["source_quadrature"]["all_observables"], "Source observables")
            for key, check in values.items():
                a = point["G3"]
                coarse = max(a["quadrature_exterior_abs"], a["quadrature_interior_abs"]) if key == "maximum_surface_abs" else a[key]
                fine = point["G5"][key]
                delta = abs(coarse - fine)
                rel = delta / abs(fine) if fine else None
                require((coarse, fine, delta, rel) == (check["coarse"], check["fine"], check["absolute_difference"],
                                                    check["relative_to_abs_fine"]), key)
                line[key] = fine
                if rel is None:
                    require(check["passes_fine_2pct"] is None, key + " zero denominator")
                    no_ratio.append(dict(index=idx, degree=row["degree"], quantity=key, G3=coarse, G5=fine, absolute_difference=delta))
                else:
                    require(check["passes_fine_2pct"] == (rel <= .02), key + " original two-percent comparison")
                    applicable += 1
                    item = dict(index=idx, degree=row["degree"], quantity=key, relative_difference=rel, absolute_difference=delta)
                    if key not in largest or rel > largest[key]["relative_difference"]:
                        largest[key] = item
                    if not check["passes_fine_2pct"]:
                        outside.append(item)
            line["C_over_C0"] = point["G5"]["C_over_C0"]
            line["B_registered_rms_mm"] = point["G5"]["B_registered_rms_mm"]
            table.append(line)

        current_idx = len(rows)
        stop = summary["stop"]
        require(stop == {"index": current_idx, "status": "point_in_progress"} and
                document("incomplete.json")["status"] == "time_budget", "Time limit")
        folder = f"points/cycle_{current_idx:03d}/"
        pending = document(folder + "progress.json")
        cache = document(folder + "corrector_resume_cache.json")
        node = pending["field"]
        previous = point_parent(rows[-1])
        require(pending["original"]["physical_degree"] == current_idx * step and
                cache["owner"]["actual_previous_parent"] == pending["actual_previous_parent"] == previous and
                cache["owner"]["node_contract"] == pending["contract"] and
                node["x_sha256"] == cache["owner"]["physical_state_sha256"] == plan["unfinished_x_sha256"] and
                cache["iteration"] == node["iteration"] and pending["history"][-1]["iteration"] == cache["iteration"] and
                cache["has_BFGS_inverse"] and cache["execution"]["execution_entry_sha256"] == run["script_sha256"],
                "Unfinished parent, state and numeric cache")
        field(node, "x", node["x_sha256"])
        numeric = cache["array"]
        cache_name = folder + numeric["name"]
        require(run["outputs"][cache_name]["sha256"] == numeric["sha256"] and
                folder + "point_result.json" not in run["outputs"], "Numeric archive")
        with ZipFile(io.BytesIO(member(cache_name))) as binary:
            for key, shape in (("gradient", (3009,)), ("inverse", (3002, 3002))):
                name = key + ".npy"
                with binary.open(name) as arr:
                    require(np.lib.format.read_magic(arr) == (1, 0), name)
                    actual, fortran, dtype = np.lib.format.read_array_header_1_0(arr)
                    require(actual == shape and not fortran and dtype == np.dtype("float64"), name)
                    require(hashlib.file_digest(arr, "sha256").hexdigest() == numeric[key + "_sha256"] ==
                            run["outputs"][cache_name]["npy_raw_payload_sha256"][name], name)
    plateau = [line for line in table if 45 <= line["degree"] <= 135]
    selected = [line for line in table if line["degree"] in (40, 42.5, 45, 90, 135, 137.5, 140, 175)]
    report = {"source": plan["producer"], "run_manifest_sha256": plan["manifest_sha256"],
              "summary_sha256": run["outputs"]["path_summary.json"]["sha256"], "space": "H150, 0.6 mm, F5, 3009 physical coefficients",
              "outgoing_step_deg": step, "actual_controls_including_A": len(rows), "accepted_loaded_controls": len(table),
              "maximum_projected_residual": maximum_g, "adjacent_source_observables": {"defined": applicable, "outside_2pct": outside,
              "zero_fine_denominator": no_ratio, "largest_relative_difference_by_quantity": largest},
              "near_zero_amplitude": {"range_deg": [45, 135], "nodes": len(plateau),
                    "maximum_abs_C_mm": max(abs(v["C_mm"]) for v in plateau),
                    "maximum_abs_torque_Nm": max(abs(v["torque_Nm"]) for v in plateau),
                    "G5_energy_range_J": [min(v["total_J"] for v in plateau), max(v["total_J"] for v in plateau)],
                    "registered_B_rms_range_mm": [min(v["B_registered_rms_mm"] for v in plateau),
                                                  max(v["B_registered_rms_mm"] for v in plateau)]},
              "selected_nodes": selected, "last_accepted": previous, "next_control_deg": current_idx * step,
              "unfinished": {"field": node, "status": pending["status"], "latest": pending["history"][-1],
                             "source_layout": cache["owner"]["source_layout"], "cache": numeric},
              "return_traversed": False}
    out.mkdir(parents=True, exist_ok=True)
    stem = plan["result_stem"]
    (out / (stem + ".json")).write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    with (out / (stem + ".csv")).open("w", newline="") as dst:
        cols = list(table[0])
        writer = csv.DictWriter(dst, fieldnames=cols, lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    read_prefix(json.loads(args.plan.read_bytes()), args.manifest, args.archive, args.out)
