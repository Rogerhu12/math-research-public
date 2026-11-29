"""R844 single static transported cell, one true initial metric and the complete closed torus."""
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
import travelling_cell_unit_tangent as field
import travelling_cell_world as tw
import travelling_cell_static_system as stat
import travelling_cell_macro_certificate as cert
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


def static_check(w,nx,nq):
    x=(np.arange(nx)+.3)/nx;q=np.r_[np.linspace(w.donor.center-w.donor.half,w.donor.center+w.donor.half,nq),.009]
    xx,qq=np.meshgrid(x,q,indexing="ij");rows=[]
    for i in (1,3):
        j=w.chart(i,xx,qq,0.);u=j[:,:,1]/np.linalg.norm(j[:,:,1],axis=-1)[...,None]
        f=eq.dot(u,j[:,:,2]);g=eq.dot(j[:,:,2],j[:,:,2]);F=f[:,-1,None];G=g[:,-1,None];W=G-F*F
        a=f[:,:-1]-F;b=g[:,:-1]-G;z=(b-2*F*a)/W
        v=.5*(abs(z)+np.sqrt(z*z+4*a*a/W))
        ij=np.unravel_index(np.argmax(v),v.shape);eps=float(v[ij])
        rows.append(dict(piece=i,maximum_relative_static_operator=eps,
             maximum_mixed_difference=float(np.max(abs(a))),maximum_angular_difference=float(np.max(abs(b))),
             maximum_hard_transverse_difference=float(np.max(abs(eq.dot(j[:,:,1],j[:,:,1])-eq.dot(j[:,-1:,1],j[:,-1:,1])))),
             material_x=float(i+x[ij[0]]),material_psi=float(q[ij[1]]),
             sufficient_true_phase_bound_if_uniform=2*eps/(1-eps) if eps<1 else None))
    return rows


def transport(w):
    d=w.donor;xi=d.half*np.array([-.85,-.25,0.,.41,.88]);x,q=np.meshgrid(
         np.array([.01,.26,.5,.79,.99]),d.center+xi,indexing="ij")
    out=[]
    for piece in (1,3):
        j=w.chart(piece,x,q,0.);P=d.values(q,0.)[6]
        for t in (.37,1.):
            moved=q+d.shift*t;new=w.chart(piece,x,moved,t)
            b=d.values(moved,t)[6]-field.rotation(P,1.20*t)
            delta=new-field.rotation(j,1.20*t);delta[:,:,0]-=b
            out.append(dict(piece=piece,alpha=t,maximum_position_rigid_transfer_error=float(np.max(np.linalg.norm(delta[:,:,0],axis=-1))),
                     maximum_sixjet_rigid_transfer_error=float(np.max(np.linalg.norm(delta,axis=-1)))))
    return out


def measure(w,ts,nx,nq):
    x=(np.arange(nx)+.31)/nx;q=2*np.pi*(np.arange(nq)+.17)/nq
    xx,qq=np.meshgrid(x,q,indexing="ij")
    base=[w.chart(i,xx,qq,0.) for i in range(4)]
    ini=[eq.quantities(j) for j in base]
    rows=[];by=[];active=[];xx_error=0.
    for t in ts:
        js=[w.chart(i,xx,qq,t) for i in range(4)] if t else base
        loc=[]
        for i,j in enumerate(js):
            g,area,n,k,_,_=eq.quantities(j)
            xx_error=max(xx_error,float(np.max(abs(g[:,:,0]/ini[i][0][:,:,0]-1))))
            loc.append([float(np.max(eq.rel(g,ini[i][0]))),float(np.max(abs(k))),float(np.min(area/ini[i][1]))])
        cs=eq.Chords(js,7.3,1.);p=np.asarray(loc)
        rows.append([float(t),float(p[:,0].max()),float(p[:,1].max()),float(p[:,2].min()),cs.maximum])
        by.append(loc)
    a=np.array(rows);z=np.array(by)
    return dict(rows=rows,columns=["alpha","actual_initial_gram","curvature","minimum_relative_area","real_inverse_normal_chord"],
           maximum_gram=float(a[:,1].max()),maximum_curvature=float(a[:,2].max()),minimum_area=float(a[:,3].min()),
           maximum_normal_chord=float(a[:,4].max()),
           independently_evaluated_static_lips=static_check(w,nx,nq),whole_static_cell_rigid_transfer=transport(w),
           hard_transverse_metric_relative=xx_error,maximum_endpoint_quadrature_residual=w.max_root,
           minimum_observed_endpoint_matrix_singular=w.min_root_singular,pieces={name:dict(maximum_gram=float(z[:,i,0].max()),
             maximum_curvature=float(z[:,i,1].max()),minimum_relative_area=float(z[:,i,2].min()))
             for i,name in enumerate(("exact_upper","outer_lip","exact_lower","inner_lip"))})


def point(job,family,sp,design,z):
    static=sha(raw(z))
    material=sha(jj(dict(static_words=static,geometry=design,basis=sp,family=family,
              source_set=job["source_set"],evaluator="one static physical tangent/exit cell and its rigid transports, true closed Cartesian alpha=0")))
    identity=dict(source_set=job["source_set"],family=family,level=sp["level"],spec=sp,design=design,
              frozen_initial_metric=material,frozen_words=sha(raw(z)),continuous_time="exact rigid transfer of the same cell by A alpha at all times")
    return sha(jj(identity)),identity


def stage(job,family,prm,sp,design,z,parent,num):
    start=time.monotonic();out=job["out"];errors=[];fit=None;actual=None;macro=None
    w=tw.World(sp,family,design,z)
    phases=np.linspace(0.,1.,sp["intervals"]+1)
    try:
        opt=stat.Problem(w,sp)
        z,fit=opt.optimize(z);w.z=z
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="one fixed static two-row cell and its implicit world exit",**exception(e)))
    try:
        actual=measure(w,np.unique(np.r_[np.linspace(0,1,sp["probe_phases"]),phases]),sp["probe_radial"],sp["probe_angles"])
        macro=cert.certificate(w)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="complete whole-world angular and temporal probe",**exception(e)))
    pk,idx=point(job,family,sp,design,z)
    fn=out/("stage-%02d-field.npz"%num);np.savez(fn,static_and_temporal_words=z,rigid_transport_knots=phases)
    ex={}
    if actual is not None:
        ar=np.array(actual["rows"])
        for key,j,fnc in (("gram",1,np.argmax),("curvature",2,np.argmax),("area",3,np.argmin),("normal_ball",4,np.argmax)):
            i=int(fnc(ar[:,j]));ex[key]=[float(ar[i,j]),float(ar[i,0])]
    score=1e8 if actual is None else (3*actual["maximum_gram"]+max(0.,actual["maximum_curvature"]/7.30-1)+
                  .45*max(0.,actual["maximum_normal_chord"]/7.30-1)+4*max(0.,.60-actual["minimum_area"]))
    if macro is not None and macro["held_ratio_lower"] is not None:score+=max(0.,.2-macro["held_ratio_lower"]["value"])
    if actual is not None:score+=max(v["maximum_relative_static_operator"] for v in actual["independently_evaluated_static_lips"])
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
            w=tw.World(sp,family,cur["design"],words,level=mult)
            a=np.stack([w.read(x,q,t) for t in ref_times]);data.append(a)
            actual=measure(w,np.linspace(0.,1.,phase_n),cfg["fixed_radial"][n],cfg["fixed_angles"][n])
            info.append(dict(level=n,success=True,director=w.donor.material,phase_count=phase_n,
                    maximum_gram=actual["maximum_gram"],actual_pieces=actual["pieces"],
                    independently_evaluated_static_lips=actual["independently_evaluated_static_lips"],
                    whole_static_cell_rigid_transfer=actual["whole_static_cell_rigid_transfer"],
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
        interpretation="One finite static tangent word and its prescribed angular transport, continuous vector endpoint root and the same frozen Cartesian initial metric. Only the angular differentiation, endpoint/spatial integration accuracy and physical phase sampling change.",
        phase_angles=ref_times,evaluations=info))
    return final,record


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--params",required=True);ap.add_argument("--out",required=True)
    ar=ap.parse_args();out=Path(ar.out);out.mkdir(parents=True,exist_ok=True);prm=json.loads(Path(ar.params).read_bytes())
    paths=[Path(__file__),Path(ar.params),*[Path(x.__file__) for x in (rc,gg,oldfield,eq,field,tw,stat,cert,terminal,torus,body,geom)]]
    ids={f.name:dict(bytes=f.stat().st_size,sha256=sha(f.read_bytes())) for f in paths};ss=sha(jj(ids))
    summary=dict(mechanism="one static moving cell with exact unit material velocity and three-component real rim exit",
                 sources=ids,source_set=ss,stages=[],terminals={})
    summary["target_sha256"]=sha(jj(["R844 static exact cell transport and actual per-final Cartesian F0",ss]))
    job=dict(out=out,source_set=ss);write(out/"summary.json",summary)
    fam=prm["families"];order=[(f,d,0) for f in fam for d in range(len(prm["starts"]))]
    order.extend((f,None,l) for l in (1,2,3) for f in fam)
    best={};last={}
    for num,(f,d,lv) in enumerate(order):
        sp=prm["levels"][lv]
        if lv==0:
            design=prm["starts"][d];par=None
            rng=np.random.default_rng(design["seed"]);z=rng.normal(size=field.size(sp))*design["noise"]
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
                 material_witness=(1.,float(world.donor.psi_at_longitude(1.10,0.))),chart_read=world.chart)
            bounds=cert.certificate(world)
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
