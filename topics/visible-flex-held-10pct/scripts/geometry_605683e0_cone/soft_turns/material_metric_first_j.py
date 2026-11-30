"""Verify material ring state and true core parameter Jacobians after physical angular transfer."""
import argparse
import json
from pathlib import Path

import numpy as np
from material_metric_flow import initial_transfer,problem
from solve import write


def main(a):
    a.out.mkdir(parents=True);r=json.loads((a.seed/"summary.json").read_text())
    obj,flow=problem(a.source,r,a.modes,max(216,12*a.modes));x,y,p,transfer=initial_transfer(a.source,a.seed,r,obj)
    rng=np.random.default_rng(298539);ix=np.unique(np.linspace(0,len(x)-1,19).astype(int))
    s=obj.chart(x[ix],p[0])[0];Y=y[:,ix]
    V,J,K=flow.apply(s,Y,p,True);tests=[]
    for k in ("state","parameter"):
        dy=rng.standard_normal(Y.shape) if k=="state" else np.zeros_like(Y)
        dp=rng.standard_normal(p.shape) if k=="parameter" else np.zeros_like(p)
        if k=="parameter":dp[0]*=.2
        direction=np.einsum("ijn,jn->in",J,dy)+np.einsum("ikn,k->in",K,dp)
        for h in (1e-6,3e-7):
            A=flow.apply(s,Y+h*dy,p+h*dp)[0];B=flow.apply(s,Y-h*dy,p-h*dp)[0]
            err=float(abs((A-B)/(2*h)-direction).max()/max(1.,float(abs(direction).max())))
            tests.append(dict(variable=k,h=h,relative=err))
        if tests[-1]["relative"]>1e-4:raise ValueError("The full implicit derivative did not replay: "+str(tests))
    row=dict(source=r["raw_sha256"],modes=a.modes,transfer=transfer,tests=tests,
             true_mean_velocity=[float(V[-1].min()),float(V[-1].max())],physical_chart_warp=0.)
    write(a.out/"material-u-first-J.json",row)
    np.savez_compressed(a.out/"material-u-warm.npz",x=x,y=y,p=p,pscale=obj.pscale,source=r["raw_sha256"])
    print(json.dumps({"genuine_material_u_implicit_jacobian":row}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("source","seed","out"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--modes",type=int,required=True);main(p.parse_args())
