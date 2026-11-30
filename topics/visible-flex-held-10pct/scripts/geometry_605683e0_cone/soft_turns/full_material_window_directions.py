"""Measure and continue the five genuine core and meridian controls of a restored nonlinear shoulder and disk."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.sparse.linalg import splu

import broad_transport as warm
import free_gap_protection as fixed
import late_true_window as window
from frozen_protection import native
from solve import digest,write


def local(a):
    r,x,y,p,sc,_,_=warm.read(a.restart);lam=r["protection_homotopy"]
    prior=a.prior or a.out.parent/("four-"+r["raw_sha256"][:14])
    if not (prior/"direction-ready").is_file() and not (prior/"fixed-direction.npz").is_file():
        subprocess.run([sys.executable,"-u",window.__file__,"--source",a.source,"--restart",a.restart,"--out",prior,"--derive"],check=True)
    with np.load(prior/"fixed-direction.npz",allow_pickle=False) as z:
        if z["source"].item()!=r["raw_sha256"] or not np.array_equal(z["x"],x) or z["lam"].item()!=lam:
            raise ValueError("Different accepted physical field or mesh for the first four tangents")
        L,G,S,K=(z[n+"_tangent"].copy() for n in ("lambda","gap","width","curvature"))
    vals={"transition":r["broad_outer_transition"],"angle":r["intermediate_cone_angle"]}
    a.out.mkdir(parents=True,exist_ok=False);F,fj=native(a.source,a.restart,lam);J=fj();lu=splu(J)
    extra={};checks={}
    for n,val in vals.items():
        ds=[]
        for h in (2e-5,8e-6):
            samples=[]
            for sg in (-1,1):
                path=a.out/f"{n}-{h}-{sg}.npy"
                subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--restart",a.restart,"--out",path,
                                "--sample",n,"--value",repr(val+sg*h)],check=True)
                ff=np.load(path,allow_pickle=False)
                if ff.shape!=F.shape or not np.isfinite(ff).all():raise ValueError("Invalid physical sample")
                samples.append(ff)
            rhs=(samples[1]-samples[0])/(2*h);v=lu.solve(-rhs)
            err=float(abs(J@v+rhs).max()/max(1.,abs(rhs).max()))
            if err>1e-6:raise ArithmeticError("New physical column failed the original complete Jacobian")
            ds.append(v)
        check=float(abs(ds[1]-ds[0]).max()/max(1.,abs(ds[1]).max()))
        if check>.004:raise ArithmeticError("Two centered physical perturbations disagree")
        extra[n]=ds[1];checks[n]=check
    cols=[G,S,K,extra["transition"],extra["angle"]]
    def weight(v):
        return np.r_[(v[:y.size].reshape(y.shape,order="F")/(1+abs(y))/np.sqrt(x.size)).ravel(),v[y.size:]/(1+abs(p))]
    M=np.stack(list(map(weight,cols)),axis=1);left=weight(L);options={}
    for name,indices in (("previous",[0,1,2]),("same_meridian",[0,1,2,3]),("angle_only_extra",[0,1,2,4]),("all",[0,1,2,3,4])):
        solution,_,rank,singular=np.linalg.lstsq(M[:,indices],-left,rcond=3e-12)
        rates=np.zeros(5);rates[indices]=solution
        if not np.isfinite(rates).all():raise FloatingPointError("Nonfinite true physical rates")
        options[name]=dict(norm=float(np.linalg.norm(left+M@rates)),rates=rates.tolist(),rank=int(rank),spectrum=singular.tolist())
    chosen="all" if options["all"]["norm"]<.85*options["same_meridian"]["norm"] else "same_meridian"
    selected=options[chosen];rates=np.array(selected["rates"])
    opts=["selected_rate","selected_width_rate","selected_curvature_rate","selected_transition_rate","selected_angle_rate"]
    out=dict(seed=r["raw_sha256"],lambda_core=lam,old_G=r["frozen_core_gap"],old_k=r["target_curvature"],old_S=r["material_halfwidth"],
             old_b=vals["transition"],old_gamma=vals["angle"],F=float(abs(F).max()),dimension=len(F),original_four_sha256=digest(prior/"fixed-direction.npz"),
             derivative_checks=checks,actual_responses=options,selection=chosen,relative_to_previous=selected["norm"]/options["previous"]["norm"],
             **dict(zip(opts,rates.tolist())))
    np.savez_compressed(a.out/"fixed-direction.npz",source=r["raw_sha256"],x=x,lam=lam,scale=sc,
                        du=L+sum(v*c for v,c in zip(cols,rates)),lambda_tangent=L,gap_tangent=G,width_tangent=S,curvature_tangent=K,
                        transition_tangent=extra["transition"],angle_tangent=extra["angle"])
    write(a.out/"fixed-direction.json",out);(a.out/"direction-ready").write_text(r["raw_sha256"]+"\n")
    print(json.dumps({"actual_full_window_directions":out}),flush=True)


def branch(a):
    a.out.mkdir(parents=True,exist_ok=False);seed=prev=a.initial;h=.016;last=0
    for i in range(1,90):
        r=fixed.read(prev);lam=r["protection_homotopy"]
        if lam==1.:break
        direction=a.out/("direction-"+r["raw_sha256"][:14])
        if not (direction/"direction-ready").is_file():
            args=[sys.executable,"-u",__file__,"--source",a.source,"--restart",prev,"--out",direction,"--derive"]
            if i==1:args+=["--prior",a.prior]
            subprocess.run(args,check=True)
        d=json.loads((direction/"fixed-direction.json").read_text())
        if i==1 and d["relative_to_previous"]>.97:
            raise RuntimeError("The added true directions do not improve the ongoing branch")
        dl=min(h,1-lam)
        S=r["material_halfwidth"]+dl*d["selected_width_rate"]
        k=r["target_curvature"]+dl*d["selected_curvature_rate"]
        b=r["broad_outer_transition"]+dl*d["selected_transition_rate"]
        target=1. if dl==1-lam else lam+dl;dest=a.out/f"step-{i:03d}"
        if 0<S<np.pi/2 and 0<b<np.pi/2-S and 0<k*S<np.pi/2:
            code=subprocess.run([sys.executable,"-u",fixed.__file__,"--source",a.source,"--restart",prev,
                "--freeze",seed,"--out",dest,"--direction",direction,"--lam",repr(target)]).returncode
            if code==22:raise RuntimeError("Unexpected complete original solver exception")
            if code==0 and (dest/"controlled-ready").is_file():
                out=fixed.read(dest)
                print(json.dumps({"true_window_return":{n:out[n] for n in ("protection_homotopy","frozen_core_gap","material_halfwidth","target_curvature","broad_outer_transition","intermediate_cone_angle","peak","rms","raw_sha256")}}),flush=True)
                prev=dest;last=i;h=min(.06,1.5*h);continue
        h/=2
        if h<.00024:raise RuntimeError("The complete independently steered branch stopped at "+str(lam))
    if fixed.read(prev)["protection_homotopy"]!=1.:raise RuntimeError("Not fully protected")
    final=prev;m=fixed.read(prev)["modes"]
    for j,n in enumerate((m,m+1,m+3),1):
        dest=a.out/f"step-{last+j:03d}"
        subprocess.run([sys.executable,"-u",str(Path(__file__).with_name("frozen_physical_gap.py")),
                "--source",a.source,"--freeze",final,"--restart",prev,"--out",dest,"--modes",str(n),"--tol","2e-7"],check=True)
        (dest/"controlled-ready").write_text(fixed.read(dest)["raw_sha256"]+"\n");prev=dest


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ("source","out"):parser.add_argument("--"+n,type=Path,required=True)
    for n in ("initial","restart","prior"):parser.add_argument("--"+n,type=Path)
    parser.add_argument("--sample",choices=["transition","angle"]);parser.add_argument("--value",type=float);parser.add_argument("--derive",action="store_true");a=parser.parse_args()
    if a.sample:np.save(a.out,native(a.source,a.restart,fixed.read(a.restart)["protection_homotopy"],**{a.sample:a.value})[0])
    elif a.derive:local(a)
    else:branch(a)
