"""Run 142. An independently launched worker handles one complete named family."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import traceback
import numpy as np
from r1151_thick_dwell_sphere import A,S,HALF_PI,World as Donor
from r1151_spatial_channel_words import Plan, World, FAMILIES
from r1151_whole_gram_response import phases,scan,ordered_probe
from r1151_spatial_inverse import solve_stage


def emit(obj):
    print(json.dumps(obj,allow_nan=False,default=lambda v:v.item()),flush=True)


def failure(exc):
    return {"exception":type(exc).__name__,"message":str(exc),"traceback":traceback.format_exc()}


def save_json(path,obj):
    path=Path(path)
    tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=1,allow_nan=False,
                              default=lambda x:x.item())+"\n",encoding="utf-8")
    os.replace(tmp,path)


def identity(path):
    path=Path(path)
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1<<20),b""):
            h.update(chunk)
    return {"file":path.name,"bytes":path.stat().st_size,"sha256":h.hexdigest()}


def freeze(out,name,plan,z):
    p=out/(name+"-field.npz")
    np.savez_compressed(p,coefficients=np.asarray(z,dtype="<f8"),
                        words=np.array([repr(k) for k in plan.names]),
                        level=np.int32(plan.level),family=plan.family)
    return identity(p)


def peak_summary(a):
    return {k:v["value"] for k,v in a.items()}


def physical(w,target,ts,nr,nq):
    phase_rows=[]
    worst={}
    parts={}
    for t in ts:
        a,sec,_,n=scan(w,target,[t],nr,nq,second=True,keep_sections=True)
        phase_rows.append({"phase":float(t),"evaluations":n,"extrema":a})
        for dst,src in [(worst,a)]+[(parts.setdefault(c,{}),vals) for c,vals in sec.items()]:
            for k,item in src.items():
                lower=k in ("lambda_min","area_ratio","gauss")
                if k not in dst or ((item["value"]<dst[k]["value"]) if lower else
                                    (item["value"]>dst[k]["value"])):
                    dst[k]=item
    return {"completed_phases":len(phase_rows),"extrema":worst,"charts":parts,
            "per_phase":phase_rows}


def same_field_quadrature(plan,z,order):
    coarse=World(plan,z,order); dense=World(plan,z,order+24)
    peak=np.zeros(6)
    for t in phases(9):
        for c in range(5):
            xx=np.unique(np.r_[np.linspace(0.,1.,17),coarse.chart_breaks(c,t)])
            x,q=np.meshgrid(xx,np.arange(24)*2.*np.pi/24.,indexing="ij")
            delta=np.abs(coarse.read(c,x,q,t)-dense.read(c,x,q,t))
            peak=np.maximum(peak,np.max(delta,axis=(0,1,3)))
    return {"orders":[int(order),int(order)+24],"phase_count":9,
            "same_coefficients":True,"same_analytic_input":True,
            "max_abs_position_x_q_xx_xq_qq":peak.tolist()}


def all_diagnostics(w,sp):
    phases_=phases(sp["validation_phases"])
    out={}
    for label,fun in [
        ("signed_normal_chords",lambda:[ordered_probe(w,float(t),4,10)
                                          for t in phases_[::max(1,(len(phases_)-1)//4)]]),
        ("seam_six_jets",lambda:[{"phase":float(t),"max_by_join":w.joins(
            np.arange(24)*2.*np.pi/24.,float(t))} for t in (0.,HALF_PI/2.,HALF_PI)]),
        ("actual_cap_displacement",lambda:{"upper_pole_translation":
            (w.witness(HALF_PI)-w.witness(0.)).tolist(),"fixed_grip_diameter":
            float(np.linalg.norm(np.diff(w.grip_pair(HALF_PI),axis=0)))})]:
        try: out[label]=fun()
        except Exception as e: out[label]={"failure":failure(e)}
    return out


def run(sp,family,out):
    if family not in FAMILIES: raise ValueError("unknown family "+family)
    out.mkdir(parents=True,exist_ok=True)
    stages=[]; fixed=[]; refitted=[]
    candidates=[]
    first=sp["stages"][0]
    incumbent=None
    # All families retain the original zero-word comparison as a selectable
    # physical field; missing or failed fits never fabricate a stage return.
    neutral=Plan(family,0)
    current=(neutral,neutral.seed(0))
    for i,cfg in enumerate(sp["stages"]):
        name=f"stage-{i:02d}"
        plan=Plan(family,cfg["level"])
        if i<3:
            z=plan.seed(i)
        else:
            if i==3 and candidates:
                current=min(candidates,key=lambda x:x[0])[1:]
            z=plan.lift(*current)
        record={"family":family,"index":i,"kind":"physical-stage","plan_level":plan.level,
                "original_design":sp["donor_result"],"start_coefficients_sha256":
                hashlib.sha256(np.asarray(z,dtype="<f8").tobytes()).hexdigest()}
        def progress(data):
            emit({"family":family,"stage":i,"iteration":data["iteration"],
                  "train_score":data["start"],"accepted":data["selected"]})
        try:
            v,details=solve_stage(plan,z,cfg,progress)
            pw=World(plan,v,cfg["order"])
            score=details["independent_whole_grid"]["extrema"]["operator"]["value"]
            # A nonaxisymmetric seed may initially lie outside the good incumbent.
            # Select the real incumbent and fitted trial on this same validation grid.
            oldv=plan.lift(*current)
            oldw=World(plan,oldv,cfg["order"])
            olda,_,_,_=scan(oldw,Donor(cfg["order"]),phases(cfg["validation_phases"]),
                             cfg["radial"],cfg["angular"],second=True)
            kk=details["independent_whole_grid"]["extrema"]["principal"]["value"]
            merit=score+cfg["curvature_penalty"]*max(0.,kk/1.01-1.)**2
            oldmerit=olda["operator"]["value"]+cfg["curvature_penalty"]*max(
                0.,olda["principal"]["value"]/1.01-1.)**2
            if merit>oldmerit:
                selected_z=oldv; winner=oldmerit; choice="incoming-real-field"
            else:
                selected_z=v; winner=merit; choice="physical-fit"
            current=(plan,selected_z)
            if i<3: candidates.append((winner,plan,selected_z))
            record.update({"status":"complete","fit_field":freeze(out,name+"-fit",plan,v),
                           "field":freeze(out,name,plan,selected_z),"choice":choice,
                           "fit":details,"incoming_extrema":olda,
                           "fit_merit":merit,"incoming_merit":oldmerit,"retained_merit":winner})
            incumbent=(plan,selected_z)
            record["independent_diagnostics_on_retained_field"]=all_diagnostics(
                World(plan,selected_z,cfg["order"]),cfg)
        except Exception as e:
            record.update({"status":"numerical_failure","failure":failure(e)})
        path=out/(name+".json"); save_json(path,record); stages.append(identity(path))
        emit({"family":family,"stage":i,"status":record["status"],
              "retained_merit":record.get("retained_merit"),"failure":record.get("failure")})
    # If all fits failed the unchanged analytic donor remains a real, constructible
    # source. It is tagged explicitly and still receives every terminal attempt.
    plan,z=incumbent if incumbent is not None else (neutral,neutral.seed(0))
    chosen=freeze(out,"selected",plan,z)
    for i,cfg in enumerate(sp["fixed"]):
        name=f"fixed-{i}"
        pw=World(plan,z,cfg["order"])
        d={"family":family,"index":i,"selected_field":chosen,"independently_evaluated":True,
           "target":"same original phase-zero Cartesian position","world":pw.identity()}
        try:
            d["true_field"]=physical(pw,Donor(cfg["order"]),phases(cfg["validation_phases"]),
                                     cfg["radial"],cfg["angular"])
            d["status"]="complete"
        except Exception as e: d.update({"status":"numerical_failure","failure":failure(e)})
        d["optional_diagnostics"]=all_diagnostics(pw,cfg)
        try: d["same_field_quadrature"]=same_field_quadrature(plan,z,cfg["order"])
        except Exception as e: d["same_field_quadrature"]={"failure":failure(e)}
        path=out/(name+".json");save_json(path,d);fixed.append(identity(path))
        emit({"family":family,"fixed":i,"status":d["status"],
              "gram":d.get("true_field",{}).get("extrema",{}).get("operator")})
    # Each refit starts from EXACTLY the retained coefficients, not a predecessor
    # refit. They have the same F0 target and do not replace the terminal field.
    for i,cfg in enumerate(sp["refit"]):
        d={"family":family,"index":i,"start_field":chosen,"fixed_initial_metric":True}
        rp=Plan(family,max(plan.level,cfg["level"]))
        try:
            vz,rr=solve_stage(rp,rp.lift(plan,z),cfg)
            d.update({"status":"complete","field":freeze(out,f"refit-{i}",rp,vz),"fit":rr})
            d["optional_diagnostics"]=all_diagnostics(World(rp,vz,cfg["order"]),cfg)
        except Exception as e: d.update({"status":"numerical_failure","failure":failure(e)})
        path=out/f"refit-{i}.json";save_json(path,d);refitted.append(identity(path))
        emit({"family":family,"refit":i,"status":d["status"]})
    term={"state":"not-returned"}
    try:
        from r1151_whole_channel_sphere_terminal import export
        cfg=sp["terminal"]
        pw=World(plan,z,cfg["order"])
        initial=World(neutral,neutral.seed(0),cfg["order"])
        tp=np.unique(np.r_[phases(65),np.asarray([.031,.219,.583,.913])*HALF_PI])
        mp=phases(65)[[0,8,18,32,46,56,64]]
        def callback(*args,**kwargs):
            emit({"family":family,"terminal_progress":args,"details":kwargs})
        value=export(out/"terminal"/"closed-body-mesh",chosen["sha256"],tp,mp,pw,initial,
                     progress=callback)
        term={"state":"returned","record":value}
    except Exception as e: term={"state":"exception","failure":failure(e)}
    record={"family":family,"stages":stages,"fixed":fixed,"refit":refitted,
            "selected_field":chosen,"used_unfitted_baseline":incumbent is None,"terminal":term}
    save_json(out/"family-return.json",record)
    emit({"family":family,"terminal_state":term["state"],"family_return":identity(out/"family-return.json")})


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--parameters",required=True);p.add_argument("--family",required=True)
    p.add_argument("--out",required=True); args=p.parse_args()
    with open(args.parameters,encoding="utf-8") as f: params=json.load(f)
    run(params,args.family,Path(args.out))
