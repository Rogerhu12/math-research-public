"""Full three-family two-height experiment. All Cartesian arrays and meshes remain on the runner."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import traceback
import numpy as np
from r1028_registered_two_height_annulus import A,B,LOG,TAU,Dictionary,LEVELS,coefficient_hash
from r1028_elliptic_grip_and_registered_caps import analytic_macro
from r1028_two_chart_gram_inverse import train
from r1028_two_frame_static_measurements import measure
from r1028_whole_registered_static_sphere import terminal


def native(obj):
    if isinstance(obj,dict):return {str(k):native(v) for k,v in obj.items()}
    if isinstance(obj,(list,tuple)):return [native(v) for v in obj]
    if isinstance(obj,np.ndarray):return native(obj.tolist())
    if isinstance(obj,np.generic):return native(obj.item())
    if isinstance(obj,float) and not math.isfinite(obj):
        return {"nonfinite":str(obj)}
    return obj


def archive(path):
    buf=path.read_bytes()
    return dict(path=path.name,bytes=len(buf),sha256=hashlib.sha256(buf).hexdigest())


def write(path,value):
    raw=(json.dumps(native(value),ensure_ascii=True,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n").encode()
    tmp=path.with_suffix(path.suffix+".partial")
    tmp.write_bytes(raw);tmp.replace(path)
    return dict(path=path.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def record(folder,name,d,z,parent=None):
    path=folder/(name+"-field.npz")
    kw=dict(z=np.asarray(z,dtype="<f8"),knots=d.knots,retained_radial_controls=d.keep,mode_numbers=d.freq,
            left_height_frame=d.left,active_shape_entries=d.active,family=d.family,theta=d.theta,
            nrad=d.nrad,modes=d.modes,warp=d.spec["warp"],ramp=d.spec["ramp"],inner=A,outer=B)
    if parent is not None:
        orig,y=parent
        kw.update(target_family=orig.family,target_nrad=orig.nrad,target_modes=orig.modes,
            target_coefficients=y,target_sha256=coefficient_hash(y))
    np.savez(path,**kw)
    return dict(raw_coefficient_sha256=coefficient_hash(z),**archive(path))


def attempt(errors,where,fn):
    try:return fn()
    except Exception as e:
        failure=dict(where=where,error=type(e).__name__,message=str(e),trace=traceback.format_exc(limit=5))
        errors.append(failure);print(json.dumps(failure,ensure_ascii=True),flush=True)
        return None


def vs_world(a,x,b,y,nr,nq):
    # True same-material differences, including the moving phases through an angular translation.
    # A supremum on the full circle is rotation invariant; this is its explicit finite sample.
    u=np.unique(np.r_[a.knots,b.knots,np.linspace(0,1,nr),a.spec["ramp"],1-a.spec["ramp"]])
    r=A*np.exp(LOG*u);q=TAU*np.arange(nq)/nq
    ja=a.tile(r,q).jets(x);jb=b.tile(r,q).jets(y)
    return dict(actual_six_jet_max=np.max(np.linalg.norm(ja-jb,axis=-1),axis=(0,1)).tolist(),
                metric_E_difference=float(np.max(abs(a.profile(r,x)[2]-b.profile(r,y)[2]))),
                radial_nodes=len(r),angular_nodes=nq)


def geom_excerpt(index):
    if index is None:return None
    keys=("point_sha256","requests","completed_phases","grids","extrema","errors","meshes","initial_mesh_D","topology","macro","endpoint_lengths","index_file")
    return {k:index[k] for k in keys if k in index}


def run(family,params,folder):
    out=Path(folder);out.mkdir(parents=True,exist_ok=True);cfg=params["settings"]
    f=params["families"].index(family);identities=[];fixed_ids=[]
    def show(item):print(json.dumps(native(dict(family=family,**item)),allow_nan=False),flush=True)
    def stage(i,lev,d,z,seed,parent=None,transfer_issue=None):
        level=cfg["levels"][lev];errs=[];name="stage-%02d"%i
        if transfer_issue:errs.extend(transfer_issue)
        solved=attempt(errs,"joint physical optimizer",lambda:train(d,z,lev,seed,cfg))
        updated,history=solved if solved is not None else (z,[])
        field=attempt(errs,"actual word archive",lambda:record(out,name,d,updated))
        pp=np.linspace(0,np.pi,level["validation_phases"])
        static=attempt(errs,"independent two-height and true material Gram",lambda:
              measure(d,updated,level["validation_radial"],level["validation_angular"],pp))
        macro=attempt(errs,"whole-image support and grip",lambda:analytic_macro(d,updated))
        geom=attempt(errs,"actual closed sphere, normal chords, held world",lambda:
              terminal(out/name/"closed-body-mesh",coefficient_hash(updated),d,updated,d,updated,pp,[],None,
                 nr=level["world_radial"],nq=level["world_angular"],cap_level=0,meshes=False,full=False))
        complete=(solved is not None and static is not None and len(static["phases"])==len(pp) and
                  geom is not None and geom["completed_phases"]==len(pp))
        ex={} if static is None else static["extrema"]
        score=None
        if ex:
            score=ex["whole_true_F0_relative_gram"]+.32*ex["rotation_design_relative_gram"]+.025*max(ex["annulus_principal_absmax"]-3.,0)
        report=dict(id=i,level=lev,family=family,seed=seed,parent=parent,status="complete" if complete else "numerical_failure",
                 field=field,dictionary=[d.nrad,d.modes],train_history=history,errors=errs,static=static,world=geom_excerpt(geom),
                 macro=macro,score=score,requested_phases=len(pp))
        ident=write(out/(name+"-return.json"),report);identities.append(dict(id=i,**ident))
        show(dict(stage=i,status=report["status"],score=score,physical_phases=geom and geom["completed_phases"],return_file=ident))
        return updated,score
    seeds=cfg["coarse_seeds"];coarse_d=Dictionary(family,*LEVELS[0]);branch=[]
    for k,seed in enumerate(seeds):
        idx=3*f+k;z,score=stage(idx,0,coarse_d,np.zeros(coarse_d.sz),seed)
        branch.append((score is None,math.inf if score is None else score,k,z))
    _,_,k,best=min(branch,key=lambda a:a[:3]);previous=3*f+k;d=coarse_d;z=best;seed=seeds[k]
    for lev in (1,2,3):
        nd=Dictionary(family,*LEVELS[lev]);ee=[]
        proposal=attempt(ee,"true static incumbent projection",lambda:d.lift(z,nd))
        if proposal is None:proposal=np.zeros(nd.sz)
        idx=9+3*(lev-1)+f
        z,_=stage(idx,lev,nd,proposal,seed,previous,ee)
        previous=idx;d=nd
    original=(d,z.copy());dprev,zprev=original;last_valid=original
    # The three fixed-field evaluations, three increasingly rich physical corrections
    # and all terminal requests are attempted independently.
    for j,c in enumerate(cfg["fixed"]):
        errs=[];name="fixed-%02d"%j;pp=np.linspace(0,np.pi,c["validation_phases"])
        fixed_eval=attempt(errs,"independent evaluation of the identical starting word",lambda:
            measure(original[0],original[1],c["validation_radial"],c["validation_angular"],pp,original))
        nd=Dictionary(family,c["nrad"],c["modes"]);nd.frozen_metric=original
        proposal=attempt(errs,"fixed-design physical projection",lambda:dprev.lift(zprev,nd))
        if proposal is None:proposal=np.zeros(nd.sz)
        opt=attempt(errs,"frozen physical metric refit, Cartesian variables only",lambda:train(nd,proposal,3,seed,cfg,c))
        zz,history=opt if opt is not None else (proposal,[])
        new_eval=attempt(errs,"refit relative to its own and the frozen original true F0",lambda:
            measure(nd,zz,c["validation_radial"],c["validation_angular"],pp,original))
        delta=attempt(errs,"actual world six jets against the original physical word",lambda:
            vs_world(nd,zz,*original,c["validation_radial"],c["validation_angular"]))
        consecutive=attempt(errs,"actual world six jets against previous physical correction",lambda:
            vs_world(nd,zz,dprev,zprev,c["validation_radial"],c["validation_angular"]))
        before=attempt(errs,"frozen original field identity",lambda:record(out,name+"-original",*original))
        point=attempt(errs,"fixed-design corrected field identity",lambda:record(out,name+"-refit",nd,zz,original))
        geom=attempt(errs,"complete corrected sphere geometry",lambda:terminal(out/name/"closed-body-mesh",
               coefficient_hash(zz),nd,zz,*original,pp,[],None,nr=c["world_radial"],nq=c["world_angular"],
               cap_level=c["cap_level"],meshes=False,full=False))
        ma=attempt(errs,"continuous support inequality on this actual word",lambda:analytic_macro(nd,zz))
        valid=new_eval is not None and new_eval["successful_phases"]>0
        if valid and opt is not None:last_valid=nd,zz.copy()
        complete=opt is not None and all(h is not None and h["successful_phases"]==len(pp) for h in (fixed_eval,new_eval))
        complete=complete and geom is not None and geom["completed_phases"]==len(pp)
        report=dict(id=j,family=family,status="complete" if complete else "numerical_failure",fixed_original=before,field=point,
             frozen_radial_metric_sha256=coefficient_hash(original[1]),reference_scope="same original frozen radial E and independent original Cartesian F0",
             requested_phases=len(pp),fixed_field_measurements=fixed_eval,fixed_metric_refit_measurements=new_eval,
             refit_vs_original=delta,refit_vs_previous=consecutive,world=geom_excerpt(geom),train_history=history,
             caught_errors=errs,macro=ma)
        ident=write(out/(name+"-return.json"),report);fixed_ids.append(dict(id=j,**ident));dprev,zprev=nd,zz
        show(dict(fixed=j,status=report["status"],return_file=ident))
    d,z=last_valid;errors=[];terminal_cfg=cfg["terminal"]
    pp=np.pi*np.unique(np.r_[np.linspace(0.,1.,terminal_cfg["regular_phase_count"]),terminal_cfg["additional_phase_fractions"]])
    mp=np.pi*np.asarray(terminal_cfg["mesh_phase_fractions"])
    idx=attempt(errors,"complete actual terminal sphere",lambda:terminal(out/"terminal"/"closed-body-mesh",
           coefficient_hash(z),d,z,*original,pp,mp,lambda a:show(dict(terminal_phase=a)),
           nr=terminal_cfg["radial"],nq=terminal_cfg["angular"],cap_level=terminal_cfg["cap_level"]))
    src=attempt(errors,"exact chosen terminal word",lambda:record(out,"terminal",d,z,original))
    report=dict(schema="run125-actual-static-sphere-family-v1",family=family,stage_returns=identities,fixed_returns=fixed_ids,
        initial_metric_and_original_F0_sha256=coefficient_hash(original[1]),terminal_field=src,
        terminal=geom_excerpt(idx),terminal_errors=errors,requested_phases=len(pp),requested_meshes=len(mp))
    write(out/"family-summary.json",report);show(dict(family_finished=True,returned_phases=None if idx is None else idx["completed_phases"],
                                                returned_meshes=None if idx is None else len(idx["meshes"])))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--family",required=True,choices=("flux-gate","balanced-disk","normal-budget"))
    parser.add_argument("--parameters",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    run(args.family,json.loads(args.parameters.read_text()),args.out)
