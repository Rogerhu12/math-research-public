"""Stream matrix-free Cartesian Gauss-Newton steps on the frozen full initial metric."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from phase_kinematics import FrozenShell
from moving_g0_probe import PhaseGrid

def run(a):
    f=FrozenShell(a.source,a.parent,a.order)
    if a.small:rules=[(21,39,.37,.19,[0,.25,.5,.75,1.]),(35,54,.53,.37,[.125,.375,.625,.875,1.])]
    else:rules=[(21,39,.37,.19,[0,.25,.5,.75,1.]),(35,54,.53,.37,[.125,.375,.625,.875,1.]),
                (73,72,.37,0.,[.25,.5,.75,1.]),(101,84,.61,.29,[.125,.375,.625,.875,1.])]
    grids=[]
    for ny,nu,sy,su,ph in rules:
        yy=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,1.]);uu=(np.arange(nu)+su)*2*np.pi/nu
        for s in ph:
            if s:grids.append(PhaseGrid(f,yy,uu,s))
        # WindowField caches arbitrary warped angle arrays; these have no callers after this grid.
        f.field.cache={f.uniform.tobytes():f.field.window_delta(f.uniform)}
    shape=grids[0].shape;c=np.zeros(shape) if a.initial is None else np.load(a.initial)['coeff']
    assert c.shape==shape
    def observe(c):
        rows=[q.state(c,True)[-1] for q in grids]
        return rows,max(s['peak'] for s in rows),max(s['focal'] for s in rows),max(s['gauss'] for s in rows)
    def sha(c):return hashlib.sha256(c.astype('<f8').tobytes()).hexdigest()
    ob,peak,k,kg=observe(c);gcap=max(kg*(1+a.gauss_margin),1e-8)
    print(json.dumps(dict(initial=ob,shape=shape,variable_count=c.size,peak=peak,focal=k,gauss=kg,gauss_cap=gcap)),flush=True)
    diagonal=np.zeros(shape)
    for g in grids:
        sp=(g.A[0]**2).mean((0,2));su=(g.A[1]**2).mean((0,2))
        yb=(g.beta**2).mean(1);yg=(g.gamma**2+(g.alpha*g.beta)**2).mean(1)
        q=(g.B[1]**2*yb[:,None]).mean(0)[:,None]*sp+(g.B[0]**2*yg[:,None]).mean(0)[:,None]*su
        diagonal+=g.time[:,None,None]**2*q/len(grids)
    scale=1/np.sqrt(np.maximum(diagonal,1e-8))
    for step in range(a.steps):
        st=[g.state(c) for g in grids];weights=[];lengths=[]
        for g,s in zip(grids,st):
            n=g.y.size*g.u.size
            weights.append(np.sqrt((1+(s[3]/(.3*peak))**2)/(n*len(grids)))[:,:,None]);lengths.append(3*n)
        def mv(x):
            z=x.reshape(shape)*scale
            return np.concatenate([(g.forward(z,s[1],s[2])*w).ravel() for g,s,w in zip(grids,st,weights)])
        def rmv(x):
            total=np.zeros(shape);i=0
            for g,s,w,n in zip(grids,st,weights,lengths):
                total+=g.reverse(x[i:i+n].reshape(len(g.y),len(g.u),3)*w,s[1],s[2]);i+=n
            return (total*scale).ravel()
        op=LinearOperator((sum(lengths),c.size),matvec=mv,rmatvec=rmv,dtype=float)
        rhs=-np.concatenate([(s[0]*w).ravel() for s,w in zip(st,weights)])
        fit=lsmr(op,rhs,damp=a.ridge,maxiter=a.iterations,atol=1e-7,btol=1e-7)
        delta=fit[0].reshape(shape)*scale
        print('linear',step+1,'it',fit[2],'residual',fit[3],'physical control norm',np.linalg.norm(delta),flush=True)
        ok=False
        for alpha in 2.**(-np.arange(12)):
            trial=c+alpha*delta;o,p,k,kg=observe(trial)
            if p<peak and k<a.focal and kg<=gcap:
                c=trial;peak=p;ok=True
                np.savez(a.output,coeff=c,initial_field='253356d7',order=a.order)
                print(json.dumps(dict(step=step+1,alpha=float(alpha),peak=p,focal=k,gauss=kg,sha=sha(c),rows=o)),flush=True);break
        if not ok:print('unaccepted',step+1,p,k,kg,flush=True);break
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--source',type=Path,required=True);a.add_argument('--parent',type=Path,required=True)
    a.add_argument('--initial',type=Path);a.add_argument('--output',type=Path,default='moving01.npz');a.add_argument('--order',type=int,default=768)
    a.add_argument('--steps',type=int,default=3);a.add_argument('--small',action='store_true');a.add_argument('--ridge',type=float,default=.012)
    a.add_argument('--iterations',type=int,default=36);a.add_argument('--focal',type=float,default=7.80);a.add_argument('--gauss-margin',type=float,default=.12)
    run(a.parse_args())
