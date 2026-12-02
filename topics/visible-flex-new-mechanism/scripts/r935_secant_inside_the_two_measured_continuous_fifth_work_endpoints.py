"""Locate the fixed-ring fifth-work zero from two actual opposite work readings.

The scalar used in the secant is lambda_5 times the full projected fifth work.
Both endpoints, their true constrained spectra, and their projected work are
read from the two archived jobs. Only new interior shapes are solved here.
The individual new shape, affine material q and primary ray are frozen during
the subsequent angular/radial refinements.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np

from r935_two_ended_polar_work_on_the_continuously_tracked_ring import (
    TwoEndGrid,geometry,polar_grams,RingWork,
)
from r935_longdouble_refined_meridian_and_rotation_fields import LD,_json_numbers


def endpoint(row,grid):
    rr=next(v for v in row["readings"] if v["grid"]==grid)
    work=rr["work"]
    frozen=row["frozen_affine_material"]
    if work["restored_full"] is None or work["lambda5"]*work["restored_full"]*work["pole_subtracted_product"]<0:
        raise ValueError("archived scalar product does not have the stated physical sign")
    return dict(lam=float(work["lambda5"]),G=float(work["pole_subtracted_product"]),
                full=float(work["restored_full"]),regular=float(work["regular"]),
                par=row["shape"]["fixed_parameters"],q=frozen["q"],ratio=frozen["physical_ratio"],
                primary_L2_x=frozen["primary_L2_x"],design_grid=frozen["design_grid"],
                quality=row["shape"]["quality"],grid=grid)


def compact_bvp(stats):
    keys=["source_relative_offnode_defect","full_terms_relative_offnode_defect",
          "successive_solution_relative_max","successive_derivative_relative_max"]
    res={}
    for key in keys:
        v=max(stats,key=lambda s:s["meshes"][-1].get(key,0.))
        r=v["meshes"][-1]
        res[key]=dict(value=float(r.get(key,0.)),mode=v["mode"],border=v["border"],worst_x=r["worst_physical_x"])
    v=max(stats,key=lambda s:s["original_DCT_relative_defect"])
    res["unmodified_DCT"]=dict(value=v["original_DCT_relative_defect"],mode=v["mode"],border=v["border"])
    return res


def main(old,cfg,ring,left,right,out,prior=None):
    begin=monotonic_ns()
    excluded=0
    opt=dict(cfg["search"].get("two_end_root",{}))
    use=list(opt.get("comparison_grid",[768,11,384]))
    cols=list(ring["center_columns"])
    eps=ring["eps"]
    ray=ring["ray"]
    for doc in (left,right):
        if doc["eps"]!=eps or doc["ray"]!=ray or doc["center_columns"]!=cols:
            raise ValueError("work endpoints do not belong to one released material chart")
    ids=left["material_sturm_indices"]
    if right["material_sturm_indices"]!=ids:
        raise ValueError("Sturm branches changed between the two work endpoints")
    report=dict(identity=cfg["identity"],static=cfg["static"],eps=eps,ray=ray,center_columns=cols,
        material_sturm_indices=ids,comparison_grid=use,received_identities=[left["identity"],right["identity"]],targets=[])
    def emit(label,x):
        nonlocal excluded
        t=monotonic_ns()
        print("R935_RING_WORK_ROOT",label,json.dumps(_json_numbers(x),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-t
    def save():
        nonlocal excluded
        t=monotonic_ns()
        report["exclusive_science_ns"]=t-begin-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(report),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-t
        return raw
    try:
        aa=[endpoint(r,use) for r in left["targets"] if any(q["grid"]==use for q in r["readings"])]
        bb=[endpoint(r,use) for r in right["targets"] if any(q["grid"]==use for q in r["readings"])]
        pairs=[sorted([a,b],key=lambda u:u["lam"]) for a in aa for b in bb if a["G"]*b["G"]<0]
        if not pairs:
            raise ValueError("no actual opposite fifth-work readings on the same comparison grid")
        lo,hi=min(pairs,key=lambda ab:ab[1]["lam"]-ab[0]["lam"])
        if lo["quality"]!=hi["quality"] or lo["design_grid"]!=hi["design_grid"] or lo["ratio"]*hi["ratio"]<=0:
            raise ValueError("shape quality, affine design grid, or real principal ray differs")
        if lo["lam"]*hi["lam"]<=0:
            raise ValueError("bracket crosses instead of avoiding the fifth spectral pole")
        if prior:
            if prior["eps"]!=eps or prior["ray"]!=ray or prior["center_columns"]!=cols or prior["comparison_grid"]!=use:
                raise ValueError("interior work history describes a different bracket")
            previous=[endpoint(r,use) for r in prior["targets"] if any(v["grid"]==use for v in r["readings"])]
            for v in previous:
                if lo["lam"]<v["lam"]<hi["lam"]:
                    if v["G"]*lo["G"]>0:
                        lo=v
                    elif v["G"]*hi["G"]>0:
                        hi=v
        report["bracket_before"]=[lo.copy(),hi.copy()]
        design=lo["design_grid"]
        grids=[design]+[v for v in opt.get("grids",[use,[1024,12,512]]) if v!=design]
        if use not in grids:
            grids.append(use)
        if not 0<float(opt.get("minimum_secant_fraction",.00001))<.3:
            raise ValueError("invalid safeguarded secant control")
        for step in range(int(opt.get("new_candidates",1))):
            frac=-lo["G"]/(hi["G"]-lo["G"])
            margin=float(opt.get("minimum_secant_fraction",.00001))
            # A near-endpoint estimate usually represents an actual small
            # residual. Only take a wider exploratory step if explicitly
            # requested; never recompute a frozen endpoint by rounding.
            frac=float(np.clip(frac,margin,1-margin))
            target=lo["lam"]+frac*(hi["lam"]-lo["lam"])
            if target in (lo["lam"],hi["lam"]):
                raise ArithmeticError("the remaining physical detuning cannot be represented more finely")
            seed=(1-frac)*np.array(lo["par"])+frac*np.array(hi["par"])
            anchor=[(1-frac)*lo["ratio"]+frac*hi["ratio"],(1-frac)*lo["q"]+frac*hi["q"]]
            par,profile,modes,shape=geometry(old,cols,eps,ring["sharpness"],seed,ids,target,lo["quality"],opt)
            root=dict(step=step,target=target,secant_fraction=frac,shape=shape,received_material_seed=seed.tolist(),
                      bracket_at_proposal=[lo,hi],readings=[])
            report["targets"].append(root)
            emit("interior_shape",dict(target=target,actual=modes[5].lam,parameters=par.tolist()))
            save()
            if not lo["lam"]<modes[5].lam<hi["lam"]:
                raise ArithmeticError("actual continuously measured eigenvalue left the bracket")
            frozen=None
            for n,L,nang in grids:
                g=TwoEndGrid(old,cfg,n,L)
                g.ring(par,cols,eps,ring["sharpness"])
                g.install(profile,modes,opt)
                work=RingWork(g,nang,[3,13,5],ids,Fraction(old["sigma"]))
                if frozen is None:
                    data=work.data([5])
                    if not data["roots"]:
                        raise ArithmeticError("new interior fixed shape has no resolved quartic root")
                    e3=modes[3].read(np.array([0.]))[0][0]
                    e13=modes[13].read(np.array([0.]))[0][0]
                    def distance(r):
                        ratio=r["x"]*e13/e3
                        return abs(ratio-anchor[0])/(.001+abs(anchor[0]))+abs(np.sqrt(r["s"])-anchor[1])/.02
                    selected=min(data["roots"],key=distance)
                    ratio=float(selected["x"]*e13/e3)
                    if ratio*anchor[0]<=0:
                        raise ArithmeticError("interior affine quartic is on a different real branch")
                    frozen=dict(q=float(np.sqrt(selected["s"])),physical_ratio=ratio,primary_L2_x=float(selected["x"]),
                                design_grid=[n,L,nang])
                    root["frozen_affine_material"]=frozen
                    root["design_quartic"]=dict(reciprocity=data["quartic_reciprocity"],
                             all_real=[[float(r["x"]*e13/e3),float(np.sqrt(r["s"]))] for r in data["roots"]])
                    save()
                x,q=LD(frozen["primary_L2_x"]),LD(frozen["q"])
                value=work.one_pole(x,q)
                grams=polar_grams(work,x,q)
                reading=dict(grid=[n,L,nang],work=value,physical_grams=grams,bvp=compact_bvp(g.bvp_log),
                             boundary_problems=len(g.bvp_log))
                root["readings"].append(reading)
                emit("same_new_metric",dict(grid=reading["grid"],target=target,O5=value["restored_full"],
                     regular=value["regular"],product=value["pole_subtracted_product"],
                     q=frozen["q"],ratio=frozen["physical_ratio"],bvp=reading["bvp"],
                     actual_gram=[v["whole"] for v in grams["differentiated_positions"]]))
                save()
            new=endpoint(root,use)
            if new["G"]*lo["G"]>0:
                lo=new
            else:
                hi=new
            report["bracket_after"]=[lo,hi]
            if abs(new["full"])<float(opt.get("comparison_work_stop",.005)):
                break
        report["status"]="new interior zero estimate and fixed-material work refinements measured"
    except (ArithmeticError,ValueError,RuntimeError,StopIteration,np.linalg.LinAlgError) as e:
        report.update(status="interior ring work reading incomplete",error=repr(e))
        emit("failure",dict(error=repr(e),complete=[len(v["readings"]) for v in report["targets"]]))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(raw),
                        summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("static","config","ring","left","right","out"):
        p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--prior",type=Path)
    a=p.parse_args()
    prev=json.loads(a.prior.read_text()) if a.prior else None
    main(*(json.loads(getattr(a,k).read_text()) for k in ("static","config","ring","left","right")),a.out,prev)
