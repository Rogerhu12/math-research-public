"""Full physical optimization of a single R1074 two-sleeve marked mast sphere."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import traceback
import numpy as np
from r1074_rigid_sleeve_chord_geometry import Dictionary,FAMILIES,INNER,OUTER,H
from r1070_poisson_clock_and_bishop_frame import A,B,TAU,Donor
from r1074_clamped_mast_world import World
from r1074_full_chord_gram_inverse import train
from r1074_chord_and_sleeve_observations import measure
from r1067_whole_mast_sphere_terminal import export


def native(v):
    if isinstance(v,dict):return {str(k):native(a) for k,a in v.items()}
    if isinstance(v,(tuple,list)):return [native(a) for a in v]
    if isinstance(v,np.ndarray):return native(v.tolist())
    if isinstance(v,np.generic):return native(v.item())
    if isinstance(v,float) and not math.isfinite(v):return {"nonfinite":str(v)}
    return v


def identity(path):
    b=path.read_bytes()
    return dict(path=path.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())


def write(path,obj):
    tmp=path.with_suffix(path.suffix+".partial")
    tmp.write_text(json.dumps(native(obj),allow_nan=False,sort_keys=True,separators=(",",":"))+"\n")
    tmp.replace(path)
    return identity(path)


def attempt(errors,where,fn):
    try:return fn()
    except Exception as e:
        info=dict(where=where,type=type(e).__name__,message=str(e),trace=traceback.format_exc(limit=5))
        errors.append(info);print(json.dumps(info,ensure_ascii=True),flush=True)
        return None


def point(folder,name,world,original=None):
    d,z=world.d,world.z;donor=world.donor
    path=folder/(name+"-field.npz")
    data=dict(family=d.family,nrad=d.nrad,modes=d.modes,physical_coefficients=z,
        inner=A,outer=B,actual_rigid_sleeve_width=H,free_chord_cuts=np.array([INNER,OUTER]),physical_frame_knots=donor.poly.x,normalized_quaternion_source=donor.coeff,
        finite_poisson_moments=donor.moments,physical_clock_edges=donor.rad,
        finite_clock_density_coefficients=donor.dens.c,clock_settings=json.dumps(donor.settings,sort_keys=True),
        representation=json.dumps(world.precision,sort_keys=True),level=world.level)
    if original is not None:data["frozen_original_word_sha256"]=original.d.identity(original.z)["sha256"]
    np.savez(path,**data)
    return dict(field_identity=d.identity(z),archive=identity(path))

def complete(obj,count):
    return isinstance(obj,dict) and obj["completed_full_phase_forms"]==count

def score(obj):
    if obj is None:return None
    e=obj["extremes"];keys=("own_initial_relative_gram","active_original_gram","principal_absmax","inverse_normal_chord")
    if any(not isinstance(e.get(k),dict) for k in keys):return None
    g,h,k,c=(e[x]["maximum"] for x in keys)
    val=max(g,h)+.028*max(0,k-2.12)+.022*max(0,c-2.12)
    return val if np.isfinite(val) else None

def compare(a,b,cfg):
    r,q=np.meshgrid(np.linspace(A,B,cfg["validation_radial"]),
        TAU*np.arange(cfg["validation_angular"])/cfg["validation_angular"],indexing="ij")
    delta=np.zeros(6);count=0;errors=[]
    for phase in np.linspace(0.,np.pi,cfg["validation_phases"]):
        pair=attempt(errors,"whole_active_twojet_comparison_"+str(float(phase)),
                     lambda:a.active(r,q,phase)-b.active(r,q,phase))
        if pair is not None:
            count+=1;delta=np.maximum(delta,np.max(np.linalg.norm(pair,axis=-1),axis=(0,1)))
    return dict(first=a.d.identity(a.z),second=b.d.identity(b.z),phases=count,
        requested_phases=cfg["validation_phases"],active_six_jet_max=None if count==0 else delta.tolist(),
        rigid_pieces_identical=True,errors=errors)

def run(family,params,out):
    out.mkdir(parents=True,exist_ok=True)
    s=params["settings"];levels=s["levels"];seeds=s["coarse_seeds"]
    donor=Donor(s["kernel"])
    def world(d,z,level,cfg):
        pr=dict(cfg["evaluation_precision"],end_graph_fraction=s["end_graph_fraction"])
        return World(donor,d,z,level,pr)
    def show(row):
        print(json.dumps(native(dict(family=family,**row)),allow_nan=False,separators=(",",":")),flush=True)
    stages=[];records=[];fixed_records=[];refits=[]
    def stage(index,degree,seed,parent=None):
        cfg=levels[degree];errs=[];d=Dictionary(family,cfg["nrad"],cfg["modes"])
        z=np.zeros(d.shape)
        if parent is not None:
            old=parent["world"]
            prop=attempt(errs,"nested_physical_transfer",lambda:d.lift(old.d,old.z))
            if prop is not None:z=prop
        opt=attempt(errs,"all_times_physical_clamped_chord_inverse",lambda:train(d,z,cfg,seed,s,donor,jitter=parent is None))
        updated,history=opt if opt is not None else (z,None)
        w=world(d,updated,degree,cfg);name="stage-%02d"%index
        saved=attempt(errs,"whole_word_archive",lambda:point(out,name,w))
        obs=attempt(errs,"independent_full_geometry",lambda:measure(w,w,cfg))
        val=attempt(errs,"actual_selection_score",lambda:score(obs))
        ok=opt is not None and complete(obs,cfg["validation_phases"])
        status="complete" if ok else "numerical_failure"
        obj=dict(stage=index,level=degree,family=family,seed=seed,parent=None if parent is None else parent["stage"],
            status=status,score=val,requested_phases=cfg["validation_phases"],optimization_returned=opt is not None,
            field=saved,history=history,measurements=obs,errors=errs)
        ret=write(out/(name+"-return.json"),obj);records.append(dict(index=index,**ret))
        show(dict(stage=index,score=val,status=status,return_file=ret))
        w.cache.clear()
        return dict(stage=index,seed=seed,score=val,complete=ok,world=w)
    for i,seed in enumerate(seeds):stages.append(stage(i,0,seed))
    chosen=min(stages,key=lambda x:(not x["complete"],x["score"] is None,
                    np.inf if x["score"] is None else x["score"],x["stage"]))
    for lev in range(1,len(levels)):
        chosen=stage(2+lev,lev,chosen["seed"],chosen);stages.append(chosen)
    src=chosen["world"];seed=chosen["seed"];prec=levels[-1]
    original=world(src.d,src.z,src.level,prec);prev=original;last=original;choice="immutable-original"
    target=original.d.identity(original.z)
    errs=[];saved=attempt(errs,"original_archive",lambda:point(out,"immutable-original",original))
    write(out/"original-metric.json",dict(source_stage=chosen["stage"],source_status=chosen["complete"],
        frozen_word=target,field=saved,actual_initial="Same native finite quaternion frame and fixed two rigid pieces at alpha zero, before every fit and every evaluation.",errors=errs))
    for i,cfg in enumerate(s["fixed"]):
        errs=[];tag="frozen-level-%02d"%i
        locked=world(original.d,original.z,4+i,cfg)
        obs=attempt(errs,"independently_refined_unchanged_word",lambda:measure(locked,original,cfg))
        cmp=attempt(errs,"same_word_cartesian_refinement",lambda:compare(locked,original,cfg))
        status="complete" if complete(obs,cfg["validation_phases"]) else "numerical_failure"
        rr=write(out/(tag+"-return.json"),dict(id=i,family=family,status=status,requested_phases=cfg["validation_phases"],
            target=target,measurements=obs,vs_frozen_original_representation=cmp,errors=errs))
        fixed_records.append(dict(index=i,**rr));show(dict(frozen=i,return_file=rr))
        errs=[];tag="fixed-metric-refit-%02d"%i
        d=Dictionary(family,cfg["nrad"],cfg["modes"])
        z=attempt(errs,"unchanged_input_word_lift",lambda:d.lift(prev.d,prev.z))
        if z is None:z=np.zeros(d.shape)
        opt=attempt(errs,"fixed_F0_global_refit",lambda:train(d,z,cfg,seed,s,donor))
        updated,hist=opt if opt is not None else (z,None)
        current=world(d,updated,4+i,cfg)
        field=attempt(errs,"refit_archive",lambda:point(out,tag,current,original))
        obs=attempt(errs,"independent_refit_world",lambda:measure(current,original,cfg))
        v1=attempt(errs,"compare_original",lambda:compare(current,locked,cfg))
        v2=attempt(errs,"compare_preceding",lambda:compare(current,prev,cfg))
        ok=opt is not None and complete(obs,cfg["validation_phases"])
        if opt is not None or isinstance(obs,dict) and obs["completed_full_phase_forms"]>0:
            last=current;choice=tag
        if prev is not original:prev.cache.clear()
        locked.cache.clear()
        prev=current
        rr=write(out/(tag+"-return.json"),dict(id=i,family=family,requested_phases=cfg["validation_phases"],
            status="complete" if ok else "numerical_failure",field=field,original_target=target,
            history=hist,optimization_returned=opt is not None,measurements=obs,vs_original=v1,vs_preceding_refit=v2,errors=errs))
        refits.append(dict(index=i,**rr));show(dict(refit=i,return_file=rr))
    tc=s["terminal"];td=last.d.identity(last.z);err=[]
    phases=np.pi*np.unique(np.r_[np.linspace(0,1,tc["regular_phase_count"]),tc["additional_phase_fractions"]])
    mp=np.pi*np.asarray(tc["mesh_phase_fractions"])
    def progress(v):
        show(dict(terminal_phase=v["phase"],completed_phases=v["completed_phases"],
                  completed_meshes=v["completed_meshes"],errors=v["errors"]))
    idx=attempt(err,"whole_marked_mast_sphere",lambda:export(out/"terminal"/"closed-body-mesh",td["sha256"],
        phases,mp,last,original,progress=progress,nr=tc["radial"],nq=tc["angular"]))
    field=attempt(err,"terminal_original_word",lambda:point(out,"terminal",last,original))
    keys=("completed_phases","initial_mesh_D","extrema","index_file","detail_files","meshes","errors","topology")
    obj=dict(schema="run136-two-rigid-sleeve-chord-mast-family-v1",family=family,original_target=target,
        terminal_choice=choice,terminal_field=field,stage_returns=records,frozen_returns=fixed_records,
        refit_returns=refits,requested_phases=len(phases),requested_meshes=len(mp),
        terminal=None if idx is None else {k:idx[k] for k in keys if k in idx},terminal_errors=err)
    saved=write(out/"family-return.json",obj);show(dict(family_finished=True,return_file=saved))
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--parameters",required=True,type=Path)
    parser.add_argument("--family",required=True,choices=tuple(FAMILIES))
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    run(args.family,json.loads(args.parameters.read_text()),args.out)
