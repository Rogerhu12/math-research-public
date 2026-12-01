"""Stream the actual full damped Gauss--Newton equations over scientific tiles.

The accumulator, PCG direction, trial and exact next tile are original state.
A public worker can return at a tile boundary and resume, including midway
through a single nonlinear iteration. No residual row is dropped on a resume.
"""
from pathlib import Path
import json, math, os, time
import numpy as np
import torch

SLICE_SECONDS=2400
SAVE_SECONDS=150

def finite_block(title,*things):
    if any(not np.isfinite(a).all() for a in things):
        raise FloatingPointError("Undefined streamed "+title)


def solve_stage(stage,seed,out,old_state=None,frozen=None,resume=None):
    import laurent_solver as S
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    idx=S.STAGES.index(stage)
    frozen_hash=None if frozen is None else S.sha_json(S.metric_descriptor(frozen))
    if old_state is not None:
        S.validate_state(old_state,S.STAGES[idx-1],seed,frozen_hash,frozen,complete=True)
    geo=S.Geometry(stage,frozen)
    layout=geo.layout
    manifest_hash=S.sha_json(S.manifest())
    sign={"stage":stage.name,"seed":int(seed),"manifest_hash":manifest_hash,
          "frozen_metric_hash": frozen_hash,"declared_steps":stage.outer_steps,
          "source_identity":S.source_identity()}
    micro=out/"stream-progress.npz"
    start_clock=time.monotonic();saved=start_clock
    p=S.preconditioner(layout)
    if frozen is not None:
        p[layout.slices["metric"]]=0.
    # Each tile contains exactly one phase, all declared transverse samples,
    # and successive original material q stations. Batching changes no quadrature.
    def tiles(grid, width):
        return [(float(t),u) for t in grid["t"] for u in range(0,len(grid["u"]),width)]
    train=S.solve_grid(stage,False);hold=S.solve_grid(stage,True)
    width=2
    trains=tiles(train,width);holds=tiles(hold,width)
    num=len(train["t"])*len(train["q"])*len(train["u"])

    if micro.exists():
        with np.load(micro,allow_pickle=False) as f:
            meta=json.loads(str(f["meta"])); arrays={k:f[k].copy() for k in f.files if k!="meta"}
        if meta.pop("binding")!=sign:
            raise RuntimeError("The streamed parent does not belong to this source, original seed and frozen target")
        ids=meta.pop("array_identities")
        finite_block("restored original vector",*arrays.values())
        for k in ("damp","trust","rr","rr0","loss","base_loss","best_cost","rowmax","forcing"):
            if meta.get(k) is not None:finite_block("restored original scalar "+k,meta[k])
        if ids!={k:S.hashlib.sha256(a.tobytes()).hexdigest() for k,a in arrays.items()}:
            raise RuntimeError("Changed original streamed arrays")
    else:
        if resume is not None:
            x,old=S.validate_state(resume,stage,seed,frozen_hash,frozen)
            best,_=S.validate_state(out/"best.npz",stage,seed,frozen_hash,frozen)
            it=old["completed_steps"]
            meta={"it":it,"damp":old["damping"],"trust":old["trust"],
                  "accepted":old["accepted_count"],"jvp":old["count_jvp"],"vjp":old["count_vjp"]}
            best_cost=old["best_cost"]
        else:
            if old_state is None:
                x=S.seed_state(geo,seed)
            else:
                ox,_=S.load_state(old_state)
                x=S.prolong(S.Layout(S.STAGES[idx-1]),ox,layout)
            if frozen is not None:
                x[layout.slices["metric"]]=frozen
            best=x.copy();best_cost=None
            meta={"it":0,"damp":.001,"trust":4.,"accepted":0,"jvp":0,"vjp":0}
        arrays={"x":x,"best":best}
        meta.update(mode="gradient" if meta["it"]<stage.outer_steps else "hold",
                    tile=0,loss=0.,rowmax=0.,best_cost=best_cost,quality=None)
        if meta["mode"]=="gradient":
            arrays["acc"]=np.zeros_like(x)
    initial_it=meta["it"]

    def checkpoint():
        nonlocal saved
        tmp=micro.with_name(micro.name+".tmp")
        h={k:S.hashlib.sha256(a.tobytes()).hexdigest() for k,a in arrays.items()}
        with tmp.open("wb") as f:
            np.savez_compressed(f,meta=np.array(S.canonical_json({**meta,"binding":sign,"array_identities":h})),**arrays)
        os.replace(tmp,micro);saved=time.monotonic()

    def block(grid,t,u):
        return {"u":grid["u"][u:u+width],"q":grid["q"],"t":np.array([t])}

    def original(status):
        return {**sign,"completed_steps":meta["it"],"damping":meta["damp"],
                "trust":meta["trust"],"accepted_count":meta["accepted"],"count_jvp":meta["jvp"],
                "count_vjp":meta["vjp"],"best_cost":meta["best_cost"],"status":status}

    def begin_krylov():
        arrays["acc"]=np.zeros_like(arrays["x"])
        meta.update(mode="normal",tile=0)

    def begin_trial():
        z=arrays["z"]
        zn=float(np.linalg.norm(z));finite_block("Krylov direction norm",z,zn)
        step=p*z*min(1.,meta["trust"]/max(1e-300,zn))
        finite_block("trust-region step",step)
        arrays["step"]=step
        meta.update(mode="trial",line=0,tile=0,loss=0.,rowmax=0.)

    while True:
        mode=meta["mode"];i=meta["tile"]
        seq=holds if mode=="hold" else trains
        if i<len(seq):
            t,u=seq[i];bg=block(hold if mode=="hold" else train,t,u)
            if mode=="hold":
                with torch.no_grad(): val=geo.physical_summary(arrays["best"],bg)
                if not S.sampled_constraint_report(val)["finite"]:
                    raise FloatingPointError("Undefined numeric value in original holdout summary")
                meta["quality"]=S.merge_quality(meta["quality"],val)
            else:
                fun=lambda y:geo.residual_block(y,bg,num,u==0)
                x=S.tt(arrays["x"])
                if mode=="gradient":
                    val,back=torch.func.vjp(fun,x)
                    if not torch.isfinite(val).all():
                        raise FloatingPointError("The original accepted field has a nonfinite full row")
                    gradient=back(val.detach())[0].detach().numpy()
                    finite_block("physical gradient tile",gradient)
                    arrays["acc"]+=p*gradient
                    finite_block("gradient accumulated through tile",arrays["acc"])
                    z=val.detach().numpy().reshape(-1)
                    meta["loss"]+=float(np.dot(z,z)/2)
                    finite_block("accepted current complete loss prefix",meta["loss"])
                    meta["rowmax"]=max(meta["rowmax"],float(np.max(np.abs(z))))
                    meta["vjp"]+=1
                    del back
                elif mode=="normal":
                    v=S.tt(p*arrays["direction"])
                    _,jv=torch.func.jvp(fun,(x,),(v,))
                    _,back=torch.func.vjp(fun,x)
                    contribution=back(jv.detach())[0].detach().numpy()
                    if not bool(torch.isfinite(jv).all()):raise FloatingPointError("Nonfinite original JVP tile")
                    finite_block("physical normal operator tile",contribution)
                    arrays["acc"]+=p*contribution
                    finite_block("accumulated normal operator tile",arrays["acc"])
                    meta["jvp"]+=1;meta["vjp"]+=1
                    del back
                else:
                    factor=2.**(-meta["line"])
                    with torch.no_grad(): val=fun(S.tt(arrays["x"]+factor*arrays["step"]))
                    z=val.detach().numpy().reshape(-1)
                    if not np.isfinite(z).all():
                        meta["invalid_trial"]=True
                    else:
                        measured=meta["loss"]+float(np.dot(z,z)/2)
                        if not np.isfinite(measured):
                            meta["invalid_trial"]=True
                        else:
                            meta["loss"]=measured
                            meta["rowmax"]=max(meta["rowmax"],float(np.max(np.abs(z))))
            meta["tile"]=i+1
        elif mode=="gradient":
            g=arrays["acc"]
            if not np.isfinite(g).all():raise FloatingPointError("Undefined full gradient")
            meta["base_loss"]=meta["loss"]
            if meta["best_cost"] is None or meta["loss"]<meta["best_cost"]:
                meta["best_cost"]=meta["loss"];arrays["best"]=arrays["x"].copy()
            b=-g.copy()
            arrays.update(z=np.zeros_like(g),res=b,direction=b.copy())
            rr=float(np.dot(b,b));finite_block("initial squared linear residual",rr)
            meta.update(k=0,rr=rr,rr0=rr,
                        forcing=min(1e-3,max(1e-11,.02*math.sqrt(max(meta["loss"],1e-30)))))
            if rr==0.:
                begin_trial()
            else:
                begin_krylov()
        elif mode=="normal":
            d=arrays["direction"];ad=arrays["acc"]+meta["damp"]*d
            pAp=float(np.dot(d,ad));rr=meta["rr"]
            if not np.isfinite(pAp) or pAp<=0:
                raise FloatingPointError("Nonpositive or nonfinite measured damped normal curvature")
            alpha=rr/pAp;finite_block("Krylov step length",alpha)
            arrays["z"]+=alpha*d;arrays["res"]-=alpha*ad
            rn=float(np.dot(arrays["res"],arrays["res"]))
            finite_block("updated CG solution, residual and norm",arrays["z"],arrays["res"],rn)
            meta["k"]+=1
            if rn<=meta["rr0"]*meta["forcing"]**2 or meta["k"]==stage.krylov_steps:
                begin_trial()
            else:
                arrays["direction"]=arrays["res"]+(rn/rr)*d
                finite_block("updated Krylov direction",arrays["direction"])
                meta["rr"]=rn;begin_krylov()
        elif mode=="trial":
            cost=meta["base_loss"];new=meta["loss"]
            accept=(not meta.get("invalid_trial",False) and
                    (new<cost or (new<=cost+1e-29 and meta["rowmax"]<1e-11)))
            if not accept and meta["line"]<9:
                meta.update(line=meta["line"]+1,tile=0,loss=0.,rowmax=0.,invalid_trial=False)
            else:
                factor=2.**(-meta["line"])
                if accept:
                    arrays["x"]=arrays["x"]+factor*arrays["step"]
                    finite_block("accepted original field word",arrays["x"])
                    meta["accepted"]+=1
                    meta["damp"]=max(1e-16,meta["damp"]*.5)
                    meta["trust"]=min(32.,meta["trust"]*(1.25 if factor==1. else .9))
                    if new<meta["best_cost"]:
                        meta["best_cost"]=new;arrays["best"]=arrays["x"].copy()
                else:
                    meta["damp"]=min(1e12,meta["damp"]*8)
                    meta["trust"]=max(1e-8,meta["trust"]*.5)
                meta["it"]+=1
                S.engine.log(out/("iterations-block-%02d.jsonl"%((meta["it"]-1)//32)),
                    {"stage":stage.name,"iteration":meta["it"],"accepted":accept,"base_cost":cost,
                     "actual_trial_cost":None if meta.get("invalid_trial",False) else new,
                     "damping":meta["damp"],"natural_krylov_steps":meta["k"],
                     "whole_train_tiles_per_pass":len(trains),"count_jvp":meta["jvp"],"count_vjp":meta["vjp"]})
                for name in ("step","z","res","direction","acc"):
                    arrays.pop(name,None)
                arrays["acc"]=np.zeros_like(arrays["x"])
                meta.update(mode="hold" if meta["it"]==stage.outer_steps else "gradient",tile=0,
                            loss=0.,rowmax=0.,invalid_trial=False,quality=None)
                checkpoint()
                S.save_state(out/"checkpoint.npz",arrays["x"],original("running"))
                S.save_state(out/"best.npz",arrays["best"],original("running"))
        else:
            q=meta["quality"]
            m={**original("complete"),"quality":q,"environment":S.environment_identity()}
            S.save_state(out/"complete.npz",arrays["best"],m)
            S.atomic_json(out/"complete.json",m)
            return out/"complete.npz"
        if time.monotonic()-saved>SAVE_SECONDS:
            checkpoint()
            S.engine.log(out/"tile-progress.jsonl",{"stage":stage.name,"outer":meta["it"],
                         "phase":meta["mode"],"completed_tiles":meta["tile"],"krylov":meta.get("k",0)})
        if time.monotonic()-start_clock>=SLICE_SECONDS or meta["it"]>=initial_it+32:
            checkpoint()
            S.atomic_json(out/"worker_status.json",{"status":"CONTINUE_ORIGINAL_STREAM","stage":stage.name,
                "completed_steps":meta["it"],"phase":meta["mode"],"next_tile":meta["tile"]})
            return None
