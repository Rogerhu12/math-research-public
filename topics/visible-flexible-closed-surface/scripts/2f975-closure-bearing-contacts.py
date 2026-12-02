"""Signed Gram/curvature contact steps on the same released, closed b11c surface."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

spec=importlib.util.spec_from_file_location('release',Path(__file__).with_name('2f975-closure-bearing-release.py'))
release=importlib.util.module_from_spec(spec);spec.loader.exec_module(release)
dot=release.normal.dot


def contact_rows(grid,c,eg,kg,source,per_group):
    rows=[]
    for it,tw in enumerate(grid.time):
        ct=(tw@c.reshape(len(tw),-1)).reshape(-1,3)
        for j,x,u,B,g,wh,_,base in grid.groups:
            X,V,U,A,M,D=base[it]+B@ct
            normal=np.cross(V,U);area=np.linalg.norm(normal,axis=1);normal/=area[:,None]
            J=np.stack((V,U),axis=1);I=J@J.swapaxes(-1,-2)
            II=np.stack((np.sum(A*normal,axis=1),np.sum(M*normal,axis=1),np.sum(M*normal,axis=1),np.sum(D*normal,axis=1)),axis=1).reshape(-1,2,2)
            W=np.linalg.inv(np.linalg.cholesky(I))
            for is_k,(w,target) in enumerate(((wh,I-g),(W,II))):
                vals,vecs=np.linalg.eigh(w@target@w.swapaxes(-1,-2))
                bound=kg if is_k else eg
                for k in (0,1):
                    active=np.flatnonzero(abs(vals[:,k])>bound*(.88 if is_k else .80))
                    if not len(active):continue
                    order=np.argsort(-abs(vals[active,k]));selected=[]
                    for i in active[order]:
                        if all(abs(i//len(u)-q//len(u))>1 or min(abs(i%len(u)-q%len(u)),len(u)-abs(i%len(u)-q%len(u)))>2 for q in selected):
                            selected.append(i)
                            if len(selected)>=per_group:break
                    selected=np.array(selected);n=normal[selected];v=vals[selected,k,None]
                    unit=(w[selected].swapaxes(-1,-2)@vecs[selected,:,k,None])[...,0]
                    a,b=unit[:,0,None],unit[:,1,None];T=a*V[selected]+b*U[selected]
                    if is_k:
                        acc=a*a*A[selected]+2*a*b*M[selected]+b*b*D[selected];acc=(acc-dot(acc,n)[:,None]*n)/area[selected,None]
                        grad=[np.cross(U[selected],acc)-2*v*a*T,np.cross(acc,V[selected])-2*v*b*T,a*a*n,2*a*b*n,b*b*n]
                    else:grad=[2*a*T,2*b*T]
                    mat=sum(B[m+1,selected,:,None]*q[:,None,:] for m,q in enumerate(grad))
                    for q,i in enumerate(selected):
                        sign=np.sign(v[q,0]);value=abs(v[q,0]);local=mat[q].reshape(-1)
                        if np.linalg.norm(local)<1e-12:continue
                        key=(is_k,source,it,j,int(i//len(u)),int(i%len(u)),k)
                        rows.append((value/bound,key,value,tw,sign*local))
    return rows


def run(args):
    f=release.ReleasedFamily(args.manifest,args.keep)
    level=(32,8,4);grids=[release.normal.Grid(f,level,params,shift) for params,shift in [((17,37,6),.31),((23,53,9),.713)]]
    with np.load(args.warm,allow_pickle=False) as z:
        if int(z['keep'])!=args.keep:raise ValueError('inconsistent cut')
        c=release.normal.nested(z['c'],level)
    out=Path(args.out);out.mkdir(exist_ok=True,parents=True)
    def report(c):return [g.evaluate(c) for g in grids]
    def emit(s):print(json.dumps(s),flush=True)
    rec=report(c);emit(dict(stage='initial',level=level,parent=f.physical,reports=[release.compact(r) for r in rec]))
    for step in range(args.steps):
        e=max(r['peak'] for r in rec);k=max(r['K'] for r in rec)
        allrows=[]
        for i,g in enumerate(grids):allrows+=contact_rows(g,c,e,k,i,4)
        rows=[]
        for which,budget in [(0,200),(1,160)]:
            group=sorted((r for r in allrows if r[1][0]==which),key=lambda r:-r[0]);rows+=group[:budget]
        J=np.stack([np.kron(tw,grad) for _,_,_,tw,grad in rows]);scale=np.linalg.norm(J,axis=1);J/=scale[:,None]
        base=np.array([r[2] for r in rows]);is_k=np.array([r[1][0] for r in rows],dtype=bool);H=J@J.T
        won=False
        for reduce_e,reduce_k,reg in [(.10,.025,.002),(.06,.015,.008),(.04,.008,.03),(.02,.008,.10)]:
            rhs=(np.where(is_k,(1-reduce_k)*k,(1-reduce_e)*e)-base)/scale
            def objective(y):
                Hx=H@y+reg*y
                return .5*np.dot(Hx,y)+np.dot(rhs,y),Hx+rhs
            solution=minimize(objective,np.zeros(len(rows)),jac=True,method='L-BFGS-B',bounds=[(0,None)]*len(rows),options={'maxiter':700,'ftol':1e-14,'gtol':1e-10})
            dc=(-J.T@solution.x).reshape(c.shape)
            for a in (1.,.65,.4,.25,.15,.08,.04,.02,.01,.005):
                trial=c+a*dc;test=report(trial)
                if max(r['peak'] for r in test)>=e*(1-1e-6) or max(r['K'] for r in test)>k*(1-1e-7) or min(r['min_det'] for r in test)<.005:continue
                c=trial;rec=test;won=True;sha=hashlib.sha256(c.tobytes()).hexdigest();np.savez(out/'latest.npz',c=c,keep=args.keep,sha=sha,level=level)
                emit(dict(step=step,alpha=a,relative_targets=[reduce_e,reduce_k],regularizer=reg,rows=len(J),iterations=solution.nit,field=sha,reports=[release.compact(r) for r in rec]))
                break
            if won:break
        if not won:break
    del grids
    if (out/'latest.npz').is_file():
        observer=release.load('2f975-closure-bearing-observer')
        emit(dict(stage='independent',**observer.observe(args.manifest,out/'latest.npz',[29,65,13])))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('warm');p.add_argument('out');p.add_argument('--keep',type=int,default=13);p.add_argument('--steps',type=int,default=20);run(p.parse_args())
