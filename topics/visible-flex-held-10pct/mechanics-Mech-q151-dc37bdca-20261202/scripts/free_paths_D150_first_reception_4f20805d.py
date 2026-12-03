"""Verify the returned D150 ZIP and native coefficient histories before producing its K17 small tables."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import free_paths_recover_returned_case_4f20805d as audit

BASE = Path(__file__).resolve().parents[1]
PLAN = BASE/"parameters/free_shell_D150_h060_K17_reception_4f20805d.json"
STEM = "free_shell_D150_h060_K17_"
PLOT = BASE/"scripts/free_paths_returned_small_plots_4f20805d.py"
PLOT_PLAN = BASE/"parameters/free_paths_small_plot_sources_4f20805d.json"


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False)+"\n")


def digest(path):
    return audit.sha(path.read_bytes())


def blob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()


def archive_file(cfg, supplied, tmp):
    if supplied is not None:
        return supplied
    helper=BASE.parent/"scripts/resume_a1252693/recover_artifacts.py"
    subprocess.run([sys.executable,str(helper),"--out",str(tmp),str(cfg["artifact_id"])],check=True)
    return tmp/(str(cfg["artifact_id"])+".zip")


def verify_archive(cfg, archive, staged):
    receipt=BASE/cfg["receipt_path"]
    raw=receipt.read_bytes()
    audit.require(len(raw)==cfg["receipt_bytes"] and blob(raw)==cfg["receipt_git_blob"],"Official run Git object differs")
    run=json.loads(raw)
    audit.require(str(run["run_id"])==cfg["run"] and run["case"]==cfg["case"] and run["source_sha"]==cfg["revision"]
                  and run["solver_step"]=="success","Official run identity")
    audit.require(archive.stat().st_size==cfg["artifact_bytes"] and digest(archive)==cfg["artifact_sha256"],"Official D150 ZIP")
    manifest=run["outputs"]
    nonstate=cfg["output_members"]
    audit.require({n for n in manifest if not n.startswith("states/")}==set(nonstate)
                  and len(manifest)==333,"Expected all nine outputs and 324 state archives")
    physical=cfg["workflow_case_inputs"]
    states,rows,checked=set(),[],{}
    (staged/"output").mkdir(parents=True)
    (staged/"run.json").write_bytes(raw)
    with ZipFile(archive) as z:
        names=z.namelist()
        audit.require(len(names)==len(set(names)) and set(names)==set(manifest),"Artifact member set")
        for n,identity in nonstate.items():
            audit.require(Path(n).name==n,"Unexpected top-level result path")
            data=z.read(n)
            audit.require(len(data)==manifest[n]["bytes"]==identity["bytes"] and audit.sha(data)==manifest[n]["sha256"]
                          and blob(data)==identity["git_blob_sha"],"Signed ZIP, Git and receipt disagree at "+n)
            if "text_sha256" in identity:
                audit.require(audit.sha(data)==identity["text_sha256"],"Previously read small text changed")
            (staged/"output"/n).write_bytes(data)
        producer=json.loads((staged/"output/free_paths_run.json").read_bytes())
        audit.require(producer["source_revision"]==cfg["revision"] and producer["status"]=="completed"
                      and producer["phase"]=="done" and len(producer["paths"])==2,"Producer completion")
        for source in producer["paths"]:
            n=source["file"]
            audit.require(n in nonstate,"Unexpected native source")
            native=json.loads((staged/"output"/n).read_bytes())
            audit.require(native["scale"]==cfg["scale_relative_to_H150"] and native["C0_mm"]==cfg["C0_mm"],
                          "D150 scale or tracked material amplitude differs")
            path,table=audit.check_path(z,manifest,run,n,physical)
            kind=path["kind"]
            audit.require(kind not in checked and source["kind"]==kind and source["states"]==len(table),"State count")
            prefix="states/"+n[:-5]+"-checkpoints/"+path["checkpoint_signature"][:16]+"/"
            members={k for k in manifest if k.startswith(prefix)}
            audit.require(not states.intersection(members) and len(members)==path["checked_npz"],"Duplicate state groups")
            states.update(members)
            checked[kind]=path
            rows.extend(table)
    audit.require(states==set(manifest)-set(nonstate) and [checked[k]["checked_npz"] for k in ("amplitude","cycle")]==[250,74]
                  and sum(v["checked_npy_payloads"] for v in checked.values())==972,"Incomplete coefficient payloads")
    return audit.sha(raw),manifest,checked,rows


def recovered_tables(cfg,out,staged,receipt_sha,manifest,checked,rows):
    native,gate=BASE/cfg["case_summary_script"],BASE/cfg["text_gate_script"]
    reference=BASE/cfg["reference"]
    audit.require(digest(native)==cfg["case_summary_script_sha256"] and digest(gate)==cfg["text_gate_script_sha256"]
                  and digest(reference)==cfg["reference_sha256"],"Reducer or reference identity")
    names=dict(summary=STEM+"summary_4f20805d.json",states_csv=STEM+"states_4f20805d.csv",
               text_gate=STEM+"text_gates_4f20805d.json")
    param_name=STEM+"summary_4f20805d.json"
    # Keep parameters separate from results because they deliberately share the summary basename.
    params=out/"parameters"
    results=out/"results"
    params.mkdir(exist_ok=True)
    results.mkdir(exist_ok=True)
    spec=params/param_name
    source_sha={k:v["sha256"] for k,v in manifest.items() if k in cfg["output_members"]}
    source_sha.update(run=receipt_sha,phase_reference=cfg["reference_sha256"])
    values=dict(schema="q151-returned-signed-case-args-v3",run=cfg["run"],case=cfg["case"],revision=cfg["revision"],
                artifact_id=cfg["artifact_id"],artifact_sha256=cfg["artifact_sha256"],artifact_bytes=cfg["artifact_bytes"],
                artifact_created_utc=cfg["artifact_created_utc"],job_id=cfg["job_id"],receipt_git_blob=cfg["receipt_git_blob"],
                receipt_path=cfg["receipt_path"],receipt_sha256=receipt_sha,source_text_sha256=source_sha,
                script=cfg["case_summary_script"],script_sha256=cfg["case_summary_script_sha256"],
                text_gate_script=cfg["text_gate_script"],text_gate_script_sha256=cfg["text_gate_script_sha256"],
                audit_script=cfg["case_archive_audit_script"],audit_script_sha256=cfg["case_archive_audit_script_sha256"],
                summary_files=names,first_reception_script_sha256=digest(Path(__file__)),
                parent_reception_plan_sha256=digest(PLAN),physical_equilibrium_solves=0,
                archive_verification=dict(whole_zip=True,all_members=333,state_npz=324,raw_payloads=972,parent_links=324))
    values["argv"]=[cfg["receipt_path"],cfg["reference"],"results/"+names["summary"],"results/"+names["states_csv"],
                    str(cfg["artifact_id"]),cfg["artifact_sha256"]]
    values["audit_argv"]=["--archive","{original_D150_artifact_zip}","--receipt",cfg["receipt_path"],"--parameters",
                         "parameters/"+param_name,"--out","results"]
    write(spec,values)
    command=["node",str(native),str(staged/"run.json"),str(reference),str(results/names["summary"]),
             str(results/names["states_csv"]),str(cfg["artifact_id"]),cfg["artifact_sha256"]]
    subprocess.run(command,check=True)
    subprocess.run(["node",str(gate),str(staged/"run.json"),str(spec),str(results/names["text_gate"])],check=True)
    values["output_sha256"]={k:digest(results/n) for k,n in names.items()}
    write(spec,values)
    tab=results/(STEM+"archive_audit_4f20805d.csv")
    with tab.open("w",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    # Each saved endpoint pair uses its own D150 coefficients and material controls.
    small=json.loads((results/names["text_gate"]).read_bytes())
    for k,p in checked.items():
        d=small["paths"][k]["counts"]
        n=p["counts"]
        audit.require((n["native_stationary"],n["fine_stationary"],n["strict_fine_global_pass"],
                       n["strict_global_and_producer_region_and_fine"])==(d["native"],d["fine"],d["strict_global"],d["strict_three"]),
                      "Independent archive and small-text gate counts disagree")
    old_cycle_path=BASE/cfg["preliminary_summary"]
    audit.require(digest(old_cycle_path)==cfg["preliminary_sha256"],"The earlier four-source receipt changed")
    old_cycle=json.loads(old_cycle_path.read_bytes())
    c=checked["cycle"]["counts"]
    audit.require(old_cycle["cycle_gate_counts"]==dict(native_stationary=c["native_stationary"],fine_stationary=c["fine_stationary"],
                  producer_global=c["producer_global"],producer_regional=c["producer_regional"],producer_three=c["producer_all_three"]),
                  "Recovered phase gates disagree with previously read small sources")
    write(results/(STEM+"archive_audit_4f20805d.json"),dict(schema="q151-first-verified-K17-archive-v1",case=cfg["case"],
          receipt_sha256=receipt_sha,archive_sha256=cfg["artifact_sha256"],verified_members=len(manifest),verified_npz=324,
          raw_payloads=972,verified_parents=324,source_revision=cfg["revision"],paths=checked,
          thirty_degree_zero_minus_well_fixed_field_energy_J=small["thirty_degree_zero_minus_well_J"],
          numerical_outputs_sha256=values["output_sha256"],gate_rows_csv_sha256=digest(tab),physical_case_converged=False))
    return spec,results


def render(spec,results,tmp,out,cfg):
    audit.require(digest(PLOT)==cfg["plot_script_sha256"] and digest(PLOT_PLAN)==cfg["plot_sources_sha256"],
                  "Previously signed five-thickness plot reader or source plan changed")
    # Use an isolated plotting project. Existing H150 tables are linked, and only the D150 tables are added.
    plot_project=tmp/"plot_project"
    (plot_project/"scripts").mkdir(parents=True)
    data=plot_project/"results"
    data.mkdir()
    plan=json.loads(PLOT_PLAN.read_bytes())
    for case in plan["cases"]:
        for tag in ("summary","states_csv"):
            n=case[tag]["name"]
            (data/n).symlink_to((BASE/"results"/n).resolve())
    generated=json.loads(spec.read_bytes())
    for tag in ("summary","states_csv"):
        n=generated["summary_files"][tag]
        (data/n).symlink_to((results/n).resolve())
    local=plot_project/"scripts"/PLOT.name
    shutil.copyfile(PLOT,local)
    subprocess.run([sys.executable,str(local),"--plan",str(PLOT_PLAN),"--extra-case-parameters",str(spec),
                    "--energy","D150-h060","--out",str(out/"figures")],check=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--archive",type=Path)
    p.add_argument("--also-audit-h080",action="store_true")
    p.add_argument("--h080-archive",type=Path)
    a=p.parse_args()
    a.out=a.out.resolve()
    a.out.mkdir(parents=True,exist_ok=True)
    cfg=json.loads(PLAN.read_bytes())
    audit.require(digest(Path(__file__))==cfg["first_reception_script_sha256"],"First-reception code differs")
    audit.require(digest(Path(audit.__file__))==cfg["case_archive_audit_script_sha256"],"Original archive verifier changed")
    status={"run":cfg["run"],"new_equilibria":0,"new_integrations":0,"D150_archive":"pending",
            "D150_figures":"pending","H150_h080_archive":"pending" if (a.also_audit_h080 or a.h080_archive) else "not_requested"}
    receipt=a.out/"D150_first_reception_status_4f20805d.json"
    with tempfile.TemporaryDirectory() as rawtmp:
        tmp=Path(rawtmp)
        try:
            arc=archive_file(cfg,a.archive,tmp)
            staged=tmp/"D150"
            info=verify_archive(cfg,arc,staged)
            spec,results=recovered_tables(cfg,a.out,staged,*info)
            status["D150_archive"]="complete"
            status["D150_parameters_sha256"]=digest(spec)
        except Exception as exc:
            status.update(D150_archive="failed",D150_figures="skipped_unverified_inputs",D150_error=str(exc))
        write(receipt,status)
        if status["D150_archive"]=="complete":
            try:
                render(spec,results,tmp,a.out,cfg)
                status["D150_figures"]="complete"
            except Exception as exc:
                status.update(D150_figures="failed",D150_plot_error=str(exc))
        if a.also_audit_h080 or a.h080_archive:
            try:
                previous=BASE/"parameters/free_shell_H150_h080_K17_summary_4f20805d.json"
                audit.require(digest(previous)==cfg["H150_h080_parameters_sha256"],"The signed h080 parameter file changed")
                prev=json.loads(previous.read_bytes())
                hzip=archive_file(prev,a.h080_archive,tmp)
                subprocess.run([sys.executable,str(BASE/prev["audit_script"]),"--archive",str(hzip),
                                "--receipt",str(BASE/prev["receipt_path"]),"--parameters",str(previous),
                                "--out",str(tmp/"h080")],check=True)
                dest=a.out/"H150_h080_audit"
                dest.mkdir(exist_ok=True)
                for suffix in ("json","csv"):
                    name="free_shell_H150_h080_K17_archive_audit_4f20805d."+suffix
                    shutil.copyfile(tmp/"h080"/name,dest/name)
                status["H150_h080_archive"]="complete"
            except Exception as exc:
                status.update(H150_h080_archive="failed",H150_h080_error=str(exc))
    write(receipt,status)
    if any(value in ("failed","skipped_unverified_inputs") for value in status.values()):
        raise SystemExit(1)


if __name__=="__main__":
    main()
