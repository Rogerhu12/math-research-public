"""Reproduce the four-rule and three-grid comparisons at H080 soft synchronous 90 degrees."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "current": ["22d54fd036653196b944a63032d234ddcefb5d3e","results/runs/47824607744/extension-1-read-H080-soft-sync90-completed-material-field-from-its-original-archive/output/current_H080_soft90_material_state_and_search.json",21804,"220f06bcf04c768d762cccfcfbe0e6ef1cbacb0fa16360935baaf25560b01d6d"],
    "catalog": ["22d54fd036653196b944a63032d234ddcefb5d3e","results/runs/47824607744/extension-1-read-H080-soft-sync90-completed-material-field-from-its-original-archive/output/held_material_archive_sources_and_measured_document_index.json",2506,"c657e5ef5c5c490232e0d8f1ab7ece03b4769d46cee20a7c79706c52e830e704"],
    "previous": ["9d892ea6a7f5208911317c72b7e4d3195972a68c","results/runs/47810967936/extension-1-receive-four-measured-held-fields-and-their-active-material-searches/output/current_H080_soft90_material_state_and_search.json",12071,"778c683dc1d25453100f0e8a672945d5b6f40b41330b46f1e4f54a9c2e0eedba"],
}
OUTPUT = "results/source_receipts/H080_soft_sync90_four_material_rules_and_three_face_grids_after_16_corrections_4f20805d.json"
SOURCE = ["membrane_J", "bending_J", "shell_J", "contact_J", "finger_J", "total_potential_J",
          "amplitude_ratio", "plus_open_N", "minus_open_N", "plus_travel_mm", "minus_travel_mm"]
TORQUE = ["upper_drive_torque_Nm", "lower_drive_torque_Nm", "drive_torque_Nm"]
SIGNED = ["middle_min", "middle_max", "exterior_min", "exterior_max", "interior_min", "interior_max"]


def read_original(which):
    commit, name, size, signature = FILES[which]
    path = ROOT / name
    data = path.read_bytes() if path.is_file() else b""
    if hashlib.sha256(data).hexdigest() != signature:
        prefix = subprocess.check_output(["git", "rev-parse", "--show-prefix"], cwd=ROOT, text=True).strip()
        data = subprocess.check_output(["git", "show", commit + ":" + prefix + name], cwd=ROOT)
    if len(data) != size or hashlib.sha256(data).hexdigest() != signature:
        raise ValueError("Different original document: " + name)
    return json.loads(data)


def compare(coarse, fine):
    # Every numeric reference in these dimensionless percent comparisons is nonzero.
    pct = [100 * (abs(a - b) / abs(b)) for a, b in zip(coarse, fine, strict=True)]
    return {"percent": pct, "passed": sum(v <= 2 for v in pct), "count": len(pct), "maximum_percent": max(pct)}


def receive(current, previous, catalog):
    entry = catalog["cases"]["H080_soft90"]
    history = current["accepted_field"]["history"]
    prior = previous["accepted_field"]["history"]
    xy = current["current_x_d"]
    operator = current["material_frame"]["operator"]
    if not (entry["archive_read_complete"] and entry["physical_archive"] == current["archive"]
            and entry["published"] == [Path(FILES["current"][1]).name, *FILES["current"][2:]]
            and entry["restart_measurement"] == [FILES["previous"][1], FILES["previous"][3]]
            and current["material_frame"] == previous["material_frame"]
            and current["frame_A_W"] == previous["frame_A_W"] and history[:len(prior)] == prior
            and xy == [history[-1]["x"], history[-1]["d"]]):
        raise ValueError("Different archive, material frame or accepted history")
    sources = {}
    for tag in ("g3t512", "g5t512"):
        for order in ("4", "8"):
            row = current["current_measured_sources"][tag][order]
            obs = row["actual"]
            stationary = obs["proper_pose"] and obs["constraint_residual"] < 1e-7 and obs["projected_inf"] <= 2e-5
            if ([obs["x_sha256"], obs["d_sha256"]] != xy or obs["operator_identity"] != operator
                    or obs["source_rule"] != tag + "_rect" + order or row["stationary"] != stationary):
                raise ValueError("Different material response: " + tag + "/" + order)
            sources[tag + "/" + order] = {
                "values": [obs[k] for k in SOURCE[:7]] + obs["finger_N"] + obs["finger_travel_mm"],
                "torque_Nm": [obs[k] for k in TORQUE], "projected_inf": obs["projected_inf"],
                "proper_pose": obs["proper_pose"], "constraint": obs["constraint_residual"], "stationary": stationary}
    edges = {}
    for first, second in (("g3t512/4", "g3t512/8"), ("g5t512/4", "g5t512/8"),
                          ("g3t512/4", "g5t512/4"), ("g3t512/8", "g5t512/8")):
        a, b = sources[first], sources[second]
        row = compare(a["values"], b["values"])
        row["maximum_field"] = SOURCE[row["percent"].index(row["maximum_percent"])]
        row["absolute_torque_delta_Nm"] = [abs(v - w) for v, w in zip(a["torque_Nm"], b["torque_Nm"])]
        edges[first + " to " + second] = row
    grids = current["face_grids"]
    envelopes = list(grids["48x512"]["envelope"])
    values = {}
    for grid, row in grids.items():
        values[grid] = {"envelope": [row["envelope"][k] for k in envelopes],
                        "signed_strain": [row["coordinates"][k]["strain"] for k in SIGNED]}
    axes = {}
    for grid in ("24x512", "48x256"):
        axis = {}
        for label, names in (("envelope", envelopes), ("signed_strain", SIGNED)):
            delta = compare(values[grid][label], values["48x512"][label])
            delta["maximum_fields"] = [k for k, v in zip(names, delta["percent"]) if v == delta["maximum_percent"]]
            axis[label] = delta
        axes[grid + " to 48x512"] = axis
    pending = previous["search"]["current_or_pending_material"]
    first = history[len(prior)]
    ancestor = next(v for v in pending if [v["x"], v["d"]] == [first["x"], first["d"]])
    return {"inputs": FILES, "physical_archive": current["archive"], "material_frame": current["material_frame"],
            "x_d": xy, "previous_accepted": len(prior), "total_accepted": len(history), "previous_prefix_matches": True,
            "previous_residual": prior[-1]["residual"], "added_steps": history[len(prior):],
            "first_new_step_prior_uniform_tiles": [ancestor["uniform"]["done"], ancestor["uniform"]["total"]],
            "source_fields": SOURCE, "torque_fields": TORQUE, "sources": sources, "source_comparisons": edges,
            "envelope_fields": envelopes, "signed_strain_fields": SIGNED, "sampled_faces": values, "face_comparisons": axes,
            "spatial_comparison": current.get("space_comparison"), "new_path_controls": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / OUTPUT)
    parser.add_argument("--check", action="store_true", help="Check numerical equality against the saved JSON.")
    args = parser.parse_args()
    result = receive(read_original("current"), read_original("previous"), read_original("catalog"))
    if args.check:
        if result != json.loads(args.out.read_bytes()):
            raise ValueError("The reported comparisons differ")
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(result, ensure_ascii=True, separators=(",", ":"), allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
