"""Smooth full-shape updates fitted to the whole normalized E,F tensor on two grids."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve

sp=importlib.util.spec_from_file_location("free_shape",Path(__file__).with_name("3f95_short_waist_free_parallel_shapes.py"))
F=importlib.util.module_from_spec(sp)
sp.loader.exec_module(F)
R,S,M,T=F.R,F.S,F.M,F.T


def bending(n,k):
    # Clamped, componentwise Sobolev cost. The final normalization and actual
    # curvatures are evaluated on the full surface for every candidate.
    s=R.Outer(n,np.zeros((n-1,3))).basis
    x,w=np.polynomial.legendre.leggauss(6)
    t=((np.arange(n)[:,None]+(x+1)/2)/n).ravel()
    w=np.tile(w/(2*n),n)
    b,b1,b2=[s(t,j)[:,3:-3]/.955**j for j in range(3)]
    hs=[a.T@(w[:,None]*a) for a in (b,b1,b2)]
    h=np.zeros(((n-1)*k,(n-1)*k))
    for i,mode in enumerate((0,3,3,6,6,9,9,3,6,9)):
        freq=1+mode*mode
        h[i::k,i::k]=hs[2]+2*freq*hs[1]+freq**2*hs[0]
    return h


def spectral(y):return .5*(abs(y[:,0])+np.hypot(y[:,0],2*y[:,1]))


def step(p,fit,reg):
    init=[m.stats(m.values()) for m in fit]
    base=p.coeff.copy()
    cur,k,J,K,fd=S.linearize(p,fit)
    y=cur[:,:2].copy();a=J[:,:2,:].copy()
    rms=(np.mean(y[:,0]**2+2*y[:,1]**2))**.5
    peak=spectral(y)
    top=peak.max()
    best=None;log=[]
    for power in (1,4,12):
        weight=(.02+(peak/top)**power)
        weight/=weight.sum()
        A=a.reshape(-1,a.shape[-1])
        weights=np.stack((weight,2*weight),axis=1).ravel()
        normal=A.T@(weights[:,None]*A)
        grad=A.T@(weights*y.ravel())
        for ridge in (1e-7,3e-6,1e-4):
            H=normal+ridge*reg
            H.flat[::len(grad)+1]+=1e-11*np.maximum(1.,np.diag(normal))
            delta=-cho_solve(cho_factor(H),grad)
            predicted=float(spectral(y+a@delta).max())
            for scale in (1.,.6,.33,.16,.07,.025,.008):
                p.coeff=base+(scale*delta).reshape(base.shape)
                values=[m.values() for m in fit]
                scores=[m.stats(v) for m,v in zip(fit,values)]
                score=max(q["peak"] for q in scores)
                if scale==1.:
                    log.append([power,ridge,predicted,score,max(x["K"] for x in scores)])
                if all(q["K"]<2.695 and q["peak"]<old["peak"] for q,old in zip(scores,init)) and (best is None or score<best[0]):
                    best=score,p.coeff.copy(),scores,dict(power=power,ridge=ridge,scale=scale,jac_fd=fd,old_rms=rms,predicted=predicted)
    p.coeff=base if best is None else best[1]
    return best,log


def main(args):
    with np.load(args.warm,allow_pickle=False) as f:
        if str(f['target'])!='R395-original-angular-mean-and-original-inner-marks' or str(f['basis'])!=F.LAYOUT or R.sha(f['c'])!=args.expected:
            raise ValueError("parent identity")
        z=f['c'].copy();n=int(f['spans'])
    p=F.Outer(args.spans,F.embed(z,n,args.spans))
    old=F.Outer(n,z)
    t=np.array([.045,.189,.621,.827,.968,1.])
    u=np.array([.023,.213,.975,1.537,2.427])
    same=max(np.max(abs(x-y)) for j in range(6) for x,y in zip(old.six(j,t,u,.137),p.six(j,t,u,.137)))
    if same>2e-10:raise ArithmeticError(("old field reproduction",same))
    print("fine parent",args.expected,R.sha(p.coeff),same,flush=True)
    fit=[S.Mesh(p,args.rad,args.angles,.275),S.Mesh(p,args.rad+9,args.angles+13,.683)]
    test=S.Mesh(p,args.rad+31,args.angles+43,.424)
    h=bending(args.spans,z.shape[1])
    print("start",json.dumps([m.stats(m.values()) for m in fit+[test]]),flush=True)
    for j in range(args.steps):
        best,log=step(p,fit,h)
        print("unit rays",j+1,json.dumps(log),flush=True)
        if best is None:
            print("no common nonlinear fit direction",flush=True)
            break
        _,c,points,details=best
        print("accepted tensor",j+1,R.sha(c),json.dumps(dict(fit=points,test=test.stats(test.values()),**details)),flush=True)
        np.savez(args.out,c=c,spans=args.spans,target='R395-original-angular-mean-and-original-inner-marks',basis=F.LAYOUT)
    for nr,nu,h,off in ((67,117,0.,.228),(89,147,1.,.381),(107,177,.728,.593)):
        print("independent complete",json.dumps(M.observe(p,nr,nu,h*T/2,off)),flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("warm",type=Path);a.add_argument("out",type=Path);a.add_argument("--expected",required=True)
    a.add_argument("--spans",type=int,default=28);a.add_argument("--rad",type=int,default=65)
    a.add_argument("--angles",type=int,default=67);a.add_argument("--steps",type=int,default=12)
    main(a.parse_args())
