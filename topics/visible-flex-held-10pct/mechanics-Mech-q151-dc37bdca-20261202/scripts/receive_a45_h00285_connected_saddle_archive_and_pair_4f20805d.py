"""Recover the measured 45-degree branch from its original numerical archive."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile

import numpy as np


BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE.parent / "scripts" / "resume_a1252693"))
import recover_artifacts as recover


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def original(path, fingerprint):
    data = path.read_bytes()
    require(digest(data) == fingerprint, "Original file changed: " + str(path))
    return data


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def archive_download(plan, target):
    stem = "/actions/artifacts/" + str(plan["archive_id"])
    info = recover.metadata(stem)
    run = info["workflow_run"]
    expected = plan["archive_sha256"]
    require(info["id"] == plan["archive_id"] and info["name"] == plan["archive_name"]
            and info["size_in_bytes"] == plan["archive_bytes"]
            and info["digest"] == "sha256:" + expected and not info["expired"]
            and run["id"] == plan["run_id"] and run["head_sha"] == plan["source_commit"],
            "The archived producer does not match the registration")
    opener = urllib.request.build_opener(recover.NoRedirect())
    for attempt in range(3):
        try:
            try:
                response = opener.open(recover.api_request(stem + "/zip"), timeout=90)
            except urllib.error.HTTPError as error:
                if error.code not in (301, 302, 303, 307, 308):
                    raise
                response = urllib.request.urlopen(error.headers["Location"], timeout=120)
            total = 0
            sha = hashlib.sha256()
            with response, target.open("wb") as output:
                while data := response.read(4 * 1024 * 1024):
                    output.write(data)
                    sha.update(data)
                    total += len(data)
            if total == plan["archive_bytes"] and sha.hexdigest() == expected:
                return
        except (OSError, EOFError):
            pass
    raise IOError("Could not read the registered numerical archive with its original digest")


def read_state(archive, row, order, C, plan):
    member = row["state"]
    expected = row["state_sha256"]
    require(member.startswith("points/") and Path(member).name == expected + ".npz",
            "Unexpected numerical state member")
    data = archive.read(member)
    require(digest(data) == expected, "Numerical state bytes changed")
    with np.load(io.BytesIO(data), allow_pickle=False) as stored:
        x = np.ascontiguousarray(stored["x"], dtype="<f8")
        meta = json.loads(str(stored["metadata"]))
    require(x.shape == (plan["old_native_columns"] + plan["added_columns"],)
            and np.isfinite(x).all() and digest(x.tobytes()) == meta["x_sha256"] == row["x_sha256"]
            and row["mode"] == meta["mode"] == "section" and meta["order"] == order
            and meta["h_mm"] == row["h_mm"] == plan["h_mm"]
            and meta["C_mm"] == row["C_mm"] == C and meta["angle_deg"] == plan["degree"]
            and row["source_blocks"] == {3: 328, 5: 556}[order]
            and row["fixed_section_dimensions"] == plan["fixed_section_dimension"],
            "A source state or the shell/control frame disagrees with the registered continuation")
    return meta


def read_pair(plan, archive, output, well, reference):
    docs = {}
    inventory = {}
    for key in ("root_member", "seed_member", "material_member"):
        name = plan[key]
        data = archive.read(name)
        docs[key] = json.loads(data)
        inventory[name] = {"bytes": len(data), "sha256": digest(data)}
        (output / ("original_" + name)).write_bytes(data)
    root, seed = docs["root_member"], docs["seed_member"]
    middle = plan["common_middle_field"]
    c0 = plan["common_middle_C_mm"]
    seed_checkpoint = seed["prior_h_C"]["G5"]["state_sha256"]
    require(seed["source"] == plan["middle_source"] and seed_checkpoint == plan["middle_state"]
            and seed["same_middle_field_for_both_branches"] == root["starting_x"] == well["common_middle_field"] == middle
            and root["starting_C_mm"] == well["common_middle_C_mm"] == c0
            and root["h_mm"] == well["h_mm"] == plan["h_mm"] and well["degree"] == plan["degree"]
            and root["role"] == "saddle" and well["k_interval_N_per_mm"][0] > 0,
            "The measured roots do not share the same middle field, thickness and angle")
    tree = {seed_checkpoint: (middle, c0)}
    steps = []
    for index, step in enumerate(root["measured_neighbor_steps"], 1):
        if not step.get("continuation_accepted"):
            steps.append({"index": index, "status": step.get("status"), "accepted": False})
            continue
        measurement = step["measurement"]
        link = step["local_continuation"]
        target = measurement["C_mm"]
        old = link["literal_G3_parent"]
        fine_parent = link["literal_G5_parent"]
        g3, g5 = (measurement["by_rule"][rule] for rule in ("G3", "G5"))
        require(link["parent_checkpoint"] == old["state_sha256"]
                and tree[old["state_sha256"]] == (old["x_sha256"], old["C_mm"]) == (link["parent_x"], link["parent_C_mm"])
                and (fine_parent["state_sha256"], fine_parent["x_sha256"], fine_parent["C_mm"]) ==
                    (g3["state_sha256"], g3["x_sha256"], target),
                "A measured continuation edge has a different parent")
        for order, row, incoming in ((3, g3, old), (5, g5, fine_parent)):
            meta = read_state(archive, row, order, target, plan)
            require(meta["parent"] == incoming, "The numerical payload names a different parent")
        tree[g5["state_sha256"]] = (g5["x_sha256"], target)
        steps.append({"index": index, "accepted": True, "C_mm": target,
                      "parent_state_sha256": old["state_sha256"], "G5_state_sha256": g5["state_sha256"],
                      "measured_force_interval_N": measurement["measured_force_interval_N"]})
    report = {"run": plan["run_id"], "job": plan["job_id"], "archive_id": plan["archive_id"],
              "archive_sha256": plan["archive_sha256"], "archive_bytes": plan["archive_bytes"],
              "members": inventory, "well_receipt": plan["minimum"], "reference": plan["reference"],
              "angle_deg": plan["degree"], "h_mm": plan["h_mm"], "common_middle_field": middle,
              "source_status": root["status"], "steps": steps,
              "same_branch_opposite_sign_bracket_mm": root["same_branch_opposite_sign_bracket_mm"],
              "finite_material_space": well["finite_material_space"], "paired_barrier": None}
    qr = root["qualified_root"]
    if qr is None:
        for rule in ("G3", "G5"):
            prefix = "points/section-005/" + rule + "/"
            for name in ("progress.json", "states/blocks/full_section/index.json"):
                path = prefix + name
                if path not in archive.namelist():
                    continue
                data = archive.read(path)
                item = json.loads(data)
                report.setdefault("last_section", {})[path] = dict(
                    bytes=len(data), sha256=digest(data), fields={k: item[k] for k in
                    ("status", "C_mm", "h_mm", "x_sha256", "checkpoint_sha256", "completed", "total") if k in item})
        return report
    measured = qr["measurement"]
    require(root["status"] == "solved_on_traced_finite_material_branch" and qr["candidate_class"] == "saddle"
            and qr["fixed_section_positive"] and qr["radial_inertia_sign"] == -1
            and measured["measured_slope_interval_N_per_mm"][1] < 0
            and qr["actual_G5_checkpoint"] == measured["by_rule"]["G5"]["state_sha256"]
            and tree[qr["actual_G5_checkpoint"]] == (measured["by_rule"]["G5"]["x_sha256"], measured["C_mm"]),
            "The reported stationary saddle is inconsistent with its numerical continuation")
    row, = (row for row in reference if row["alpha_deg"] == plan["degree"])
    denominator = row["Ub_Nmm"] * .001 * (plan["h_mm"] / plan["reference"]["wall_mm"]) ** 3
    require(denominator > 0, "Invalid bending-energy reference")
    paired = {"minimum_C_mm": well["C_mm"], "saddle_C_mm": measured["C_mm"],
              "minimum_position_resolution_mm": well["local_resolution"]["linearized_distance_mm"],
              "saddle_position_resolution_mm": qr["resolution"]["linearized_distance_mm"],
              "bending_reference_J": denominator, "by_rule": {}}
    for source in ("G3", "G5"):
        r = measured["by_rule"][source]
        w = well["by_rule"][source]
        require(r["fixed_section_positive"] and r["k_N_per_mm"] < 0 < w["k_N_per_mm"],
                "The two measured radial curvatures do not have the registered signs")
        sadd, minimum = r["source_observables"], w["observables"]
        delta = sadd["energy_J"] - minimum["energy_J"]
        dm = sadd["membrane_J"] - minimum["membrane_J"]
        paired["by_rule"][source] = dict(
            minimum_J=minimum["energy_J"], saddle_J=sadd["energy_J"], delta_U_J=delta,
            delta_U_over_reference=delta / denominator, percent=100 * delta / denominator,
            minimum_membrane_J=minimum["membrane_J"], saddle_membrane_J=sadd["membrane_J"],
            minimum_bending_J=minimum["bending_J"], saddle_bending_J=sadd["bending_J"],
            delta_membrane_J=dm, delta_bending_J=sadd["bending_J"] - minimum["bending_J"],
            d_ratio_d_log_h_at_stationary_fields=-2 * dm / denominator,
            minimum_k_N_per_mm=w["k_N_per_mm"], saddle_k_N_per_mm=r["k_N_per_mm"],
            saddle_r_N=r["relaxed_force_N"], saddle_fixed_gradient_inf=r["section_g_inf"],
            minimum_local_energy_correction_scales_J=well["local_resolution"]["local_energy_correction_scales"][source],
            saddle_local_energy_correction_scales_J=qr["resolution"]["local_energy_correction_scales"][source])
    report["paired_barrier"] = paired
    report["scope"] = ("Measured energies on two continuations from the same middle field in the registered M9+24 space. "
                       "The location and energy corrections are local numerical estimates. "
                       "The positive-thickness fold and its displacement-space convergence require separate measurements.")
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--grid-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--registration", required=True)
    parser.add_argument("--sha256", required=True)
    a = parser.parse_args()
    p = json.loads(original(BASE / a.registration, a.sha256))
    original(BASE / p["producer_entry"], p["producer_sha256"])
    original(BASE / p["source_request"], p["source_request_sha256"])
    well, reference = (json.loads(original(BASE / p[key]["path"], p[key]["sha256"]))
                       for key in ("minimum", "reference"))
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
        path = Path(temporary) / "numerical.zip"
        archive_download(p, path)
        with zipfile.ZipFile(path) as archive:
            report = read_pair(p, archive, a.out, well, reference)
    save(a.out / "actual_a45_pair.json", report)
    print(json.dumps({"source_status": report["source_status"], "paired_barrier": report["paired_barrier"],
                      "number_of_continuation_records": len(report["steps"])}, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()
