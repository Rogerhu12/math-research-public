"""Run79 complete angular Gauss, true nonlinear endpoint restoration and three frozen whole shells."""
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
import darboux_closed_sphere_terminal as shell
import darboux_rigid_grip_and_eccentric_cap as caps
import closed_body_mesh_terminal as common
import closed_body_mesh_geometry as spherical
import r820_global_shape_certificate as certificate
import conformal_inverse_material as ci
import conformal_inverse_world as cw
import conformal_inverse_spectral_system as sol
import conformal_inverse_tangent as tg


def digest(raw):
    return sha256(raw).hexdigest()


def words(x):
    return np.ascontiguousarray(x,dtype="<f8").tobytes()


def scalar(v):
    if isinstance(v,np.generic):return v.item()
    if isinstance(v,np.ndarray):return v.tolist()
    raise TypeError(type(v).__name__)


def jj(v):
    return (json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False,default=scalar)+"\n").encode()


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
    return cw.shared_run_stage(cw, digest, eq, event, exc, jj, np, sol, time, words, write, job, prm, space, sp, design, parent, z, t, number)


def refinement(space,cur,prm,dest):
    return cw.shared_refinement(ci, cw, digest, eq, exc, np, p, words, write, space, cur, prm, dest)


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--params",required=True);ap.add_argument("--out",required=True)
    ar=ap.parse_args();out=Path(ar.out);out.mkdir(parents=True,exist_ok=True)
    prm=json.loads(Path(ar.params).read_bytes())
    modules=[matlib,p,eq,geom,shell,caps,common,spherical,certificate,ci,cw,sol,tg]
    paths=[Path(__file__),Path(ar.params),*[Path(q.__file__) for q in modules]]
    ids={q.name:dict(bytes=q.stat().st_size,sha256=digest(q.read_bytes())) for q in paths}
    source_set=digest(jj(ids))
    summary=dict(mechanism="complete angular Gauss at every source node with exact analytic constrained directions and nonlinear restoration of actual endpoint equations",
            sources=ids,source_set=source_set,donor=prm["donor"],stages=[],terminals={})
    write(out/"summary.json",summary)
    prior,rays=matlib.donor();mat=matlib.build_seed(matlib.pick_material(prm["material"],prior,rays))
    c=np.r_[mat.valleys,mat.patch.x0,mat.patch.width,mat.patch.amplitude,mat.patch.center]
    target=digest(jj([matlib.ARCHIVE_SHA,ids[Path(matlib.__file__).name],digest(words(c)),
             "reference R814 donor for trial radial angles and adjacent seeds; actual inverse radial metric chosen once before each terminal"]))
    summary["target_sha256"]=target;summary["material"]=mat.record;summary["material_words"]=c.tolist()
    write(out/"summary.json",summary);event(dict(reference_donor=target,actual_reference_double_kernel=mat.record))
    job=dict(out=out,target=target,source_set=source_set)
    fam=prm["families"];order=[(f,d,0) for f in fam for d in range(len(prm["starts"]))]
    order.extend((f,None,i) for i in (1,2,3) for f in fam)
    best={};last={};spaces={}
    for i,(f,d,lv) in enumerate(order):
        sp=prm["levels"][lv];k=(lv,f)
        if k not in spaces:spaces[k]=ci.Core(mat,sp,f)
        space=spaces[k];t=np.linspace(0.,1.,sp["intervals"]+1)
        if lv==0:
            par=None;design=prm["starts"][d];z=np.stack([ci.init(sp,design,u) for u in t])
        else:
            par=best[f] if lv==1 else last[f];design=par["design"]
            enlarged=np.stack([ci.prolong(y,par["spec"],sp) for y in par["z"]])
            z=np.stack([interpolate(par["t"],enlarged,u) for u in t])
        short,cur=run_stage(job,prm,space,sp,design,par,z,t,i)
        summary["stages"].append(short);write(out/"summary.json",summary);event(short)
        if lv==0 and (f not in best or cur["score"]<best[f]["score"]):best[f]=cur
        last[f]=cur
    cfg=prm["terminal"];mt=np.linspace(0,np.pi,cfg["mesh_intervals"]+1)
    phases=np.unique(np.r_[np.linspace(0,np.pi,cfg["phase_intervals"]+1),mt])

    for f in fam:
        dest=out if f==fam[0] else out/f;dest.mkdir(exist_ok=True)
        cur=last[f];space=spaces[(3,f)]
        try:world,ref=refinement(space,cur,prm,dest)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            world=None;ref=write(dest/"fixed-field-refinement.json",dict(family=f,point=cur["point"],failure=exc(e),evaluations=[]))
        try:
            if world is None:raise ArithmeticError("finest fixed-field SE(3) development unavailable")
            extra=world.field.s.mat.patch.grain()
            result=shell.export_shell(dest,cur["point"],phases,mt,world.read,lambda r:world.field.s.mat.metric(r)[0],
                world.theta,world.center,progress=lambda x:event(dict(terminal=f,measurement=x)),radial_extra=extra)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            result=dict(point_sha256=cur["point"],completed_phases=0,phase_count=len(phases),phases=[],meshes=[],
              details=[],errors=[dict(where="complete three-piece capped surface",**exc(e))],finite_extrema={})
        result["frozen_evaluation"]=ref
        result["fixed_radial_metric"]=None if world is None else world.field.metric_identity
        result["fixed_shape"]=None if world is None else world.field.shape_identity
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
              finite_extrema=result.get("finite_extrema"),continuous_r820=result["continuous_r820"],
              fixed_radial_metric=result["fixed_radial_metric"],fixed_shape=result["fixed_shape"])
        write(out/"summary.json",summary)
    summary["finished"]=True;write(out/"summary.json",summary);event(dict(finished=True,stages=len(order),families=fam))


if __name__=="__main__":
    main()
