"""Measure independent turn rates or independent material-core gap and transition on the complete BVP."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.optimize import lsq_linear
from scipy.sparse.linalg import splu

import broad_protected as broad
from broad_true_tangent import native
from broad_transport import read
from solve import digest,write


def analyze(a):
    a.out.mkdir(parents=True,exist_ok=True)
    r,x,y,p,sc,s,_=read(a.seed)
    lam=r["protection_homotopy"];angle=r["intermediate_cone_angle"]
    core=a.family=="core"
    baseline=np.array([r["support_gap_lambda_derivative"],r.get("broad_outer_transition",.65)] if core else r["turn_caps"],float)
    names=("gap_rate","transition") if core else ("up","down")
    m=r["modes"]
    if r["fixed"] or lam>=1. or r["true_inlet_lift"]!=1.:raise ValueError("Require a complete full-lift design seed")
    first=a.directions/"directions.npz"
    with np.load(first,allow_pickle=False) as f:
        if (f["source"].item()!=r["raw_sha256"] or f["lam"].item()!=lam or f["angle"].item()!=angle
            or not np.array_equal(x,f["x"])):raise ValueError("The original physical directions do not belong to this field")
        ds={"lambda":f["dlambda"],"angle":f["dangle"]}
    F,getjac,bc=native(a.source,a.seed,lam,angle)
    J=getjac();lu=splu(J)
    checks={}
    for i,key in enumerate(names):
        results=[];each=[]
        for h in (2e-5,8e-6):
            fields=[]
            for sign in (-1,1):
                c=baseline.copy();c[i]+=sign*h
                name=a.out/f"{key}-{h}-{sign}.npy"
                subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--seed",a.seed,"--out",name,
                                "--family",a.family,"--controls",repr(float(c[0])),repr(float(c[1]))],check=True)
                fields.append(np.load(name,allow_pickle=False))
            rhs=(fields[1]-fields[0])/(2*h)
            d=lu.solve(-rhs);rel=float(abs(J@d+rhs).max()/max(1.,float(abs(rhs).max())))
            if not np.isfinite(d).all() or rel>1e-6:raise ValueError("Unresolved complete physical derivative")
            results.append(d);each.append(dict(step=h,relative_linear_solve_error=rel))
        gap=float(abs(results[1]-results[0]).max()/max(1.,float(abs(results[1]).max())))
        if gap>.003:raise ValueError("Independent complete derivatives disagree")
        ds[key]=results[-1];checks[key]=dict(relative_difference=gap,tests=each)
    w=np.empty(len(s));w[0]=.5*(s[1]-s[0]);w[-1]=.5*(s[-1]-s[-2]);w[1:-1]=.5*(s[2:]-s[:-2])
    freq=2*np.arange(1,m+1);weight=np.r_[1.,1+freq**2,1+freq**2,1+freq**2]
    def weighted(d):
        dy=d[:y.size].reshape(y.shape,order="F")
        return np.r_[(r["requested_q"]*dy*weight[:,None]*np.sqrt(w[None,:]/s[-1])).ravel(),
                     d[y.size+1:]*sc*(freq[1:]**2-1.)]
    b=weighted(ds["lambda"]);M=np.stack([weighted(ds[k]) for k in ("angle",*names)],axis=1)
    if np.linalg.matrix_rank(M)<3:raise ValueError("The three physical controls do not give three resolved directions")
    total=1.-lam;g=np.r_[angle,baseline]
    # Predicted endpoints are bounded only for this first-design fit, not for the BVP equation.
    lo,hi=([-0.02,.36],[.24,.725]) if core else ([1.45,1.25],[2.95,2.60])
    lower=(np.array([-math.atan2(1.,r["physical_cut_slope"])+.002,*lo])-g)/total
    upper=(np.array([-.005,*hi])-g)/total
    def summary(sel):
        opt=lsq_linear(M[:,sel],-b,bounds=(lower[sel],upper[sel]),tol=1e-12)
        coeff=np.zeros(3);coeff[sel]=opt.x
        return dict(slope=coeff.tolist(),relative_remaining=float(np.linalg.norm(b+M@coeff)/np.linalg.norm(b)),
                    full_interval_linear_prediction=(g+total*coeff).tolist(),least_squares_converged=bool(opt.success))
    comparisons={k:summary(sel) for k,sel in (("angle",[0]),("angle_"+names[0],[0,1]),("angle_"+names[1],[0,2]),("all",[0,1,2]))}
    data=dict(seed=r["raw_sha256"],parent_directions_sha256=digest(first),lambda_core=lam,
              physical_controls=g.tolist(),control_names=["angle",*names],cap=r["cap_metric_sha256"],M=m,peak=r["peak"],
              equations=J.shape[0],original_F_inf=float(abs(F).max()),original_BC_inf=float(abs(bc).max()),
              checks=checks,control_singular_values=np.linalg.svd(M,compute_uv=False).tolist(),fit=comparisons)
    np.savez_compressed(a.out/"physical-directions.npz",source=r["raw_sha256"],x=x,lam=lam,controls=g,**ds)
    write(a.out/"physical-directions.json",data)
    print(json.dumps({"extra_true_meridian_directions":data}),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("source","seed","out"):ap.add_argument("--"+name,type=Path,required=True)
    ap.add_argument("--directions",type=Path);ap.add_argument("--family",choices=("rates","core"),default="rates")
    ap.add_argument("--controls",nargs=2,type=float);a=ap.parse_args()
    if a.controls is None:analyze(a)
    else:
        row=json.loads((a.seed/"summary.json").read_text())
        caps=None if a.family=="core" else a.controls
        shape=a.controls if a.family=="core" else None
        np.save(a.out,native(a.source,a.seed,row["protection_homotopy"],row["intermediate_cone_angle"],caps,shape)[0])
