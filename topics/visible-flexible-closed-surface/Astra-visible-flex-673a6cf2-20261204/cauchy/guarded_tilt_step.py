"""Fixed-tilt minimax correction with linearized principal-curvature constraints."""
import argparse
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from finite_tilt_height import Surface, physical, physical_grid, seed_module


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--steps",type=int,default=6)
    p.add_argument("--warm-scale",type=float,default=.8)
    p.add_argument("--angle",type=float,default=.148)
    p.add_argument("--arch-height",type=float,default=.015)
    p.add_argument("--spans",type=int,default=16)
    p.add_argument("--modes",type=int,default=10)
    p.add_argument("--fit",type=int,nargs=2,default=[93,49])
    args=p.parse_args()
    donor,_=seed_module()
    shape=Surface(args.angle,args.spans,args.modes,donor,args.arch_height)
    coef=args.warm_scale*np.load(args.input)
    nr,nu=args.fit
    r,u=physical_grid(shape,nr,nu)
    pre=[shape.prepared(r,u,compact=True)]
    mask=(np.arange(nu)[None,:]<=nu//2).repeat(len(r),axis=0)
    def active(c):
        gram,cur=physical(shape,c,nr,nu,cached=pre,full=True,geometry=True)
        a,m,b=gram.reshape(len(r),nu,3)[mask].T
        rad=np.hypot(a-b,np.sqrt(2)*m)
        # Negative minimum eigenvalue and positive maximum give the spectral norm.
        return np.r_[.5*(rad-a-b),.5*(rad+a+b)],cur.reshape(len(r),nu)[mask]
    def checks(c):
        return np.array([physical(shape,c,n,a,geometry=True)
                         for n,a in [(141,57),(241,73),(361,97),(721,129)]])
    for iteration in range(args.steps+1):
        obs=checks(coef)
        print("guarded solve",iteration,"global finite Gram, curvature, gate position/angle",
              max(obs[:,0]),max(obs[:,3]),obs[-1,1:3],flush=True)
        assert np.max(obs[:,3])<2.15
        if iteration==args.steps:break
        f,kappa=active(coef)
        n=len(coef)
        m=np.zeros((len(f)+len(kappa),n+1))
        for j in range(n):
            c=coef.copy();c[j]+=1e-7
            f1,k1=active(c)
            m[:,j]=np.r_[f1-f,k1-kappa]/1e-7
        m[:len(f),-1]=-1.
        rhs=np.r_[-f,2.13-kappa]
        rows=np.r_[np.argsort(f)[-35:],len(f)+np.argsort(kappa)[-50:]]
        accepted=False
        for trust in (.0018,.0007,.00025):
            chosen=rows.copy()
            for _ in range(14):
                lp=linprog(np.r_[np.zeros(n),1.],A_ub=m[chosen],b_ub=rhs[chosen],
                           bounds=[(-trust,trust)]*n+[(0.,None)],method="highs",
                           options={"threads":1})
                if not lp.success:break
                excess=m@lp.x-rhs
                if excess.max()<2e-7:break
                worst=np.flatnonzero(excess>2e-7)
                worst=worst[np.argsort(excess[worst])[-85:]]
                chosen=np.union1d(chosen,worst)
            if not lp.success:continue
            d=lp.x[:-1]
            for h in 2.**(-np.arange(10)):
                c=coef+h*d
                now=checks(c)
                if np.max(now[:,3])<2.15 and np.all(now[:,0]<obs[:,0]-1e-9):
                    coef=c;np.save(args.output,c);accepted=True;break
            if accepted:break
        if not accepted:
            print("no accepted feasible step",flush=True);break
    print("final observations",checks(coef).tolist(),
          "coefficient SHA",sha256(coef.tobytes()).hexdigest(),flush=True)
    np.save(args.output,coef)


if __name__=="__main__":
    main()
