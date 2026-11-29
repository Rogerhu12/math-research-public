"""Solve physical active inequalities in the metric induced by all first-jet rows.

Keeps the archived small-XYZ object's grids, source and result replayable.
The Euclidean active-cone step is replaced by a curvature-constrained step
measured in the damped full signed-Gram Jacobian norm. No large normal matrix.
"""
import argparse
import hashlib
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded,LinAlgError
from scipy.optimize import minimize
ROOT=Path(__file__).resolve().parent

def directions(train,tr,x,A,v,o,shared):
    """Obtain the primal step with an overlap-aware physical preconditioner."""
    opts=argparse.Namespace(sw=.012,kw=o.kw,kappa=8.35,support=.20,peak_weight=o.peak_weight)
    H,g,_=shared.normal_system(train,x,tr,opts)
    sc=1/np.sqrt(np.maximum(H[0],1e-12));nn=len(sc)
    for j in range(len(H)):H[j,:nn-j]*=sc[j:]*sc[:nn-j]
    diag=H[0].copy();rows=A*sc
    for reg in (o.ridge,o.ridge*10,o.ridge*.1):
        H[0]=diag+reg
        try:chol=cholesky_banded(H,lower=True,check_finite=False)
        except LinAlgError:continue
        base=cho_solve_banded((chol,True),-sc*g,check_finite=False)
        inverse=cho_solve_banded((chol,True),rows.T,check_finite=False)
        K=rows@inverse
        scale=1/np.sqrt(np.maximum(K.diagonal(),1e-30))
        K*=scale[:,None]*scale[None,:]
        for amount in (1.,0.):
            b=base*amount
            rhs=(v-rows@b)*scale
            def objective(alpha):
                z=K@alpha+o.soft*alpha
                return .5*alpha@z+rhs@alpha,z+rhs
            sol=minimize(objective,np.zeros(len(rhs)),jac=True,bounds=[(0,None)]*len(rhs),method="L-BFGS-B",
                         options=dict(maxiter=850,ftol=1e-21,gtol=1e-12,maxls=35))
            yield sc*(b-inverse@(scale*sol.x))
        yield sc*base

def run(o):
    path=ROOT/"3f95_strong_small_xyz.py";raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!="ae2892077ef6c4f1af2afe92d6cffb9f72a242f1fda0d79c052a46b26b1c3327":
        raise ValueError("Registered physical evaluator changed")
    s=raw.decode();start=s.index("        A*=scale\n");end=s.index("        if best is None:break\n        x=best[1]",start)
    s=s[:start]+"""        best=None
        for dx in directions(train,tr,x,A,v,o,shared):
            for fraction in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                z=x+fraction*dx;observed=observe(z);new=max(y["gram"] for y in observed)
                if new<pk*(1-1e-7) and max(y["kappa"] for y in observed)<o.ceiling and min(y["minimumSupport"] for y in observed)>.14:
                    if best is None or new<best[0]:best=new,z
            if best is not None and best[0]<.995*pk:break
"""+s[end:]
    # Add both original-profile active neighborhoods and independent knots.
    s=s.replace("nt=(172 if check else 133);nu=(157 if check else 119)",
                "nt=(177 if check else 139);nu=(171 if check else 132)")
    s=s.replace("t=np.unique(np.r_[np.linspace(a,b,len(old)+2)",
                "t=np.unique(np.r_[(.05+(.045/31)*(np.arange(31)+(.423 if check else .159))),np.linspace(a,b,len(old)+2)")
    s=s.replace("u=np.unique(np.r_[0.,half,(np.arange(nu)",
                "u=np.unique(np.r_[np.linspace(0,.065,19),0.,half,(np.arange(nu)")
    env=dict(__name__="metric_conditioned_solver",__file__=str(Path(__file__)),directions=directions)
    exec(compile(s,str(path),"exec"),env);env["run"](o)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","frozen","seed","previous","out"):p.add_argument(n,type=Path)
    p.add_argument("--bands",type=int,nargs="+",default=[0,1,2,3,4,5,6,7,8,9,10,12,15,21,32,43,54,65,72,80])
    p.add_argument("--spans",type=int,default=20);p.add_argument("--steps",type=int,default=8)
    p.add_argument("--factor",type=float,default=.94);p.add_argument("--ridge",type=float,default=.0001)
    p.add_argument("--kw",type=float,default=.009);p.add_argument("--peak-weight",type=float,default=14.)
    p.add_argument("--soft",type=float,default=.0001);p.add_argument("--ceiling",type=float,default=8.64)
    p.add_argument("--length-rows",action="store_true")
    p.set_defaults(freq_scale=25.)
    run(p.parse_args())
