"""R1005 full original phase continuation, deterministic direction order and line search."""
import numpy as np
from r945_run118_joint_island_four_true_shoulders import (
    refweights,true_original,fixed_cloud,candidate_pairs,objective,gram_lsmr
)


def fit(grid,layout,initial,rounds,nd,seed,pool):
    c=initial.copy();w=refweights(grid);target=true_original(grid);fixed=fixed_cloud(grid.sf,layout)
    rng=np.random.default_rng(seed);record=[]
    for k in range(rounds):
        F=grid.actual(c);active=candidate_pairs(F,fixed,4*nd)
        r=objective(F,target,w,active,fixed)
        allstep,ls=gram_lsmr(grid,c,F,w,24+3*nd) if k==0 else (None,None)
        vv=[]
        if allstep is not None and np.max(abs(allstep))>1e-10:
            vv.append(allstep/max(1.,np.max(abs(allstep))))
        # Directions cover all physical component blocks and both axial ends;
        # new independent dense directions at every round preserve all modes.
        while len(vv)<nd:
            v=rng.normal(size=c.shape)
            v/=np.maximum(1.,np.arange(1,c.shape[2]+1))[None,None,:,None,None]**.7
            v/=np.maximum(1.,np.arange(1,c.shape[3]+1))[None,None,None,:,None]**.6
            v/=max(1.,np.max(abs(v)));vv.append(v)
        jets=list(pool.map(grid.correction,vv))
        def column(q):
            return (objective(F+2e-5*q,target,w,active,fixed)-r)/2e-5
        cols=list(pool.map(column,jets))
        mat=np.stack(cols,1);h=mat.T@mat
        y=np.linalg.solve(h+(.00004+np.trace(h)*2e-5/nd)*np.eye(nd),-mat.T@r)
        q=np.tensordot(y,jets,axes=1);v=np.tensordot(y,vv,axes=1)
        old=float(np.dot(r,r));best=old;step=0.
        def price(a):
            z=objective(F+a*q,target,w,active,fixed)
            return float(z@z)
        steps=(1.,.5,.25,.125,.0625)
        for a,value in zip(steps,pool.map(price,steps)):
            if value<best:best=value;step=a
        c+=step*v
        record.append(dict(round=k+1,before=old,after=best,step=step,all_coefficient_lsmr=ls,
                           selected_signed_pairs=sum(len(row[1]) for row in active)))
    return c,record
