"""Read actual coupled fold centers, derivative resolution and source ancestry from the numerical archive."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archived


BASE = Path(__file__).resolve().parents[1]
require = archived.require


def checkpoint(z, row, parent, plan, contract):
    name = row["state"]
    order = row["order"]
    h, C = row["h_mm"], row["C_mm"]
    path = Path(name)
    require(path.parts[0] == "points" and path.parent.name == "states" and
            path.name == row["npz_sha256"] + ".npz" and order in (3, 5), "Different measured state path")
    binary = z.read(name)
    require(archived.digest(binary) == row["npz_sha256"], "Changed numerical state bytes")
    with np.load(BytesIO(binary), allow_pickle=False) as source:
        x = np.ascontiguousarray(source["x"], dtype="<f8")
        m = json.loads(str(source["metadata"]))
    require(x.shape == (plan["model_size"],) and np.isfinite(x).all() and
            archived.digest(x.tobytes()) == m["x_sha256"] == row["x_sha256"] and
            (m["h_mm"],m["C_mm"],m["order"],m["angle_deg"],m["mode"]) == (h,C,order,plan["degree"],"section")
            and (m["K"],m["M"]) == (65,9) and m["profile_contract"] == contract
            and (m["parent"]["state_sha256"],m["parent"]["x_sha256"],m["parent"]["incoming_h_mm"],m["parent"]["C_mm"]) == parent,
            "A calculated field has different coordinates, controls or source parent")
    observation = m["latest_observation"]
    mapping = {"relaxed_r_N":"relaxed_radial_force_N", "r_N":"force_N", "k_N_per_mm":"k_N_per_mm",
               "fixed_lambda_min":"fixed_section_lambda_min", "section_g_inf":"projected_inf",
               "dr_dh_N_per_mm":"dr_dh_N_per_mm", "energy_J":"energy_J",
               "source_force_error_N":"linear_fixed_residual_force_bound_N"}
    require(all(row[key] == observation[value] for key,value in mapping.items()) and
            all(observation[key] == value for key,value in row["physical_observables"].items()),
            "The reader and the original stored source disagree")
    index_name = (path.parent/"blocks"/"full_section"/"index.json").as_posix()
    ib = z.read(index_name)
    head = json.loads(ib)
    cover = m["source_block_coverage"]["full_section"]
    require(archived.digest(ib) == cover["index_sha256"] and head["contract_sha256"] == cover["contract_sha256"]
            and head["total"] == head["completed"] == cover["completed_blocks"] == (328 if order == 3 else 556),
            "Different measured source coverage")
    out = {key: row[key] for key in
           ("state","npz_sha256","x_sha256","order","h_mm","C_mm","energy_J","r_N","relaxed_r_N",
            "k_N_per_mm","dr_dh_N_per_mm","dk_dC_N_per_mm2","dk_dh_N_per_mm2","fixed_lambda_min",
            "section_g_inf","source_force_error_N","physical_observables","physical_rank","actual_derivative_tests")}
    for key in ("linear_h_C_resolution_mm","proposed_h_C_step_mm"):
        if key in row:
            out[key] = row[key]
    out.update(parent=list(parent), source=cover["index_sha256"], source_blocks=head["total"],
               fixed_section_D_sha256=m["fixed_section_D_sha256"],
               radial_lift_sha256=m["one_mm_radial_lift_sha256"],
               minimum_fixed_section_resolved=observation["fixed_section_minimum_resolved"],
               force_N_per_h_cubed=row["relaxed_r_N"]/h**3, curvature_per_h_cubed=row["k_N_per_mm"]/h**3)
    return out


def read(z, plan, producer, pair):
    payload = z.read("connected_fold.json")
    doc = json.loads(payload)
    init = doc["initial"]
    starting = init["point"]
    require(doc["source_pair"] == plan["source_pair"] == producer["pair"]
            and pair["angle_deg"] == plan["degree"] and pair["h_mm"] == plan["original_pair_wall_mm"]
            and starting["state_sha256"] == producer["seed_state"] == plan["initial_G5_checkpoint"]
            and starting["h_mm"] == pair["h_mm"] and init["source"] == pair["roots"]["saddle"]["source"],
            "Changed measured root pair or original interior source")
    identity = json.loads(z.read("identity.json"))
    require(identity["contract"] == doc["contract"] and identity["request_sha256"] == plan["producer_request_sha256"],
            "Different coupled fold request")
    parent = (starting["state_sha256"],starting["x_sha256"],starting["h_mm"],starting["C_mm"])
    rows = []
    for trial in doc["trials"]:
        require((trial["source_parent"],trial["source_parent_h_mm"],trial["source_parent_C_mm"]) ==
                (parent[0],parent[2],parent[3]), "The coupled iterations are discontinuous")
        rows.append(checkpoint(z, trial, parent, plan, doc["contract"]))
        parent = (trial["npz_sha256"],trial["x_sha256"],trial["h_mm"],trial["C_mm"])
    measured = {}
    for name, center in doc["measured_centers"].items():
        found = [row for row in rows if row["npz_sha256"] == center["npz_sha256"] and
                 name == "G" + str(row["order"])]
        require(len(found) == 1 and all(found[0][key] == center[key] for key in
                ("h_mm","C_mm","r_N","relaxed_r_N","k_N_per_mm","physical_rank","linear_h_C_resolution_mm")),
                "The reported center does not match the accepted numerical state")
        measured[name] = found[0]
    report = dict(producer={k:plan[k] for k in ("run_id","job_id","source_commit","archive_id","archive_sha256","archive_bytes")},
                  degree=plan["degree"],actual_report=dict(path="connected_fold.json",bytes=len(payload),sha256=archived.digest(payload)),
                  contract=doc["contract"],request=plan["producer_request_sha256"],starting_checkpoint=starting["state_sha256"],
                  common_pair=plan["source_pair"],trials=rows,centers=measured,
                  status=doc.get("status","original_output_partial"),stage=doc.get("stage"),
                  fixed_section_dimension=plan["fixed_dimension"])
    for key in ("local_fold_h_mm","local_source_linear_h_envelope_mm","source_G3_G5_at_same_h_C",
                "converged_critical_h_mm","source_h_relative_difference","source_C_relative_difference",
                "source_h_pass_2pct","side_validation_complete","displacement_space_convergence_verified","resolution_scope"):
        if key in doc:
            report[key] = doc[key]
    if doc.get("local_fold_h_mm") is not None:
        require(set(measured) == {"G3","G5"} and doc["local_fold_h_mm"] == measured["G5"]["h_mm"]
                and all(v["physical_rank"]["fold_rank_resolved"] for v in measured.values()),
                "Incomplete two-source fold classification")
    return report


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--grid-dir",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--registration",required=True)
    parser.add_argument("--sha256",required=True)
    a=parser.parse_args()
    p=json.loads(archived.original(BASE/a.registration,a.sha256))
    archived.original(BASE/p["archive_reader"],p["archive_reader_sha256"])
    archived.original(BASE/p["producer_entry"],p["producer_sha256"])
    producer=json.loads(archived.original(BASE/p["producer_request"],p["producer_request_sha256"]))
    pair=json.loads(archived.original(BASE/p["source_pair"][0],p["source_pair"][1]))
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/"archive.zip"
        archived.archive_download(p,path)
        with ZipFile(path) as z:
            value=read(z,p,producer,pair)
    out=a.out/"measured_90deg_coupled_fold.json"
    archived.save(out,value)
    print(json.dumps(value,allow_nan=False,separators=(",",":")),flush=True)
    print("measurement_file_sha256",sha256(out.read_bytes()).hexdigest(),flush=True)


if __name__ == "__main__":
    main()
