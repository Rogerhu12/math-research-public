"""Read the original 60-degree affine fold, its own checkpoints and any retained incomplete cursor."""
import argparse
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import receive_a90_measured_coupled_fold_source_4f20805d as folds

archived, require, BASE = folds.archived, folds.require, folds.BASE


def cursors(z):
    rows = []
    for name in sorted(z.namelist()):
        path = Path(name)
        if not name.startswith("points/"):
            continue
        if path.name == "progress.json":
            data = z.read(name)
            raw = json.loads(data)
            current = raw.get("checkpoint_file")
            digest = raw.get("checkpoint_sha256")
            row = {key:raw[key] for key in ("status","order","h_mm","C_mm","x_sha256","parent","iteration") if key in raw}
            if current is not None:
                member = (path.parent/current).as_posix()
                require(member in z.namelist() and archived.digest(z.read(member)) == digest,
                        "Different saved candidate or current fixed-section state")
                row.update(checkpoint=member, checkpoint_sha256=digest)
            rows.append(dict(path=name, sha256=archived.digest(data), **row))
        elif path.name == "index.json" and path.parent.parent.name == "blocks":
            data = z.read(name)
            raw = json.loads(data)
            require(isinstance(raw["completed"], int) and 0 <= raw["completed"] <= raw["total"],
                    "Invalid physical quadrature cursor")
            rows.append(dict(path=name,sha256=archived.digest(data),contract=raw["contract_sha256"],
                             completed=raw["completed"],total=raw["total"]))
    return rows


def read(z, plan, producer, branch, endpoints):
    names = set(z.namelist())
    require(len(names) == len(z.namelist()), "Ambiguous original archive members")
    identity = json.loads(z.read("identity.json"))
    seed = branch["sections"]["adaptive_flank"]
    chord = branch["coordinates"]["preserved_chord_coordinate"]
    require(plan["degree"] == 60 and plan["model_size"] == 3745 and plan["fixed_dimension"] == 3736 and
            identity["request_sha256"] == plan["producer_request_sha256"] and
            producer["branch_receipt"] == plan["source_branch"] and
            seed["response"]["field"] == producer["seed_field"] and
            seed["response"]["checkpoint"] == producer["seed_state"] and
            seed["response"]["full_H_sha256"] == producer["seed_H"] and
            seed["response"]["source_index"]["index_sha256"] == producer["seed_index"] and
            seed["field_and_force"]["G5"]["state_sha256"] == producer["seed_state"] and
            seed["force_interval_N"][1] < 0 and seed["field_and_force"]["G5"]["fixed_section_min_eigen"] > 0 and
            endpoints["degree"] == 60 and endpoints["h_mm"] == branch["h_mm"] and
            endpoints["saddle_initial_checkpoint"] == producer["seed_state"] and
            endpoints["common_middle_G5"] == seed["parent"] and endpoints["affine_chord_coordinate"] == chord,
            "Changed fixed-wall branch or retained coordinate")
    out = dict(producer={k:plan[k] for k in ("run_id","job_id","source_commit","archive_id","archive_sha256","archive_bytes")},
        degree=60, fixed_section_dimension=3736, physical_coordinates=3745, fixed_chord_coordinate=chord,
        coordinate_scope="Fixed affine coordinate in the original 60-degree admissible section",
        archive_contract=identity["contract"], starting_checkpoint=producer["seed_state"], source_branch=plan["source_branch"],
        same_wall_pair=plan["accepted_endpoints"], paired_reference_wall_mm=branch["h_mm"], centers={},trials=[],
        local_fold_h_mm=None,converged_critical_h_mm=None)
    if "connected_fold.json" not in names:
        out.update(status="original_fold_report_not_yet_written",source_cursors=cursors(z))
    else:
        body = z.read("connected_fold.json")
        doc = json.loads(body)
        init = doc["initial"]
        src = json.loads(z.read("original_affine_source.json"))
        require(doc["contract"] == identity["contract"] and doc["source_branch"] == plan["source_branch"] and
                doc["path_scope"] == "resolved 60-degree affine branch" and
                all(init[key] == value for key,value in src.items()) and
                (init["checkpoint"],init["field"],init["common_parent"],init["C_mm"],init["h_mm"]) ==
                (producer["seed_state"],producer["seed_field"],seed["parent"],seed["C_mm"],branch["h_mm"]) and
                init["physical_chord_offset"] == chord and init["allowed_fixed_CS_directions"] == 3736,
                "Changed actual interior source or numerical contract")
        parent = (init["checkpoint"],init["field"],init["h_mm"],init["C_mm"])
        out.update(actual_report=dict(path="connected_fold.json",bytes=len(body),sha256=archived.digest(body)),
                   original_source=src,original_directional_read=init.get("new_directional_read"),status=doc.get("status"),
                   stage=doc.get("stage"))
        for trial in doc["trials"]:
            require((trial["source_parent"],trial["source_parent_h_mm"],trial["source_parent_C_mm"]) ==
                    (parent[0],parent[2],parent[3]), "Disconnected 60-degree fold iterations")
            current = folds.checkpoint(z,trial,parent,plan,doc["contract"])
            with np.load(BytesIO(z.read(trial["state"])),allow_pickle=False) as state:
                require(float(state["x"][-1]) == chord,"A folded state moved the unresolved chord coordinate")
            out["trials"].append(current)
            parent = (trial["npz_sha256"],trial["x_sha256"],trial["h_mm"],trial["C_mm"])
        for label,center in doc["measured_centers"].items():
            (matched,) = [row for row in out["trials"] if row["npz_sha256"] == center["npz_sha256"]
                          and label == "G"+str(row["order"])]
            require(all(matched[key] == center[key] for key in
                ("h_mm","C_mm","r_N","relaxed_r_N","k_N_per_mm","physical_rank","linear_h_C_resolution_mm")),
                "Original reported center differs from its measured state")
            out["centers"][label] = matched
        for key in ("local_fold_h_mm","local_source_linear_h_envelope_mm","source_G3_G5_at_same_h_C",
                    "converged_critical_h_mm","source_h_relative_difference","source_C_relative_difference","source_h_pass_2pct",
                    "side_validation_complete","displacement_space_convergence_verified","resolution_scope"):
            if key in doc:
                out[key] = doc[key]
        if out["local_fold_h_mm"] is not None:
            require(set(out["centers"]) == {"G3","G5"} and out["local_fold_h_mm"] == out["centers"]["G5"]["h_mm"] and
                    all(c["physical_rank"]["fold_rank_resolved"] for c in out["centers"].values()),"Missing actual source center")
        else:
            out["source_cursors"] = cursors(z)
    for key in ("incomplete.json","failed.json"):
        if key in names:
            data=z.read(key)
            out[key]=dict(sha256=archived.digest(data),bytes=len(data),contents=json.loads(data))
    return out


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--grid-dir",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--registration",required=True)
    parser.add_argument("--sha256",required=True)
    a=parser.parse_args()
    p=json.loads(archived.original(BASE/a.registration,a.sha256))
    for path,sha in p["operators"].items():
        archived.original(BASE/path,sha)
    producer=json.loads(archived.original(BASE/p["producer_request"],p["producer_request_sha256"]))
    branch=json.loads(archived.original(BASE/p["source_branch"][0],p["source_branch"][1]))
    pair=json.loads(archived.original(BASE/p["accepted_endpoints"][0],p["accepted_endpoints"][1]))["a60_affine"]
    a.out.mkdir(parents=True,exist_ok=True); a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as temp:
        path=Path(temp)/"source.zip"
        archived.archive_download(p,path)
        with ZipFile(path) as z:
            output=read(z,p,producer,branch,pair)
    target=a.out/"a60_original_affine_fold_source_read.json"
    archived.save(target,output)
    print(json.dumps(dict(status=output["status"],local_fold_h_mm=output["local_fold_h_mm"],
        rules=list(output["centers"]),trials=len(output["trials"]),sha256=archived.digest(target.read_bytes())),
        sort_keys=True,allow_nan=False),flush=True)


if __name__=="__main__":
    main()
