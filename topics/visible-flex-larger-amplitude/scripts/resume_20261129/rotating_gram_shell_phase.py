"""R872 actual rotating-Gram sources and moment-preserving physical representation on the full R866 shell."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import time
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"resume_20261128"))
import ruled_closed_core as rc
import ruled_closed_lip_geometry as gg
import ruled_closed_lip_field as oldfield
import ruled_closed_lip_system as eq
import rotating_gram_physical_world as field
import rotating_gram_lip_inverse as stat
import rotating_gram_lip_facts as probe
import central_height_lip_moment as moments
import macro_lips_whole_torus_terminal as terminal
import closed_torus_mesh_terminal as torus
import closed_body_mesh_terminal as body
import closed_body_mesh_geometry as geom


def sha(v):return sha256(v).hexdigest()
def raw(a):return np.ascontiguousarray(a,dtype="<f8").tobytes()


def native(v):
    if isinstance(v,np.generic):return v.item()
    if isinstance(v,np.ndarray):return v.tolist()
    raise TypeError(type(v).__name__)


def jj(v):return (json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False,default=native)+"\n").encode()


def write(p,v):
    t=jj(v);f=p.with_suffix(".pending");f.write_bytes(t);os.replace(f,p)
    return dict(path=p.name,bytes=len(t),sha256=sha(t))


def event(v):print(jj(v).decode().strip(),flush=True)
def exception(e):return dict(type=type(e).__name__,message=str(e))


def point(job,family,sp,design,z):
    static=sha(raw(z))
    material=sha(jj(dict(periodic_temporal_words=static,geometry=design,basis=sp,family=family,
              source_set=job["source_set"],evaluator="R866 exact physical ODE sleeves, true shifted radii and labels, full phase-dependent central yaw and positive density, R872 slope-consistent mass and vector moments at the original mesh, their physical nonunit Cartesian derivatives and actual F0")))
    identity=dict(source_set=job["source_set"],family=family,level=sp["level"],spec=sp,design=design,
              frozen_initial_metric=material,frozen_words=sha(raw(z)),continuous_time="one frozen yaw and density word, original nodal quadrature, donor, exact-sleeve formula, differentiated moment representation and its own physical F0")
    return sha(jj(identity)),identity


def stage(job,family,prm,sp,design,z,parent,num):
    start=time.monotonic();out=job["out"];errors=[];fit=None;actual=None;macro=None
    w=field.World(sp,family,design,z)
    phases=np.linspace(0.,1.,sp["intervals"]+1)
    try:
        opt=stat.Problem(w,sp)
        z,fit=opt.optimize(z);w.z=z
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="two true same-label initial Gram rows on the entire period and every physical optimization phase",**exception(e)))
    try:
        actual=probe.measure(w,np.unique(np.r_[np.linspace(0,1,sp["probe_phases"]),phases]),sp["probe_radial"],sp["probe_angles"])
        macro=probe.certificate(w)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="complete whole-world angular and temporal probe",**exception(e)))
    pk,idx=point(job,family,sp,design,z)
    fn=out/("stage-%02d-field.npz"%num);np.savez(fn,static_and_temporal_words=z,physical_phase_knots=phases)
    ex={}
    if actual is not None:
        ar=np.array(actual["rows"])
        for key,j,fnc in (("gram",1,np.argmax),("curvature",2,np.argmax),("area",3,np.argmin),("normal_ball",4,np.argmax)):
            i=int(fnc(ar[:,j]));ex[key]=[float(ar[i,j]),float(ar[i,0])]
    score=1e8 if actual is None else (3*actual["maximum_gram"]+max(0.,actual["maximum_curvature"]/sp["inverse_radius"]-1)+
                  .45*max(0.,actual["maximum_normal_chord"]/sp["inverse_radius"]-1)+4*max(0.,.60-actual["minimum_area"]))
    if macro is not None and macro["held_ratio_lower"] is not None:score+=max(0.,.2-macro["held_ratio_lower"]["value"])
    rec=dict(stage=num,family=family,level=sp["level"],design="seed-%s"%design["seed"],
          status="numerical_failure" if errors else "complete",error=errors or None,
          score=score,history=fit,actual=actual,analytic_bounds=macro,extrema=ex,
          point_shape=list(z.shape),point_sha256=idx["frozen_words"],closed_point_sha256=pk,identity=idx,
          parent=None if parent is None else parent["point"],phase_knots=phases.tolist(),
          phase_rows=[] if actual is None else actual["rows"],phase_columns=[] if actual is None else actual["columns"],
          field_npz_bytes=fn.stat().st_size,field_npz_sha256=sha(fn.read_bytes()),elapsed_seconds=time.monotonic()-start)
    report=write(out/("stage-%02d-return.json"%num),rec)
    short={k:rec[k] for k in ("stage","level","family","design","status","error","score","extrema",
                 "point_shape","point_sha256","closed_point_sha256","parent")}
    short["report"]=report
    return short,dict(point=pk,z=z,spec=sp,design=design,score=score,identity=idx)


def refine(cur,family,dest,cfg):
    sp=cur["spec"];words=cur["z"];data=[];info=[];final=None
    x,q=np.meshgrid((np.arange(41)+.27)*4/41,2*np.pi*(np.arange(53)+.18)/53,indexing="ij")
    ref_times=(0.,.271,.5,.763,1.)
    for n,(mult,phase_n) in enumerate(zip(cfg["director_multipliers"],cfg["fixed_phase_counts"])):
        try:
            # The original finite field remains at its fitted radial/angle donor
            # resolution. Only the differentiation step and the observation
            # grids change in its three independent physical evaluations.
            w=field.World(sp,family,cur["design"],words,level=1.)
            w.step/=mult
            a=np.stack([w.read(x,q,t) for t in ref_times]);data.append(a)
            actual=probe.measure(w,np.linspace(0.,1.,phase_n),cfg["fixed_radial"][n],cfg["fixed_angles"][n])
            # Independently retain the original multiplier budget for convergence
            # of different physical moment representations of the same word.
            # These are never substituted for the fixed Cartesian field.
            alternative=w if mult==1 else field.World(sp,family,cur["design"],words,level=mult)
            alt_j=a if mult==1 else np.stack([alternative.read(x,q,t) for t in ref_times])
            alt_actual=actual if mult==1 else probe.measure(alternative,np.linspace(0.,1.,phase_n),cfg["fixed_radial"][n],cfg["fixed_angles"][n])
            alt_diff=alt_j-a
            comparison=dict(donor=alternative.donor.material,radial_multiplier=mult,
                phases=phase_n,maximum_position_difference=float(np.max(np.linalg.norm(alt_diff[...,0,:],axis=-1))),
                maximum_sixjet_difference=float(np.max(np.linalg.norm(alt_diff,axis=-1))),
                maximum_relative_gram_to_own_initial=alt_actual["maximum_gram"],
                maximum_absolute_principal_curvature=alt_actual["maximum_curvature"],
                maximum_ordered_inverse_chord=alt_actual["maximum_normal_chord"],
                minimum_relative_area=alt_actual["minimum_area"],shape_and_position_sha256=sha(raw(alt_j)))
            info.append(dict(level=n,success=True,director=w.donor.material,phase_count=phase_n,
                    independent_radial_representations=comparison,actual_fixed_angular_step=w.step,
                    maximum_gram=actual["maximum_gram"],actual_pieces=actual["pieces"],
                    independent_closed_lip_rows=actual["independent_closed_lip_rows"],
                    density_moments=actual["density_moments"],
                    full_second_form=actual["full_second_form"],unpaid_normal_pairs=actual["unpaid_normal_pairs"],
                    signed_normal_flow=actual["signed_normal_flow"],physical_sections=actual["physical_sections"],
                    rotating_gram_transport=actual["rotating_gram_transport"],
                    initial_angular_dependence_and_K=actual["initial_angular_dependence_and_K"],
                    maximum_endpoint_quadrature_residual=actual["maximum_endpoint_quadrature_residual"],
                    minimum_observed_endpoint_matrix_singular=actual["minimum_observed_endpoint_matrix_singular"],
                    hard_transverse_metric_relative=actual["hard_transverse_metric_relative"],
                    maximum_curvature=actual["maximum_curvature"],maximum_normal_chord=actual["maximum_normal_chord"],
                    minimum_area=actual["minimum_area"],sampled_sixjet_sha256=sha(raw(a))))
            if n==len(cfg["director_multipliers"])-1:final=w
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            if len(data)==n:data.append(None)
            else:data[-1]=None
            info.append(dict(level=n,success=False,exception=exception(e)))
    if final is not None:
        g0=eq.quantities(data[-1][0])[0]
        for a,detail in zip(data,info):
            if a is None:continue
            d=a-data[-1];detail["maximum_position_difference"]=float(np.max(np.linalg.norm(d[...,0,:],axis=-1)))
            detail["maximum_sixjet_difference"]=float(np.max(np.linalg.norm(d,axis=-1)))
            detail["maximum_gram_vs_finest_real_F0"]=max(float(np.max(eq.rel(eq.quantities(j)[0],g0))) for j in a)
    record=write(dest/"fixed-field-refinement.json",dict(family=family,point=cur["point"],
        fixed_inverse_metric=cur["identity"]["frozen_initial_metric"],frozen_words=cur["identity"]["frozen_words"],
        interpretation="The three physical audits freeze the complete represented field, including its original donor and radial nodes and slopes. The actual Cartesian angular step and observation grids refine. Separate full-budget runs at radial/director multipliers 1,1.5,2 retain their own initial metrics and six-jet discrepancies to the frozen field; only the frozen field passes to the whole-torus terminal.",
        phase_angles=ref_times,evaluations=info))
    return final,record


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--params",required=True);ap.add_argument("--out",required=True)
    ar=ap.parse_args();out=Path(ar.out);out.mkdir(parents=True,exist_ok=True);prm=json.loads(Path(ar.params).read_bytes())
    paths=[Path(ar.params)]
    for name in prm["physical_source_files"]:
        paths.append(HERE.parent / name)
    ids={f.name:dict(bytes=f.stat().st_size,sha256=sha(f.read_bytes())) for f in paths};ss=sha(jj(ids))
    summary=dict(mechanism="R866 exact material sleeves, R872 rotating-defect forcing from both rims with the differentiated moment curve, all shape and signed flow",
                 sources=ids,source_set=ss,stages=[],terminals={})
    summary["target_sha256"]=sha(jj(["R872 actual differentiated moment field and its true frozen initial Gram, two physical meridian forcing components and both measured end primitives",ss]))
    job=dict(out=out,source_set=ss);write(out/"summary.json",summary)
    fam=prm["families"];order=[(f,d,0) for f in fam for d in range(len(prm["starts"]))]
    order.extend((f,None,l) for l in (1,2,3) for f in fam)
    best={};last={}
    for num,(f,d,lv) in enumerate(order):
        sp=prm["levels"][lv]
        if lv==0:
            design=prm["starts"][d];par=None
            rng=np.random.default_rng(design["seed"]);shape=field.size(sp)
            z=rng.normal(size=shape)*design["noise"]/np.sqrt(np.prod(shape[1:4]))
            for side in range(2):
                sign=1.-2*side
                z[side,0,2,1,0]+=.85*sign*design["initial_shear"]
                z[side,0,1,0,0]-=.30*design["initial_shear"]
                z[side,1,2,0,0]+=sign*design["initial_shear"]
                z[side,2,1,1,0]-=sign*1.2*design["initial_shear"]
                z[side,1,3,2,0]+=.65*design["initial_shear"]
        else:
            par=best[f] if lv==1 else last[f];design=par["design"];z=field.lift(par["z"],sp)
        event(dict(stage=num,family=f,level=lv,starting=True))
        short,cur=stage(job,f,prm,sp,design,z,par,num)
        summary["stages"].append(short);write(out/"summary.json",summary);event(short)
        if lv==0 and (f not in best or cur["score"]<best[f]["score"]):best[f]=cur
        last[f]=cur
    cfg=prm["terminal"];mesh=np.linspace(0,1,cfg["mesh_intervals"]+1)
    phases=np.unique(np.r_[np.linspace(0,1,cfg["phase_intervals"]+1),mesh])
    for f in fam:
        dest=out if f==fam[0] else out/f;dest.mkdir(exist_ok=True);cur=last[f]
        world,ref=refine(cur,f,dest,cfg)
        try:
            if world is None:raise ArithmeticError("final fixed double-core field unavailable")
            result=terminal.export(dest,cur["point"],phases,mesh,world.read,lambda x,q:world.read(x,q,0.),
                 progress=lambda v:event(dict(terminal=f,measurement=v)),hold_patch=(0.,1.,.001,.015),
                 material_witness=(1.,float(world.donor.psi_at_longitude(1.10,0.))),chart_read=world.chart,
                 section_extra=np.unique(np.r_[1+field.control.extra_local(),3+field.control.extra_local()]))
            bounds=probe.certificate(world)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            result=dict(point_sha256=cur["point"],completed_phases=0,phase_count=len(phases),phases=[],meshes=[],
                  details=[],errors=[dict(where="complete double-lip closed body",**exception(e))],finite_extrema={})
            bounds=dict(error=exception(e),actual_continuous_reach_verified=False)
        macro=write(dest/"continuous-macro-lip-bounds.json",bounds)
        result["frozen_evaluation"]=ref;result["continuous_macro_bounds"]=macro
        ix=write(dest/"closed-geometry-index.json",result)
        summary["terminals"][f]=dict(point=cur["point"],index=ix,phases=len(phases),returned=result.get("completed_phases"),
                 errors=result.get("errors"),finite_extrema=result.get("finite_extrema"),analytic_bounds=macro,
                 frozen_initial_metric=cur["identity"]["frozen_initial_metric"])
        write(out/"summary.json",summary)
    summary["finished"]=True;write(out/"summary.json",summary);event(dict(finished=True,stages=len(order),families=fam))


if __name__=="__main__":main()
