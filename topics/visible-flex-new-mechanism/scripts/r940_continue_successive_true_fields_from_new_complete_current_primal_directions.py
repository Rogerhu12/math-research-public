"""Continue actual fields with new current-base primal directions and exact nonlinear gates.

Each child starts only from the immediately preceding accepted complete
physical field and its two saved exact world loads.  The pinned child performs the new current-base primal construction;
every original actual nonlinear acceptance gate is unchanged.  This
driver performs no repeated old target, cone, or parent Poisson solve.
"""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import time
import numpy as np

WHOLE="complete-actual-hard-offset-pressure-sphere-with-finite-focal-reserves.npz"
PARAMETERS="latest-actual-hard-offset-physical-coefficients.npz"
LOADS=["latest-actual-hard-offset-world-load-%d.npz"%i for i in range(2)]
MEMBERS=[WHOLE,PARAMETERS,*LOADS]

def save(path,value):
    Path(path).write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")

def emit(kind,value):
    print(kind,json.dumps(value,allow_nan=False),flush=True)

def unique_targets(old,directory):
    values=[list(map(float,x)) for x in old]
    for path in sorted(directory.glob("actual-joint-hard-target-*.npz")):
        with np.load(path) as a:
            value=np.r_[a["actual_waist_parameters"],a["actual_cap_parameters"]]
            if value.shape!=(6,) or not np.isfinite(value).all():
                raise ArithmeticError("An actual saved hard target lost its six-parameter identity")
            values.append(value.tolist())
    attempted=directory/"actual-attempted-hard-targets.json"
    if attempted.is_file():
        for record in json.loads(attempted.read_text()):
            value=np.asarray(record["parameters"],float)
            if value.shape!=(6,) or not np.isfinite(value).all():
                raise ArithmeticError("An attempted hard target lost its six-parameter identity")
            values.append(value.tolist())
    unique={}
    for value in values:
        unique[tuple(value)]=value
    return list(unique.values())

def parent_after(cfg,summary,directory,root,index):
    accepted=int(summary["new_actual_joint_hard_and_soft_steps_accepted"])
    if accepted not in (0,1):
        raise ArithmeticError("The single scientific step has an invalid acceptance count")
    old_count=int(cfg["restored_global_physical_steps"])
    if int(summary["total_global_physical_steps"])!=old_count+accepted:
        raise ArithmeticError("The actual global count differs from its real acceptance")
    prefix="native-actual-chain-step-%02d"%index
    retained=root/prefix
    retained.mkdir()
    for member in MEMBERS:
        path=directory/member
        if not path.is_file():raise FileNotFoundError(path)
        # A local hard link preserves the same bytes without duplicating
        # the previous large physical field. Every child writes a new dir.
        os.link(path,retained/member)
    with np.load(retained/WHOLE) as a:
        total=int(a["new_global_physical_steps_accepted"])+int(a["prior_global_physical_steps_restored"])
        if total!=old_count+accepted:raise ArithmeticError("The complete actual field count differs from its summary")
        if int(a["new_physical_steps_accepted"])!=cfg["restored_physical_steps"]:
            raise ArithmeticError("The original physical provenance changed")
        if int(a["new_joint_steps_accepted"])+int(a["prior_joint_steps_restored"])!=cfg["restored_joint_steps"]:
            raise ArithmeticError("The original joint provenance changed")
    nxt=json.loads(json.dumps(cfg))
    final=summary["final_full"]
    nxt["physical_member"]=nxt["atlas_member"]=prefix+"/"+WHOLE
    nxt["parent_checkpoint_member"]=prefix+"/"+PARAMETERS
    nxt["restored_global_physical_steps"]=old_count+accepted
    nxt["restored_parent_joint_steps"]=0
    nxt["starting_closed_waist_parameters"]=final["released_closed_waist_parameters"]
    nxt["starting_cap_parameters"]=final["released_positive_cap_parameters"]
    nxt["initial_diameter_epigraph"]=final["geometry"]["actual_initial_diameter_epigraph"]
    nxt["retained_parent_metric"]={k:final["metric"][k] for k in nxt["retained_parent_metric"]}
    nxt["minimum_retained_metric_sites"]=int(summary["metric_sites"])
    nxt["minimum_retained_geometry_sites"]=int(summary["geometry_sites"])
    nxt["global_parent_native_run"]=int(os.environ["GITHUB_RUN_ID"])
    nxt["global_parent_chain_step"]=index
    nxt.pop("global_parent_native_job",None)
    nxt["previous_eight_hard_targets_in_waist_cap_order"]=unique_targets(
        nxt.get("previous_eight_hard_targets_in_waist_cap_order",[]),directory)
    for j,item in enumerate(nxt["global_grid_inputs"]):
        item["mapping_member"]=item["retained_load_member"]=prefix+"/"+LOADS[j]
        item["retained_objective_value"]=summary["whole_global_objective_values"][j]
    nxt["inherited_global_native"]=dict(run=int(os.environ["GITHUB_RUN_ID"]),
        chain_step=index,restored_joint_steps=nxt["restored_joint_steps"],
        new_global_steps=accepted,total_global_steps=old_count+accepted,
        new_cones=summary["actual_new_cones"],old_parent_PDE_solves=0,
        new_hard_targets=summary["actual_new_hard_target_attempts"])
    nxt["current_hard_increment_discretization"]["finite_path"]=(
        "actual immediately preceding accepted field plus the true H%d finite difference plus the affine soft increment"
        %int(nxt["released_cap_darboux_order"]))
    return nxt

def main(config,root,out):
    began=time.perf_counter()
    root=root.resolve();out=out.resolve();out.mkdir(parents=True,exist_ok=True)
    cfg=json.loads(json.dumps(config))
    initial_count=int(cfg["restored_global_physical_steps"])
    source=Path(__file__).with_name("single_true_waist_step.py")
    raw=source.read_bytes()
    digest=hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
    if digest!=cfg["chain_single_step_source_blob"]:
        raise ArithmeticError("The pinned original scientific step changed")
    compile(raw,str(source),"exec")
    cfg["source_script"]="scripts/single_true_waist_step.py"
    cfg["source_git_blob"]=digest
    steps=[];latest=None;failed=False
    stop="Configured finite successive-step count reached; last actual endpoint retained"
    for index in range(int(config["chain_maximum_new_steps"])):
        elapsed=time.perf_counter()-began
        remaining=float(config["chain_seconds_budget"])-elapsed
        if remaining<float(config["chain_minimum_remaining_seconds"]):
            stop="Finite native budget; the last accepted actual parent is retained"
            break
        directory=out/("step-%02d"%index);directory.mkdir()
        cfg["seconds_budget"]=min(float(config["seconds_budget"]),remaining)
        config_path=directory/"exact-current-parent-config.json"
        save(config_path,cfg)
        emit("ACTUAL_SUCCESSIVE_TRUE_WAIST_BEGIN",dict(index=index,
            parent_global_steps=cfg["restored_global_physical_steps"],
            metric_sites=cfg["minimum_retained_metric_sites"],
            geometry_sites=cfg["minimum_retained_geometry_sites"],
            parent_objectives=[v["retained_objective_value"] for v in cfg["global_grid_inputs"]],
            remaining_native_seconds=remaining))
        run=subprocess.run([sys.executable,str(source),str(config_path),str(root),str(directory)])
        if run.returncode or not (directory/"summary.json").is_file():
            stop="A child implementation failed; all previous actual fields and partial targets are preserved"
            failed=True
            steps.append(dict(index=index,child_exit_code=run.returncode,status="partial",
                actual_checkpoint_directory=directory.name))
            break
        summary=json.loads((directory/"summary.json").read_text())
        item={k:summary[k] for k in (
            "total_global_physical_steps","new_actual_joint_hard_and_soft_steps_accepted",
            "whole_global_objective_values","metric_sites","geometry_sites","seconds",
            "actual_new_cones","actual_new_hard_target_attempts",
            "successful_new_hard_target_evaluations","old_parent_Poisson_solves_repeated",
            "retained_latest_qualified_direction_after_a_later_failure",
            "final_qualified_direction_kind","final_qualified_raw_member","stop")}
        item.update(index=index,actual_checkpoint_directory=directory.name)
        steps.append(item)
        latest=dict(directory=directory.name,result=summary)
        emit("ACTUAL_SUCCESSIVE_TRUE_WAIST_STEP",item)
        save(out/"successive-actual-step-progress.json",dict(initial_global_steps=initial_count,
            steps=steps,latest_checkpoint_directory=directory.name,completion_claimed=False))
        cfg=parent_after(cfg,summary,directory,root,index)
        # The artifact-relative names are explicit; a future restoration must
        # prefix them with that artifact's real id, size and digest.
        template=json.loads(json.dumps(cfg))
        for key in ("physical_member","atlas_member","parent_checkpoint_member"):
            template[key]="__ACTUAL_ARTIFACT_ID__/"+directory.name+"/"+Path(template[key]).name
        for j,grid in enumerate(template["global_grid_inputs"]):
            grid["mapping_member"]=grid["retained_load_member"]=(
                "__ACTUAL_ARTIFACT_ID__/"+directory.name+"/"+LOADS[j])
        save(out/"latest-actual-parent-config-template.json",template)
        if not summary["new_actual_joint_hard_and_soft_steps_accepted"]:
            stop="The new actual base produced no accepted step; preserve it for a changed input, with no automatic replay"
            break
    result=dict(initial_global_steps=initial_count,steps=steps,
        total_global_physical_steps=(latest["result"]["total_global_physical_steps"] if latest else initial_count),
        new_accepted_steps=sum(int(s.get("new_actual_joint_hard_and_soft_steps_accepted",0)) for s in steps),
        latest_checkpoint_directory=latest["directory"] if latest else None,
        final_full=latest["result"]["final_full"] if latest else None,
        whole_global_objective_values=latest["result"]["whole_global_objective_values"] if latest else None,
        seconds=time.perf_counter()-began,stop=stop,child_failed=failed,
        every_child_uses_the_immediately_preceding_actual_field=True,
        old_accepted_steps_or_parent_PDE_replayed=False,
        original_actual_nonlinear_acceptance_gates_unchanged=True,
        old_optimizer_termination_is_not_reclassified_as_solved=True,
        continuous_common_metric_or_reach_claimed=False,completion_claimed=False)
    save(out/"summary.json",result)
    emit("ACTUAL_SUCCESSIVE_TRUE_WAIST_RESULT",result)
    if failed:raise RuntimeError(stop)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
