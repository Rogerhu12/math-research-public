#!/usr/bin/env python3
"""Run157 complete candidate search, once-only metric freeze, and refinements.

No --quick, --smoke, or reduced-budget option exists. Each design seed must
finish D1,D2,D3; then one metric is frozen from the twelve completed outputs.
Every frozen run executes F1,F2,F3 without altering its metric descriptor.
Scientific execution belongs in the public Actions contract, never locally.
"""
from __future__ import annotations
import argparse
import gc
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shutil
import sys
import time
import traceback
import numpy as np
import scipy
from scipy.sparse.linalg import LinearOperator, lsmr
import torch
from torch.func import jvp, vjp
from r1233_world_geometry import (
    STAGES, DESIGN_SEEDS, Geometry, Layout, manifest, canonical_json, sha_json,
    metric_descriptor, anchor_theta, seed_state, solve_grid, preconditioner,
    prolong, tt, DT, sampled_constraint_report,
)

WORKER_BLOCK_STEPS = 32

def atomic_json(path,obj):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+".tmp")
    tmp.write_text(json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)

def source_identity():
    here=Path(__file__).resolve()
    files=[here,here.with_name("r1233_world_geometry.py"),
           here.with_name("r1233_world_audit.py")]
    return {p.name:{"bytes":p.stat().st_size,
                     "sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
            for p in files if p.exists()}

def environment_identity():
    return {"python":sys.version,"numpy":np.__version__,"scipy":scipy.__version__,
            "torch":torch.__version__,"platform":platform.platform(),
            "threads":torch.get_num_threads(),
            "github_run_id":os.environ.get("GITHUB_RUN_ID"),
            "github_sha":os.environ.get("GITHUB_SHA"),
            "github_run_attempt":os.environ.get("GITHUB_RUN_ATTEMPT")}

def log(path,event):
    ev=dict(event); ev["utc"]=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())
    with Path(path).open("a") as out:
        out.write(canonical_json(ev)+"\n")
    print(canonical_json(ev),flush=True)

def save_state(path,x,meta):
    path=Path(path); tmp=path.with_name(path.name+".tmp")
    arr=np.asarray(x,dtype=np.float64)
    meta=dict(meta)
    meta["x_sha256"]=hashlib.sha256(np.asarray(arr,dtype="<f8").tobytes()).hexdigest()
    with tmp.open("wb") as f:
        np.savez_compressed(f,x=arr,meta=np.array(canonical_json(meta)))
    os.replace(tmp,path)

def load_state(path):
    with np.load(path,allow_pickle=False) as f:
        x=f["x"].copy(); meta=json.loads(str(f["meta"]))
    actual=hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest()
    if meta.get("x_sha256")!=actual:
        raise RuntimeError("Saved coefficient bytes do not match their actual state identity")
    return x,meta

def guards_inactive(q):
    vals=q["cap_gram_max"]+q["band_gram_max"]
    return all(np.isfinite(vals)) and q["min_q0_prime"]>.05 and q["min_q1_prime"]>.05 and q["max_abs_theta_prime"]<.98

def load_anchor_state(directory,stage):
    path=Path(directory)/"anchor_state.npz"
    raw=path.read_bytes()
    with np.load(path,allow_pickle=False) as f:
        coeff=np.asarray(f["coeff"],dtype=np.float64).copy()
        ap=float(f["ap"]); meta=json.loads(str(f["meta"]))
    if (meta.get("stage")!=stage.name or meta.get("modes")!=stage.anchor_modes or
        meta.get("manifest_hash")!=sha_json(manifest()) or
        meta.get("source_identity")!=source_identity() or
        coeff.shape!=(stage.anchor_modes,) or not np.all(np.isfinite(coeff)) or
        not math.isfinite(ap)):
        raise RuntimeError("Original stage anchor identity or contents changed")
    binding={"stage":stage.name,"modes":stage.anchor_modes,
             "archive_sha256":hashlib.sha256(raw).hexdigest(),
             "coeff_sha256":hashlib.sha256(np.asarray(coeff,dtype="<f8").tobytes()).hexdigest(),
             "ap_hex":ap.hex()}
    return {"coeff":coeff,"ap":ap,"holdout_max":meta["holdout_max"],
            "history":meta["history"]},binding

def ensure_anchor_state(directory,stage,ap_override=None):
    directory=Path(directory); path=directory/"anchor_state.npz"
    if not path.exists():
        if (directory/"checkpoint.npz").exists() or (directory/"best.npz").exists():
            raise RuntimeError("A saved iteration lost its original anchor; reconstruction is forbidden")
        anchor=anchor_theta(stage.anchor_modes)
        computed_ap=float(anchor["ap"])
        if ap_override is not None:
            anchor["ap"]=float(ap_override)
        meta={"stage":stage.name,"modes":stage.anchor_modes,
              "manifest_hash":sha_json(manifest()),"source_identity":source_identity(),
              "holdout_max":anchor["holdout_max"],"history":anchor["history"],
              "computed_quadrature_ap_hex":computed_ap.hex(),
              "retained_original_ap_hex":float(anchor["ap"]).hex()}
        tmp=path.with_name(path.name+".tmp")
        with tmp.open("wb") as f:
            np.savez_compressed(f,coeff=np.asarray(anchor["coeff"],np.float64),
                                ap=np.array(anchor["ap"],np.float64),
                                meta=np.array(canonical_json(meta)))
        os.replace(tmp,path)
    anchor,binding=load_anchor_state(directory,stage)
    if ap_override is not None and float(anchor["ap"]).hex()!=float(ap_override).hex():
        raise RuntimeError("A new resolution changed the fixed original p observation")
    # These auxiliary readouts do not replace the authoritative immutable archive.
    coeff_path=directory/"anchor_theta_coeff.npy"
    if coeff_path.exists():
        if not np.array_equal(np.load(coeff_path,allow_pickle=False),anchor["coeff"]):
            raise RuntimeError("Auxiliary original anchor coefficient file changed")
    else:
        with coeff_path.with_suffix(".npy.tmp").open("wb") as f:
            np.save(f,anchor["coeff"])
        os.replace(coeff_path.with_suffix(".npy.tmp"),coeff_path)
    summary={"modes":stage.anchor_modes,"ap":anchor["ap"],
             "holdout_max":anchor["holdout_max"],"history":anchor["history"],
             "anchor_identity":binding}
    aux=directory/"anchor_summary.json"
    if aux.exists():
        if json.loads(aux.read_text())!=summary:
            raise RuntimeError("Auxiliary original anchor summary changed")
    else:
        atomic_json(aux,summary)
    return anchor,binding

def validate_state(path,stage,seed,frozen_hash=None,frozen=None,complete=False):
    x,meta=load_state(path)
    count=meta.get("completed_steps")
    if (meta.get("stage")!=stage.name or meta.get("seed")!=int(seed) or
        meta.get("manifest_hash")!=sha_json(manifest()) or
        meta.get("source_identity")!=source_identity() or
        meta.get("declared_steps")!=stage.outer_steps or
        meta.get("status") not in ("running","complete") or
        type(count) is not int or not (0<=count<=stage.outer_steps) or
        meta.get("frozen_metric_hash")!=frozen_hash or
        x.shape!=(Layout(stage).size,) or not np.all(np.isfinite(x))):
        raise RuntimeError("State seed/stage/budget/manifest/source/layout identity changed")
    if complete and (meta.get("status")!="complete" or count!=stage.outer_steps):
        raise RuntimeError("An incomplete state cannot be used as a completed parent")
    _,anchor_id=load_anchor_state(Path(path).parent,stage)
    if meta.get("anchor_identity")!=anchor_id:
        raise RuntimeError("Iteration state does not bind its actual original anchor")
    if frozen_hash is not None:
        actual=np.asarray(Layout(stage).split(x)["metric"])
        if sha_json(metric_descriptor(actual))!=frozen_hash:
            raise RuntimeError("State contains different actual frozen metric bytes")
        if frozen is not None and not np.array_equal(actual,np.asarray(frozen)):
            raise RuntimeError("State actual metric differs from the requested frozen input")
    return x,meta

def stage_by_name(name):
    for s in STAGES:
        if s.name==name: return s
    raise ValueError(name)

def solve_stage(stage,seed,out,old_state=None,frozen=None,resume=None):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    logpath=out/"iterations.jsonl"
    parent_ap=None
    if old_state is not None:
        index=STAGES.index(stage)
        if index==0: raise RuntimeError("D1 has no scientific predecessor")
        previous=STAGES[index-1]
        parent_hash=None if frozen is None else sha_json(metric_descriptor(frozen))
        validate_state(old_state,previous,seed,parent_hash,frozen,complete=True)
        parent_anchor,_=load_anchor_state(Path(old_state).parent,previous)
        parent_ap=parent_anchor["ap"]
    anchor,anchor_id=ensure_anchor_state(out,stage,parent_ap)
    geom=Geometry(stage,anchor,frozen_metric=frozen)
    grid=solve_grid(stage,False)
    manifest_hash=sha_json(manifest())
    start=0; damping=1e-3; trust=4.; accepted_count=0; count_jvp=0; count_vjp=0
    frozen_hash=None if frozen is None else sha_json(metric_descriptor(frozen))
    if resume is not None:
        x,meta=validate_state(resume,stage,seed,frozen_hash,frozen,complete=False)
        if (meta["stage"]!=stage.name or meta["manifest_hash"]!=manifest_hash or
            meta.get("source_identity")!=source_identity()):
            raise RuntimeError("Resume input is not the same declared stage/manifest")
        if meta.get("frozen_metric_hash")!=frozen_hash:
            raise RuntimeError("Resume changed the frozen metric")
        start=int(meta["completed_steps"])
        damping=float(meta["damping"]); trust=float(meta["trust"])
        accepted_count=int(meta["accepted_count"])
        count_jvp=int(meta.get("count_jvp",0)); count_vjp=int(meta.get("count_vjp",0))
        if len(x)!=geom.layout.size:
            raise RuntimeError("Resume layout mismatch")
    elif old_state is None:
        x=seed_state(geom,seed)
    else:
        ox,om=load_state(old_state)
        ospec=stage_by_name(om["stage"])
        x=prolong(Layout(ospec),ox,geom.layout)
    if frozen is not None:
        x[geom.layout.slices["metric"]]=frozen
    scale=preconditioner(geom.layout)
    if frozen is not None:
        scale[geom.layout.slices["metric"]]=0.
    full_cap_count=len(grid["u"])*len(grid["v"])*len(grid["t"])
    block_grids=[]
    for startu in range(0,len(grid["u"]),24):
        bg=dict(grid); bg["u"]=grid["u"][startu:startu+24]
        block_grids.append(bg)
    rfunctions=[(lambda z,bg=bg,i=i:geom.residual_block(z,bg,full_cap_count,i==0))
                for i,bg in enumerate(block_grids)]
    block_sizes=[]
    with torch.no_grad():
        for fun in rfunctions:
            block_sizes.append(int(fun(tt(x)).numel()))
    block_ends=np.cumsum([0]+block_sizes)
    def evaluate(xx):
        ans=[]
        with torch.no_grad():
            for fun in rfunctions:
                ans.append(fun(tt(xx)).detach().numpy())
        return np.concatenate(ans)
    rr=evaluate(x)
    if not np.all(np.isfinite(rr)):
        raise RuntimeError("Nonfinite full-stage initializer")
    best_x=x.copy(); best_cost=float(np.dot(rr,rr)/2)
    if resume is not None and (out/"best.npz").exists():
        bx,bm=validate_state(out/"best.npz",stage,seed,frozen_hash,frozen,complete=False)
        if bm.get("source_identity")!=source_identity() or bm["completed_steps"]>start:
            raise RuntimeError("Saved best point changed its source")
        br=evaluate(bx); bc=float(np.dot(br,br)/2)
        if np.all(np.isfinite(br)) and bc<best_cost:
            best_x=bx; best_cost=bc
    # A stage's predeclared outer budget is executed completely. A small residual
    # is logged but does not turn an early stage into an accepted result.
    end=min(stage.outer_steps,start+WORKER_BLOCK_STEPS)
    logpath=out/("iterations-block-%02d.jsonl"%(start//WORKER_BLOCK_STEPS))
    for it in range(start,end):
        x_tensor=tt(x)
        r=evaluate(x)
        if not np.all(np.isfinite(r)):
            raise RuntimeError("Current accepted state became nonfinite")
        cost=float(np.dot(r,r)/2)
        nrow=len(r); ncol=len(x)
        pc=tt(scale)
        this_jvp=0; this_vjp=0
        def mv(v):
            nonlocal this_jvp
            this_jvp+=1
            vv=tt(np.asarray(v).reshape(-1))*pc
            values=[]
            for fun in rfunctions:
                _,ans=jvp(fun,(x_tensor,),(vv,))
                values.append(ans.detach().numpy())
            return np.concatenate(values)
        def rmv(v):
            nonlocal this_vjp
            this_vjp+=1
            cot=np.asarray(v).reshape(-1)
            total=np.zeros(ncol)
            for bi,fun in enumerate(rfunctions):
                value,back=vjp(fun,x_tensor)
                part=back(tt(cot[block_ends[bi]:block_ends[bi+1]]))[0]
                total+=part.detach().numpy()
                del value,back,part
            return total*scale
        lin=LinearOperator((nrow,ncol),matvec=mv,rmatvec=rmv,dtype=np.float64)
        # Fixed complete Krylov ceiling; lsmr may meet its own backward-error
        # criterion sooner. It never changes the nonlinear/stage budget.
        forcing=min(1e-3,max(1e-11,0.02*math.sqrt(max(cost,1e-30))))
        ans=lsmr(lin,-r,damp=math.sqrt(damping),atol=forcing,btol=forcing,
                 conlim=1e12,maxiter=stage.krylov_steps,show=False)
        z=np.asarray(ans[0]); zn=float(np.linalg.norm(z))
        if zn>trust: z=z*(trust/zn)
        step=scale*z
        if frozen is not None:
            step[geom.layout.slices["metric"]]=0.
        accepted=False; factor=0.; new_cost=cost; trial_r=None
        for ls in range(10):
            factor=2.**(-ls)
            xt=x+factor*step
            if frozen is not None:
                xt[geom.layout.slices["metric"]]=frozen
            rt=evaluate(xt)
            if np.all(np.isfinite(rt)):
                ct=float(np.dot(rt,rt)/2)
                if ct<cost or (ct<=cost+1e-29 and np.max(np.abs(rt))<1e-11):
                    accepted=True; x=xt; trial_r=rt; new_cost=ct; break
        if accepted:
            accepted_count+=1
            damping=max(1e-16,damping/2)
            trust=min(32.,trust*(1.25 if factor==1 else .9))
            if new_cost<best_cost:
                best_cost=new_cost; best_x=x.copy()
        else:
            damping=min(1e12,damping*8)
            trust=max(1e-8,trust/2)
        count_jvp+=this_jvp; count_vjp+=this_vjp
        row={"stage":stage.name,"seed":int(seed),"iteration":it+1,
             "declared_iterations":stage.outer_steps,"accepted":accepted,
             "cost":cost,"new_cost":new_cost,"best_cost":best_cost,
             "max_weighted_balanced_residual":float(np.max(np.abs(r))),
             "damping":damping,"trust":trust,"line_factor":factor,
             "step_norm":float(np.linalg.norm(step)),
             "krylov_stop":int(ans[1]),"krylov_iterations":int(ans[2]),
             "krylov_normr":float(ans[3]),"krylov_conda":float(ans[6]),
             "jvp_calls":this_jvp,"vjp_calls":this_vjp,
             "frozen_metric_hash":frozen_hash}
        log(logpath,row)
        meta={"stage":stage.name,"seed":int(seed),"manifest_hash":manifest_hash,
              "completed_steps":it+1,"declared_steps":stage.outer_steps,
              "damping":damping,"trust":trust,"accepted_count":accepted_count,
              "count_jvp":count_jvp,"count_vjp":count_vjp,
              "frozen_metric_hash":frozen_hash,"status":"running",
              "source_identity":source_identity(),"anchor_identity":anchor_id}
        save_state(out/"checkpoint.npz",x,meta)
        save_state(out/"best.npz",best_x,{**meta,"best_cost":best_cost})
        # Drop the retained reverse graph before constructing the next one.
        del lin,x_tensor,r,ans
        gc.collect()
    if end<stage.outer_steps:
        atomic_json(out/"worker_status.json",{
            "status":"CONTINUE_SAME_STAGE","stage":stage.name,
            "completed_steps":end,"declared_steps":stage.outer_steps,
            "manifest_hash":manifest_hash,"frozen_metric_hash":frozen_hash})
        return None
    final=best_x
    if frozen is not None:
        final[geom.layout.slices["metric"]]=frozen
    hold=solve_grid(stage,True)
    q=None
    for startu in range(0,len(hold["u"]),24):
        hg=dict(hold); hg["u"]=hold["u"][startu:startu+24]
        part=geom.physical_summary(final,hg)
        if q is None:
            q=part
        else:
            q["cap_gram_max"]=[max(a,b) for a,b in zip(q["cap_gram_max"],part["cap_gram_max"])]
            q["band_gram_max"]=[max(a,b) for a,b in zip(q["band_gram_max"],part["band_gram_max"])]
            q["max_gram"]=max(q["max_gram"],part["max_gram"])
            q["max_cap_radius"]=max(q["max_cap_radius"],part["max_cap_radius"])
            q["min_cap_vertical_speed"]=min(q["min_cap_vertical_speed"],part["min_cap_vertical_speed"])
            q["max_pole_curvature"]=max(q["max_pole_curvature"],part["max_pole_curvature"])
    meta={"stage":stage.name,"seed":int(seed),"manifest_hash":manifest_hash,
          "completed_steps":stage.outer_steps,"declared_steps":stage.outer_steps,
          "accepted_count":accepted_count,"count_jvp":count_jvp,"count_vjp":count_vjp,
          "frozen_metric_hash":frozen_hash,"status":"complete",
          "damping":damping,"trust":trust,"source_identity":source_identity(),
          "anchor_identity":anchor_id,"quality":q,"environment":environment_identity()}
    save_state(out/"complete.npz",final,meta)
    atomic_json(out/"complete.json",meta)
    log(logpath,{"stage":stage.name,"event":"complete","quality":q,
                 "completion_scope":"full numerical stage; not a continuous certificate"})
    return out/"complete.npz"

def design(args):
    if not (0<=args.seed<len(DESIGN_SEEDS)): raise ValueError("seed must be 0..11")
    out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    atomic_json(out/"manifest.json",manifest())
    atomic_json(out/"source_identity.json",source_identity())
    prev=None
    for stage in STAGES[:3]:
        sd=out/stage.name
        done=sd/"complete.npz"
        if done.exists():
            xx,mm=validate_state(done,stage,args.seed,complete=True)
            if (mm["status"]!="complete" or mm["manifest_hash"]!=sha_json(manifest()) or
                mm.get("source_identity")!=source_identity()):
                raise RuntimeError("A previous stage is incomplete or has a different contract")
            prev=done; continue
        checkpoint=sd/"checkpoint.npz"
        prev=solve_stage(stage,args.seed,sd,old_state=prev,
                         resume=checkpoint if checkpoint.exists() else None)
        if prev is None or stage.name!="D3":
            atomic_json(out/"worker_status.json",{"status":"CONTINUE_FULL_DESIGN",
                        "seed":args.seed,"last_stage":stage.name,
                        "manifest_hash":sha_json(manifest())})
            return
    _,meta=load_state(prev)
    atomic_json(out/"design_complete.json",{
        "seed":args.seed,"stages_complete":["D1","D2","D3"],
        "manifest_hash":sha_json(manifest()),"quality":meta["quality"],
        "state_path":"D3/complete.npz",
        "scope":"numerical design; no completeness claim"})

def freeze(args):
    root=Path(args.design_root); out=Path(args.out)
    rows=[]
    for seed in range(len(DESIGN_SEEDS)):
        dd=root/f"seed-{seed:02d}"
        record=json.loads((dd/"design_complete.json").read_text())
        if (record["stages_complete"]!=["D1","D2","D3"] or
            record.get("seed")!=seed or record.get("state_path")!="D3/complete.npz" or
            record["manifest_hash"]!=sha_json(manifest())):
            raise RuntimeError("All twelve complete original designs are required")
        xx,mm=validate_state(dd/"D3"/"complete.npz",STAGES[2],seed,complete=True)
        if (mm["completed_steps"]!=STAGES[2].outer_steps or
            mm.get("source_identity")!=source_identity()):
            raise RuntimeError("A design stopped before its whole declared budget")
        q=mm["quality"]
        if record.get("quality")!=q:
            raise RuntimeError("Design completion receipt is not the actual completed D3 report")
        penalty=max(0.,.12-q["min_q0_prime"],.12-q["min_q1_prime"],
                    q["max_abs_theta_prime"]-.94,q["max_cap_radius"]-1.99,
                    -q["min_cap_vertical_speed"],q["max_pole_curvature"]-2.40,
                    max(abs(z) for z in q["pole_height_range"])-1.99)
        score=q["max_gram"]+100*penalty
        rows.append((score,seed,xx,mm))
    rows.sort(key=lambda z:(z[0],z[1]))
    score,seed,xx,mm=rows[0]
    m=np.asarray(Layout(STAGES[2]).split(xx)["metric"])
    descriptor=metric_descriptor(m); digest=sha_json(descriptor)
    out.mkdir(parents=True,exist_ok=True)
    design_gates=[{"seed":s,"sampled_inequalities":sampled_constraint_report(mt["quality"]),
                   "holdout_three_gram_below_1e_minus_6":mt["quality"]["max_gram"]<=1e-6,
                   "guards_inactive":guards_inactive(mt["quality"])}
                  for _,s,_,mt in rows]
    for gate in design_gates:
        gate["passes_declared_d3_numerical_gates"]=(gate["sampled_inequalities"]["all_pass"] and
            gate["holdout_three_gram_below_1e_minus_6"] and gate["guards_inactive"])
    chosen_gate=next(g for g in design_gates if g["seed"]==seed)
    record={
        "descriptor":descriptor,"sha256":digest,"chosen_seed":seed,
        "selection_score":score,"manifest_hash":sha_json(manifest()),
        "all_design_sampled_gate_reports":design_gates,
        "number_designs_passing_declared_d3_numerical_gates":sum(g["passes_declared_d3_numerical_gates"] for g in design_gates),
        "chosen_design_passes_declared_d3_numerical_gates":chosen_gate["passes_declared_d3_numerical_gates"],
        "selected_input_status":("SAMPLED_D3_CANDIDATE_NOT_CERTIFIED" if chosen_gate["passes_declared_d3_numerical_gates"]
                                 else "BEST_ATTEMPT_HAS_FAILED_GATES_CONTINUING_FULL_REFINEMENT"),
        "all_design_scores":[{"seed":s,"score":sc,"quality":mt["quality"]}
                             for sc,s,_,mt in rows],
        "freeze_rule":"lowest independent full holdout maximum plus 100 times the maximum clock/frame/radius/vertical/pole-curvature violation; ties by seed",
        "scope":"one numerical candidate metric; no geometric acceptance yet"}
    if (out/"frozen_metric.json").exists():
        existing=json.loads((out/"frozen_metric.json").read_text())
        if existing!=record:
            raise RuntimeError("Existing frozen selection cannot be changed")
        saved,sm=validate_state(out/"frozen_input.npz",STAGES[2],seed,digest,m,complete=True)
        if not np.array_equal(saved,xx):
            raise RuntimeError("Existing frozen input differs from the original selected D3 state")
        return
    # Copy the immutable selected anchor before creating the scientific state.
    chosen=root/f"seed-{seed:02d}"/"D3"
    for name in ("anchor_state.npz","anchor_theta_coeff.npy","anchor_summary.json"):
        src=chosen/name; dst=out/name
        if dst.exists():
            if dst.read_bytes()!=src.read_bytes():
                raise RuntimeError("Interrupted freeze contains a different selected anchor")
        else:
            temp=dst.with_name(dst.name+".tmp"); shutil.copyfile(src,temp); os.replace(temp,dst)
    if (out/"frozen_input.npz").exists():
        saved,sm=validate_state(out/"frozen_input.npz",STAGES[2],seed,digest,m,complete=True)
        if not np.array_equal(saved,xx):
            raise RuntimeError("Interrupted freeze contains a different selected input")
    else:
        save_state(out/"frozen_input.npz",xx,{**mm,"frozen_metric_hash":digest})
    # The JSON is the LAST atomic commit marker. A restart before it completes
    # the same selected freeze; a restart after it validates and reuses it.
    atomic_json(out/"frozen_metric.json",record)
    print(canonical_json({"event":"metric_frozen","sha256":digest,
                          "seed":seed,"score":score}),flush=True)

def refine(args):
    freeze_dir=Path(args.frozen); out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    rec=json.loads((freeze_dir/"frozen_metric.json").read_text())
    if rec["manifest_hash"]!=sha_json(manifest()): raise RuntimeError("Changed contract")
    metric=np.array([float.fromhex(v) for v in rec["descriptor"]["coeff_hex"]])
    if sha_json(metric_descriptor(metric))!=rec["sha256"]: raise RuntimeError("Metric hash mismatch")
    prev=freeze_dir/"frozen_input.npz"
    seed=int(rec["chosen_seed"]); results=[]
    validate_state(prev,STAGES[2],seed,rec["sha256"],metric,complete=True)
    for stage in STAGES[3:]:
        sd=out/stage.name; done=sd/"complete.npz"
        if done.exists():
            _,meta=validate_state(done,stage,seed,rec["sha256"],metric,complete=True)
            if (meta["frozen_metric_hash"]!=rec["sha256"] or
                meta["completed_steps"]!=stage.outer_steps or meta["status"]!="complete" or
                meta.get("source_identity")!=source_identity()):
                raise RuntimeError("Existing refinement changed or did not finish its input")
            prev=done
        else:
            checkpoint=sd/"checkpoint.npz"
            prev=solve_stage(stage,seed,sd,old_state=prev,frozen=metric,
                             resume=checkpoint if checkpoint.exists() else None)
            if prev is None or stage.name!="F3":
                atomic_json(out/"worker_status.json",{"status":"CONTINUE_FROZEN_REFINEMENT",
                            "last_stage":stage.name,"frozen_metric_hash":rec["sha256"],
                            "manifest_hash":sha_json(manifest())})
                return
        _,meta=load_state(prev); results.append(meta["quality"])
    numerical=all(guards_inactive(q) for q in results)
    hard=[sampled_constraint_report(q) for q in results]
    monotone=all(results[j]["max_gram"]<results[j-1]["max_gram"] for j in range(1,3))
    under=results[-1]["max_gram"]<=1e-6
    atomic_json(out/"refinement_complete.json",{
        "stages_complete":["F1","F2","F3"],"frozen_metric_hash":rec["sha256"],
        "manifest_hash":sha_json(manifest()),"quality":results,
        "holdout_three_gram_below_1e_minus_6":under,
        "strictly_decreasing_holdout_error":monotone,
        "valid_clocks_and_frames":numerical,
        "all_declared_sampled_inequality_reports":hard,
        "final_declared_sampled_inequalities_pass":hard[-1]["all_pass"],
        "machine_floor_established":False,"continuous_certificate":False,
        "status":"NUMERICAL_CANDIDATE" if under and monotone and numerical and hard[-1]["all_pass"] else "NUMERICAL_GATES_FAILED",
        "completion_warning":"A grid maximum is not an all-angle/all-time bound or a global reach certificate."})

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="command",required=True)
    d=sub.add_parser("design"); d.add_argument("--seed",type=int,required=True); d.add_argument("--out",required=True)
    f=sub.add_parser("freeze"); f.add_argument("--design-root",required=True); f.add_argument("--out",required=True)
    r=sub.add_parser("refine"); r.add_argument("--frozen",required=True); r.add_argument("--out",required=True)
    a=p.parse_args()
    torch.set_num_threads(max(1,min(4,os.cpu_count() or 1)))
    try:
        {"design":design,"freeze":freeze,"refine":refine}[a.command](a)
    except BaseException as exc:
        out=Path(getattr(a,"out","run157-failure")); out.mkdir(parents=True,exist_ok=True)
        atomic_json(out/"failure.json",{
            "error_type":type(exc).__name__,"error":str(exc),
            "traceback":traceback.format_exc(),"manifest_hash":sha_json(manifest()),
            "source_identity":source_identity(),"environment":environment_identity(),
            "status":"FAILED_NO_COMPLETENESS_CLAIM"})
        raise

if __name__=="__main__":
    main()
