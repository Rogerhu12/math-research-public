"""Receive the complete signed H150 K25 free paths at 0.1 and 0.6 mm without new shell solves."""
import argparse
import csv
import gzip
import json
import math
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import free_paths_D150_first_reception_4f20805d as reception
import free_paths_recover_returned_case_4f20805d as audit

BASE = Path(__file__).resolve().parents[1]
PLAN = BASE/"parameters/free_shell_H150_K25_dual_reception_4f20805d.json"
PREVIOUS = BASE/"results/free_shell_H150_K25_dual_native_received_4f20805d.json"
ANGLES = (0,30,45,60,90)
COUNTS = {"amplitude":250, "cycle":146}
METRICS = {"membrane_J","bending_J","shell_J",*(face+"_"+sign for face in ("middle","exterior","interior")
                                                for sign in ("min","max"))}


def write_csv(path, rows):
    with path.open("w",newline="") as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def controls(native, reader, expected, compact, kind):
    c0=native["C0_mm"]
    extrema={"saved_vs_native_ring_max_mm":0., "q0_vs_native_ring_max_mm":0.}
    audit.require(abs(c0-expected)<1e-8 and native["scale"]==1 and native["stationarity_gate"]==2e-5,
                  "Returned H150 material ring, size or stationarity gate changed")
    states=native["states"]
    if kind=="cycle":
        wanted=[("forward",i*2.5) for i in range(73)]+[("return",i*2.5) for i in range(72,-1,-1)]
        audit.require([(s["branch"],s["degree"]) for s in states]==wanted,"Incomplete 2.5 degree phase histories")
    else:
        for deg in ANGLES:
            for branch in ("from-full","from-revolution"):
                seq=[s for s in states if s["degree"]==deg and s["branch"]==branch]
                audit.require([s["index"] for s in seq]==list(range(25)),"Missing fixed-amplitude history")
                for i,s in enumerate(seq):
                    wanted=(24-i if branch=="from-full" else i)/24
                    audit.require(abs(s["C_over_C0"]-wanted)<=1e-8 and abs(s["target_mm"]-c0*wanted)<=1e-8,
                                  "Mismatched signed material control")
    for i,(s,r) in enumerate(zip(states,reader["records"],strict=True)):
        strict_measures=[audit.measures(r[key]) for key in ("coarse","fine")]
        audit.require(all(set(m)==METRICS and all(math.isfinite(x) for x in m.values()) for m in strict_measures),
                      "Expected finite membrane, bending, total and six strain extrema")
        audit.require(all(math.isfinite(v) for v in (s["projected_gradient"],r["projected_gradient_fine"]["projected_inf"])),
                      "Nonfinite native or readback projected residual")
        for label in ("controls_coarse","controls_fine"):
            ctl=r[label]
            saved=np.asarray(ctl["saved_ring_C_S_mm"])
            true=np.asarray(ctl["native_ring_C_S_mm"])
            q0=np.asarray(ctl["q0_C_S_mm"])
            audit.require(all(v.shape==(2,) and np.isfinite(v).all() for v in (saved,true,q0)) and
                          np.max(abs(saved-[s["C_mm"],s["S_mm"]]))<=1e-8,"Signed readback ring identity")
            difference=float(np.max(abs(saved-true)))
            audit.require(difference<=1e-8+1e-8*np.max(abs(saved)),"Native ring did not reproduce saved C,S")
            extrema["saved_vs_native_ring_max_mm"]=max(extrema["saved_vs_native_ring_max_mm"],difference)
            extrema["q0_vs_native_ring_max_mm"]=max(extrema["q0_vs_native_ring_max_mm"],float(np.max(abs(q0-true))))
        lo,hi=strict_measures
        compact.append(dict(kind=kind,ordinal=i,branch=s["branch"],degree=s["degree"],C_over_C0=s["C_over_C0"],
            native_membrane_J=s["membrane_J"],native_bending_J=s["bending_J"],
            fine_membrane_J=hi["membrane_J"],fine_bending_J=hi["bending_J"],native_mid_abs=s["mid_abs"],
            native_surface_abs=s["surface_abs"],native_reaction_N_or_torque_Nm=
                 s["amplitude_reaction_N"] if kind=="amplitude" else s["torque_Nm"],
            fine_projected_inf=r["projected_gradient_fine"]["projected_inf"]))
    return extrema


def verified(cfg, plan, arc, staged):
    raw=(BASE/cfg["receipt_path"]).read_bytes()
    audit.require(len(raw)==cfg["receipt_bytes"] and reception.blob(raw)==cfg["receipt_git_blob"],"Official run object")
    run=json.loads(raw)
    audit.require(str(run["run_id"])==plan["run"] and run["case"]==cfg["case"] and
                  run["source_sha"]==plan["revision"] and run["solver_step"]=="success","Effective case or source")
    audit.require(arc.stat().st_size==cfg["artifact_bytes"] and reception.digest(arc)==cfg["artifact_sha256"],"Full ZIP digest")
    manifest=run["outputs"]
    nonstate=cfg["output_members"]
    audit.require(len(manifest)==405 and {n for n in manifest if not n.startswith("states/")}==set(nonstate)
                  and len(nonstate)==9,"Missing a numerical or state member")
    (staged/"output").mkdir(parents=True)
    (staged/"run.json").write_bytes(raw)
    expected=dict(size="H150",h_mm=cfg["h_mm"],nr=64,nt=128,K=25,M=5)
    checked, rows, curves, ring, contracts, mapped={},[],[],{},{},set()
    with ZipFile(arc) as z:
        names=z.namelist()
        audit.require(len(names)==len(set(names)) and set(names)==set(manifest),"ZIP member set")
        for name,meta in nonstate.items():
            audit.require(Path(name).name==name,"Unexpected top-level name")
            data=z.read(name)
            sha=audit.sha(data)
            audit.require(len(data)==meta["bytes"]==manifest[name]["bytes"] and sha==manifest[name]["sha256"] and
                          reception.blob(data)==meta["git_blob_sha"] and sha==meta.get("text_sha256",sha),
                          "Archive, manifest, repository member or earlier small text mismatch: "+name)
            (staged/"output"/name).write_bytes(data)
        producer=json.loads(z.read("free_paths_run.json"))
        audit.require(producer["source_revision"]==plan["revision"] and producer["status"]=="completed" and
                      producer["phase"]=="done" and len(producer["paths"])==2,"Incomplete producer")
        for entry in producer["paths"]:
            k,n=entry["kind"],entry["file"]
            audit.require(k in COUNTS and k not in checked and n in nonstate and entry["states"]==COUNTS[k],"Path roster")
            doc=json.loads(z.read(n))
            reader=json.loads(gzip.decompress(z.read(n[:-5]+"-readback.json.gz")))
            result,diag=audit.check_path(z,manifest,run,n,expected)
            audit.require(result["kind"]==k and result["checked_npz"]==COUNTS[k] and
                          result["checked_npy_payloads"]==3*COUNTS[k] and result["checked_parent_links"]==COUNTS[k]
                          and result["independent_chains"]==(10 if k=="amplitude" else 1) and
                          result["readback_grids"]=={"1":[64,128],"2":[128,256]},"Independent coverage or grids")
            prefix="states/"+n[:-5]+"-checkpoints/"+doc["checkpoint_signature"][:16]+"/"
            members={f for f in manifest if f.startswith(prefix)}
            audit.require(len(members)==COUNTS[k] and mapped.isdisjoint(members),"Shared or missing state objects")
            mapped.update(members)
            contracts[k]={key:doc[key] for key in ("size","h_mm","scale","nr","nt","K","M","n_coeff","raw_angles_deg","C0_mm")}
            ring[k]=controls(doc,reader,cfg["own_native_C0_check_mm"],curves,k)
            checked[k]=result
            rows.extend(diag)
    audit.require(mapped==set(manifest)-set(nonstate) and contracts["amplitude"]==contracts["cycle"],
                  "Unaccounted coefficients or distinct native spaces within one case")
    return audit.sha(raw),run,checked,rows,curves,ring,contracts["amplitude"]


def zero_minus_well(checked):
    zero,=(v for v in checked["amplitude"]["native_and_readback_endpoints"] if v["degree"]==30 and v["role"]=="zero")
    well,=checked["cycle"]["native_and_readback_endpoints"]
    result={}
    for k in ("membrane_J","bending_J","shell_J"):
        diff=audit.fine_change(zero["coarse"][k]-well["coarse"][k],zero["fine"][k]-well["fine"][k],None)
        diff.pop("relative_to_path_fine_peak")
        native="total_J" if k=="shell_J" else k
        diff["native"]=zero["native"][native]-well["native"][native]
        result[k]=diff
    return result


def figure(out,cfg,rows,stem):
    fig,axes=plt.subplots(2,2,figsize=(10,7.2))
    for ax,k,title in zip(axes.flat[:3],("total","membrane","bending"),("Total","Membrane","Bending"),strict=True):
        for deg,color in zip(ANGLES,("#242f40","#007f86","#ba6615","#b23868","#6557ae"),strict=True):
            for branch,style in (("from-full","-"),("from-revolution","--")):
                a=[s for s in rows if s["kind"]=="amplitude" and s["branch"]==branch and s["degree"]==deg]
                y=[s["native_membrane_J"]+s["native_bending_J"] if k=="total" else s["native_"+k+"_J"] for s in a]
                ax.plot([s["C_over_C0"] for s in a],np.asarray(y)*1000,ls=style,color=color,marker=".",ms=3,lw=1.2,
                        label=f"{deg}°" if branch=="from-full" else None)
        ax.set(xlim=(1.01,-.01),xlabel="Material amplitude C / C₀",ylabel=title+" energy (mJ)")
    axes[0,0].legend(fontsize=8,frameon=False,ncol=3)
    for branch,style,col in (("forward","-","#007f86"),("return","--","#b23868")):
        a=[s for s in rows if s["kind"]=="cycle" and s["branch"]==branch]
        axes[1,1].plot([s["degree"] for s in a],[s["C_over_C0"] for s in a],ls=style,color=col,
                       marker=".",ms=3,lw=1.2,label=branch.capitalize())
    axes[1,1].legend(frameon=False,fontsize=8)
    axes[1,1].set(xlim=(0,180),xticks=(0,45,90,135,180),xlabel="Controlled phase α (deg)",ylabel="Material amplitude C / C₀")
    fig.suptitle(f"H150, h={cfg['h_mm']:g} mm, K25/M5 | Saved native paths; spatial convergence pending")
    fig.text(.5,.014,"Energy curves start at full (solid) or zero (dashed) amplitude. Markers are saved controls.",
             ha="center",fontsize=8)
    fig.tight_layout(rect=(0,.035,1,.94))
    path=out/(stem+"curves_4f20805d.png")
    fig.savefig(path,dpi=160)
    plt.close(fig)
    return path


def one(tag,cfg,plan,pre,archive,work,out):
    staged=work/tag
    z=reception.archive_file(cfg,archive,work)
    rh,run,checked,diag,curves,ring,space=verified(cfg,plan,z,staged)
    case=cfg["case"]
    early=pre["cases"][case]
    audit.require(early["observed_native_cycle_rows"]==checked["cycle"]["checked_npz"] and
                  early["observed_native_stationary"]==checked["cycle"]["counts"]["native_stationary"],"Early cycle mismatch")
    if early["observed_fine_cycle"] is not None:
        c=checked["cycle"]["counts"]
        f=early["observed_fine_cycle"]
        audit.require([c[k] for k in ("fine_stationary","producer_global","producer_regional","producer_all_three")]
                      ==[f[k] for k in ("stationary","producer_global","producer_region","three")],"Early fine cycle mismatch")
    dirs={k:out/k for k in ("results","figures","parameters")}
    for d in dirs.values():
        d.mkdir(exist_ok=True)
    stem="free_shell_H150_"+tag+"_K25_"
    summary=dirs["results"]/(stem+"summary_4f20805d.json")
    curves_path=dirs["results"]/(stem+"curves_4f20805d.csv")
    gate_path=dirs["results"]/(stem+"gates_4f20805d.csv")
    archive_result=dirs["results"]/(stem+"archive_audit_4f20805d.json")
    # The unabridged original reducer also emits a native-only table in scratch. The published curves
    # retain all 396 controls and both native/fine energy components in one purpose-specific table.
    subprocess.run(["node",str(BASE/"scripts/amplitude_case_summary_4f20805d.mjs"),str(staged/"run.json"),
                    str(BASE/plan["reference"]),str(summary),str(staged/"full_native_states.csv"),
                    str(cfg["artifact_id"]),cfg["artifact_sha256"]],check=True)
    core=json.loads(summary.read_bytes())
    audit.require(core["grid"]==plan["grid"] and core["case"]==case and core["n_coeff"]==space["n_coeff"] and
                  core["C0_mm"]==space["C0_mm"] and len(core["profiles"])==5 and core["phase_cycle"]["counts"]==[73,73],
                  "K25 aggregate space or path mismatch")
    for k,c in checked.items():
        native=core["independent_gates"][k]
        counts=c["counts"]
        audit.require([native[n] for n in ("count","native_stationary","fine_stationary","global_2pct","regional_2pct","all_three_independent")]
                      ==[COUNTS[k],*[counts[n] for n in ("native_stationary","fine_stationary","producer_global",
                                                         "producer_regional","producer_all_three")]],"Independent CSV gate counts differ")
    write_csv(curves_path,curves)
    write_csv(gate_path,diag)
    final=dict(schema="q151-H150-K25-returned-archive-and-fine-gates-v1",case=case,producer_run=plan["run"],
               producer_job=cfg["job_id"],source_revision=plan["revision"],original_run_sha256=rh,
               original_archive_id=cfg["artifact_id"],original_archive_sha256=cfg["artifact_sha256"],
               verified_member_count=len(run["outputs"]),verified_state_npz=396,verified_raw_payloads=1188,
               verified_parent_links=396,verified_chains=11,native_space=space,tracked_ring_readback=ring,
               ring_scope="The original native material-ring harmonic is checked separately from the continuum q0 diagnostic.",
               paths=checked,thirty_degree_zero_minus_well_fixed_fields_J=zero_minus_well(checked),
               energy_unit="J",curve_force_column_units={"amplitude":"N","cycle":"N m"},
               new_equilibrium_solves=0,new_field_integrations=0,physical_case_converged=False)
    reception.write(archive_result,final)
    output=[summary,curves_path,gate_path,archive_result]
    # A drawing error must leave the measured small files available to a later plotting-only reader.
    specpath=dirs["parameters"]/(stem+"returned_4f20805d.json")
    provenance=dict(case=case,source_revision=plan["revision"],run=plan["run"],job=cfg["job_id"],source_receipt=cfg["receipt_path"],
        source_receipt_git_blob=cfg["receipt_git_blob"],receipt_sha256=rh,archive=cfg["artifact_id"],
        archive_sha256=cfg["artifact_sha256"],archive_bytes=cfg["artifact_bytes"],native_space=space,
        plan_sha256=reception.digest(PLAN),worker_sha256=reception.digest(Path(__file__)),
        source_member_sha256={k:run["outputs"][k]["sha256"] for k in cfg["output_members"]},
        reproducible_from_original_zip=True,output_sha256={str(p.relative_to(out)):reception.digest(p) for p in output})
    reception.write(specpath,provenance)
    try:
        fig=figure(dirs["figures"],cfg,curves,stem)
    except Exception as exc:
        return dict(archive="complete",figures="failed",error=f"{type(exc).__name__}: {exc}",
                    parameters_sha256=reception.digest(specpath))
    provenance["output_sha256"][str(fig.relative_to(out))]=reception.digest(fig)
    reception.write(specpath,provenance)
    return dict(archive="complete",figures="complete",parameters_sha256=reception.digest(specpath),
                outputs=provenance["output_sha256"])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cases",default="h010,h060",help="Exactly the requested remaining case tags")
    for tag in ("h010","h060"):
        p.add_argument("--archive-"+tag,type=Path)
    args=p.parse_args()
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    plan=json.loads(PLAN.read_bytes())
    audit.require(plan["schema"]=="q151-original-H150-K25-free-dual-reception-v1" and
                  reception.digest(Path(__file__))==plan["worker_sha256"],"K25 reception plan or worker changed")
    audit.require(reception.digest(PREVIOUS)==plan["early_cycle_notice_sha256"] and
                  reception.digest(BASE/plan["reference"])==plan["reference_sha256"],"Early notice or prescribed reference changed")
    for name,sha in plan["reducers"].items():
        audit.require(reception.digest(BASE/name)==sha,"Reducer changed: "+name)
    requested=args.cases.split(",")
    if not requested or len(set(requested))!=len(requested) or set(requested)-set(plan["cases"]):
        p.error("Unknown or repeated K25 case tag")
    previous=json.loads(PREVIOUS.read_bytes())
    status={"new_equilibrium_solves":0,"new_integrations":0,"physical_convergence_accepted":False,"cases":{}}
    target=out/"K25_first_reception_status_4f20805d.json"
    with tempfile.TemporaryDirectory() as tmp:
        for tag in requested:
            try:
                status["cases"][tag]=one(tag,plan["cases"][tag],plan,previous,getattr(args,"archive_"+tag),Path(tmp),out)
            except Exception as exc:
                status["cases"][tag]=dict(archive="failed",figures="skipped",error=f"{type(exc).__name__}: {exc}")
            reception.write(target,status)
    if any(v["archive"]!="complete" or v["figures"]!="complete" for v in status["cases"].values()):
        raise SystemExit(1)


if __name__=="__main__":
    main()
