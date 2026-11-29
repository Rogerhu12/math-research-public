"""R824 constrained full odd kernel, independently charged even determinant and opposing diameter rays."""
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
import darboux_two_valley_material as matlib
import codazzi_global_potential as p
import codazzi_projected_gauss_system as eq
import codazzi_world_development as geom
import codazzi_parity_fields as parlib
import codazzi_parity_system as odd
import darboux_closed_sphere_terminal as shell
import darboux_rigid_grip_and_eccentric_cap as caps
import closed_body_mesh_terminal as common
import closed_body_mesh_geometry as spherical
import r820_global_shape_certificate as certificate


def digest(raw):
    return sha256(raw).hexdigest()


def words(x):
    return np.ascontiguousarray(x,dtype="<f8").tobytes()


def json_scalar(value):
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, np.floating) and value.dtype.itemsize <= 8:
        return float(value)
    raise TypeError(f"Unsupported JSON value {type(value).__name__}")


def jj(v):
    return (json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False,
                       default=json_scalar)+"\n").encode()


def write(path,v):
    raw=jj(v);tmp=path.with_suffix(".pending");tmp.write_bytes(raw);os.replace(tmp,path)
    return dict(path=path.name,bytes=len(raw),sha256=digest(raw))


def event(v):
    print(jj(v).decode().strip(),flush=True)


def exc(v):
    return dict(type=type(v).__name__,message=str(v))


def interpolate(t,z,a):
    j=np.clip(np.searchsorted(t,a)-1,0,len(t)-2);f=(a-t[j])/(t[j+1]-t[j])
    return (1-f)*z[j]+f*z[j+1]


def run_stage(job,prm,space,sp,design,parent,z,t,number):
    out=job["out"];family=space.fam;level=sp["level"];start=time.monotonic()
    opt=odd.Solver(space);hist=[];errors=[];readout=None
    for k,u in enumerate(t):
        if k:
            v=.3 if parent is None else .16
            z[k]=v*z[k-1]+(1-v)*z[k]
        try:
            z[k],r=opt.fit(z[k],float(np.arcsin(prm["sin_tilt"]*u)),int(design["seed"])+31*k+101*level)
            hist.append(dict(knot=k,continuation=float(u),**r))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            errors.append(dict(knot=k,where="full nonlinear Gauss and signed angle",**exc(e)))
        event(dict(stage=number,level=level,family=family,knot=k,nknots=len(t),
            latest_G=hist[-1]["maximum_G"] if hist else None,latest_true_angle=hist[-1]["real_tilt"] if hist else None,
            latest_odd_gauss=hist[-1]["maximum_odd_G"] if hist else None,
            latest_even_gauss=hist[-1]["maximum_even_G"] if hist else None))
    try:
        goal=float(np.arcsin(prm["sin_tilt"]))
        field=space.frozen(z[-1],goal,space.s.N)
        world=geom.World(field,sp["world_radial"],sp["world_angles"],space.s.N)
        readout=eq.probe(world,sp)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        errors.append(dict(where="complete periodic SE(3) world and same-material F0",**exc(e)))
    h=hist[-1] if hist else None;goal=float(np.arcsin(prm["sin_tilt"]))
    if readout is None:score=1e6+(h["maximum_G"] if h else 1e5)
    else:
        gc=readout["holonomy"]
        score=(readout["maximum_gram"]+4*abs(readout["tilt"]-goal)+.22*gc["connection"]+
               .09*gc["connection_phi"]+.15*max(0.,.03*readout["maximum_curvature"]-1)+
               .08*max(0.,.03*readout["maximum_normal_chord"]-1))
    ex={}
    if readout is not None:
        for k,a in (("gram","maximum_gram"),("design_gram","maximum_design_gram"),("curvature","maximum_curvature"),
                    ("area","minimum_area"),("normal_ball","maximum_normal_chord"),("actual_tilt","tilt")):
            ex[k]=[readout[a],None]
        ex["tilt_error"]=[abs(readout["tilt"]-goal),None]
        for k,a in (("G","G"),("Gphi","Gp"),("codazzi_b","codazzi_b"),("codazzi_y","codazzi_y"),
                    ("connection","connection"),("connection_phi","connection_phi")):
            ex[k]=[readout["holonomy"][a],None]
    if h is not None:
        for label,key in (("odd_G","maximum_odd_G"),("even_G","maximum_even_G"),
                          ("opposite_center_real","opposite_spoke_center_real"),("opposite_center_imag","opposite_spoke_center_imag"),
                          ("even_arc_budget","even_arc_budget_surplus"),("odd_tilt","odd_lift_angle")):
            ex[label]=[h[key],None]
        if h["pure_constrained_odd_solves"]:
            ex["conditional_odd_residual"]=[h["pure_constrained_odd_solves"][-1]["minimum_sampled_scaled_residual"],None]
    wh=digest(words(z));ident=dict(frozen_E=job["target"],source_set=job["source_set"],family=family,
        level=level,spec=sp,design=design,continuation=digest(words(t)),words=wh,
        frozen_static_end=digest(words(z[-1])),physical_sin_tilt_goal=prm["sin_tilt"])
    point=digest(jj(ident));path=out/("stage-%02d-field.npz"%number)
    np.savez(path,potential_words=z,static_continuation=t)
    raw=path.read_bytes()
    rec=dict(stage=number,level=level,family=family,design="seed-%d"%design["seed"],
            status="numerical_failure" if errors else "complete",error=errors or None,
            score=score,extrema=ex,history=hist,actual=readout,identity=ident,
            phase_knots=t.tolist(),phase_columns=[] if readout is None else readout["columns"],
            phase_rows=[] if readout is None else readout["rows"],point_sha256=wh,
            closed_point_sha256=point,point_shape=list(z.shape),
            parent=None if parent is None else parent["point"],
            field_npz_bytes=len(raw),field_npz_sha256=digest(raw),elapsed_seconds=time.monotonic()-start)
    meta=write(out/("stage-%02d-return.json"%number),rec)
    short={k:rec[k] for k in ("stage","level","family","design","status","error","score",
                        "extrema","point_shape","point_sha256","closed_point_sha256","parent")}
    short["report"]=meta
    return short,dict(point=point,z=z,t=t,spec=sp,design=design,score=score)


def refinement(space,cur,prm,dest):
    sp=cur["spec"];cfg=prm["terminal"];z=cur["z"][-1]
    ns=[round(space.s.N*t) for t in cfg["tail_multipliers"]]
    field=space.frozen(z,float(np.arcsin(prm["sin_tilt"])),max(ns));samples=[];info=[];finest=None
    r,phi=np.meshgrid(np.geomspace(p.A,p.B,35),2*np.pi*np.arange(47)/47,indexing="ij")
    rr=r.ravel();vv=phi.ravel();ts=(0.,np.pi/3,np.pi/2,np.pi)
    for i,(m,n,N) in enumerate(zip(cfg["radial_multipliers"],cfg["angle_multipliers"],ns)):
        try:
            w=geom.World(field,round(sp["world_radial"]*m),round(sp["world_angles"]*n),N)
            rows=np.stack([w.read(rr,vv-t) for t in ts])
            d=dict(level=i,success=True,physical_G_and_Codazzi=w.geometry_controls,
                theta=w.theta,center=w.center.tolist(),frozen_words=digest(words(z)),
                world_coefficients_sha256=digest(np.ascontiguousarray(w.coefficients,dtype="<c16").tobytes()),
                world_knots_sha256=digest(words(w.knots)))
            samples.append(rows);info.append(d)
            if i==len(ns)-1:finest=w
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            info.append(dict(level=i,success=False,exception=exc(e)));samples.append(None)
    if finest is not None:
        g0=eq.gram(samples[-1][0])
        for got,q in zip(samples,info):
            if got is None:continue
            d=got-samples[-1]
            q["maximum_world_position_difference"]=float(np.max(np.linalg.norm(d[:,:,0],axis=-1)))
            q["maximum_world_sixjet_difference"]=float(np.max(np.linalg.norm(d,axis=-1)))
            q["maximum_gram_vs_finest_fixed_F0"]=max(float(np.max(eq.rel(eq.gram(j),g0))) for j in got)
            q["maximum_gram_vs_own_F0"]=max(float(np.max(eq.rel(eq.gram(j),eq.gram(got[0])))) for j in got)
    rec=write(dest/"fixed-field-refinement.json",dict(family=space.fam,point=cur["point"],
        common_shape_radial_nodes=digest(words(space.s.x)),signed_spoke=field.spoke_statistics,fixed_infinite_potential=digest(words(z)),
        interpretation="Same fixed metric, even positive radial mean, parity-projected infinite angular potentials, full-rim moments, and signed-tilt lift. Only evaluation of angular tails and the physical SE(3)/spline quadrature change.",
        phase_angles=list(ts),evaluations=info))
    return finest,rec


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--params",required=True);ap.add_argument("--out",required=True)
    ar=ap.parse_args();out=Path(ar.out);out.mkdir(parents=True,exist_ok=True)
    prm=json.loads(Path(ar.params).read_bytes())
    modules=[matlib,p,eq,geom,parlib,odd,shell,caps,common,spherical,certificate]
    paths=[Path(__file__),Path(ar.params),*[Path(q.__file__) for q in modules]]
    ids={q.name:dict(bytes=q.stat().st_size,sha256=digest(q.read_bytes())) for q in paths}
    source_set=digest(jj(ids))
    summary=dict(mechanism="finite-angle even and homogeneous odd full Gauss on one immutable two-valley metric",
            sources=ids,source_set=source_set,donor=prm["donor"],stages=[],terminals={})
    write(out/"summary.json",summary)
    prior,rays=matlib.donor();mat=matlib.build_seed(matlib.pick_material(prm["material"],prior,rays))
    c=np.r_[mat.valleys,mat.patch.x0,mat.patch.width,mat.patch.amplitude,mat.patch.center]
    target=digest(jj([matlib.ARCHIVE_SHA,ids[Path(matlib.__file__).name],digest(words(c)),
             "immutable E=1+W(r)^2 with genuine infinite dyadic collars"]))
    summary["target_sha256"]=target;summary["material"]=mat.record;summary["material_words"]=c.tolist()
    write(out/"summary.json",summary);event(dict(frozen_E=target,actual_double_kernel_seed=mat.record))
    job=dict(out=out,target=target,source_set=source_set)
    fam=prm["families"];order=[(f,d,0) for f in fam for d in range(len(prm["starts"]))]
    order.extend((f,None,i) for i in (1,2,3) for f in fam)
    best={};last={};spaces={}
    for i,(f,d,lv) in enumerate(order):
        sp=prm["levels"][lv];k=(lv,f)
        if k not in spaces:spaces[k]=parlib.Basis(mat,sp,f)
        space=spaces[k];t=np.linspace(0.,1.,sp["intervals"]+1)
        if lv==0:
            par=None;design=prm["starts"][d];z=np.stack([parlib.init(sp,design,u) for u in t])
        else:
            par=best[f] if lv==1 else last[f];design=par["design"]
            enlarged=np.stack([parlib.prolong(y,par["spec"],sp) for y in par["z"]])
            z=np.stack([interpolate(par["t"],enlarged,u) for u in t])
        short,cur=run_stage(job,prm,space,sp,design,par,z,t,i)
        summary["stages"].append(short);write(out/"summary.json",summary);event(short)
        if lv==0 and (f not in best or cur["score"]<best[f]["score"]):best[f]=cur
        last[f]=cur
    cfg=prm["terminal"];mt=np.linspace(0,np.pi,cfg["mesh_intervals"]+1)
    phases=np.unique(np.r_[np.linspace(0,np.pi,cfg["phase_intervals"]+1),mt])
    extra=np.unique(np.r_[matlib.cell_cuts(cfg["extra_dyadic"]),mat.patch.grain()])
    for f in fam:
        dest=out if f==fam[0] else out/f;dest.mkdir(exist_ok=True)
        cur=last[f];space=spaces[(3,f)];world,ref=refinement(space,cur,prm,dest)
        try:
            if world is None:raise ArithmeticError("finest fixed-field SE(3) development unavailable")
            result=shell.export_shell(dest,cur["point"],phases,mt,world.read,lambda r:mat.metric(r)[0],
                world.theta,world.center,progress=lambda x:event(dict(terminal=f,measurement=x)),radial_extra=extra)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            result=dict(point_sha256=cur["point"],completed_phases=0,phase_count=len(phases),phases=[],meshes=[],
              details=[],errors=[dict(where="complete three-piece capped surface",**exc(e))],finite_extrema={})
        result["frozen_evaluation"]=ref
        try:
            if world is None:raise ArithmeticError("source representative unavailable")
            cert=certificate.certify(dest,world.knots,world.coefficients,world.center,
                 {"angle_radians":world.theta},angular_cells=cfg["certificate_angular_cells"])
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            cert=dict(whole_field_delta_E_strictly_positive_by_R820=False,exception=exc(e))
            write(dest/"continuous-shape-distance.json",cert)
        sdpath=dest/"continuous-shape-distance.json"
        result["continuous_r820"]=dict(path=sdpath.name,bytes=sdpath.stat().st_size,
             sha256=digest(sdpath.read_bytes()),strict=cert["whole_field_delta_E_strictly_positive_by_R820"])
        ix=write(dest/"closed-geometry-index.json",result)
        summary["terminals"][f]=dict(point=cur["point"],index=ix,phases=len(phases),
              returned=result.get("completed_phases"),errors=result.get("errors"),
              finite_extrema=result.get("finite_extrema"),continuous_r820=result["continuous_r820"])
        write(out/"summary.json",summary)
    summary["finished"]=True;write(out/"summary.json",summary);event(dict(finished=True,stages=len(order),families=fam))


if __name__=="__main__":
    main()
