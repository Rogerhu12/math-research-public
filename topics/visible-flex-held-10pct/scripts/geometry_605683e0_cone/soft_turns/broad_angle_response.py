"""Compare true native responses to the physical core parameter and the negative-cone angle."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.sparse.linalg import splu

from broad_transport import read
from broad_true_tangent import native
from solve import write

def solve(source,seed,out):
    out.mkdir(parents=True,exist_ok=True)
    meta,x,y,p,sc,s,poly=read(seed);lam=meta["protection_homotopy"];angle=meta["intermediate_cone_angle"]
    center,jac,bc=native(source,seed,lam,angle);J=jac();lu=splu(J);m=meta["modes"]
    derivatives={};check={}
    for key in ("lambda","angle"):
        tests=[];solutions=[]
        for h in (2e-5,8e-6):
            F=[]
            for sign in (-1,1):
                l=lam+h*sign if key=="lambda" else lam;g=angle+h*sign if key=="angle" else angle
                file=out/(key+"-"+str(h)+"-"+str(sign)+".npy")
                subprocess.run([sys.executable,"-u",__file__,"--source",source,"--seed",seed,"--out",file,
                                "--lam",repr(l),"--angle",repr(g)],check=True)
                F.append(np.load(file,allow_pickle=False))
            rhs=(F[1]-F[0])/(2*h);d=lu.solve(-rhs)
            err=float(abs(J@d+rhs).max());tests.append(dict(step=h,relative_residual=err/max(1.,float(abs(rhs).max()))))
            if not np.isfinite(d).all() or tests[-1]["relative_residual"]>1e-6:raise ValueError("Unresolved native response")
            solutions.append(d)
        dif=float(abs(solutions[0]-solutions[1]).max()/max(1.,float(abs(solutions[-1]).max())))
        if dif>.003:raise ValueError("Inconsistent physical direction: "+str((key,dif)))
        derivatives[key]=solutions[-1];check[key]=dict(tests=tests,derivative_difference=dif)
    # Penalize the physical angular-curvature changes of the actual coefficient fields, with material arclength weights.
    w=np.empty(len(s));w[0]=.5*(s[1]-s[0]);w[-1]=.5*(s[-1]-s[-2]);w[1:-1]=.5*(s[2:]-s[:-2])
    freq=2*np.arange(1,m+1);factor=np.r_[1.,1+freq**2,1+freq**2,1+freq**2]
    def vector(d):
        v=d[:y.size].reshape(y.shape,order="F")
        physical=meta["requested_q"]*v*factor[:,None]*np.sqrt(w[None,:]/s[-1])
        controls=d[y.size+1:]*sc*(freq[1:]**2-1.)
        return physical.ravel(),controls
    u,cu=vector(derivatives["lambda"]);v,cv=vector(derivatives["angle"])
    def steer(a,b):
        slope=-float(a@b/(b@b))
        return dict(theta_prime=slope,relative_remaining=float(np.linalg.norm(a+slope*b)/np.linalg.norm(a)),
                    base=float(np.linalg.norm(a)),angle=float(np.linalg.norm(b)),cosine=float(a@b/np.linalg.norm(a)/np.linalg.norm(b)))
    combined=steer(np.r_[u,cu],np.r_[v,cv])
    row=dict(seed=meta["raw_sha256"],lambda_core=lam,cone_angle=angle,physical_radius=meta["physical_cut_radius"],
             physical_slope=meta["physical_cut_slope"],modes=m,equations=int(J.shape[0]),nonzeros=J.nnz,
             original_F=float(abs(center).max()),source_rms=meta["rms"],source_bc=float(abs(bc).max()),
             directions=check,angular_state_only=steer(u,v),higher_support_only=steer(cu,cv),combined=combined,
             unsteered_peak_derivative=float(derivatives["lambda"][y.size]),
             angle_peak_derivative=float(derivatives["angle"][y.size]))
    write(out/"steering.json",row);np.savez_compressed(out/"directions.npz",dlambda=derivatives["lambda"],dangle=derivatives["angle"],
          source=meta["raw_sha256"],lam=lam,angle=angle,x=x)
    print(json.dumps({"two_physical_directions":row}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--lam",type=float);p.add_argument("--angle",type=float);a=p.parse_args()
    if a.lam is None:solve(a.source,a.seed,a.out)
    else:np.save(a.out,native(a.source,a.seed,a.lam,a.angle)[0])
