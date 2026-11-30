#!/usr/bin/env python3
"""Execute every original Run156 design/fixed/refit stage and all whole meshes.
A worker handoff preserves the exact original next physical iteration and target.
"""
from __future__ import annotations
import argparse,hashlib,json,os,sys,time,traceback
from pathlib import Path
import numpy as np
import scipy
import r1221_run156_seed as seed
from r1221_static_gram_model import StripeBasis,Field,Metric,fit_stage
from r1221_static_geometry_reports import GeometryGuard,full_static_report,write_mesh,write_json,identity,clean

class WorkerHandoff(Exception):pass

def digest_array(array):
    return hashlib.sha256(np.asarray(array,dtype="<f8").tobytes()).hexdigest()

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument("--parameters",required=True);arg.add_argument("--output",required=True)
    arg.add_argument("--source-commit",required=True);arg.add_argument("--root-run",required=True)
    args=arg.parse_args()
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    params_path=Path(args.parameters);params=json.loads(params_path.read_text())
    params_id=identity(params_path)
    started=time.monotonic()
    state_path=out/"continuation-state.json";progress_path=out/"current-progress.json"
    if state_path.exists():
        state=json.loads(state_path.read_text())
        if state["source_commit"]!=args.source_commit or state["parameter_sha256"]!=params_id["sha256"]:
            raise ValueError("Actual original continuation source or parameters differ")
        saved=state["word"];word_path=out/saved["relative_path"]
        if identity(word_path)["sha256"]!=saved["sha256"]:raise ValueError("Actual full continuation word differs")
        word=np.load(word_path,allow_pickle=False)
        basis=StripeBasis(state["angular_order"],state["radial_intervals"])
        field=Field(basis,word["field"])
        metric=Metric(params["metric_radial_intervals"],word["metric"])
        if state["metric_frozen"]:
            metric.frozen=True;metric.coeff.setflags(write=False)
        records=state["iteration_records"];stage_reports=state["stage_reports"]
        root_run=state["root_run"]
    else:
        basis=StripeBasis(params["stages"][0]["angular_order"],params["stages"][0]["radial_intervals"])
        field=Field(basis);metric=Metric(params["metric_radial_intervals"])
        records=[];stage_reports=[];root_run=args.root_run
        state={"schema":"run156-complete-original-continuation-v1",
            "source_commit":args.source_commit,"root_run":root_run,
            "parameter_sha256":params_id["sha256"],"stage_index":0,"next_iteration":0,
            "next_damping":params["initial_damping"],"metric_frozen":False,
            "frozen_metric_coefficient_sha256":None,"freeze_record":None,
            "iteration_records":records,"stage_reports":stage_reports,
            "budget_complete":False,"actual_software":{"python":sys.version,"numpy":np.__version__,"scipy":scipy.__version__},
            "actual_geometry_constants":seed.CONSTANTS}
    def invariant():
        if metric.frozen and digest_array(metric.coeff)!=state["frozen_metric_coefficient_sha256"]:
            raise RuntimeError("Actual frozen target coefficient bytes changed")
    def save_word(tag,persist=True):
        fhash=digest_array(field.coeff);ghash=digest_array(metric.coeff)
        worker=os.environ.get("GITHUB_RUN_ID","manual")+"-"+os.environ.get("GITHUB_RUN_ATTEMPT","1")
        rel="words/"+worker+"-"+tag+"-"+fhash[:16]+"-"+ghash[:16]+".npz"
        path=out/rel;path.parent.mkdir(parents=True,exist_ok=True)
        if not path.exists():np.savez_compressed(path,field=field.coeff,metric=metric.coeff)
        word_id=identity(path);word_id["relative_path"]=rel
        state.update(word=word_id,angular_order=field.basis.order,
            radial_intervals=field.basis.intervals,metric_frozen=metric.frozen)
        if persist:write_json(state_path,state)
        return word_id
    def progress(phase,last=None):
        invariant()
        value={"schema":"run156-original-scientific-progress-v1","phase":phase,
            "source_commit":args.source_commit,"root_run":root_run,"pid":os.getpid(),
            "stage_index":state["stage_index"],"next_iteration":state["next_iteration"],
            "metric_frozen":metric.frozen,"freeze_record":state["freeze_record"],
            "frozen_metric_coefficient_sha256":state["frozen_metric_coefficient_sha256"],
            "completed_stage_reports":stage_reports,"actual_iteration_records":len(records),
            "declared_original_budget":params["completed_scientific_budget"],
            "original_parameter_identity":params_id,
            "actual_full_word_identity":state.get("word"),
            "whole_continuation_identity":identity(state_path) if state_path.exists() else None,
            "last_actual_iteration":last,"budget_complete":state["budget_complete"]}
        write_json(progress_path,value)
    save_word("entry")
    progress("original-entry")
    try:
        for index in range(int(state["stage_index"]),len(params["stages"])):
            original_stage=params["stages"][index]
            design=original_stage["kind"]=="design"
            if not design and not metric.frozen:
                state["freeze_record"]=metric.freeze(params["design_path_goal"])
                state["frozen_metric_coefficient_sha256"]=digest_array(metric.coeff)
                # Save the complete initial target separately before any fixed iteration.
                np.savez_compressed(out/"original-frozen-metric.npz",metric=metric.coeff)
                state["original_frozen_metric_identity"]=identity(out/"original-frozen-metric.npz")
                save_word("original-target-frozen-before-fixed")
            invariant()
            if field.basis.order!=original_stage["angular_order"] or field.basis.intervals!=original_stage["radial_intervals"]:
                field=field.prolonged(StripeBasis(original_stage["angular_order"],original_stage["radial_intervals"]))
                state["next_iteration"]=0;state["next_damping"]=params["initial_damping"]
            state["stage_index"]=index
            stage=dict(original_stage,resume_start_iteration=int(state["next_iteration"]),
                       resume_damping=float(state["next_damping"]))
            save_word(original_stage["id"]+"-original-suffix-entry")
            progress("original-stage-suffix-entry")
            geometry=GeometryGuard(field.basis,params)
            def iteration(record,actual_field,actual_metric):
                invariant()
                state["next_iteration"]=int(record["iteration"])+1
                state["next_damping"]=float(record["next_damping"])
                word_id=save_word(original_stage["id"]+"-i"+str(record["iteration"]),persist=False)
                payload={"stage_id":original_stage["id"],"stage_index":index,
                    "full_original_stage_budget":original_stage,"physical_iteration":record,
                    "actual_word_identity":word_id,"frozen_metric_sha256":state["frozen_metric_coefficient_sha256"]}
                worker=os.environ.get("GITHUB_RUN_ID","manual")+"-"+os.environ.get("GITHUB_RUN_ATTEMPT","1")
                record_rel="iterations/"+worker+"-"+original_stage["id"]+"-i"+str(record["iteration"])+"-"+word_id["sha256"][:16]+".json"
                rid=write_json(out/record_rel,payload);rid["relative_path"]=record_rel
                records.append(rid);state["iteration_records"]=records
                write_json(state_path,state)
                progress("original-physical-iteration",record)
                if time.monotonic()-started>=params["worker_soft_seconds"]:
                    raise WorkerHandoff()
            fit_stage(field,metric,design,stage,params,geometry,iteration)
            invariant()
            report=full_static_report(field,metric,params)
            relevant=[]
            for rid in records:
                payload=json.loads((out/rid["relative_path"]).read_text())
                if payload["stage_index"]==index:relevant.append(payload)
            actual_indices=sorted({int(x["physical_iteration"]["iteration"]) for x in relevant})
            completed=actual_indices==list(range(original_stage["iterations"]))
            full={"schema":"run156-full-original-stage-report-v1",
                "source_commit":args.source_commit,"stage_index":index,
                "original_budget":original_stage,"actual_iteration_records":relevant,
                "complete_original_iteration_indices":actual_indices,
                "stage_budget_complete":completed,
                "actual_doubled_full_report":report,
                "field_word":save_word(original_stage["id"]+"-returned"),
                "frozen_metric_sha256":state["frozen_metric_coefficient_sha256"]}
            if not completed:raise RuntimeError("Original stage iteration lineage is incomplete")
            rid=write_json(out/"stages"/(original_stage["id"]+".json"),full)
            summary={"id":original_stage["id"],"kind":original_stage["kind"],
                "original_iterations":original_stage["iterations"],"actual_iterations":len(actual_indices),
                "accepted_iterations":sum(x["physical_iteration"]["accepted"] for x in relevant),
                "complete":completed,"whole_original_report":rid,
                "doubled_metric":report["doubled_whole_annular_metric"],
                "actual_quadrature_route_length":report["actual_quadrature_route_length"],
                "target_profile_diagnostics":report["target_profile_diagnostics"],
                "whole_closed_sampled_geometry":report["whole_closed_sampled_geometry"],
                "frozen_metric_sha256":state["frozen_metric_coefficient_sha256"]}
            stage_reports.append(summary);state["stage_reports"]=stage_reports
            state["stage_index"]=index+1;state["next_iteration"]=0
            state["next_damping"]=params["initial_damping"]
            save_word(original_stage["id"]+"-complete")
            progress("original-stage-complete")
            if time.monotonic()-started>=params["worker_soft_seconds"] and index+1<len(params["stages"]):
                raise WorkerHandoff()
        meshes=[]
        for level,res in enumerate(params["mesh_levels"]):
            for j,t in enumerate(params["mesh_phases"]):
                rel=f"meshes/ellipse-level{level}-phase{j}.ply"
                meshes.append(write_mesh(out/rel,field,res["angular_nodes"],
                    res["radial_intervals"],res["cap_rings"],t))
        invariant()
        state["budget_complete"]=True
        save_word("complete-original-final")
        terminal={"schema":"run156-complete-original-final-v1","source_commit":args.source_commit,
            "root_run":root_run,"child_pid":os.getpid(),"scientific_budget_complete":True,
            "actual_stages":stage_reports,"actual_meshes":meshes,
            "original_complete_parameters":params_id,
            "frozen_metric_coefficient_sha256":state["frozen_metric_coefficient_sha256"],
            "original_frozen_metric_identity":state.get("original_frozen_metric_identity"),
            "final_word":state["word"],"readme_completion_claimed":False,
            "scope":"All original stages and meshes executed. Finite measurements do not declare the topic solved."}
        tid=write_json(out/"complete-original-final.json",terminal)
        progress("original-scientific-budget-complete")
        write_json(out/"worker-result.json",{"returncode":0,"handoff":False,
            "scientific_budget_complete":True,"whole_final_identity":tid})
        return 0
    except WorkerHandoff:
        invariant();save_word("worker-handoff");progress("worker-handoff-not-scientific-completion")
        write_json(out/"worker-result.json",{"returncode":75,"handoff":True,
            "scientific_budget_complete":False,"continuation_state":identity(state_path)})
        return 75
    except BaseException as exc:
        try:
            save_word("actual-worker-exception")
            write_json(out/"actual-worker-exception.json",{"type":type(exc).__name__,"message":str(exc),
                "traceback":traceback.format_exc(),"scientific_budget_complete":False,
                "actual_state":identity(state_path)})
            progress("actual-worker-exception")
        except Exception:pass
        raise

if __name__=="__main__":sys.exit(main())
