"""Complete-Gram bulk motion, corrected by signed contacts on five retained grids."""
import argparse
import hashlib
import importlib.util
import json
import resource
from pathlib import Path

import numpy as np
from scipy.linalg import solve
from scipy.optimize import minimize

spec=importlib.util.spec_from_file_location('block',Path(__file__).with_name('2f975-closure-bearing-blocked.py'));block=importlib.util.module_from_spec(spec);spec.loader.exec_module(block);R=block.release


def bulk_direction(f,grid,c,level):
    spans,m,td=(8,4,2);spatial=(spans-1)*(2*m+1)*3;n=spatial*(td+1);H=np.zeros((n,n));rhs=np.zeros(n)
    sgrid=[]
    for j,x,u,_,_,_,_,_ in grid.groups:
        r,az=f.basis(j,x,u,spans,m);sgrid.append([np.einsum('xi,uf->xuif',r[a],az[b]).reshape(len(x)*len(u),-1) for a,b in [(1,0),(0,1)]])
    for it,tw in enumerate(grid.time):
        ct=(tw@c.reshape(len(tw),-1)).reshape(-1,3);smallH=np.zeros((spatial,spatial));smallb=np.zeros(spatial)
        for (j,x,u,B,g,wh,_,base),(Br,Bu) in zip(grid.groups,sgrid):
            _,V,U,*_=(base[it]+B@ct);J=np.stack((V,U),axis=1);Q=wh@J;G=Q@Q.swapaxes(-1,-2);G-=np.eye(2);err=np.max(abs(np.linalg.eigvalsh(G)),axis=1)
            factor=.12+np.minimum(1.5,err/.23)**1.5
            den1=wh[:,0,0,None]*Br+wh[:,0,1,None]*Bu;den2=wh[:,1,0,None]*Br+wh[:,1,1,None]*Bu
            for i,k,wi in [(0,0,1.),(1,1,1.),(0,1,np.sqrt(2.))]:
                ds=[den1,den2];mat=ds[i][...,None]*Q[:,k,None,:]+ds[k][...,None]*Q[:,i,None,:];w=factor*wi;mat=(mat*w[:,None,None]).reshape(len(w),-1);smallH+=mat.T@mat;smallb-=mat.T@(G[:,i,k]*w)
        H+=np.kron(np.outer(tw[:td+1],tw[:td+1]),smallH);rhs+=np.kron(tw[:td+1],smallb)
    H.flat[::len(H)+1]+=.003*(1+np.diag(H).copy());d=solve(H,rhs,assume_a='pos').reshape(td+1,spans-1,2*m+1,3)
    return R.normal.nested(d,level)


def fit(o):
    lev=tuple(o.level);f=R.ReleasedFamily(o.manifest,13);out=Path(o.out);out.mkdir(exist_ok=True,parents=True)
    with np.load(o.warm) as z:
        parent=str(z['sha']);assert int(z['keep'])==13 and parent==hashlib.sha256(z['c'].tobytes()).hexdigest();c=R.normal.nested(z['c'],lev)
    spec=[((17,37,6),.31),((23,53,9),.713),((29,65,13),.487),((31,71,15),.871),((33,73,17),.487)]
    grids=[block.Grid(f,lev,d,s) for d,s in spec];base=[g.evaluate(c) for g in grids];emit=lambda rec:print(json.dumps(rec),flush=True)
    emit(dict(stage='initial',level=lev,parent=parent,reports=[R.compact(x) for x in base]));woncount=0
    for step in range(o.steps):
        e=max(r['peak'] for r in base);k=max(r['K'] for r in base);bulk=bulk_direction(f,grids[0],c,lev).ravel();active=[]
        for i,g in enumerate(grids):
            rows=block.old.contact_rows(g,c,e,k,i,4)
            for kind,n in [(0,165),(1,125)]:
                sel=sorted((r for r in rows if r[1][0]==kind),key=lambda r:-r[0])[:n];active+=sel
            del rows
        final=[]
        for kind,n in [(0,165),(1,125)]:final+=sorted((r for r in active if r[1][0]==kind),key=lambda r:-r[0])[:n]
        del active
        vals=np.array([r[2] for r in final]);is_k=np.array([r[1][0] for r in final],dtype=bool);J=np.empty((len(final),c.size))
        for i,r in enumerate(final):J[i]=np.kron(r[3],r[4]);del r
        del final
        scale=np.linalg.norm(J,axis=1);J/=scale[:,None];H=J@J.T;zbulk=J@bulk;won=False
        for mult,ge,gk,reg in [(1.,.12,.035,.001),(.35,.12,.035,.001),(.1,.10,.025,.003),(0.,.08,.018,.003),(0.,.04,.01,.02)]:
            b=(np.where(is_k,(1-gk)*k,(1-ge)*e)-vals)/scale-mult*zbulk
            def obj(y):
                v=H@y+reg*y;return .5*np.dot(y,v)+np.dot(y,b),v+b
            ans=minimize(obj,np.zeros(len(b)),jac=True,method='L-BFGS-B',bounds=[(0,None)]*len(b),options={'maxiter':600,'ftol':1e-13,'gtol':1e-10});dc=(mult*bulk-J.T@ans.x).reshape(c.shape)
            for a in (1.,.6,.35,.2,.1,.05,.025,.0125,.006):
                trial=c+a*dc;tests=[]
                for g in grids:
                    obs=g.evaluate(trial)
                    if obs['peak']>=e*(1-1e-6) or obs['K']>=k*(1-1e-7) or obs['min_det']<.005:break
                    tests.append(obs)
                if len(tests)!=len(grids):continue
                c=trial;base=tests;woncount+=1;won=True;sha=hashlib.sha256(c.tobytes()).hexdigest();np.savez(out/'next.npz',c=c,keep=13,sha=sha,level=lev);(out/'next.npz').replace(out/'latest.npz');emit(dict(step=step,alpha=a,bulk_multiplier=mult,bulk_norm=float(np.linalg.norm(bulk)),ge=ge,gk=gk,ridge=reg,iterations=ans.nit,row_count=len(J),field=sha,reports=[R.compact(v) for v in tests],rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss));break
            if won:break
        del J,H
        if not won:break
    return woncount
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('warm');p.add_argument('out');p.add_argument('--level',type=int,nargs=3,default=[32,10,5]);p.add_argument('--steps',type=int,default=8);o=p.parse_args();n=fit(o)
    if n:print(json.dumps(dict(stage='independent',**block.load('2f975-closure-bearing-observer').observe(o.manifest,Path(o.out)/'latest.npz',[35,79,19],.183))),flush=True)
