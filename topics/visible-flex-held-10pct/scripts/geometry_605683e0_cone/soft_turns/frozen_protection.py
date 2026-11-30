"""Advance the exact material protection on one already frozen metric and one prescribed support gap."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.integrate._bvp import prepare_sys
from scipy.sparse.linalg import splu

import broad_protected as broad
import broad_transport as warm
from frozen_physical_gap import more_modes,run
from plateau_profile import PlateauTurns
from regular_joint import Boundary
from solve import digest,model,setup,write
import turn_profile


def native(source,seed,lam,gap=None,angle=None,width=None,curvature=None,transition=None):
    r,x,y,p,sc,s,poly=warm.read(seed)
    if not r["fixed"] or "frozen_core_gap" not in r:raise ValueError("Require the truly fixed physical gap seed")
    broad.GROWTH=r["support_gap_lambda_derivative"];broad.TRANSITION=r["broad_outer_transition"] if transition is None else float(transition)
    broad.HALFWIDTH=r["material_halfwidth"] if width is None else float(width)
    broad.K=r["target_curvature"] if curvature is None else float(curvature)
    if "complement_core_anchor" in r:
        from broad_complement_basis import install
        install(r["complement_core_anchor"])
    class Actual(PlateauTurns):intermediate_angle=r["intermediate_cone_angle"] if angle is None else angle
    turn_profile.Turns=Actual;_,cls=setup(source);port,_=more_modes(r["modes"])
    obj=model(cls,port,r["requested_q"],r["modes"],True,r["peak"],r["turn_caps"])
    obj.pscale=sc.copy();obj._core_key=None
    broad.install(lam,1.,r["turn_caps"],fixed_gap=(r["frozen_core_gap"] if gap is None else gap))(obj)
    resp=json.loads((seed/"response.json").read_text())
    end=Boundary(obj,resp["cap_angular_modes"],resp["cap_radial_degree"],disk=broad.DISK)
    end.cap.initialize(seed/"cap-field.npz")
    col,jac=prepare_sys(obj.n,len(x),obj.M,obj.fun,obj.bc,obj.fun_jac,obj.bc_jac,x,np.diff(x))
    cr,ym,nodes,mids=col(y,p);bc=obj.bc(y[:,0],y[:,-1],p)
    return np.r_[cr.ravel(order="F"),bc],lambda:jac(y,p,ym,nodes,mids,bc)


def derivative(a):
    r,x,y,p,sc,s,poly=warm.read(a.restart);lam=r["protection_homotopy"]
    a.out.mkdir(parents=True,exist_ok=True)
    F,jac=native(a.source,a.restart,lam);J=jac();lu=splu(J)
    ds=[];checks=[]
    for h in (2e-5,8e-6):
        fs=[]
        for sign in (-1,1):
            name=a.out/f"F-{h}-{sign}.npy"
            subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--restart",a.restart,
                            "--out",name,"--evaluate",repr(lam+h*sign)],check=True)
            fs.append(np.load(name,allow_pickle=False))
        rhs=(fs[1]-fs[0])/(2*h);d=lu.solve(-rhs)
        rel=float(abs(J@d+rhs).max()/max(1.,float(abs(rhs).max())))
        if not np.isfinite(d).all() or rel>1e-6:raise ValueError("Unresolved fixed physical tangent")
        ds.append(d);checks.append(rel)
    drift=float(abs(ds[1]-ds[0]).max()/max(1.,float(abs(ds[1]).max())))
    if drift>.003:raise ValueError("Independent derivatives of the frozen geometry disagree")
    np.savez_compressed(a.out/"fixed-direction.npz",x=x,source=r["raw_sha256"],du=ds[1],lam=lam,scale=sc)
    row=dict(seed=r["raw_sha256"],lam=lam,F=float(abs(F).max()),jac_shape=J.shape[0],relative_crosscheck=drift,
             solves=checks,physical_metric_peak=r["peak"],physical_gap=r["frozen_core_gap"],raw_q_derivative=r["actual_primary"]*ds[1][y.size])
    write(a.out/"fixed-direction.json",row);print(json.dumps({"fixed_geometry_tangent":row}),flush=True)


def install_predictor(a):
    import solve
    def start(cls,port,obj,seed):
        r,x,y,oldp,sc,s,poly=warm.read(seed);lam=r["protection_homotopy"]
        with np.load(a.direction/"fixed-direction.npz",allow_pickle=False) as z:
            if z["source"].item()!=r["raw_sha256"] or not np.array_equal(x,z["x"]) or z["lam"].item()!=lam:
                raise ValueError("The fixed physical derivative did not come from this complete mesh")
            du=z["du"]*(a.target_lambda-lam)
        p=warm.direct_parameters(obj,r,oldp,sc)
        dp=du[y.size:].copy();dp[1:]*=sc/obj.pscale;dy=du[:y.size].reshape(y.shape,order="F")
        best=None;trials=[]
        for alpha in (1.,.7,.4,0.):
            pp=p+alpha*dp;yy=y+alpha*dy
            try:
                inlet=obj.initial(pp);flow=obj.flow(pp[0]);ss=obj.chart(x,pp[0])[0]
                if not getattr(a,"new_physical_profile",False) and abs(ss-s).max()>3e-12:raise ValueError("The fixed spatial grid changed")
                if not np.all(np.diff(ss)>0.) or abs(ss[-1]-flow.end)>3e-12:raise ValueError("Invalid recomputed material meridian")
                yy=yy+(inlet-yy[:,0])[:,None]*warm.taper(flow,ss)
                value,diag=warm.merit(obj,x,yy,pp);trials.append(dict(alpha=alpha,**diag))
                if best is None or value<best[0]:best=(value,yy,pp,alpha)
            except (FloatingPointError,ValueError,np.linalg.LinAlgError) as e:trials.append(dict(alpha=alpha,domain=str(e)[:220]))
        if best is None:raise FloatingPointError("Admissible fixed-gap predictor absent: "+repr(trials))
        _,v,pp,alpha=best;obj.initial(pp)
        write(a.out/"warm-readback.json",dict(actual_fixed_geometry=True,selected=alpha,trials=trials,source=r["raw_sha256"]))
        return x,v,pp
    solve.warm=start


def branch(a):
    a.out.mkdir(parents=True,exist_ok=False);prior=a.initial
    read=lambda v:json.loads((v/"summary.json").read_text())
    start=read(prior);lam=start["protection_homotopy"];m=start["modes"];delta=.025
    for i in range(1,66):
        row=read(prior);dd=a.out/("direction-"+row["raw_sha256"][:14])
        if not (dd/"fixed-direction.npz").is_file():
            subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--restart",prior,"--out",dd,"--differentiate"],check=True)
            (dd/"direction-ready").write_text(row["raw_sha256"]+"\n")
        value=min(1.,lam+delta);out=a.out/f"step-{i:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--restart",prior,"--freeze",a.initial,"--out",out,
             "--direction",dd,"--target-lambda",repr(value),"--modes",str(m),"--tol","0.000004"]
        result=subprocess.run(cmd)
        if result.returncode or not (out/"accepted-ready").is_file():
            delta/=2
            if delta<.0003:raise RuntimeError("Fixed metric and gap protection stopped at "+str(lam))
            continue
        got=read(out)
        if got["frozen_core_gap"]!=start["frozen_core_gap"] or got["peak"]!=start["peak"] or got["protection_homotopy"]!=value:
            raise ValueError("Different frozen geometric input")
        (out/"controlled-ready").write_text(got["raw_sha256"]+"\n")
        prior=out;lam=value;delta=min(.12,delta*1.5)
        if lam==1.:return
    raise RuntimeError("Finite attempts exhausted on fixed geometry")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","out"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("initial","restart","direction","freeze"):p.add_argument("--"+k,type=Path)
    p.add_argument("--differentiate",action="store_true");p.add_argument("--evaluate",type=float)
    p.add_argument("--target-lambda",type=float);p.add_argument("--modes",type=int);p.add_argument("--tol",type=float)
    a=p.parse_args()
    if a.evaluate is not None:np.save(a.out,native(a.source,a.restart,a.evaluate)[0])
    elif a.differentiate:derivative(a)
    elif a.restart:
        a.interior_test=True;a.balanced=True;a.polish=True;run(a)
    else:branch(a)
