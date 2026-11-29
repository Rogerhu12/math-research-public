"""Take a bounded 8-coordinate physical step before expanding the registered whole-shell operator."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
from zipfile import ZipFile
import sys

import numpy as np
from scipy.optimize import lsq_linear

from r851_native_paid_book import aid, ClockStop, plain, save_json, rebuild
from r754_ranged_zip import api, RangedArchive
from r884_actual_whole_transferred_cone_and_paired_shoulders import make_models
from r893_actual_larger_static_shoulder_and_complete_active_world import good
from r917_whole_four_grid_and_positive_phase_observations import grid
from r924_matched_open_Enneper_collars_and_fixed_whole_metric import ID, prepare
from r929_actual_broadened_Enneper_connector_and_whole_world import assessment, local_rows, pack, unpack
from r931_registered_alternating_bridge_and_two_remaining_shoulders import Candidate
from r931_direct_registered_world_from_selected_checkpoints import ROOT, read, setup
from r931_first_complete_operator_with_minimal_continuation import export, COMPACT

STATE = ROOT / "subspace-state.json"
SOLVE = (ValueError, ArithmeticError, FloatingPointError, np.linalg.LinAlgError)


def candidates(port, n, insertion):
    names = {tuple(name): 338+i for i,name in enumerate(port.names)}
    # At complete insertion the 336 inherited warm-shape derivatives are identically zero.
    # The material metric's last ten parameters stay fixed. Active shape, cone phase, and
    # insertion coordinates change the world on the very same registered metric.
    rows = [
        n-1,
        names[("end_displacement", 0, 2)],
        names[("end_displacement", 1, 1)],
        names[("broad_arched", 0, 2, 2, 0)],
        names[("broad_arched", 0, 1, 1, 1)],
        names[("middle", "rate", 0, 0, 0, 0)],
        names[("outer", "trace", 0, 2, 0, 0)],
        n-2,
        names[("end_displacement", 0, 1)],
        names[("end_displacement", 1, 2)],
        names[("broad_arched", 0, 0, 1, 0)],
        names[("broad_arched", 1, 2, 0, 0)],
        names[("middle", "roll", 0, 0, 2, 1)],
        names[("outer", "middle", 0, 2, 0, 0)],
        port.endpoint_column,
        names[("outer", "trace", 1, 0, 1, 0)],
    ]
    if insertion < 1.:
        # Two actual moving-parent coordinates enter the expanded search after the blend opens.
        rows[13],rows[15]=72,192
    if len(set(rows))!=16 or any(i is None or not 0<=i<n for i in rows):
        raise ValueError("different registered coordinate layout")
    return rows


def summary(after):
    return dict(rank=after["rank"], eta=after["eta"].tolist(), rms=after["rms"].tolist(),
                gates=after["geometry"].tolist(), reference_diameter_bound=after["common_diameter"],
                spatial_mode=after["k"], spatial_scale=after["sc"])


def all_finite(after):
    return bool(np.all(np.isfinite(np.r_[after["eta"],after["rms"],after["geometry"],after["rank"],
                                         after["common_diameter"]])))


def compact_parent(run_id,head):
    """Read the registered vectors and only those old compact derivatives needed below."""
    with api("/actions/runs/"+str(run_id)) as f:
        run=json.load(f)
    if run["status"]!="completed" or run["head_sha"]!=head or run["head_repository"]["full_name"]!="Rogerhu12/math-research-public":
        raise ValueError("the specified R931 parent is not naturally complete at the given commit")
    with api("/actions/runs/"+str(run_id)+"/artifacts?per_page=100") as f:
        items=json.load(f)["artifacts"]
    names={f"r931-current-signed-arch-continuation-{run_id}-{run['run_attempt']}",
           f"r931-bounded-coordinate-continuation-{run_id}-{run['run_attempt']}"}
    entries=[r for r in items if r["name"] in names and not r["expired"]]
    if len(entries)!=1:raise ValueError("missing unambiguous compact R931 continuation")
    obj=entries[0];check=obj.get("digest","")
    if not check.startswith("sha256:") or len(check)!=71:raise ValueError("missing finalized artifact digest")
    spec=dict(run_id=run_id,head_sha=head,artifact_id=obj["id"],artifact_bytes=obj["size_in_bytes"],artifact_sha256=check[7:])
    folder=ROOT/"selected-previous-checkpoint";folder.mkdir(exist_ok=True)
    with RangedArchive(spec,authenticated=True) as stream,ZipFile(stream) as z:
        members=set(z.namelist())
        def take(name):
            if name not in members:return None
            data=z.read(name);dest=folder/name
            dest.parent.mkdir(exist_ok=True,parents=True);dest.write_bytes(data);return dest
        checkpoint=take("subspace-state.json") or take("checkpoint.json")
        if checkpoint is None:raise ValueError("the compact scientific parent has no saved shape state")
        prior=take("partial-readout.json")
        if "selected-cost.jsonl" in members:
            ledger=take("selected-cost.jsonl");inventory=take("retained-operator-members.json")
            pins={v["file"]:v for v in read(inventory)}
            kept=[]
            for line in ledger.read_bytes().splitlines():
                record=json.loads(line);name=record["file"]
                if record["kind"] not in ("R931_all_original_and_current_shoulder_columns_on_frozen_rows",
                                          "R931_selected_registered_physical_columns_v1"):continue
                if Path(name).name!=name:raise ValueError("invalid old compact member")
                # Keep small spatial blocks, including the archived warm columns. Exact matching is done at use.
                dest=take("units/"+name);pin=pins[name]
                if dest is None or pin["bytes"]!=dest.stat().st_size or hashlib.sha256(dest.read_bytes()).hexdigest()!=pin["sha256"]:
                    raise ValueError("previous compact derivative differs")
                kept.append(record)
            save_json(folder/"columns.json",kept)
        save_json(folder/"source.json",dict(official=spec,conclusion=run["conclusion"],
                  former_pending=read(prior).get("exact_next",read(prior).get("unpaid")) if prior else None,
                  selected_bytes=stream.bytes_received))
    return checkpoint


def recovered_columns(ctx,indices):
    folder=ROOT/"selected-previous-checkpoint"
    inventory=folder/"columns.json"
    if not inventory.exists():return {}
    out={}
    for row in read(inventory):
        old=row["key"]
        if len(old)!=5 or old[:4]!=json.loads(plain(ctx)):continue
        cols=old[4]
        overlap=set(indices).intersection(cols)
        if not overlap:continue
        with np.load(folder/"units"/row["file"],allow_pickle=False) as saved:
            meta=json.loads(bytes(saved["meta"]).decode())
            if meta["kind"]!=row["kind"] or meta["key"]!=old:raise ValueError("different old physical derivative")
            matrix=rebuild(meta["data"],saved)
            if matrix.ndim!=2 or matrix.shape[1]!=len(cols) or not np.all(np.isfinite(matrix)):
                raise ValueError("malformed compact derivative matrix")
            for c in overlap:out[c]=matrix[:,cols.index(c)].copy()
    return out


def start_vector(host,port,opt,source):
    seed = dict(host.seeds)["893"]
    a,b=opt["positive_R917_A_and_insertion"][0]
    shape=port.pack(seed,*host.seed_amplitudes["893"])
    baseline=pack(shape,a,b)
    if source is None:
        return baseline,dict(kind="registered_R893_source",original=aid(seed))
    doc=read(source)
    if doc.get("method")=="R931-bounded-coordinate-step-v1":
        z=np.asarray(doc["z"],dtype="<f8"); identity=doc["q_id"]
        if doc["port"]!=json.loads(plain(port.port_id)) or doc["initial_q_id"]!=aid(baseline):
            raise ValueError("different physical port or starting shape")
    else:
        key=["direct",0,"893",0]
        row=doc["branches"].get(plain(key))
        if row is None:
            if any(v.get("accepts") for v in doc["branches"].values()):
                raise ValueError("registered parent updated another physical branch")
            return baseline,dict(kind="explicit initial R893 state; prior had no saved first-branch step",
                                 original=aid(baseline),former_frontier=doc.get("next"))
        if row["seed"]!=key or row["selected"]!="893":
            raise ValueError("different original R931 physical branch")
        z=np.asarray(row["z"],dtype="<f8"); identity=row["id"]
    if aid(z)!=identity or z.shape!=baseline.shape or not np.array_equal(z[-10:],baseline[-10:]):
        raise ValueError("published current shape or frozen material differs")
    return z,dict(kind="prior_registered_R931_checkpoint",sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  original_shape=identity)


def coordinate_step(J,r,base,lower,upper,opt,trust):
    if not np.all(np.isfinite(np.r_[J.ravel(),r])):raise ValueError("nonfinite restricted operator")
    aug=np.vstack((J,opt["damping"]*np.eye(J.shape[1])))
    rhs=np.r_[-r,np.zeros(J.shape[1])]
    solution=lsq_linear(aug,rhs,bounds=(lower-base,upper-base),method="bvls")
    if not solution.success:raise ArithmeticError(solution.message)
    p=solution.x
    p=p*min(1.,trust/max(1.e-300,np.linalg.norm(p)))
    slope=float(r@(J@p))
    return p,slope


def solve(req,opt,incoming):
    if (req["scope"]["active_metric_variant"]!="R924" or req["scope"]["active_spatial_input"]!="R931"
            or opt["active_target_for_the_new_rows"]!=ID):
        raise ValueError("different fixed metric or registered family")
    opening={}
    state=None
    try:
        host=setup(req,opt,ROOT,opening)
        domain=prepare(host)
        method,sign=opt["shoulder_constructions"][0]
        widths,offsets=opt["transition_widths_and_six_start_offsets"][0]
        if method!="independent_outgoing" or widths!=[.1,.1] or any(offsets):
            raise ValueError("the registered R931 first branch differs")
        port=Candidate(host,domain,method,sign,opt["cone_radial_cells"],opt["angular_control_nodes"],
                       opt["positive_length_nodes"],widths,opt["radius"],offsets)
        lower,upper=port.limits();n=len(lower)
        seed,provenance=start_vector(host,port,opt,incoming)
        initial,_=start_vector(host,port,opt,None)
        inherited=read(incoming) if incoming is not None else {}
        if STATE.is_file():
            state=read(STATE)
            if state["identity"]!=host.book.fresh.id:raise ValueError("different optimization identity")
        else:
            state=dict(method="R931-bounded-coordinate-step-v1",identity=host.book.fresh.id,source=provenance,
                       port=json.loads(plain(port.port_id)),initial_q_id=aid(initial),z=seed.tolist(),q_id=aid(seed),
                       level=0,iteration=0,width=8,attempts=[],accepted=[],next=None,complete=False)
        if not STATE.exists() and inherited.get("method")=="R931-bounded-coordinate-step-v1":
            state.update(level=inherited["level"],iteration=inherited["iteration"],width=inherited["width"],
                         prior_accepted_total=len(inherited["accepted"])+inherited.get("prior_accepted_total",0),
                         prior_next=inherited.get("next"))
        def checkpoint(next_op):
            state["next"]=next_op
            save_json(STATE,state)
        checkpoint("four full starting grids")
        for level in range(state["level"],len(opt["levels"])):
            stage=opt["levels"][level];settings=[stage[k] for k in ("work","independent")]
            models=make_models(host,opt,stage);net=grid(models[0],port,settings[0])
            for it in range(state["iteration"],stage["iterations"]):
                z=np.asarray(state["z"],dtype="<f8")
                if z.shape!=(n+10,) or aid(z)!=state["q_id"] or np.any(z[:-10]<lower) or np.any(z[:-10]>upper):
                    raise ValueError("invalid registered current state")
                q,a,b=unpack(z)
                checkpoint(["measure all four independent shell/chart combinations",aid(z)])
                current=assessment(host,models,settings,port,q,a,b,opt)
                if not all_finite(current):raise ValueError("nonfinite complete baseline")
                state["current_four_grids"]=summary(current)
                tags=current["charts"][0]["tags"]
                def rows(v,indices):
                    return local_rows(host,models[0],port,v,settings[0],net,opt,current["k"],current["sc"],tags,indices)
                r=rows(z,[])[0]
                dims=candidates(port,n,b)
                accepted=False
                for width in (8,16):
                    if width<state["width"]:continue
                    state["width"]=width
                    ctx=[port.port_id,level,it,aid(z)]
                    chunks=[]
                    for begin in range(0,width,4):
                        part=dims[begin:begin+4]
                        checkpoint(["true restricted physical derivatives",ctx,part])
                        available=recovered_columns(ctx,part)
                        missing=[c for c in part if c not in available]
                        if missing:
                            matrix=host.book.unit("R931_selected_registered_physical_columns_v1",ctx+[missing],
                                                 lambda missing=missing:rows(z,missing)[1])
                            available.update({c:matrix[:,i] for i,c in enumerate(missing)})
                        chunks.append(np.column_stack([available[c] for c in part]))
                    indices=dims[:width];J=np.column_stack(chunks)
                    step,slope=coordinate_step(J,r,z[indices],lower[indices],upper[indices],opt,opt["trust"])
                    if not np.isfinite(slope):raise ValueError("nonfinite restricted merit slope")
                    report=dict(level=level,iteration=it,q=aid(z),indices=indices,slope=slope,
                                model_norm=float(np.linalg.norm(r+J@step)),old_norm=float(np.linalg.norm(r)),
                                step=step.tolist(),backtracks=[])
                    state["attempts"].append(report)
                    checkpoint(["test restricted physical step",width,aid(z)])
                    if slope>=0 or not np.any(step):
                        report["status"]="no signed feasible descent";checkpoint(["expand restriction",width]);continue
                    for back in range(opt["backtracks"]):
                        trial=z.copy()
                        trial[indices]=np.clip(z[indices]+step/(2**back),lower[indices],upper[indices])
                        delta=trial[indices]-z[indices]
                        signed=float(r@(J@delta))
                        if signed>=0:continue
                        checkpoint(["frozen physical residual then full four-grid acceptance",aid(trial),back])
                        try:
                            rr=rows(trial,[])[0]
                            old2=float(r@r);new2=float(rr@rr)
                            entry=dict(q=aid(trial),factor=2.**(-back),linear_merit_slope=signed,
                                       true_frozen_merit_change=(new2-old2)/2.,accepted=False)
                            if np.isfinite(new2) and new2<=old2+2.e-4*signed and new2<old2:
                                nq,na,nb=unpack(trial)
                                after=assessment(host,models,settings,port,nq,na,nb,opt)
                                entry["four_grids"]=summary(after)
                                accepted=all_finite(after) and bool(good(after,current,opt))
                                entry["accepted"]=accepted
                        except SOLVE as er:
                            entry=dict(q=aid(trial),factor=2.**(-back),accepted=False,reason=repr(er))
                        report["backtracks"].append(entry)
                        if accepted:
                            state["accepted"].append(dict(level=level,iteration=it,source=aid(z),q=aid(trial),
                                                          dimensions=width,observed=entry))
                            state.update(z=trial.tolist(),q_id=aid(trial),iteration=it+1,width=8,
                                         current_four_grids=entry["four_grids"])
                            checkpoint(["next restricted step",level,it+1]);break
                        checkpoint(["next restricted backtrack",width,back+1])
                    if accepted:break
                if not accepted:break
            state.update(level=level+1,iteration=0,width=8)
            checkpoint(["refine both physical models and both grids",level+1])
        state["complete"]=True;checkpoint(None)
    except ClockStop:
        if state is not None:
            state["true_unpaid_operation"]=opening["fresh"].next
            save_json(STATE,state)
    finally:
        if "fresh" in opening:
            fresh=opening["fresh"]
            out=dict(new_units=fresh.new,exclusive_seconds=fresh.cost,unpaid=fresh.next,
                     completed=bool(state and state["complete"]),q=state and state["q_id"],
                     accepted_count=len(state["accepted"]) if state else 0,
                     full_jacobian_formed=False,continuous_shell_verified=False)
            save_json(ROOT/"partial-readout.json",out)
            print("R931_RESTRICTED "+plain(out),flush=True)
        # The common writer filters physical blocks on the active vector and keeps their real micro-ledger.
        if state is not None:
            save_json(ROOT/"checkpoint.json",dict(active=[["subspace"]],branches={plain(["subspace"]):{"id":state["q_id"]}},
                                                  next=state["next"],subspace_state="subspace-state.json"))
        import r931_first_complete_operator_with_minimal_continuation as storage
        storage.KEEP=storage.KEEP|{"R931_selected_registered_physical_columns_v1"}
        export()
        source=ROOT/"selected-previous-checkpoint"/"source.json"
        if source.exists():shutil.copyfile(source,COMPACT/"previous-physical-source.json")
        if STATE.is_file():shutil.copyfile(STATE,COMPACT/"subspace-state.json")


if __name__=="__main__":
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--config",type=Path,required=True)
    p.add_argument("--start",type=Path)
    p.add_argument("--parent-run",type=int)
    p.add_argument("--parent-head")
    args=p.parse_args()
    request=read(args.request)
    if hashlib.sha256(args.config.read_bytes()).hexdigest()!=request["source_sha256"][str(args.config)]:
        raise ValueError("different fixed solver schedule")
    proof=read(ROOT/"original-90-control-proof"/"received.json")
    if proof["original"]!=request["scope"]["public_R931_control_evaluation"]["whole"] or proof["signed_count"]!=90:
        raise ValueError("missing published R931 fixed-source comparison")
    if (args.parent_run is None)!=(args.parent_head is None) or (args.parent_run and args.start):
        p.error("specify exactly one matching parent run/head or local checkpoint")
    incoming=compact_parent(args.parent_run,args.parent_head) if args.parent_run else args.start
    solve(request,read(args.config),incoming)
