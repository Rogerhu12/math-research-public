"""Complete R873 positive packet, real periodic Cauchy collars and both whole spatial lips."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import time
import subprocess
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"resume_20261128"))
import ruled_closed_core as rc
import ruled_closed_lip_geometry as gg
import ruled_closed_lip_field as oldfield
import ruled_closed_lip_system as eq
import screened_registered_lip_world as field
import screened_physical_lip_inverse as stat
import screened_registered_lip_facts as probe
import mixed_type_lip_moment as moments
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


def finite_record(v):
    bad=[]
    def visit(x,path):
        if isinstance(x,np.generic):x=x.item()
        if isinstance(x,np.ndarray):x=x.tolist()
        if isinstance(x,dict):return {k:visit(a,path+[str(k)]) for k,a in x.items()}
        if isinstance(x,(list,tuple)):return [visit(a,path+[str(i)]) for i,a in enumerate(x)]
        if isinstance(x,float) and not np.isfinite(x):
            bad.append(dict(path=path,reported_ieee=str(x)));return None
        return x
    return visit(v,[]),bad


def jj(v):return (json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False,default=native)+"\n").encode()


def write(p,v):
    clean,bad=finite_record(v)
    if bad:
        clean["nonfinite_numerical_fields"]=bad
        clean["finite_numeric_report_complete"]=False
        if "status" in clean:clean["status"]="numerical_failure"
        if "success" in clean:clean["success"]=False
    t=jj(clean);f=p.with_suffix(".pending");f.write_bytes(t);os.replace(f,p)
    return dict(path=p.name,bytes=len(t),sha256=sha(t))


def event(v):print(jj(dict(physical_input=os.environ.get("SCREENED_TORUS_PHYSICAL_INPUT"),**v)).decode().strip(),flush=True)
def exception(e):return dict(type=type(e).__name__,message=str(e))


def point(job,family,sp,design,z,coeff):
    static=sha(raw(z))
    material=sha(jj(dict(periodic_temporal_words=static,geometry=design,basis=sp,family=family,
              source_set=job["source_set"],evaluator="Run100 shared physical Cartesian shape optimized with both marked Dirichlet forms, their zero-screening derivative, original whole geometry and the same real initial Gram after the degree-one registration")))
    identity=dict(source_set=job["source_set"],family=family,level=sp["level"],spec=sp,design=design,
              frozen_initial_metric=material,frozen_words=sha(raw(z)),shared_ambient_rotation_sha256=sha(raw(coeff)),continuous_time="all five geometric parameters and all density coefficients are one frozen angular/temporal word across the physical material, coupled to the actual F0")
    return sha(jj(identity)),identity


def stage(job,family,prm,sp,design,z,parent,num):
    start=time.monotonic();out=job["out"];errors=[];fit=None;actual=None;macro=None
    w=field.World(sp,family,design,z)
    coeff=stat.rotation.lift(None if parent is None else parent["flow"],sp)
    w.flow_coeff=coeff;w.flow_offsets=sp["flow_audit_offsets"]
    phases=np.linspace(0.,1.,sp["intervals"]+1)
    try:
        opt=stat.Problem(w.base,sp)
        z,coeff,fit=opt.optimize(z,coeff);w.z=z;w.flow_coeff=coeff
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="two true same-label initial Gram rows on the entire period and every physical optimization phase",**exception(e)))
    try:
        full_phases=np.unique(np.r_[np.linspace(0,1,sp["probe_phases"]),phases])
        w.stored_prefix=probe.independent_prefix_and_collars(w,full_phases,sp["probe_angles"])
        if sp["screened_physical_input"]=="positive-endpoint-domain":
            w.stored_endpoint_domain=probe.positive.endpoint_moment_domain(w.base,full_phases,sp["probe_angles"])
        w.stored_screened_energy=probe.summarize_screened(w,full_phases,sp["probe_radial"],sp["probe_angles"])
        w.stored_registration=probe.summarize(w,full_phases)
        actual=probe.measure(w,full_phases,sp["probe_radial"],sp["probe_angles"])
        macro=probe.certificate(w)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="complete whole-world angular and temporal probe",**exception(e)))
    pk,idx=point(job,family,sp,design,z,coeff)
    fn=out/("stage-%02d-field.npz"%num);np.savez(fn,static_and_temporal_words=z,physical_phase_knots=phases,shared_world_rotating_coefficients=coeff)
    ex={}
    if actual is not None:
        ar=np.array(actual["rows"])
        for key,j,fnc in (("gram",1,np.argmax),("curvature",2,np.argmax),("area",3,np.argmin),("normal_ball",4,np.argmax)):
            i=int(fnc(ar[:,j]));ex[key]=[float(ar[i,j]),float(ar[i,0])]
    score=1e8 if actual is None else (3*actual["maximum_gram"]+max(0.,actual["maximum_curvature"]/sp["inverse_radius"]-1)+
                  .45*max(0.,actual["maximum_normal_chord"]/sp["inverse_radius"]-1)+4*max(0.,.60-actual["minimum_area"]))
    if actual is not None and "screened_physical_response" in actual:
        for side in ("outer","inner"):
            exs=actual["screened_physical_response"][side]["comparison_extrema"]
            score+=sp["screened_rank_weight"]*sum(exs[k]["value"] for k in (
                "physical_zero_screening_derivative_change","physical_actual_relative_area_change",
                "physical_1.0_finite_primal_change_norm") if k in exs)
    if macro is not None and macro["held_ratio_lower"] is not None:score+=max(0.,.2-macro["held_ratio_lower"]["value"])
    if actual is not None and "shared_world_rotating_flow" in actual:
        rotation=actual["shared_world_rotating_flow"]
        least=min(rotation[str(i)]["whole_piece"]["minimum_normalized"]["value"] for i in range(4))
        score+=sp["flow_rank_weight"]*max(0.,sp["flow_training_margin"]-least)
    rec=dict(stage=num,family=family,level=sp["level"],design="seed-%s"%design["seed"],
          status="numerical_failure" if errors else "complete",error=errors or None,
          score=score,history=fit,actual=actual,analytic_bounds=macro,extrema=ex,
          separate_actual_prefix_and_collars=getattr(w,"stored_prefix",None),
          independent_two_rim_registration=getattr(w,"stored_registration",None),
          independent_screened_response=getattr(w,"stored_screened_energy",None),
          independent_positive_endpoint_domain=getattr(w,"stored_endpoint_domain",None),
          returned_gc_periods=[dict(side=k[0],phase=k[1],**v) for k,v in sorted(w.gc_reports.items())],
          failed_gc_periods=[dict(side=k[0],phase=k[1],message=v) for k,v in sorted(w.gc_failures.items())],
          point_shape=list(z.shape),point_sha256=idx["frozen_words"],closed_point_sha256=pk,identity=idx,
          parent=None if parent is None else parent["point"],phase_knots=phases.tolist(),
          phase_rows=[] if actual is None else actual["rows"],phase_columns=[] if actual is None else actual["columns"],
          field_npz_bytes=fn.stat().st_size,field_npz_sha256=sha(fn.read_bytes()),elapsed_seconds=time.monotonic()-start)
    rec,invalid=finite_record(rec)
    if invalid:
        rec["nonfinite_numerical_fields"]=invalid
        errors.append(dict(where="actual fitted or independently measured numeric field",type="NonFiniteMeasurement",
                          message="Unrepresentable entries are individually null with original path and IEEE class."))
        rec["status"]="numerical_failure";rec["error"]=errors
        rec["score"]=score=1.e8
        for name in list(rec["extrema"]):
            if rec["extrema"][name][0] is None:del rec["extrema"][name]
    report=write(out/("stage-%02d-return.json"%num),rec)
    short={k:rec[k] for k in ("stage","level","family","design","status","error","score","extrema",
                 "point_shape","point_sha256","closed_point_sha256","parent")}
    short["report"]=report
    return short,dict(point=pk,z=z,flow=coeff,spec=sp,design=design,score=score,identity=idx)


def evaluate_frozen(w,times,nx,nq,x,q,ref_times):
    failures=[]
    def observe(name,fn):
        try:return fn()
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            failures.append(dict(where=name,**exception(exc)))
            return None
    w.stored_prefix=observe("independent C2 true sleeves",lambda:probe.independent_prefix_and_collars(w,times,nq))
    if w.sp["screened_physical_input"]=="positive-endpoint-domain":
        w.stored_endpoint_domain=observe("full angular physical endpoint domain",lambda:probe.positive.endpoint_moment_domain(w.base,times,nq))
    w.stored_screened_energy=observe("screened and zero-screening-derivative response",lambda:probe.summarize_screened(w,times,nx,nq))
    w.stored_registration=observe("two-rim material response",lambda:probe.summarize(w,times))
    data=observe("fixed genuine Cartesian position and both derivatives",lambda:np.stack([w.read(x,q,t) for t in ref_times]))
    actual=observe("full initial Gram, II and normal-pair probe",lambda:probe.measure(w,times,nx,nq))
    record=dict(success=data is not None and actual is not None,phase_count=len(times),errors=failures,
                director=w.donor.material,actual_stencil_step=w.step,
                consistent_prefix_and_stencil=w.stored_prefix,
                harmonic_two_rim_registration=w.stored_registration,screened_physical_response=w.stored_screened_energy,
                positive_endpoint_domain=getattr(w,"stored_endpoint_domain",None))
    if data is not None:record["sampled_sixjet_sha256"]=sha(raw(data))
    if actual is not None:
        keys=("maximum_gram","independent_closed_lip_rows","density_moments","full_second_form","unpaid_normal_pairs",
              "signed_normal_flow","physical_sections","central_height_transport","full_width_curvature_transport",
              "shared_world_rotating_flow","positive_packet_period","true_cauchy_collars",
              "cartesian_collar_against_prescribed_metric","initial_angular_dependence_and_K",
              "maximum_endpoint_quadrature_residual","minimum_observed_endpoint_matrix_singular",
              "hard_transverse_metric_relative","maximum_curvature","maximum_normal_chord","minimum_area")
        record.update({k:actual[k] for k in keys})
        record["actual_pieces"]=actual["pieces"]
    record,invalid=finite_record(record)
    if invalid:record["nonfinite_numerical_fields"]=invalid;record["success"]=False
    return record,data

def comparison_value(record, key, calculate):
    try:
        value = float(calculate())
        if not np.isfinite(value):
            raise FloatingPointError("nonfinite comparison " + str(value))
        record[key] = value
    except (ArithmeticError, ValueError, np.linalg.LinAlgError) as exc:
        record[key] = None
        record.setdefault("comparison_errors", {})[key] = exception(exc)


def compare_fixed(other,fixed):
    if other is None or fixed is None:return dict(available=False)
    record = dict(available=True)
    comparison_value(record, "position_difference_to_frozen",
                     lambda: np.max(np.linalg.norm(other[...,0,:]-fixed[...,0,:],axis=-1)))
    comparison_value(record, "sixjet_difference_to_frozen",
                     lambda: np.max(np.linalg.norm(other-fixed,axis=-1)))
    comparison_value(record, "maximum_initial_Gram_difference",
                     lambda: np.max(eq.rel(eq.quantities(other[0])[0],eq.quantities(fixed[0])[0])))
    comparison_value(record, "same_cartesian_initial_sixjet_maximum_difference",
                     lambda: np.max(abs(other[0]-fixed[0])))
    return record

def refine(cur,family,dest,cfg):
    sp=cur["spec"];words=cur["z"];info=[];data=[];final=None
    x,q=np.meshgrid((np.arange(41)+.27)*4/41,2*np.pi*(np.arange(53)+.18)/53,indexing="ij")
    ref_times=(0.,.271,.5,.763,1.)
    for n,(mult,count) in enumerate(zip(cfg["director_multipliers"],cfg["fixed_phase_counts"])):
        times=np.linspace(0.,1.,count)
        def evaluate(physical,material):
            try:
                w=field.World(sp,family,cur["design"],words,level=physical,material_level=material)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                return dict(success=False,phase_count=count,exception=exception(exc)),None,None
            w.step/=mult if physical==1 else 1.
            w.flow_coeff=cur["flow"];w.flow_offsets=cfg["frozen_flow_offset_counts"][n]
            item,a=evaluate_frozen(w,times,cfg["fixed_radial"][n],cfg["fixed_angles"][n],x,q,ref_times)
            return item,a,w
        entry,a,w=evaluate(1.,1.);data.append(a)
        if n==len(cfg["director_multipliers"])-1:final=w
        entry["level"]=n
        for physical,material,key in ((1.,mult,"fixed_physical_base_material_evaluation"),
                                      (mult,mult,"original_complete_rediscretization")):
            if mult==1:
                # Retain the one actually shared readout and its complete matrix identity.
                rec={k:v for k,v in entry.items() if k not in ("fixed_physical_base_material_evaluation","original_complete_rediscretization")}
                b=a
            else:rec,b,_=evaluate(physical,material)
            rec.update(compare_fixed(b,a),physical_base_resolution=physical,material_evaluation_multiplier=material)
            rec["maximum_own_initial_metric"]=rec.get("maximum_gram")
            rec["actual_five_sections"]=rec.get("physical_sections")
            rec["complete_sixjet_sha256"]=rec.get("sampled_sixjet_sha256")
            entry[key]=rec
        info.append(entry)
    if data[-1] is not None:
        for a,detail in zip(data,info):
            if a is None:continue
            comparison_value(detail, "maximum_position_difference",
                             lambda: np.max(np.linalg.norm(a[...,0,:]-data[-1][...,0,:],axis=-1)))
            comparison_value(detail, "maximum_sixjet_difference",
                             lambda: np.max(np.linalg.norm(a-data[-1],axis=-1)))
            def gram_to_finest():
                g0=eq.quantities(data[-1][0])[0]
                return max(float(np.max(eq.rel(eq.quantities(j)[0],g0))) for j in a)
            comparison_value(detail, "maximum_gram_vs_finest_real_F0", gram_to_finest)
    record=write(dest/"fixed-field-refinement.json",dict(family=family,point=cur["point"],
        shared_ambient_rotation=probe.identity(cur["flow"]),fixed_inverse_metric=cur["identity"]["frozen_initial_metric"],
        frozen_words=cur["identity"]["frozen_words"],phase_angles=ref_times,evaluations=info,
        interpretation="Each primary and the complete closed terminal use one fixed physical global surface and one fixed material map. Both independent refinements are measured at their full requested phase counts even when another representation fails. The same physical base and a fully rediscretized physical base have separate initial metrics and screened responses."))
    return final,record

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--params",required=True);ap.add_argument("--out",required=True)
    ap.add_argument("--physical-input",choices=("original-moment-domain","positive-endpoint-domain"))
    ar=ap.parse_args();out=Path(ar.out);out.mkdir(parents=True,exist_ok=True);prm=json.loads(Path(ar.params).read_bytes())
    if ar.physical_input is None:
        workers=[]
        for model in prm["physical_inputs"]:
            location=out if model=="positive-endpoint-domain" else out/model
            location.mkdir(parents=True,exist_ok=True)
            cmd=[sys.executable,str(Path(__file__).resolve()),"--params",ar.params,"--out",str(location),"--physical-input",model]
            workers.append((model,location,subprocess.Popen(cmd)))
        returned={}
        for model,location,proc in workers:
            code=proc.wait();p=location/"summary.json"
            returned[model]=dict(pid=proc.pid,exit_code=code,
                summary_sha256=sha(p.read_bytes()) if p.exists() else None,summary_bytes=p.stat().st_size if p.exists() else None)
        write(out/"both-physical-inputs.json",returned)
        return int(any(v["exit_code"] for v in returned.values()))
    model=ar.physical_input;os.environ["SCREENED_TORUS_PHYSICAL_INPUT"]=model
    for sp in prm["levels"]:sp["screened_physical_input"]=model
    paths=[Path(ar.params),*[HERE.parent / p for p in prm["physical_source_files"]]]
    ids={f.name:dict(bytes=f.stat().st_size,sha256=sha(f.read_bytes())) for f in paths};ss=sha(jj(ids))
    summary=dict(mechanism="Run100 screened physical Cartesian shape, unscreened harmonic-product mass, marked nonlinear registration and whole fixed-initial shell.",
                 sources=ids,source_set=ss,physical_input=model,stages=[],terminals={})
    summary["target_sha256"]=sha(jj(["Run100 two whole physical lips, both marked energy families and first screening derivative, one actual source base and one true phase-zero full metric",ss]))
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
                z[side,1,2,0,0]+=.35*sign*design["initial_shear"]
                z[side,3,3,1,0]+=.25*sign*design["initial_shear"]
                z[side,4,1,0,0]-=.16*design["initial_shear"]
                z[side,field.control.NC,2,0,0]+=sign*design["initial_shear"]
                z[side,field.control.NC+1,1,1,0]-=sign*1.2*design["initial_shear"]
                z[side,field.control.NC,3,2,0]+=.65*design["initial_shear"]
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
                 material_witness=(1.,float(world.donor.psi_at_longitude(1.98,0.))),chart_read=world.chart,
                 section_extra=np.unique(np.r_[1+field.control.extra_local(world.edge),3+field.control.extra_local(world.edge)]))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            result=dict(point_sha256=cur["point"],completed_phases=0,phase_count=len(phases),phases=[],meshes=[],
                  details=[],errors=[dict(where="complete double-lip closed body",**exception(e))],finite_extrema={})
        try:
            if world is None:raise ArithmeticError("no final represented physical surface")
            bounds=probe.certificate(world)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            bounds=dict(error=exception(e),actual_continuous_reach_verified=False)
        try:
            if world is None:raise ArithmeticError("no final represented physical surface")
            final_flow=probe.measure_flow(world,phases,cfg["fixed_radial"][-1],cfg["fixed_angles"][-1],
                                          cfg["terminal_flow_offsets"])
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            final_flow=dict(error=exception(e),requested_phases=len(phases),
                            coefficient_identity=probe.identity(cur["flow"]),continuous_whole_reach_verified=False)
        if world is not None:
            final_registration=probe.summarize(world,phases)
        else:
            final_registration=dict(error="no frozen closed field",requested_phase_count=len(phases))
        registration_file=write(dest/"harmonic-two-rim-terminal.json",final_registration)
        result["harmonic_two_rim_registration"]=registration_file
        if world is not None:
            try:final_screened=probe.summarize_screened(world,phases,cfg["fixed_radial"][-1],cfg["fixed_angles"][-1])
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                final_screened=dict(error=exception(exc),requested_phase_count=len(phases))
        else:final_screened=dict(error="physical object construction unavailable",requested_phase_count=len(phases))
        screened_file=write(dest/"screened-two-rim-terminal.json",final_screened)
        result["screened_physical_response"]=screened_file
        if world is not None and model=="positive-endpoint-domain":
            try:domain=probe.positive.endpoint_moment_domain(world.base,phases,cfg["fixed_angles"][-1])
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:domain=dict(error=exception(exc))
            result["positive_endpoint_domain"]=write(dest/"positive-endpoint-domain-terminal.json",domain)
        flow_file=write(dest/"shared-world-flow-terminal.json",final_flow)
        result["shared_world_flow"]=flow_file
        macro=write(dest/"continuous-macro-lip-bounds.json",bounds)
        result["frozen_evaluation"]=ref;result["continuous_macro_bounds"]=macro
        ix=write(dest/"closed-geometry-index.json",result)
        summary["terminals"][f]=dict(point=cur["point"],index=ix,phases=len(phases),returned=result.get("completed_phases"),
                 errors=result.get("errors"),finite_extrema=result.get("finite_extrema"),analytic_bounds=macro,shared_world_flow=flow_file,harmonic_two_rim_registration=registration_file,
                 screened_physical_response=screened_file,positive_endpoint_domain=result.get("positive_endpoint_domain"),
                 frozen_initial_metric=cur["identity"]["frozen_initial_metric"])
        write(out/"summary.json",summary)
    summary["finished"]=True;write(out/"summary.json",summary);event(dict(finished=True,stages=len(order),families=fam))


if __name__=="__main__":raise SystemExit(main())
