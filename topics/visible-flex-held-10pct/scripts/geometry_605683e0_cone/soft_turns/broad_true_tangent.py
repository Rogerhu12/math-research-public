"""Differentiate the original complete collocation/DN system at a true protected material solution."""
import argparse
from functools import partial
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from scipy.integrate._bvp import prepare_sys
from scipy.sparse.linalg import splu

import broad_protected as broad
from broad_transport import read
from plateau_profile import PlateauTurns
from regular_joint import Boundary
from solve import model,setup,write
from steep_joint import disk_port
import turn_profile


def native(source,seed,lam,angle=None,turn_caps=None,core_controls=None):
    meta,x,y,p,sc,ss,poly=read(seed)
    if meta["fixed"]:raise ValueError("Design tangent requires free physical peak")
    res=json.loads((seed/"response.json").read_text())
    shape=(meta.get("support_gap_lambda_derivative",.18),meta.get("broad_outer_transition",.65)) if core_controls is None else core_controls
    broad.GROWTH,broad.TRANSITION=map(float,shape)
    if "complement_core_anchor" in meta:
        from broad_complement_basis import install as use_material_anchor
        use_material_anchor(meta["complement_core_anchor"])
    controls=meta["turn_caps"] if turn_caps is None else turn_caps
    selected=meta["intermediate_cone_angle"] if angle is None else angle
    class PhysicalAngle(PlateauTurns):
        intermediate_angle=selected
    turn_profile.Turns=PhysicalAngle
    _,cls=setup(source);port,_=disk_port(broad.DISK)
    obj=model(cls,port,meta["requested_q"],meta["modes"],False,meta["reference_peak"],controls)
    obj.pscale=sc.copy();obj._core_key=None
    broad.install(lam,min(1.,2*lam),controls)(obj)
    boundary=Boundary(obj,res["cap_angular_modes"],res["cap_radial_degree"],allow_design=True,disk=broad.DISK)
    boundary.cap.initialize(seed/"cap-field.npz")
    col,jac=prepare_sys(obj.n,len(x),obj.M,obj.fun,obj.bc,obj.fun_jac,obj.bc_jac,x,np.diff(x))
    cr,ym,fn,fm=col(y,p);bc=obj.bc(y[:,0],y[:,-1],p)
    F=np.r_[cr.ravel(order="F"),bc]
    if not np.isfinite(F).all():raise ValueError("Nonfinite original collocation residual")
    return F,lambda:jac(y,p,ym,fn,fm,bc),bc

def build(source,seed,out):
    out.mkdir(parents=True,exist_ok=True)
    meta,x,y,p,sc,ss,poly=read(seed);lam=meta["protection_homotopy"]
    center,jac,bc=native(source,seed,lam)
    if abs(float(abs(bc).max())-meta["normalized_bc"])>2e-9:raise ValueError("Original true physical boundary did not replay")
    J=jac();lu=splu(J)
    if not np.isfinite(J.data).all():raise ValueError("Nonfinite native Jacobian")
    slopes=[];responses=[]
    for h in (2e-5,8e-6):
        diff=[]
        for sign in (-1,1):
            name=out/("lambda_"+str(sign)+"_"+str(h)+".npy")
            subprocess.run([sys.executable,"-u",__file__,"--source",source,"--seed",seed,
                "--out",name,"--evaluate",repr(lam+sign*h)],check=True)
            diff.append(np.load(name,allow_pickle=False))
        dF=(diff[1]-diff[0])/(2*h)
        dU=lu.solve(-dF)
        error=float(abs(J@dU+dF).max())
        if not np.isfinite(dU).all() or error>1e-6*max(1.,float(abs(dF).max())):
            raise ValueError("The full tangent equation did not solve")
        slopes.append(dU);responses.append(dict(step=h,residual=error,F_lambda_inf=float(abs(dF).max())))
    tangent=slopes[-1];scale=max(1.,float(abs(tangent).max()));difference=float(abs(slopes[0]-tangent).max()/scale)
    if difference>1e-3:raise ValueError("Two independent original RHS derivatives do not agree: "+str(difference))
    dy=tangent[:y.size].reshape(y.shape,order="F");dp=tangent[y.size:]
    row=dict(source=meta["raw_sha256"],modes=meta["modes"],lam=lam,nodes=len(x),equations=int(J.shape[0]),
             true_sparse_coefficients=J.nnz,original_Fmax=float(abs(center).max()),original_BC=float(abs(bc).max()),
             relative_tangent_comparison=difference,checks=responses,peak_derivative=float(dp[0]),
             maximum_state_derivative=float(abs(dy).max()),higher_physical_derivatives=(dp[1:]*sc).tolist())
    write(out/"tangent.json",row);np.savez_compressed(out/"tangent.npz",dy=dy,dp=dp,x=x,source=meta["raw_sha256"],lam=lam)
    print(json.dumps({"complete_original_tangent":row}),flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):ap.add_argument("--"+k,type=Path,required=True)
    ap.add_argument("--evaluate",type=float);o=ap.parse_args()
    if o.evaluate is None:build(o.source,o.seed,o.out)
    else:np.save(o.out,native(o.source,o.seed,o.evaluate)[0])
