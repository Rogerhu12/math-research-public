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
import compensated_common_roll_torus as field
import common_roll_interval_inverse as stat
import common_roll_interval_facts as probe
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
              source_set=job["source_set"],evaluator="Run121 R971 complete central rotation with four compensated anchors, two independent R950 straight-interval endpoint moments, original R942 turn modes and full validation-phase extreme metric response and R924 tensor-Hermite Cauchy position and R922 positive half-surplus continuation and fixed R910 physical interfaces and same-field quintic collars, global central endpoint moments; safe five-arc endpoint density on a differentiated C2 Cartesian torus and its own initial metric")))
    identity=dict(source_set=job["source_set"],family=family,level=sp["level"],spec=sp,design=design,
              frozen_initial_metric=material,frozen_words=sha(raw(z)),shared_ambient_rotation_sha256=sha(raw(coeff)),continuous_time="all five geometric parameters and all density coefficients are one frozen angular/temporal word across the physical material, coupled to the actual F0")
    return sha(jj(identity)),identity


def stage(job,family,prm,sp,design,z,parent,num):
    return terminal.solve_dwell_stage(exception, field, finite_record, point, probe, sha, stat, time, write, job, family, prm, sp, design, z, parent, num)


def evaluate_frozen(world,times,nx,nq,x,q,ref_times):
    return terminal.measure_fixed_three_sites(exception, finite_record, probe, raw, sha, world, times, nx, nq, x, q, ref_times)

def refine(cur,family,dest,cfg):
    return terminal.refine_three_site_shell(eq, evaluate_frozen, exception, field, probe, write, cur, family, dest, cfg)

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--params",required=True);ap.add_argument("--out",required=True)
    ar=ap.parse_args();out=Path(ar.out);out.mkdir(parents=True,exist_ok=True);prm=json.loads(Path(ar.params).read_bytes())
    paths=[Path(ar.params),*[HERE.parent / p for p in prm["physical_source_files"]]]
    ids={f.name:dict(bytes=f.stat().st_size,sha256=sha(f.read_bytes())) for f in paths};ss=sha(jj(ids))
    summary=dict(mechanism="One finite axial rotation of every true curve interval paid by four positive anchors, and two independent straight-interval changes preserving net length and spatial displacement, every original R942 physical turn and validation metric response, true six-jets on the current material interval, the actual own phase-zero metric, and complete signed-flow and full-width transport.",
                 sources=ids,source_set=ss,stages=[],terminals={})
    summary["target_sha256"]=sha(jj(["Run121 R971 complete central rotation with four compensated anchors, two independent R950 straight-interval endpoint moments, original R942 turn modes and full validation-phase extreme metric response and R924 true shared Cauchy nodes, R922 half-surplus continuation and fixed R910 physical interfaces and same-field quintic collars, global central endpoint moments; physical five-arc positive moment continuation, original six-waypoint alternative, actual C2 torus/true initial G0, R881/R876/R872 complete tests",ss]))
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
                z[side,-3:-1,0,0,0]=design["initial_optional_words_by_lip"][side]
                z[side,-1,0,0,0]=design["initial_roll_by_lip"][side]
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
        result["straight_interval_three_site_bounds"]=write(dest/"straight-interval-three-label-terminal.json",three)
        result["whole_matching_width"]=write(dest/"prescribed-exit-shoulders-terminal.json",widths)
        moment_file=write(dest/"positive-endpoint-terminal.json",final_moment)
        result["positive_endpoint_domain"]=moment_file
        try:
            if world is None:raise ArithmeticError("the physical terminal world was not constructed")
            core=probe.material.core_enclosure(world.donor.divisions)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            core=dict(error=exception(e),core_reach_lower=None,full_shell_reach=None)
        result["corrected_finite_core"]=write(dest/"corrected-finite-core-terminal.json",core)
        flow_file=write(dest/"shared-world-flow-terminal.json",final_flow)
        result["shared_world_flow"]=flow_file
        macro=write(dest/"continuous-macro-lip-bounds.json",bounds)
        result["frozen_evaluation"]=ref;result["continuous_macro_bounds"]=macro
        ix=write(dest/"closed-geometry-index.json",result)
        summary["terminals"][f]=dict(point=cur["point"],index=ix,phases=len(phases),returned=result.get("completed_phases"),
                 straight_interval_three_site_bounds=result["straight_interval_three_site_bounds"],
                 whole_matching_width=result["whole_matching_width"],corrected_finite_core=result["corrected_finite_core"],errors=result.get("errors"),finite_extrema=result.get("finite_extrema"),analytic_bounds=macro,shared_world_flow=flow_file,positive_endpoint_domain=moment_file,
                 frozen_initial_metric=cur["identity"]["frozen_initial_metric"])
        write(out/"summary.json",summary)
    summary["finished"]=True;write(out/"summary.json",summary);event(dict(finished=True,stages=len(order),families=fam))


if __name__=="__main__":main()
