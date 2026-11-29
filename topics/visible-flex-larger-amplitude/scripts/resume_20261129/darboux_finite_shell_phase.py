"""One finite inverse-designed metric, 18 nonlinear stages, three frozen capped-shell families."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import time
import numpy as np

BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parent/"resume_20261128"))
import darboux_two_valley_material as m
import darboux_height_development as h
import darboux_residual_system as eq
import darboux_closed_sphere_terminal as shell
import darboux_rigid_grip_and_eccentric_cap as caps
import closed_body_mesh_terminal as mesh
import closed_body_mesh_geometry as geometry


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def words(a):
    return np.ascontiguousarray(a,dtype="<f8").tobytes()


def json_bytes(q):
    return (json.dumps(q,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()


def write(path,q):
    raw=json_bytes(q);tmp=path.with_suffix(".pending");tmp.write_bytes(raw);os.replace(tmp,path)
    return dict(path=path.name,bytes=len(raw),sha256=digest(raw))


def note(q):
    print(json_bytes(q).decode().strip(),flush=True)


def flag(e):
    return {"type":type(e).__name__,"message":str(e)}


def phase_interpolate(t,x,u):
    j=min(len(t)-2,max(0,np.searchsorted(t,u,side="right")-1))
    f=(u-t[j])/(t[j+1]-t[j])
    return (1-f)*x[j]+f*x[j+1]


def comparison(a,b):
    diff=np.asarray(a)-np.asarray(b)
    return float(np.max(np.linalg.norm(diff,axis=-1)))


def fixed_refinement(mat,cur,spec,family,theta,prm,out):
    # Freeze the height coefficients, E and source IVP. Only quadrature
    # resolution varies. The finest material Gram is the same reference for
    # all three evaluated worlds below; each direct comparison is also recorded.
    data=[];scales=prm["terminal"]["fixed_field_evaluation_scales"]
    u=cur["z"][-1].copy()
    rr=np.unique(np.r_[np.linspace(m.A,m.B,46),mat.patch.grain()])
    p=np.arange(50)*2*np.pi/50
    r,v=np.meshgrid(rr,p,indexing="ij");r=r.ravel();v=v.ravel()
    rows=[];refdg=None
    for f in scales:
        sp=dict(spec)
        for key in ("physical_radial","physical_angles"):sp[key]=max(16,round(f*spec[key]))
        he=h.Height(mat,u,sp,family,theta);dev=h.Development(he,True)
        row=np.stack([dev.read(r,v-t) for t in (0.,np.pi/3,np.pi/2,np.pi)])
        data.append(row);rows.append(dict(scale=f,radial=len(dev.r),angles=len(dev.k),
                minimum_cosine_squared=dev.min_chart,max_D=dev.max_D))
        refdg=dev
    g0=eq.gram(data[-1][0])
    for i,entry in enumerate(rows):
        J=data[i]
        entry["max_cartesian_position_vs_finest"]=comparison(J[:,:,0],data[-1][:,:,0])
        entry["max_cartesian_sixjet_vs_finest"]=comparison(J,data[-1])
        entry["maximum_gram_vs_finest_fixed_F0"]=max(float(np.max(eq.relative(eq.gram(j),g0))) for j in J)
        entry["maximum_gram_vs_own_F0"]=max(float(np.max(eq.relative(eq.gram(j),eq.gram(J[0])))) for j in J)
    report=write(out/"fixed-field-refinement.json",dict(family=family,base_point=cur["point"],
        fixed_height_words_sha256=digest(words(u)),fixed_radial_E_sha256=mat.frozen["frozen_sha256"],
        physical_phase_angles=[0.,np.pi/3,np.pi/2,np.pi],evaluations=rows))
    return refdg,report


def stage_run(prm,mat,family,design,spec,times,z,parent,out,stage,source_set):
    tic=time.monotonic();level=spec["level"];opt=eq.Trial(mat,spec,family)
    hist=[];errors=[];probe=None
    # These continuation knots solve a succession of static design problems.
    # The actual time orbit below always uses one final height at full tilt.
    for k,t in enumerate(times):
        theta=float(np.arcsin(prm["sin_tilt"]*t))
        if k and parent is None:z[k]=.65*z[k-1]+.35*z[k]
        elif k:z[k]=.80*z[k]+.20*z[k-1]
        try:
            z[k],ret=opt.optimize(z[k],theta)
            hist.append(dict(index=k,lambda_value=float(t),sin_tilt=float(np.sin(theta)),**ret))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            errors.append(dict(where="nonlinear finite Darboux solve",knot=k,**flag(exc)))
        note(dict(stage=stage,family=family,knot=k,requested_knots=len(times),
                last_D=hist[-1]["D_peak"] if hist else None,errors=len(errors)))
    try:
        dev=h.Development(h.Height(mat,z[-1],spec,family,float(np.arcsin(prm["sin_tilt"]))),True)
        probe=eq.actual_probe(dev,spec)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
        errors.append(dict(where="whole-angle actual Cartesian field",**flag(exc)))
    loss=hist[-1]["D_peak"] if hist else 1e6
    if probe is None:score=1e5+min(1e4,loss)
    else:
        score=(probe["maximum_gram"]+.15*max(0.,.03*probe["maximum_curvature"]-1)+
            .12*max(0.,.03*probe["maximum_nearby_normal_chord"]-1)+.5*loss)
    status="numerical_failure" if errors else "complete"
    ident=dict(source_set=source_set,family=family,design=design,spec=spec,
        fixed_E=mat.frozen["frozen_sha256"],continuation=digest(words(times)),
        field=digest(words(z)),actual_frozen_height=digest(words(z[-1])),sin_tilt=prm["sin_tilt"])
    point=digest(json_bytes(ident));pth=out/("stage-%02d-field.npz"%stage)
    np.savez(pth,continuation=times,height_coefficients=z)
    raw=pth.read_bytes()
    ex={} if probe is None else {k:[probe[a],None] for k,a in
          (("gram","maximum_gram"),("design_gram","maximum_design_gram"),("curvature","maximum_curvature"),
           ("area","minimum_area"),("normal_ball","maximum_nearby_normal_chord"),("D","max_D"),
           ("cosine_squared","min_chart"))}
    record=dict(stage=stage,level=level,family=family,design="seed-%d"%design["seed"],status=status,
        error=errors or None,score=score,extrema=ex,history=hist,actual=probe,identity=ident,
        phase_columns=[] if probe is None else probe["columns"],phase_rows=[] if probe is None else probe["phase_rows"],
        phase_knots=times.tolist(),continuation_interpretation="intermediate static design knots; each recorded material rotation uses the one full-tilt end field",
        point_sha256=ident["field"],closed_point_sha256=point,point_shape=list(z.shape),
        parent=None if parent is None else parent["point"],field_npz_bytes=len(raw),
        field_npz_sha256=digest(raw),elapsed_seconds=time.monotonic()-tic)
    meta=write(out/("stage-%02d-return.json"%stage),record)
    short={k:record[k] for k in ("stage","level","family","design","status","error","score","extrema",
                                 "point_shape","closed_point_sha256","point_sha256","parent")}
    short["report"]=meta
    return short,dict(z=z,times=times,design=design,spec=spec,point=point,score=score)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--params",required=True);parser.add_argument("--out",required=True)
    ar=parser.parse_args();out=Path(ar.out);out.mkdir(parents=True,exist_ok=True)
    prm=json.loads(Path(ar.params).read_text())
    mods=(m,h,eq,shell,caps,mesh,geometry)
    paths=[Path(__file__),Path(ar.params),*[Path(q.__file__) for q in mods]]
    ids={p.name:{"sha256":digest(p.read_bytes()),"bytes":p.stat().st_size} for p in paths}
    source_set=digest(json_bytes(ids))
    summary=dict(mechanism="one finite height and radial inverse-designed metric, rigid grip and eccentric shell",
            sources=ids,source_set=source_set,donor=prm["donor"],stages=[],terminals={})
    write(out/"summary.json",summary)
    prior,rays=m.donor();note(dict(original_paid_cap_source=m.ARCHIVE_SHA,parsing_complete=True))
    mat=m.build_seed(m.pick_material(prm["material"],prior,rays))
    mat.frozen=h.design_metric(mat,prm);summary["material"]=mat.record;summary["radial_design"]=mat.frozen
    target_path=out/"frozen-radial-design.npz"
    np.savez(target_path,valleys=mat.valleys,patch=np.array([mat.patch.x0,mat.patch.width,mat.patch.amplitude]),
             log_slope_delta_knots=mat.delta.x,log_slope_delta_coefficients=mat.delta.c)
    summary["frozen_radial_file"]=dict(bytes=target_path.stat().st_size,sha256=digest(target_path.read_bytes()))
    summary["target_sha256"]=mat.frozen["frozen_sha256"]
    write(out/"summary.json",summary);note(dict(common_metric=mat.frozen,original_double_shoot=mat.record))
    fam=prm["families"];best={};last={}
    order=[(f,d,0) for f in fam for d in range(len(prm["starts"]))]
    order.extend((f,None,level) for level in (1,2,3) for f in fam)
    for idx,(f,d,level) in enumerate(order):
        sp=prm["levels"][level];ts=np.linspace(0,1,sp["intervals"]+1)
        if level==0:
            parent=None;des=prm["starts"][d]
            zz=np.stack([h.initial(sp,des,np.arcsin(prm["sin_tilt"]*t),f)*np.sqrt(t) for t in ts])
        else:
            parent=best[f] if level==1 else last[f];des=parent["design"]
            lifted=np.stack([h.prolong(x,parent["spec"],sp,f) for x in parent["z"]])
            zz=np.stack([phase_interpolate(parent["times"],lifted,t) for t in ts])
        short,cur=stage_run(prm,mat,f,des,sp,ts,zz,parent,out,idx,source_set)
        summary["stages"].append(short);write(out/"summary.json",summary);note(short)
        if level==0 and (f not in best or cur["score"]<best[f]["score"]):best[f]=cur
        last[f]=cur
    cfg=prm["terminal"]
    mt=np.linspace(0,np.pi,cfg["mesh_intervals"]+1)
    phases=np.unique(np.r_[np.linspace(0,np.pi,cfg["phase_intervals"]+1),mt])
    extra=np.unique(np.r_[m.cell_cuts(cfg["extra_radial_dyadic_depth"]),mat.patch.grain()])
    for f in fam:
        cur=last[f];dest=out if f==fam[0] else out/f;dest.mkdir(exist_ok=True)
        theta=np.arcsin(prm["sin_tilt"])
        try:
            dev,ref=fixed_refinement(mat,cur,cur["spec"],f,theta,prm,dest)
            result=shell.export_shell(dest,cur["point"],phases,mt,dev.read,lambda r:mat.metric(r)[0],
                theta,dev.center,progress=lambda x:note({"terminal":f,"measurement":x}),radial_extra=extra)
            result["frozen_evaluation"]=ref
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            result=dict(point_sha256=cur["point"],completed_phases=0,phase_count=len(phases),meshes=[],phases=[],
                        details=[],finite_extrema={},errors=[dict(where="fixed height development or physical exporter",**flag(exc))])
        ix=write(dest/"closed-geometry-index.json",result)
        summary["terminals"][f]=dict(index=ix,point=cur["point"],phases=len(phases),
            returned=result.get("completed_phases"),errors=result.get("errors"),finite_extrema=result.get("finite_extrema"))
        write(out/"summary.json",summary)
    summary["finished"]=True;write(out/"summary.json",summary);note(dict(finished=True,stages=len(order),families=fam))


if __name__=="__main__":
    main()
