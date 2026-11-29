"""Complete R873 positive packet, real periodic Cauchy collars and both whole spatial lips."""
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
import strong_end_affine_shoulder_torus as field
import strong_end_two_lip_inverse as stat
import strong_end_complete_annulus_facts as probe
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


def event(v):
    clean,bad=finite_record(v)
    if bad:clean["nonfinite_event_fields"]=bad
    print(jj(clean).decode().strip(),flush=True)
def exception(e):return dict(type=type(e).__name__,message=str(e))


def point(job,family,sp,design,z,coeff):
    static=sha(raw(z))
    material=sha(jj(dict(periodic_temporal_words=static,geometry=design,basis=sp,family=family,
              source_set=job["source_set"],evaluator="Run123 R991 full fixed affine annuli and two strongly folded orthogonal end intervals on R974 physical triples and material slopes with R971 complete central rotation with four compensated anchors, two independent R950 straight-interval endpoint moments, original R942 turn modes and full validation-phase extreme metric response and R991 entire affine-shoulder positions and R922 positive half-surplus continuation and fixed R910 physical interfaces and same-field affine extensions with the R910 radial clock, global central endpoint moments; safe five-arc endpoint density on a differentiated C2 Cartesian torus and its own initial metric")))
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
        opt=stat.Problem(w,sp)
        z,coeff,fit=opt.optimize(z,coeff);w.z=z;w.flow_coeff=coeff
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="own initial metric and two true physical arclength slopes on all selected triples and validation phases",**exception(e)))
    full_phases=np.unique(np.r_[np.linspace(0,1,sp["probe_phases"]),phases])
    def independently(where,fn):
        try:return fn()
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            errors.append(dict(where=where,**exception(e)))
            return None
    w.stored_prefix=independently("independent finite donor and sleeves",lambda:probe.independent_prefix_and_collars(w,full_phases,sp["probe_angles"]))
    w.stored_endpoint_domain=independently("whole-material affine-shoulder endpoint bound, continuous arclength moments, independent covariance and JVP checks",lambda:probe.endpoint_moment_domain(w,full_phases,sp["probe_angles"]))
    w.stored_width=independently("actual entire transverse matching width against own finite F0",lambda:probe.whole_shoulder_domain(w,full_phases,sp["probe_angles"]))
    actual=independently("complete whole-world angular and temporal probe",lambda:probe.measure(w,full_phases,sp["probe_radial"],sp["probe_angles"]))
    macro=independently("separate analytic model scope",lambda:probe.certificate(w))
    pk,idx=point(job,family,sp,design,z,coeff)
    fn=out/("stage-%02d-field.npz"%num);np.savez(fn,static_and_temporal_words=z,physical_phase_knots=phases,shared_world_rotating_coefficients=coeff)
    ex={}
    if actual is not None:
        ar=np.array(actual["rows"])
        for key,j,fnc in (("gram",1,np.argmax),("curvature",2,np.argmax),("area",3,np.argmin),("normal_ball",4,np.argmax)):
            i=int(fnc(ar[:,j]));ex[key]=[float(ar[i,j]),float(ar[i,0])]
    score=1e8 if actual is None else (3*actual["maximum_gram"]+max(0.,actual["maximum_curvature"]/sp["inverse_radius"]-1)+
                  .45*max(0.,actual["maximum_normal_chord"]/sp["inverse_radius"]-1)+4*max(0.,.60-actual["minimum_area"]))
    if macro is not None and macro["held_ratio_lower"] is not None:score+=max(0.,.2-macro["held_ratio_lower"]["value"])
    if actual is not None and isinstance(actual.get("shared_world_rotating_flow"),dict) and all(str(i) in actual["shared_world_rotating_flow"] for i in range(4)):
        rotation=actual["shared_world_rotating_flow"]
        least=min(rotation[str(i)]["whole_piece"]["minimum_normalized"]["value"] for i in range(4))
        score+=sp["flow_rank_weight"]*max(0.,sp["flow_training_margin"]-least)
    rec=dict(stage=num,family=family,level=sp["level"],design="seed-%s"%design["seed"],
          status="numerical_failure" if errors else "complete",error=errors or None,
          score=score,history=fit,actual=actual,analytic_bounds=macro,extrema=ex,
          independent_complete_matching_width=w.stored_width,
          separate_actual_prefix_and_collars=getattr(w,"stored_prefix",None),independent_endpoint_domain=getattr(w,"stored_endpoint_domain",None),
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


def evaluate_frozen(world,times,nx,nq,x,q,ref_times):
    failures=[]
    def measured(label,call):
        try:return call()
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            failures.append(dict(where=label,**exception(e)))
            return None
    world.stored_prefix=measured("independent actual prefix and collars",
        lambda:probe.independent_prefix_and_collars(world,times,nq))
    world.stored_endpoint_domain=measured("whole-angular physical endpoint moment domain",
        lambda:probe.endpoint_moment_domain(world,times,nq))
    world.stored_width=measured("actual complete matching width on this particular initial field",lambda:probe.whole_shoulder_domain(world,times,nq))
    data=measured("independent fixed-field Cartesian six-jets",
        lambda:np.stack([world.read(x,q,t) for t in ref_times]))
    actual=measured("full measured frozen field on the requested physical phase grid",
        lambda:probe.measure(world,times,nx,nq))
    row=dict(success=data is not None and actual is not None,phase_count=len(times),errors=failures,
             director=world.donor.material,actual_stencil_step=world.step,
             consistent_prefix_and_stencil=world.stored_prefix,positive_endpoint_domain=world.stored_endpoint_domain,
             independent_complete_matching_width=world.stored_width)
    if data is not None:row["sampled_sixjet_sha256"]=sha(raw(data))
    if actual is not None:
        keep=("maximum_gram","independent_closed_lip_rows","density_moments","full_second_form",
              "unpaid_normal_pairs","signed_normal_flow","physical_sections","central_height_transport",
              "full_width_curvature_transport","central_nonplanar_gram_addresses","curved_interval_three_material_labels","shared_world_rotating_flow","positive_packet_period",
              "true_cauchy_collars","cartesian_collar_against_prescribed_metric","initial_angular_dependence_and_K",
              "maximum_endpoint_quadrature_residual","minimum_observed_endpoint_matrix_singular",
              "hard_transverse_metric_relative","maximum_curvature","maximum_normal_chord","minimum_area")
        row.update({key:actual[key] for key in keep if key in actual})
        row["actual_pieces"]=actual["pieces"]
    clean,invalid=finite_record(row)
    if invalid:
        clean.update(success=False,nonfinite_numerical_fields=invalid)
    return clean,data

def refine(cur,family,dest,cfg):
    sp=cur["spec"];words=cur["z"];rows=[];sampled=[];final=None
    x,q=np.meshgrid((np.arange(41)+.27)*4/41,2*np.pi*(np.arange(53)+.18)/53,indexing="ij")
    ref_times=(0.,.271,.5,.763,1.)
    for n,(mult,count) in enumerate(zip(cfg["director_multipliers"],cfg["fixed_phase_counts"])):
        times=np.linspace(0.,1.,count)
        def evaluate(resolution,stencil_scale):
            try:
                world=field.World(sp,family,cur["design"],words,level=resolution)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                return dict(success=False,phase_count=count,errors=[dict(where="construct physical field",**exception(e))]),None,None
            world.step/=stencil_scale;world.flow_coeff=cur["flow"];world.flow_offsets=cfg["frozen_flow_offset_counts"][n]
            row,data=evaluate_frozen(world,times,cfg["fixed_radial"][n],cfg["fixed_angles"][n],x,q,ref_times)
            return row,data,world
        entry,a,world=evaluate(1.,mult)
        # The terminal receives this real fixed word and standard physical
        # representation, independently of every optional quadrature/probe result.
        if n==len(cfg["fixed_phase_counts"])-1:final=world
        sampled.append(a)
        if mult==1:
            alternate=dict(entry);b=a
        else:
            alternate,b,_=evaluate(mult,1.)
        compared=dict(director_multiplier=mult,complete_phases=count,success=alternate["success"],
                errors=alternate.get("errors"),independent_complete_matching_width=alternate.get("independent_complete_matching_width"),positive_endpoint_domain=alternate.get("positive_endpoint_domain"),
                consistent_prefix_and_stencil=alternate.get("consistent_prefix_and_stencil"))
        for new,old in (("maximum_own_initial_metric","maximum_gram"),("actual_five_sections","physical_sections"),
                        ("central_nonplanar_gram_addresses","central_nonplanar_gram_addresses"),
                        ("curved_interval_three_material_labels","curved_interval_three_material_labels"),
                        ("complete_sixjet_sha256","sampled_sixjet_sha256"),("maximum_curvature","maximum_curvature"),
                        ("maximum_normal_chord","maximum_normal_chord"),("minimum_area","minimum_area"),
                        ("nonfinite_numerical_fields","nonfinite_numerical_fields")):
            if old in alternate:compared[new]=alternate[old]
        if b is not None and a is not None:
            try:
                diff=b-a
                compared.update(position_difference_to_frozen=float(np.max(np.linalg.norm(diff[...,0,:],axis=-1))),
                                sixjet_difference_to_frozen=float(np.max(np.linalg.norm(diff,axis=-1))),
                                maximum_initial_Gram_difference=float(np.max(eq.rel(eq.quantities(b[0])[0],eq.quantities(a[0])[0]))))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                compared["comparison_error"]=exception(e)
        entry["level"]=n;entry["original_complete_rediscretization"]=compared;rows.append(entry)
    if sampled[-1] is not None:
        for a,row in zip(sampled,rows):
            if a is None:continue
            try:
                g0=eq.quantities(sampled[-1][0])[0];offset=a-sampled[-1]
                row.update(maximum_position_difference=float(np.max(np.linalg.norm(offset[...,0,:],axis=-1))),
                     maximum_sixjet_difference=float(np.max(np.linalg.norm(offset,axis=-1))),
                     maximum_gram_vs_finest_real_F0=max(float(np.max(eq.rel(eq.quantities(j)[0],g0))) for j in a))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                row["cross_refinement_error"]=exception(e)
    if final is None:
        # A fresh original-resolution construction is the only available
        # terminal input if even the last primary evaluator failed to construct.
        try:
            final=field.World(sp,family,cur["design"],words,level=1.)
            final.flow_coeff=cur["flow"];final.flow_offsets=cfg["frozen_flow_offset_counts"][-1]
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
            rows[-1]["terminal_construction_error"]=exception(e)
    record=write(dest/"fixed-field-refinement.json",dict(family=family,point=cur["point"],
           shared_ambient_rotation=probe.identity(cur["flow"]),fixed_inverse_metric=cur["identity"]["frozen_initial_metric"],
           frozen_words=cur["identity"]["frozen_words"],phase_angles=ref_times,evaluations=rows,
           interpretation="All evaluations use the same fixed polynomial core, end basis, angular word and phase-zero geometry; independent quadratures and stencils are refined. The complete 69-phase physical terminal always attempts the actual frozen level-one field from its word."))
    return final,record

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--params",required=True);ap.add_argument("--out",required=True)
    ar=ap.parse_args();out=Path(ar.out);out.mkdir(parents=True,exist_ok=True);prm=json.loads(Path(ar.params).read_bytes())
    paths=[Path(ar.params),*[HERE.parent / p for p in prm["physical_source_files"]]]
    ids={f.name:dict(bytes=f.stat().st_size,sha256=sha(f.read_bytes())) for f in paths};ss=sha(jj(ids))
    summary=dict(mechanism="Two strong orthogonal end profiles with exact compensation, four widened affine shoulders, six curved intervals with their physical arclength, four solved anchors, three Gram coefficients and two slopes on material triples. One finite axial rotation of every true curve interval paid by four positive anchors, and two independent straight-interval changes preserving net length and spatial displacement, every original R942 physical turn and validation metric response, true six-jets on the current material interval, the actual own phase-zero metric, and complete signed-flow and full-width transport.",
                 sources=ids,source_set=ss,stages=[],terminals={})
    summary["target_sha256"]=sha(jj(["Run123 R991 full fixed affine annuli and two strongly folded orthogonal end intervals on R974 physical triples and material slopes with R971 complete central rotation with four compensated anchors, two independent R950 straight-interval endpoint moments, original R942 turn modes and full validation-phase extreme metric response and two translated affine annuli on the same finite director, R922 half-surplus continuation and fixed R910 physical interfaces and same-field affine extensions with the R910 radial clock, global central endpoint moments; physical five-arc positive moment continuation, original six-waypoint alternative, actual C2 torus/true initial G0, R881/R876/R872 complete tests",ss]))
    job=dict(out=out,source_set=ss);write(out/"summary.json",summary)
    fam=prm["families"];order=[(f,d,0) for f in fam for d in range(len(prm["starts"]))]
    order.extend((f,None,l) for l in (1,2,3) for f in fam)
    best={};last={}
    for num,(f,d,lv) in enumerate(order):
        sp=prm["levels"][lv]
        if lv==0:
            design=prm["starts"][d];par=None
            rng=np.random.default_rng(design["seed"]);shape=field.previous.size(sp)
            z=np.zeros(field.size(sp))
            z[:,:-field.extra(sp)]=rng.normal(size=shape)*design["noise"]/np.sqrt(np.prod(shape[1:4]))
            for side in range(2):
                z[side,-field.EXTRA-field.CURVE_WORDS-3:-field.EXTRA-field.CURVE_WORDS-1,0,0,0]=design["initial_optional_words_by_lip"][side]
                z[side,-field.EXTRA-field.CURVE_WORDS-1,0,0,0]=design["initial_roll_by_lip"][side]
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
                  details=[],complete_requested_meshes=False,all_phase_measurements_returned=False,errors=[dict(where="complete double-lip closed body",**exception(e))],finite_extrema={})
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
        try:
            if world is None:raise ArithmeticError("no final represented physical surface")
            final_moment=probe.endpoint_moment_domain(world,phases,cfg["fixed_angles"][-1])
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            final_moment=dict(error=exception(e),requested_phases=len(phases))
        try:
            if world is None:raise ArithmeticError("no physical terminal field")
            widths=probe.whole_shoulder_domain(world,phases,cfg["fixed_angles"][-1])
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            widths=dict(error=exception(e),requested_phases=len(phases))
        try:
            if world is None:raise ArithmeticError("no final physical surface for the interval comparison")
            three=probe.three_sites(world,phases,cfg["fixed_angles"][-1])
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
            three=dict(error=exception(err),requested_phases=len(phases))
        result["curved_interval_three_material_labels"]=write(dest/"curved-interval-three-label-terminal.json",three)
        result["whole_matching_width"]=write(dest/"prescribed-exit-shoulders-terminal.json",widths)
        moment_file=write(dest/"positive-endpoint-terminal.json",final_moment)
        result["positive_endpoint_domain"]=moment_file
        try:
            if world is None:raise ArithmeticError("the physical terminal world was not constructed")
            core=dict(probe.material.core_enclosure(world.donor.divisions),expanded_annuli=probe.certify(world.donor.divisions))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            core=dict(error=exception(e),core_reach_lower=None,full_shell_reach=None)
        result["corrected_finite_core"]=write(dest/"corrected-finite-core-terminal.json",core)
        flow_file=write(dest/"shared-world-flow-terminal.json",final_flow)
        result["shared_world_flow"]=flow_file
        macro=write(dest/"continuous-macro-lip-bounds.json",bounds)
        result["frozen_evaluation"]=ref;result["continuous_macro_bounds"]=macro
        ix=write(dest/"closed-geometry-index.json",result)
        summary["terminals"][f]=dict(point=cur["point"],index=ix,phases=len(phases),returned=result.get("completed_phases"),
                 curved_interval_three_material_labels=result["curved_interval_three_material_labels"],
                 whole_matching_width=result["whole_matching_width"],corrected_finite_core=result["corrected_finite_core"],errors=result.get("errors"),finite_extrema=result.get("finite_extrema"),analytic_bounds=macro,shared_world_flow=flow_file,positive_endpoint_domain=moment_file,
                 frozen_initial_metric=cur["identity"]["frozen_initial_metric"])
        write(out/"summary.json",summary)
    summary["finished"]=True;write(out/"summary.json",summary);event(dict(finished=True,stages=len(order),families=fam))


if __name__=="__main__":main()
