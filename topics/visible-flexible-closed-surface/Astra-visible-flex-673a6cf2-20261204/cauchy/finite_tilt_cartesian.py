"""Correct an explicit two-end Cartesian development on one frozen target metric."""
from pathlib import Path
import argparse
import hashlib
import numpy as np
from scipy.linalg import lstsq
from scipy.interpolate import BSpline
from finite_tilt_height import A, B, Surface, physical_grid, physical, seed_module


def refine(coef, old, new):
    if new.modes < old.modes or new.spans % old.spans:
        raise ValueError("coarse space must be nested in refined space")
    table=coef[:-1].reshape(-1,old.modes+1)
    spline=BSpline(old.knots,np.pad(table,((3,3),(0,0))),5)
    for knot in np.unique(new.knots):
        if not np.any(abs(old.knots-knot)<1e-13):
            spline=spline.insert_knot(knot)
    table=np.pad(spline.c[3:-3],((0,0),(0,new.modes-old.modes)))
    return np.r_[table.ravel(),coef[-1]]


def solve(shape, coef, steps, nrad, nangle, curvature_limit=None, checkpoint=None):
    r,u=physical_grid(shape,nrad,nangle)
    cached=[shape.prepared(r,u,compact=True)]
    def field(c):
        if curvature_limit is None:
            return physical(shape,c,nrad,nangle,cached=cached,full=True)
        gram,cur=physical(shape,c,nrad,nangle,cached=cached,full=True,geometry=True)
        return np.r_[gram,.065*np.maximum(cur-(curvature_limit-.15),0.)]
    for it in range(steps+1):
        f=field(coef)
        obs=[physical(shape,coef,nr,na,geometry=curvature_limit is not None) for nr,na in [(141,57),(241,73)]]
        print("cartesian",shape.spans,shape.modes,it,"peak at two grids / gate",
              obs, "fit RMS",np.sqrt(np.mean(f*f)),flush=True)
        if it==steps:break
        jac=np.zeros((len(f),len(coef)))
        eps=1e-7
        for j in range(len(coef)):
            tmp=coef.copy()
            tmp[j]+=eps
            jac[:,j]=(field(tmp)-f)/eps
        weights=(1+(abs(f)/(np.sqrt(np.mean(f*f))+1e-12))**2)**.21
        jac*=weights[:,None]
        scale=np.maximum(1e-8,np.linalg.norm(jac,axis=0))
        damping=.017
        if len(coef) > 250:
            jac/=scale
            normal=jac.T@jac
            normal.flat[::len(coef)+1]+=damping**2
            rhs=jac.T@(-f*weights)
            d=np.linalg.solve(normal,rhs)/scale
        else:
            d=lstsq(np.vstack((jac/scale,damping*np.eye(len(coef)))),
                    np.r_[-f*weights,np.zeros(len(coef))],lapack_driver="gelsy")[0]/scale
        del jac
        for scale_step in 2.**(-np.arange(0,14 if curvature_limit is not None else 7)):
            candidate=coef+scale_step*d
            if np.mean(field(candidate)**2) >= np.mean(f*f):
                continue
            new=[physical(shape,candidate,nr,na,geometry=curvature_limit is not None)
                 for nr,na in [(141,57),(241,73)]]
            safe=curvature_limit is None or max(v[3] for v in new)<curvature_limit
            if safe and all(v[0] < old[0] for v,old in zip(new,obs)):
                coef=candidate
                if checkpoint is not None:
                    np.save(checkpoint,coef)
                break
        else:
            print("no accepted physical step",flush=True)
            break
    return coef


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--angle",type=float,default=.148)
    p.add_argument("--arch-height",type=float)
    p.add_argument("--curvature-limit",type=float)
    p.add_argument("--steps",nargs=2,type=int,default=[5,4])
    p.add_argument("--initial",type=Path)
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    donor,digest=seed_module()
    old=Surface(args.angle,8,6,donor,args.arch_height)
    coef=np.load(args.initial) if args.initial else np.zeros(old.n)
    print("seed SHA",digest,"input coefficients",hashlib.sha256(coef.tobytes()).hexdigest())
    coef=solve(old,coef,args.steps[0],53,25,args.curvature_limit)
    new=Surface(args.angle,16,10,donor,args.arch_height)
    coef=refine(coef,old,new)
    coef=solve(new,coef,args.steps[1],77,39,args.curvature_limit)
    print("final physical evaluations", [physical(new,coef,nr,nu,geometry=True) for nr,nu in
          [(181,65),(361,97),(721,129)]],"coefficients SHA256",hashlib.sha256(coef.tobytes()).hexdigest(),flush=True)
    if args.output:np.save(args.output,coef)


if __name__=="__main__":
    main()
