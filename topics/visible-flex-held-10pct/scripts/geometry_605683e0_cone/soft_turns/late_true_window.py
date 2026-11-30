"""Measure the true support, protected material width and circular-curvature directions independently on the same fixed meridian."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np
from scipy.sparse.linalg import splu

import broad_transport as warm
import free_gap_protection as previous
from frozen_protection import native
from solve import digest,write


def marker_budget(G,S,k):
    L=np.pi/2;U=L-S
    if not (0<S<L and k>0 and 0<k*S<L):return None
    Xs=np.sin(k*S)/k;Ys=(1-np.cos(k*S))/k;d=G-Xs+Ys
    if d*d>2*U**2:return None
    O=1/k-Ys-(np.sqrt(2*U*U-d*d)-d)/2
    if O<=0:return None
    w=np.linspace(.1,2*S-.012,1025);angle=2*S-.01-w
    held=2*O*np.sin(k*angle/2)-2e-6;diam=2*np.sin(k*w/2)/k
    v=np.minimum(10*held,5*diam);j=int(np.argmax(v))
    return dict(core_if_exact_G=G,halfwidth=S,curvature=k,phase=angle[j],material_window=w[j],diam_budget=v[j])


def derivative(a):
    r,x,y,p,sc,s,_=warm.read(a.restart);l=r["protection_homotopy"];g=r["frozen_core_gap"]
    S=r["material_halfwidth"];k=r["target_curvature"];a.out.mkdir(parents=True,exist_ok=False)
    src=a.prior
    if src is None or json.loads((src/"fixed-direction.json").read_text())["seed"]!=r["raw_sha256"]:
        src=a.out.parent/("two-"+r["raw_sha256"][:14])
        if not (src/"direction-ready").is_file():
            subprocess.run([sys.executable,"-u",previous.__file__,"--source",a.source,"--restart",a.restart,
                 "--out",src,"--differentiate"],check=True)
    with np.load(src/"fixed-direction.npz",allow_pickle=False) as z:
        if z["source"].item()!=r["raw_sha256"] or not np.array_equal(z["x"],x):raise ValueError("Wrong full G tangent")
        L,G=z["lambda_tangent"].copy(),z["gap_tangent"].copy()
    F,jac=native(a.source,a.restart,l);J=jac();lu=splu(J);extra=[];errors=[]
    for name,v in (("width",S),("curvature",k)):
        cols=[]
        for h in (2e-5,8e-6):
            f=[]
            for sign in (-1,1):
                path=a.out/f"F-{name}-{h}-{sign}.npy"
                subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--restart",a.restart,"--out",path,
                                "--sample",name,"--value",repr(v+sign*h)],check=True)
                f.append(np.load(path,allow_pickle=False))
            rhs=(f[1]-f[0])/(2*h);du=lu.solve(-rhs)
            if abs(J@du+rhs).max()>1e-6*max(1.,abs(rhs).max()):raise ArithmeticError("Unresolved full angular shape tangent")
            cols.append(du)
        error=float(abs(cols[1]-cols[0]).max()/max(1.,abs(cols[1]).max()))
        if error>.004:raise ArithmeticError("The two physical shape tangent derivatives disagree")
        errors.append(error);extra.append(cols[1])
    def scale(v):
        return np.r_[(v[:y.size].reshape(y.shape,order="F")/(1+abs(y))/np.sqrt(x.size)).ravel(),v[y.size:]/(1+abs(p))]
    ll=scale(L);matrix=np.stack([scale(v) for v in [G,*extra]],axis=1)
    options={}
    for name,indices in (("gap",(0,)),("gap_width",(0,1)),("gap_curvature",(0,2)),("all",(0,1,2))):
        sub=matrix[:,indices];rr,sums,rank,sing=np.linalg.lstsq(sub,-ll,rcond=3e-12);rate=np.zeros(3);rate[list(indices)]=rr
        h=min(.012,1-l);design=marker_budget(g+h*rate[0],S+h*rate[1],k+h*rate[2])
        options[name]=dict(rate=rate.tolist(),residual=float(np.linalg.norm(ll+matrix@rate)),singular=sing.tolist(),
                           predicted_local_exact_window_budget=design)
    base=options["gap"]["residual"]
    # Choose by the *local* complete physical tangent. The marker budget is reported at that
    # point. No lower or upper G value is imposed by extending a short tangent to lambda=1.
    choice=min(options,key=lambda n:options[n]["residual"]);selected=options[choice]
    rate=np.asarray(selected["rate"]);v=L+rate[0]*G+rate[1]*extra[0]+rate[2]*extra[1]
    out=dict(seed=r["raw_sha256"],lambda_core=l,gap=g,old_width=S,old_curvature=k,F=float(abs(F).max()),
          peak=r["peak"],dimensions=len(F),shape_derivative_crosschecks=errors,real_raw_controls=options,
          selected=choice,selected_rate=rate[0],selected_width_rate=rate[1],selected_curvature_rate=rate[2],
          relative_to_gap_only=selected["residual"]/base,starting_budget_if_exact=marker_budget(g,S,k),
          source_two_tangents=digest(src/"fixed-direction.npz"))
    np.savez_compressed(a.out/"fixed-direction.npz",source=r["raw_sha256"],x=x,lam=l,scale=sc,du=v,
                        lambda_tangent=L,gap_tangent=G,width_tangent=extra[0],curvature_tangent=extra[1])
    write(a.out/"fixed-direction.json",out);(a.out/"direction-ready").write_text(r["raw_sha256"]+"\n")
    print(json.dumps({"true_window_width_curvature_response":out}),flush=True)


def branch(a):
    a.out.mkdir(parents=True,exist_ok=False);seed=prior=a.initial;h=.012
    for i in range(1,70):
        r=previous.read(prior);l=r["protection_homotopy"]
        if l==1.:return
        dd=a.out/("direction-"+r["raw_sha256"][:14])
        if i==1 and a.first_direction and not dd.exists():
            saved=json.loads((a.first_direction/"fixed-direction.json").read_text())
            with np.load(a.first_direction/"fixed-direction.npz",allow_pickle=False) as cert:
                if saved["seed"]!=r["raw_sha256"] or cert["source"].item()!=saved["seed"] or not np.array_equal(cert["x"],warm.read(prior)[1]):
                    raise ValueError("Recovered complete material-window tangent has a different physical source")
            dd.mkdir();shutil.copy2(a.first_direction/"fixed-direction.json",dd/"fixed-direction.json");shutil.copy2(a.first_direction/"fixed-direction.npz",dd/"fixed-direction.npz")
            (dd/"direction-ready").write_text(saved["seed"]+"\n")
        if not (dd/"direction-ready").exists():
            args=[sys.executable,"-u",__file__,"--source",a.source,"--restart",prior,"--out",dd,"--derive"]
            if i==1 and a.prior:args+=["--prior",a.prior]
            subprocess.run(args,check=True)
        d=json.loads((dd/"fixed-direction.json").read_text())
        if i==1 and d["relative_to_gap_only"]>.9:raise RuntimeError("The genuine new window directions have no substantial gain over the ongoing support path")
        dl=min(h,1-l);b=marker_budget(r["frozen_core_gap"]+d["selected_rate"]*dl,r["material_halfwidth"]+d["selected_width_rate"]*dl,
                                     r["target_curvature"]+d["selected_curvature_rate"]*dl)
        if b is None or b["halfwidth"]+r["broad_outer_transition"]>=np.pi/2:
            h/=2
            if h<.0003:raise RuntimeError("Local physical window left the real circular construction")
            continue
        dest=a.out/f"step-{i:03d}"
        args=[sys.executable,"-u",previous.__file__,"--source",a.source,"--restart",prior,"--freeze",seed,
              "--out",dest,"--lam",repr(l+dl),"--direction",dd]
        status=subprocess.run(args).returncode
        if status==22:raise RuntimeError("Unexpected true physical window implementation error")
        if status or not (dest/"controlled-ready").exists():
            h/=2
            if h<.0003:raise RuntimeError("The physical circular-window path stopped at "+str(l))
        else:
            got=previous.read(dest);print(json.dumps({"actual_changed_window":dict(lambda_core=got["protection_homotopy"],
              G=got["frozen_core_gap"],S=got["material_halfwidth"],k=got["target_curvature"],raw=got["raw_sha256"],
              budget_if_exact=b)}),flush=True)
            prior=dest;h=min(.07,1.5*h)
    raise RuntimeError("Finite complete physical window stages exhausted")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","out"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("initial","restart","prior"):p.add_argument("--"+k,type=Path)
    p.add_argument("--sample",choices=("width","curvature"));p.add_argument("--value",type=float)
    p.add_argument("--first-direction",type=Path);p.add_argument("--derive",action="store_true");a=p.parse_args()
    if a.sample is not None:
        r=previous.read(a.restart);np.save(a.out,native(a.source,a.restart,r["protection_homotopy"],**{a.sample:a.value})[0])
    elif a.derive:derivative(a)
    else:branch(a)
