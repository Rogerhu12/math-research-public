"""Read the two original coupled-fold calculations from their respective numerical archives."""
import argparse
import inspect
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import receive_a60_actual_affine_coupled_fold_trials_and_source_cursors_4f20805d as previous

folds, archived, require, BASE = previous.folds, previous.archived, previous.require, previous.BASE


def checked_json(pair):
    return json.loads(archived.original(BASE/pair[0],pair[1]))


def recorded(z,path):
    data=z.read(path)
    return json.loads(data), dict(path=path,bytes=len(data),sha256=archived.digest(data))


def checkpoint_reader():
    source=inspect.getsource(folds.checkpoint)
    old='(m["K"],m["M"]) == (65,9)'
    require(source.count(old)==1,"Changed measured field identity implementation")
    env=folds.checkpoint.__globals__.copy()
    exec(compile(source.replace(old,'(m["K"],m["M"]) == (plan["K"],plan["M"])'),
                 folds.__file__+"::measured_local_spaces","exec"),env)
    return env["checkpoint"]


def observed_seed(z,s,physical,names,out):
    if s["degree"]==30:
        prior=checked_json(physical["branch_evidence"])["alpha30"]
        require(prior["physical_dimension"]==4656 and prior["fixed_dimension"]==4648 and
                prior["common_middle_state"]==physical["seed_state"],"Different 30-degree branch")
        if "recovered_interior.json" not in names:
            return None
        seed,stamp=recorded(z,"recovered_interior.json")
        require(seed["checkpoint"]==prior["common_middle_state"] and seed["field"]==prior["common_middle_x"]
                and seed["h_mm"]==prior["h_mm"] and seed["measured_saddle_state"]==prior["saddle_state"]
                and seed["source_force_interval_N"][1]<0,"Different K81 starting section")
        out["original_input"]=dict(stamp,starting_h_mm=seed["h_mm"],starting_C_mm=seed["C_mm"],
                                   full_section=seed["source_H_index"],saddle_state=prior["saddle_state"])
        return (seed["checkpoint"],seed["field"],seed["h_mm"],seed["C_mm"])

    old=checked_json(physical["measured_fold"])
    require(old["angle_deg"]==45 and old["frame"]["natural_h_mm"]==.034 and
            old["frame"]["reference_sha256"]==physical["old_H0_sha256"],"Different 45-degree natural frame")
    title="M11_sections_at_the_original_fold.json"
    if title not in names:
        return None
    initial,stamp=recorded(z,title)
    require(initial["source_M9_fold"]==physical["measured_fold"] and initial["source_archive"]==old["producer"],
            "Different original measured M9 pair of centers")
    out["original_input"]=dict(stamp,original_M9_h_mm=old["local_fold_h_mm"],fields={},
                               comparisons=initial["comparisons"])
    parent=None
    for key,field in initial["fields"].items():
        order=int(key[1:])
        prior=old["centers"][key]
        evidence=field["original_source"]
        require(order in (3,5) and evidence["original_state"]==prior["npz_sha256"]==physical["original_centers"][key]
                and evidence["original_x"]==prior["x_sha256"] and evidence["index"]==prior["source"]
                and (field["h_mm"],field["C_mm"])==(prior["h_mm"],prior["C_mm"]),
                "Different M9 source for the enlarged section")
        item=dict(h_mm=field["h_mm"],C_mm=field["C_mm"],original_state=evidence["original_state"],
                  original_x=evidence["original_x"],embedded_x=evidence["embedded_x"],original_H=evidence["H"],
                  source_index=evidence["index"],original_blocks=evidence["source_blocks"])
        out["original_input"]["fields"][key]=item
        if "state" not in field:
            item["physical_stop"]=field.get("physical_stop")
            continue
        name=Path(field["state"])
        data=z.read(name.as_posix())
        require(name.parts[:2]==("points","original_45_center") and
                name.name==field["npz_sha256"]+".npz" and archived.digest(data)==field["npz_sha256"],
                "Different M11 fixed-section file")
        with np.load(BytesIO(data),allow_pickle=False) as f:
            x=np.ascontiguousarray(f["x"],dtype="<f8")
            m=json.loads(str(f["metadata"]))
        h,C=m["h_mm"],m["C_mm"]
        require(x.shape==(4524,) and archived.digest(x.tobytes())==field["x_sha256"]==m["x_sha256"] and
                (h,C,m["order"],m["K"],m["M"],m["angle_deg"],m["mode"],m["reference_seed_h_mm"])==
                (prior["h_mm"],prior["C_mm"],order,65,11,45,"section",.034) and
                m["status"]=="solved" and m["profile_contract"]==out["contract"] and
                (m["parent"]["state_sha256"],m["parent"]["x_sha256"])==(prior["npz_sha256"],prior["x_sha256"]),
                "Different M11 starting field, source rule or parent")
        ob=m["latest_observation"]
        require(all(field[k]==ob[v] for k,v in (("reaction_N","force_N"),("k_N_per_mm","k_N_per_mm"),
                        ("projected_inf","projected_inf"),("uncertainty_N","linear_fixed_residual_force_bound_N"),
                        ("fixed_lambda","fixed_section_lambda_min"))),"Different original M11 starting responses")
        idx,ih=recorded(z,(name.parent/"blocks/full_section/index.json").as_posix())
        cov=m["source_block_coverage"]["full_section"]
        require(ih["sha256"]==cov["index_sha256"] and idx["contract_sha256"]==cov["contract_sha256"]
                and idx["completed"]==idx["total"]==cov["completed_blocks"]==(328 if order==3 else 556),
                "Different M11 initial section coverage")
        item.update({k:field[k] for k in ("state","npz_sha256","x_sha256","reaction_N","k_N_per_mm",
                    "projected_inf","uncertainty_N","fixed_lambda")},full_section=ih)
        if order==5:
            parent=(field["npz_sha256"],field["x_sha256"],h,C)
    return parent


def read(z,s):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),"Ambiguous original archive name")
    producer=checked_json(s["producer_request"])
    identity,stamp=recorded(z,"identity.json")
    contract=identity["contract"]
    require(identity["request_sha256"]==s["producer_request"][1] and producer["angle_deg"]==s["degree"],
            "Different numerical calculation")
    out=dict(archive={k:s[k] for k in ("run_id","job_id","archive_bytes","archive_id","archive_sha256","source_commit")},
             identity=stamp,contract=contract,degree=s["degree"],K=s["K"],M=s["M"],physical_dimension=s["model_size"],
             fixed_section_dimension=s["fixed_dimension"],trials=[],centers={},local_fold_h_mm=None,converged_critical_h_mm=None)
    parent=observed_seed(z,s,producer,names,out)
    out["status"]="original_fold_report_not_yet_written"
    if "connected_fold.json" in names:
        doc,report=recorded(z,"connected_fold.json")
        out.update(report=report,status=doc.get("status","partial_source"),stage=doc.get("stage"))
        if "contract" in doc:
            require(doc["contract"]==contract and parent is not None,"Changed measured local branch or parent")
            if s["degree"]==30:
                require(doc["source_branch"]==producer["branch_evidence"] and doc["initial"]["checkpoint"]==parent[0],
                        "Different K81 continuation")
            else:
                require(doc["source_M9_fold"]==producer["measured_fold"] and doc["physical_dimension"]==4524
                        and doc["fixed_section_dimension"]==4516,"Different 45-degree M11 branch")
        else:
            require(s["degree"]==45 and doc["status"]=="starting_M11_section_incomplete"
                    and not doc["measured_centers"] and doc["local_fold_h_mm"] is None,"Unrecognized partial source")
        check=checkpoint_reader()
        for row in doc.get("trials",[]):
            require(parent is not None and (row["source_parent"],row["source_parent_h_mm"],row["source_parent_C_mm"])==
                    (parent[0],parent[2],parent[3]),"Interrupted sequence of measured parents")
            item=check(z,row,parent,s,contract)
            out["trials"].append(item)
            parent=(item["npz_sha256"],item["x_sha256"],item["h_mm"],item["C_mm"])
        for key,center in doc["measured_centers"].items():
            hits=[item for item in out["trials"] if item["npz_sha256"]==center["npz_sha256"] and
                  key=="G"+str(item["order"])]
            require(len(hits)==1 and all(hits[0][n]==center[n] for n in
                    ("h_mm","C_mm","r_N","relaxed_r_N","k_N_per_mm","physical_rank","linear_h_C_resolution_mm")),
                    "Center absent from measured source sequence")
            out["centers"][key]=hits[0]
        for key in ("local_fold_h_mm","local_source_linear_h_envelope_mm","source_G3_G5_at_same_h_C",
                    "converged_critical_h_mm","source_h_relative_difference","source_C_relative_difference",
                    "source_h_pass_2pct","side_validation_complete","displacement_space_convergence_verified",
                    "adjacent_M9_M11_fold","resolution_scope"):
            if key in doc:
                out[key]=doc[key]
        if out["local_fold_h_mm"] is not None:
            require(set(out["centers"])=={"G3","G5"} and out["local_fold_h_mm"]==out["centers"]["G5"]["h_mm"] and
                    all(v["physical_rank"]["fold_rank_resolved"] for v in out["centers"].values()),
                    "Unresolved coupled center")
    if out["local_fold_h_mm"] is None:
        out["source_cursors"]=previous.cursors(z)
    for name in ("incomplete.json","failed.json"):
        if name in names:
            val,ref=recorded(z,name)
            out[name]=dict(ref,contents=val)
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--grid-dir",required=True,type=Path)
    p.add_argument("--registration",required=True)
    p.add_argument("--sha256",required=True)
    a=p.parse_args()
    plan=checked_json([a.registration,a.sha256])
    for dep,sha in plan["operators"].items():
        archived.original(BASE/dep,sha)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    for s in plan["cases"]:
        with TemporaryDirectory(dir=a.grid_dir) as tmp:
            archive=Path(tmp)/"source.zip"
            archived.archive_download(s,archive)
            with ZipFile(archive) as z:
                result=read(z,s)
            archived.save(a.out/s["output"],result)
            print(s["degree"],result["status"],len(result["trials"]),result["local_fold_h_mm"],flush=True)


if __name__=="__main__":
    main()
