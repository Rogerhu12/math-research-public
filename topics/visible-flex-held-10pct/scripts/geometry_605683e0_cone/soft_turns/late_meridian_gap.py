"""Resolve an independent true meridian-angle column after removing the measured support fold."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.sparse.linalg import splu

import broad_transport as warm
import free_gap_protection as previous
from frozen_protection import native
from solve import digest,write


def derive(a):
    r,x,y,p,sc,s,_=warm.read(a.restart);l=r["protection_homotopy"];g=r["frozen_core_gap"];angle=r["intermediate_cone_angle"]
    if not r["fixed"] or not r["solver_success"]:raise ValueError("A genuine whole meridian return is required")
    old=a.prior
    if old is None or json.loads((old/"fixed-direction.json").read_text())["seed"]!=r["raw_sha256"]:
        old=a.out.parent/("two-"+r["raw_sha256"][:14])
        if not (old/"direction-ready").exists():
            subprocess.run([sys.executable,"-u",previous.__file__,"--source",a.source,"--out",old,
                            "--restart",a.restart,"--differentiate"],check=True)
    with np.load(old/"fixed-direction.npz",allow_pickle=False) as f:
        if f["source"].item()!=r["raw_sha256"] or not np.array_equal(f["x"],x):raise ValueError("Mismatched native physical derivatives")
        L,G=f["lambda_tangent"].copy(),f["gap_tangent"].copy()
    base,JJ=native(a.source,a.restart,l);J=JJ();lu=splu(J);ds=[]
    a.out.mkdir(parents=True,exist_ok=False)
    for h in (2e-5,8e-6):
        vals=[]
        for sg in (-1,1):
            fname=a.out/f"meridian-{h}-{sg}.npy"
            subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--restart",a.restart,
                            "--out",fname,"--sample-angle",repr(angle+sg*h)],check=True)
            vals.append(np.load(fname,allow_pickle=False))
        b=(vals[1]-vals[0])/(2*h);v=lu.solve(-b)
        if abs(J@v+b).max()>1e-6*max(1.,abs(b).max()):raise ArithmeticError("New true meridian column failed the original sparse equation")
        ds.append(v)
    A=ds[1];drift=float(abs(ds[0]-A).max()/max(1.,abs(A).max()))
    if drift>.003:raise ArithmeticError("Independent physical meridian columns disagree")
    def normalized(v):
        return np.r_[(v[:y.size].reshape(y.shape,order="F")/(1+abs(y))/np.sqrt(x.size)).ravel(),
                      v[y.size:]/(1+abs(p))]
    l0,g0,a0=list(map(normalized,(L,G,A)));ones=-float(l0@g0/(g0@g0))
    D=np.stack((g0,a0),axis=1);rates,_,_,singular=np.linalg.lstsq(D,-l0,rcond=3e-12)
    if not np.isfinite(rates).all():raise ArithmeticError("Nonfinite physical meridian-support direction")
    # Distinct physical chart lengths and magnitudes are measured, not prescribed to stay fixed during design.
    out=dict(seed=r["raw_sha256"],dimension=len(base),lambda_core=l,gap=g,angle=angle,peak=r["peak"],
             Fmax=float(abs(base).max()),angle_FD_drift=drift,original_two_control_archive=digest(old/"fixed-direction.npz"),
             gap_only_rate=ones,full_singular_values=singular.tolist(),selected_rate=float(rates[0]),selected_angle_rate=float(rates[1]),
             gap_only_norm=float(np.linalg.norm(l0+ones*g0)),joint_norm=float(np.linalg.norm(l0+D@rates)),
             relative_to_original=float(np.linalg.norm(l0+D@rates)/np.linalg.norm(l0)),
             relative_to_gap_only=float(np.linalg.norm(l0+D@rates)/np.linalg.norm(l0+ones*g0)))
    combined=L+rates[0]*G+rates[1]*A
    np.savez_compressed(a.out/"fixed-direction.npz",x=x,lam=l,source=r["raw_sha256"],scale=sc,du=combined,
                        lambda_tangent=L,gap_tangent=G,angle_tangent=A)
    write(a.out/"fixed-direction.json",out);(a.out/"direction-ready").write_text(r["raw_sha256"]+"\n")
    print(json.dumps({"actual_supported_meridian_controls":out}),flush=True)


def branch(a):
    a.out.mkdir(parents=True,exist_ok=False);seed=a.initial;prior=seed;d=.020
    for i in range(1,60):
        r=previous.read(prior);l=r["protection_homotopy"]
        if l==1.:return
        dest=a.out/f"step-{i:03d}";dd=a.out/("direction-"+r["raw_sha256"][:14])
        if not (dd/"direction-ready").is_file():
            cmd=[sys.executable,"-u",__file__,"--source",a.source,"--restart",prior,"--out",dd,"--derive"]
            if i==1 and a.prior:cmd+=["--prior",a.prior]
            subprocess.run(cmd,check=True)
        direction=json.loads((dd/"fixed-direction.json").read_text())
        if i==1 and direction["relative_to_gap_only"]>.90:
            raise RuntimeError("Independent physical meridian angle adds little to the already-running true support path")
        cmd=[sys.executable,"-u",previous.__file__,"--source",a.source,"--restart",prior,"--freeze",seed,
             "--out",dest,"--lam",repr(min(1.,l+d)),"--direction",dd]
        rc=subprocess.run(cmd).returncode
        if rc==22:raise RuntimeError("Physical meridian continuation implementation exception")
        if rc or not (dest/"controlled-ready").is_file():
            d/=2
            if d<.00035:raise RuntimeError("The jointly steered physical branch stopped at "+str(l))
        else:prior=dest;d=min(.07,1.5*d)
    raise RuntimeError("Finite meridian continuation exhausted")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("out","source"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("restart","initial","prior"):p.add_argument("--"+k,type=Path)
    p.add_argument("--sample-angle",type=float);p.add_argument("--derive",action="store_true");a=p.parse_args()
    if a.sample_angle is not None:
        r=previous.read(a.restart);np.save(a.out,native(a.source,a.restart,r["protection_homotopy"],angle=a.sample_angle)[0])
    elif a.derive:derive(a)
    else:branch(a)
