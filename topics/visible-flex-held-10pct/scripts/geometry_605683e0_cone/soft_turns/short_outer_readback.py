"""Read the full saved short ruled joint, aligning outer and inner rings at identical physical angles."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import PPoly

from audit import jets
from polar_shoulder import provider
from short_ruled_disk import Short, physical_angle_values
from solve import digest,model,setup,write


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ["source","field","out"]:p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    meta=json.loads((a.field/"summary.json").read_text());port,_=provider()
    if not meta["solver_success"] or not meta["fixed"] or meta["config_sha256"]!=port["parameters"]["full_config_sha256"]:
        raise ValueError("A different physical shoulder was returned")
    assert digest(a.field/"state.npz")==meta["raw_sha256"] and digest(a.field/"physical.npz")==meta["quintic_sha256"]
    _,cls=setup(a.source);obj=model(cls,port,meta["requested_q"],meta["modes"],True,meta["peak"],meta["turn_caps"])
    cone=Short(obj,meta["ruled_width"],512,meta["finite_cap_modes"],meta["cap_radial_degree"])
    with np.load(a.field/"state.npz") as z:x,y,par=z["x"],z["y"],z["p"]
    with np.load(a.field/"physical.npz") as z:s,c=z["s"],z["coeff"]
    f,L=cone.geometry(par)
    if max(abs(s-L*x))>8e-15:raise ValueError("Original Cartesian mesh does not bind")
    physical=SimpleNamespace(x=s,y=y,p=par,sol=PPoly.construct_fast(c,s,extrapolate=False,axis=1))
    obj.initial(par)
    height=f.height_integral(physical,s,max(384,32*obj.M),6)[-1]
    yy=y[:,-1];yp=f.fun(np.array([s[-1]]),yy[:,None],par)[:,0]
    # Use the original returned terminal slice for both, preserving its saved physical arclength.
    L=s[-1];r0=float(f.profile([L])[0][0]);rv=f.profile([L])[1][0];rows=[]
    for N in [2048,4096,8192]:
        outer,_=cone.circle(f,L,yy,yp,N,r0,height)
        inner,_=cone.circle(f,L,yy,yp,N,cone.r,height)
        pos,xs,xt,xss,xst,xtt=jets(obj,f,physical,np.array([L]),np.array([height]),N,f.basis(N))
        native=dict(X=pos[0],Xr=xs[0]/rv,Xt=xt[0],Xrr=xss[0]/rv**2,Xrt=xst[0]/rv,Xtt=xtt[0])
        src=physical_angle_values(f,L,native)
        gaps={k:src[k]-outer[k] for k in src}
        mag={k:float(np.max(np.linalg.norm(value,axis=1))) for k,value in gaps.items()}
        rows.append(dict(angles=N,outer_r=r0,outer_jet_gaps=mag,inner_axis_zrr=[float(inner["Xrr"][j,2]) for j in (0,N//4)]))
        if N==4096:
            with np.load(a.field/"cut-cartesian.npz") as old:
                original_inner={k:float(np.max(abs(inner[k]-old[k]))) for k in src}
            np.savez_compressed(a.out/"outer-cartesian.npz",theta=outer["theta"],**{k+"_shoulder":v for k,v in src.items()},
                               **{k+"_ruled":outer[k] for k in src})
            np.savez_compressed(a.out/"cut-cartesian.npz",**inner)
    out=dict(state_sha256=meta["raw_sha256"],quintic_sha256=meta["quintic_sha256"],modes=obj.M,
             actual_q=meta["actual_primary"],width=cone.width,cap_modes=meta["finite_cap_modes"],samplings=rows,
             saved_inner_jet_max_differences=original_inner,
             outer_cartesian_sha256=digest(a.out/"outer-cartesian.npz"),inner_sha256=digest(a.out/"cut-cartesian.npz"))
    write(a.out/"readback.json",out);print(json.dumps(out),flush=True)

if __name__=="__main__":main()
