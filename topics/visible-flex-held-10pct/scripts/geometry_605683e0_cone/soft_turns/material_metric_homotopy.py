"""Trace the complete fixed-mesh collocation residual from the verified seed to zero on the true metric."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.integrate._bvp import prepare_sys
from scipy.sparse.linalg import splu

from material_metric_flow import problem
from material_metric_global import system
from solve import write


def main(a):
    a.out.mkdir(parents=True,exist_ok=False);row=json.loads((a.seed/"summary.json").read_text())
    m=a.modes;obj,ops=problem(a.source,row,m,max(216,12*m));cap,fun,jac,bc,bcjac=system(obj,ops)
    with np.load(a.warm/"material-u-warm.npz",allow_pickle=False) as z:
        x,y,p=[z[k].copy() for k in ("x","y","p")]
        if z["source"].item()!=row["raw_sha256"] or not np.array_equal(z["pscale"],obj.pscale):raise ValueError("Wrong complete starting coordinates")
    h=np.diff(x);col,JJ=prepare_sys(obj.n,len(x),m,fun,bc,jac,bcjac,x,h)
    def data(Y,P,need_J=False):
        cr,ym,fn,fm=col(Y,P);b=bc(Y[:,0],Y[:,-1],P);F=np.r_[cr.ravel(order="F"),b]
        return F,(JJ(Y,P,ym,fn,fm,b) if need_J else None),fm
    F0,J0,fm0=data(y,p,True);factor=splu(J0)
    w=np.r_[(1/(h[None,:]*(1+abs(fm0)))).ravel(order="F"),np.ones(obj.n+m)]
    dim=y.size
    def split(d):return d[:dim].reshape(y.shape,order="F"),d[dim:]
    def score(v):
        u=w*v
        # Equal standing for the entire normalized spatial residual and original physical boundary.
        return max(float(np.sqrt(np.mean(u[:-(obj.n+m)]**2))),float(abs(u[-(obj.n+m):]).max()))
    rng=np.random.default_rng(24751);d=rng.standard_normal(len(F0));dy,dp=split(d);dp*=.1
    checks=[];target=J0@np.r_[dy.ravel(order="F"),dp]
    for z in (4e-7,1.2e-7):
        hi=data(y+z*dy,p+z*dp)[0];lo=data(y-z*dy,p-z*dp)[0];actual=(hi-lo)/(2*z)
        err=abs(actual-target);checks.append(dict(h=z,space=float(err[:-(m+obj.n)].max()/max(1.,float(abs(target[:-(m+obj.n)]).max()))),
                     boundary=float(err[-(m+obj.n):].max()/max(1.,float(abs(target[-(m+obj.n):]).max())))))
    if max(checks[-1]["space"],checks[-1]["boundary"])>5e-5:raise ValueError("Complete physical sparse Jacobian failed "+repr(checks))
    info=dict(seed=row["raw_sha256"],equations=len(F0),nnz=J0.nnz,M=m,nodes=len(x),initial_F=float(abs(F0).max()),
              initial_weighted=float(abs(w*F0).max()),score=score(F0),checks=checks)
    write(a.out/"actual-full-FJ.json",info);print(json.dumps({"source_complete_FJ":info}),flush=True)
    at=0.;step=.07;attempts=[];count=0
    def root_try(v,Y,P,J):
        forced=(1-v)*F0;start=score(data(Y,P)[0]-forced)
        traces=[];best=(start,Y,P);last_j=J
        for it in range(18):
            F,JJ0,_=data(Y,P,need_J=(it>0));A=last_j if JJ0 is None else JJ0
            residual=F-forced;measure=score(residual);largest=float(abs(w*residual).max())
            if largest<max(1e-9,min(8e-8,2e-6*(v-at))):
                return Y,P,A,traces,True
            try:lu=splu(A);du=lu.solve(-residual)
            except RuntimeError:break
            dy,dp=split(du);choice=None;tests=[]
            for power in range(20):
                alpha=2.**(-power);yy=Y+alpha*dy;pp=P+alpha*dp
                try:rf=data(yy,pp)[0]-forced
                except (FloatingPointError,ValueError,np.linalg.LinAlgError) as ex:
                    tests.append([alpha,str(ex)[:150]]);continue
                val=score(rf);tests.append([alpha,val])
                if val<measure*(1.-.005*alpha):
                    choice=(yy,pp,val,alpha);break
            traces.append(dict(before=measure,largest=largest,backtracking=tests))
            if choice is None:break
            Y,P,val,alpha=choice
            if val<best[0]:best=(val,Y,P)
            print(json.dumps(dict(artificial_source_fraction=1-v,actual_newton=it,weighted=val,alpha=alpha)),flush=True)
        return best[1],best[2],last_j,traces,False
    while at<1. and count<65:
        count+=1;v=min(1.,at+step)
        Y,P,newJ,trace,ok=root_try(v,y.copy(),p.copy(),J0)
        report=dict(at=at,target=v,accepted=ok,iterations=len(trace),trace=trace)
        attempts.append(report);write(a.out/"progress.json",attempts)
        if not ok:
            step*=.5
            if step<.0008:raise RuntimeError("Source-forcing continuation stopped at "+str(at))
            continue
        y,p=Y,P;at=v
        original,J0,_=data(y,p,True)
        dest=a.out/f"accepted-{count:03d}";dest.mkdir()
        np.savez_compressed(dest/"state.npz",x=x,y=y,p=p,pscale=obj.pscale,sigma=at,source=row["raw_sha256"])
        brief=dict(seed=row["raw_sha256"],sigma=at,unforced=(at==1.),original_F=float(abs(original).max()),
                   remaining=1-at,actual_forced_error=float(abs(w*(original-(1-at)*F0)).max()),
                   highest_shape_amplitude=float(obj.support_amplitude),equations=len(F0))
        write(dest/"stage.json",brief);(dest/"stage-ready").write_text(str(at)+"\n");print(json.dumps({"complete_residual_stage":brief}),flush=True)
        step=min(.22,1.55*step)
    if at!=1.:raise RuntimeError("No full unforced finite fixed-mesh return")
    run=[sys.executable,"-u",str(Path(__file__).with_name("material_metric_global.py")),"--source",a.source,"--seed",a.seed,
         "--warm",a.warm,"--collocation-warm",dest/"state.npz","--modes",str(m),"--out",a.out/"unforced-BVP"]
    subprocess.run(run,check=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","seed","out","warm"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--modes",type=int,required=True);main(p.parse_args())
