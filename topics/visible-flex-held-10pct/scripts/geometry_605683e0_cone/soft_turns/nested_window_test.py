"""Recover the full original F/J at zero additional flattening and measure the newly localized exact-circle direction."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.sparse.linalg import splu

from actual_equator_marker_budget import calculate
from broad_transport import read
from frozen_protection import native
from metric_ring_test import geometry
from nested_material_circle import finish,reference,install
from solve import write


def experiment(a):
    r,x,y,p,sc,_,_=read(a.seed);anchor=reference(r);l=anchor["lam"];g=anchor["G"];k=anchor["k"]
    a.out.mkdir(parents=True,exist_ok=False)
    _,obj,_,_,_=geometry(a.source,a.seed);old=obj._core
    u=np.arange(8192)*2*np.pi/8192;base=old.evaluate(u);candidates=[]
    for S in (.6,.62,.64,.66,.68,.7,.72):
        b=min(.16,anchor["S"]-S-.003)
        if b<=.035:continue
        try:
            actual=finish(old,anchor,1.,g,S,b,k);f=actual.evaluate(u)
            new,_,_=calculate(actual,k,S,4096,1024)
            error=float(max(abs(actual.evaluate(np.linspace(np.pi/2-S,np.pi/2+S,513))["kappa"]-k)))
            if error>1e-11:raise ArithmeticError("The newly exact circle has nonconstant physical curvature")
            candidates.append(dict(S=S,b=b,budget=new["design_D_if_exact_marker_and_true_reach"],support=new,arc_error=error,
                  displacement=[float(np.linalg.norm(f[n]-base[n],axis=1).max()) for n in ("F","Ft","Ftt")],
                  sampled_curvature=[float(f["kappa"].min()),float(f["kappa"].max())]))
        except FloatingPointError as exc:candidates.append(dict(S=S,b=b,invalid=str(exc)))
    viable=[w for w in candidates if w.get("budget",0)>3.19]
    if not viable:raise RuntimeError("None of the measured true shortened materials retains a design margin: "+repr(candidates))
    choice=viable[0];S,b=choice["S"],choice["b"]
    first,ff=native(a.source,a.seed,l);Jold=ff();Jold.sort_indices()
    oldcurve=finish(old,anchor,l,g,S,b,k).evaluate(u)
    e=[float(np.linalg.norm(oldcurve[n]-base[n],axis=1).max()) for n in ("F","Ft","Ftt")]
    install(anchor);rest,jj=native(a.source,a.seed,l,width=S,transition=b);J=jj();J.sort_indices()
    if not np.array_equal(J.indptr,Jold.indptr) or not np.array_equal(J.indices,Jold.indices):
        raise ValueError("The native full physical Jacobian sparsity changed at zero extra protection")
    df=float(abs(rest-first).max());dj=float(abs(J.data-Jold.data).max()/max(1.,abs(Jold.data).max()))
    if max(e)>3e-10 or df>1e-9 or dj>2e-8:
        raise ValueError("The old full physical return did not reproduce on the new true chart: "+repr([e,df,dj]))
    baseline=dict(seed=r["raw_sha256"],chosen=choice,all_candidates=candidates,zero_recovery_xyz=e,zero_recovery_F=df,zero_recovery_J=dj)
    write(a.out/"actual-zero-localized-chart.json",baseline);print(json.dumps({"verified_short_zero":baseline}),flush=True)
    lu=splu(J);rows={};directions={}
    for name in ("old_lam","local_lam","local_gap"):
        ds=[]
        for h in (2e-5,8e-6):
            vals=[]
            for sign in (-1,1):
                path=a.out/f"{name}-{h}-{sign}.npy"
                subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--seed",a.seed,"--out",path,
                    "--sample",name,"--delta="+repr(sign*h),"--width",repr(S),"--transition",repr(b)],check=True)
                vals.append(np.load(path,allow_pickle=False))
            rhs=(vals[1]-vals[0])/(2*h);v=lu.solve(-rhs)
            if abs(J@v+rhs).max()>1e-6*max(1.,abs(rhs).max()):raise ValueError("The native complete tangent residual did not vanish")
            ds.append(v)
        drift=float(abs(ds[0]-ds[1]).max()/max(1.,abs(ds[1]).max()))
        if drift>.006:raise ValueError("Differences disagree on the measured physical direction")
        rows[name]=dict(drift=drift);directions[name]=ds[1]
    def norm(v):
        return np.r_[(v[:y.size].reshape(y.shape,order="F")/(1+abs(y))/np.sqrt(x.size)).ravel(),v[y.size:]/(1+abs(p))]
    left=norm(directions["local_lam"]);gg=norm(directions["local_gap"]);rate=-float(left@gg/(gg@gg))
    raw=r["raw_sha256"]
    out=dict(seed=raw,lambda_core=l,old_G=g,whole_form=len(first),candidate_curves=candidates,chosen_width=S,chosen_transition=b,
             original_F_max=float(abs(first).max()),zero_recovery_xyz=e,zero_recovery_F=df,zero_recovery_J=dj,
             derivative_checks=rows,old_lambda_norm=float(np.linalg.norm(norm(directions["old_lam"]))),localized_lambda_norm=float(np.linalg.norm(left)),
             same_true_gap_adjusted_norm=float(np.linalg.norm(left+rate*gg)),selected_rate=rate,nested_window_anchor=anchor,
             scope="The exact short plane curve is real. The unforced spatial shoulder and regular cap are known only at the parent protection until the native continuation passes.")
    write(a.out/"fixed-direction.json",out);np.savez_compressed(a.out/"fixed-direction.npz",source=raw,x=x,lam=l,scale=sc,
          lambda_tangent=directions["local_lam"],gap_tangent=directions["local_gap"],du=directions["local_lam"]+rate*directions["local_gap"])
    (a.out/"direction-ready").write_text(raw+"\n");print(json.dumps({"short_true_circle_response":out}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("source","seed","out"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--sample",choices=("old_lam","local_lam","local_gap"));p.add_argument("--width",type=float)
    p.add_argument("--transition",type=float);p.add_argument("--delta",type=float);a=p.parse_args()
    if a.sample:
        r,*_=read(a.seed);v=r["protection_homotopy"];g=r["frozen_core_gap"];kw={}
        if a.sample!="old_lam":
            install(reference(r));kw=dict(width=a.width,transition=a.transition)
        if a.sample=="local_gap":g+=a.delta
        else:v+=a.delta
        np.save(a.out,native(a.source,a.seed,v,gap=g,**kw)[0])
    else:experiment(a)
