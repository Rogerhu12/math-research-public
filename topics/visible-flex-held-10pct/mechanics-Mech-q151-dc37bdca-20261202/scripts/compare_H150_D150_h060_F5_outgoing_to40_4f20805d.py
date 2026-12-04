"""Compare independently continued H150 and D150 shells at equal thickness and angle."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

METRICS = {
    "C_mm": "mm", "C_over_C0": "1", "total_J": "J", "membrane_J": "J",
    "bending_J": "J", "torque_Nm": "N m", "S_constraint_reaction_N": "N",
    "membrane_peak_abs": "1", "exterior_peak_abs": "1", "interior_peak_abs": "1",
    "maximum_surface_abs": "1",
}
POINT_KEYS = {"membrane_peak_abs": "quadrature_mid_abs", "exterior_peak_abs": "quadrature_exterior_abs",
              "interior_peak_abs": "quadrature_interior_abs"}


def checked(condition, message):
    if not condition:
        raise ValueError(message)


def signed(path, expected):
    data = path.read_bytes()
    checked(hashlib.sha256(data).hexdigest() == expected, f"Changed source: {path}")
    return json.loads(data)


def verify_parent(point, parent, first_h):
    prev = point["actual_previous_parent"]
    if first_h:
        checked(prev["actual_natural_A_ancestry_preserved"] and not prev["old_coefficient_candidate_imported"]
                and prev["natural_A_x_sha256"] == parent["field"]["x_sha256"], "Changed H150 first predecessor")
    else:
        for key in ("index", "degree", "field", "node_contract", "document_sha256"):
            checked(parent[key] == prev[key], "Changed predecessor " + key)


def read_size(base, name, spec):
    directory = base / spec["folder"]
    manifest = signed(directory / "run.json", spec["run_sha256"])
    members = manifest["outputs"]
    for member, key in (("history_identity.json", "identity_sha256"), ("path_summary.json", "summary_sha256")):
        checked(members[member]["sha256"] == spec[key], "Changed producer register")
    path = signed(directory / "output/path_summary.json", spec["summary_sha256"])
    ident = signed(directory / "output/history_identity.json", spec["identity_sha256"])
    scale = 1.0 if name == "H150" else ident["scale"]
    checked(path["contract"] == ident["contract"] and ident["h_mm"] == 0.6
            and (name == "H150" or ident["size"] == "D150" and 0 < scale < 1), "Changed physical identity")
    rows = path["actual_rows"]
    checked(len(rows) == path["completed_points"] == 9 and all(row["degree"] == 5 * i
            and row["index"] == i and row["leg"] == "out" for i, row in enumerate(rows)), "Incomplete prefix")
    start = rows[0]
    checked(start["field"]["analytic_undeformed_A"] and start["C_over_C0"] == 1 and start["total_J"] == 0,
            "Missing natural reference")
    points = []
    values = [{key: (0.0 if key == "S_constraint_reaction_N" else start[key]) for key in METRICS}]
    for index, row in enumerate(rows[1:], 1):
        checked(members[row["document"]]["sha256"] == row["document_sha256"], "Changed node document")
        node = signed(directory / "output" / row["document"], row["document_sha256"])
        verify_parent(node, rows[index - 1], name == "H150" and index == 1)
        field = row["field"]
        source = members[field["member"]]
        checked(node["field"] == field and node["node_contract"] == row["node_contract"]
                and source["sha256"] == field["npz_sha256"]
                and source["npy_raw_payload_sha256"]["x.npy"] == field["x_sha256"], "Changed state pointer")
        checked(node["size"] == name and node["scale"] == scale and node["h_mm"] == 0.6
                and node["n_coeff"] == 3009 and node["control"] == {"degree": row["degree"], "target_mm": None}
                and node["C0_mm"] == start["C_mm"] and row["source_stationarity_both"] and node["source_stationarity_both"],
                "Changed material, control or status")
        for order in ("G3", "G5"):
            stage = node[order]
            checked(stage["stationarity_pass"] and stage["constraint_pose_pass"] and
                    max(stage["projected_inf"], stage["old_L1_reference_projected_inf"]) <= 2e-5,
                    "Unqualified source gradient")
        nq = node["source_quadrature"]
        checked(nq == row["source_quadrature"] and all(x["passes_fine_2pct"] for x in nq["all_observables"].values()),
                "Unqualified source quadrature")
        v = {key: row[key] for key in METRICS if key != "S_constraint_reaction_N"}
        v["S_constraint_reaction_N"] = node["G5"]["S_constraint_reaction_N"]
        for key, val in v.items():
            if key == "C_over_C0":
                checked(abs(val - node["G5"]["C_mm"]/node["C0_mm"]) < 1e-12, "Different normalization")
            else:
                src = POINT_KEYS.get(key, key)
                checked(val == nq["all_observables"][src]["fine"], "Changed G5 value: " + key)
        values.append(v)
        points.append({"deg": row["degree"], "node": row["document"], "document_sha256": row["document_sha256"],
                       "x_sha256": field["x_sha256"], "previous_x_sha256": rows[index - 1]["field"]["x_sha256"],
                       "G3_g_inf": node["G3"]["projected_inf"], "G5_g_inf": node["G5"]["projected_inf"]})
    stop = path["stop"]
    rejected = signed(directory / "output" / stop["document"], stop["document_sha256"])
    verify_parent(rejected, rows[-1], False)
    checked(members[stop["document"]]["sha256"] == stop["document_sha256"] and stop["index"] == 9 and
            rejected["degree"] == 45 and not rejected["source_stationarity_both"] and
            not stop["G3_valid"] and not stop["G5_valid"], "Changed 45-degree termination")
    return values, {"case": manifest["case"], "producer_commit": manifest["source_sha"], "run": manifest["run_id"],
                    "length_scale": scale, "h_mm": ident["h_mm"], "C0_mm": start["C_mm"], "actual_nodes": points,
                    "original_45_degree_stop": {"status": stop["G3_status"], "x_sha256": rejected["field"]["x_sha256"],
                        "G3_g_inf": rejected["G3"]["projected_inf"], "G5_g_inf": rejected["G5"]["projected_inf"]}}



def mapped_trial_energies(base, dspec, h_rows, d_rows, scale):
    directory = base / dspec["folder"]
    name, checksum = dspec["homothety_member"], dspec["homothety_sha256"]
    manifest = signed(directory / "run.json", dspec["run_sha256"])
    checked(manifest["outputs"][name]["sha256"] == checksum, "Changed D150 homothety register")
    observation = signed(directory / "output" / name, checksum)["physical_observations"]
    checked(observation["scale"] == scale and observation["h_mm"] == 0.6
            and observation["equivalent_H150_h_mm"] == 0.6/scale
            and observation["displacement_coordinate_map"] == "x_D=s*x_H; B_D=B_H"
            and observation["energy_map"] == "U_D(x_D,h_D)=s^3*U_H(x_D/s,h_D/s)",
            "Changed Koiter energy or displacement scale")
    rows = []
    for i, (h, d) in enumerate(zip(h_rows, d_rows, strict=True)):
        # At fixed physical thickness the membrane term scales with area.
        # Curvature squared and area cancel in the bending term.
        d_trial = scale**2*h["membrane_J"] + h["bending_J"]
        h_trial = d["membrane_J"]/scale**2 + d["bending_J"]
        rows.append({"degree": 5*i, "D150_own_J": d["total_J"], "D150_mapped_H150_J": d_trial,
                     "D150_trial_minus_own_J": d_trial - d["total_J"],
                     "H150_own_J": h["total_J"], "H150_mapped_D150_J": h_trial,
                     "H150_trial_minus_own_J": h_trial - h["total_J"]})
    return {"D150_homothety_sha256": checksum, "scale": scale,
            "D150_h060_equivalent_H150_thickness_mm": observation["equivalent_H150_h_mm"],
            "fixed_thickness_map": "U_D(s*x,h)=s^2*Um_H(x,h)+Ub_H(x,h)",
            "scope": "Trial energies use the measured G5 components and the Koiter size law. The two fields obey the same fixed phase orientation. This compares one mapped trial against each independent local equilibrium.",
            "rows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("registration", type=Path)
    parser.add_argument("output", type=Path)
    a = parser.parse_args()
    specs = json.loads(a.registration.read_bytes())["sizes"]
    h, hs = read_size(a.base, "H150", specs["H150"])
    d, ds = read_size(a.base, "D150", specs["D150"])
    a.output.mkdir(parents=True, exist_ok=True)
    stem = "H150_D150_h060_F5_outgoing_0_to40_4f20805d"
    csv_path = a.output / (stem + ".csv")
    with csv_path.open("w", encoding="utf-8", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow(("degree", "quantity", "unit", "H150", "D150", "D_minus_H", "D_minus_H_over_H"))
        for index, (hv, dv) in enumerate(zip(h, d, strict=True)):
            for key, unit in METRICS.items():
                delta = dv[key] - hv[key]
                out.writerow((5 * index, key, unit, hv[key], dv[key], delta, delta/hv[key] if hv[key] else ""))
    report = {"registration_sha256": hashlib.sha256(a.registration.read_bytes()).hexdigest(),
              "H150": hs, "D150": ds,
              "equal_thickness_mapped_trials": mapped_trial_energies(a.base, specs["D150"], h, d, ds["length_scale"]),
              "table_sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest(),
              "angle_deg": [5*i for i in range(len(h))], "scope": "Separate natural-A histories at equal 0.6 mm thickness. Relative differences use H150 as reference and describe the change of physical size. Peaks are G5 quadrature-node extrema. The 45-degree stop is reported for the two source runs and is excluded from the comparison."}
    (a.output / (stem + ".json")).write_text(json.dumps(report, indent=2, allow_nan=False)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
