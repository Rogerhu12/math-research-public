"""Factored six-jet tensor evaluations with the proved curvature contact on three grids."""
import argparse
import hashlib
import importlib.util
import json
import resource
from pathlib import Path

import numpy as np
from scipy.optimize import minimize


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

old=load('2f975-closure-bearing-contacts');release=old.release

class Factored:
    def __init__(self,r,az,nu):self.r=r;self.az=az;self.nu=nu
    def __matmul__(self,ct):
        c=ct.reshape(self.r[0].shape[1],self.az[0].shape[1],3)
        return np.stack([np.einsum('xi,uf,ifc->xuc',self.r[a],self.az[b],c,optimize=True).reshape(-1,3) for a,b in release.physical.JETS])
    def __getitem__(self,key):
        order,idx,full,unit=key
        if full!=slice(None) or unit is not None:raise ValueError('unsupported row request')
        a,b=release.physical.JETS[order]
        return np.einsum('qi,qf->qif',self.r[a][idx//self.nu],self.az[b][idx%self.nu]).reshape(len(idx),-1,1)

class Grid(release.normal.Grid):
    def __init__(self,f,level,grid,shift):
        ns,m,td=level;nr,nu,nt=grid;self.shape=(td+1,ns-1,2*m+1,3);self.groups=[]
        ts=.5-.5*np.cos(np.pi*np.arange(nt)/(nt-1));self.time=np.polynomial.chebyshev.chebvander(1-2*ts,td)
        u=np.unique(np.r_[2*np.pi*(np.arange(nu)+shift)/nu,0.,.001,2*np.pi/3,4*np.pi/3,2*np.pi*np.array([5,11,21,27,37,43,53,59])/64])
        end=release.physical.END
        for j in range(6):
            extra=([1-end,.25,.38,10/64] if j==0 else [end,.75,.62,54/64] if j==5 else [.11/.12,.108/.12] if j==1 else [.01/.12,.012/.12] if j==4 else [])
            x=np.unique(np.r_[0.,1.,(np.arange(nr)+shift)/nr,extra]);r,az=f.basis(j,x,u,ns,m);B=Factored(r,az,len(u));geom,_,kg=f.original.geometry(j,x,u);g=geom.reshape(-1,2,2)
            base=[f.six(j,x,u,t*np.pi/3).reshape(6,-1,3) for t in ts]
            self.groups.append((j,x,u,B,g,np.linalg.inv(np.linalg.cholesky(g)),kg.ravel(),base))


def fit(o):
    f=release.ReleasedFamily(o.manifest,13);level=tuple(o.level);out=Path(o.out);out.mkdir(exist_ok=True,parents=True)
    with np.load(o.parent,allow_pickle=False) as z:
        if int(z['keep'])!=13 or str(z['sha'])!=hashlib.sha256(z['c'].tobytes()).hexdigest():raise ValueError('bad parent')
        c=release.normal.nested(z['c'],level);parent=str(z['sha'])
    g=[Grid(f,level,dim,b) for dim,b in [((17,37,6),.31),((23,53,9),.713),((29,65,13),.487)]]
    def report(c):return [grid.evaluate(c) for grid in g]
    def emit(s):print(json.dumps(s),flush=True)
    rec=report(c);emit(dict(stage='start',parent=parent,level=level,reports=[release.compact(r) for r in rec]))
    stored=0
    for step in range(o.steps):
        e=max(r['peak'] for r in rec);k=max(r['K'] for r in rec);allrows=[]
        for i,grid in enumerate(g):allrows+=old.contact_rows(grid,c,e,k,i,4)
        active=[]
        for kind,budget in [(0,230),(1,190)]:
            group=sorted((r for r in allrows if r[1][0]==kind),key=lambda r:-r[0]);active.extend(group[:budget])
        J=np.empty((len(active),c.size));vals=np.array([r[2] for r in active]);curv=np.array([r[1][0] for r in active],dtype=bool)
        for i,r in enumerate(active):J[i]=np.kron(r[3],r[4]);del r
        del active,allrows
        scale=np.linalg.norm(J,axis=1);J/=scale[:,None];H=J@J.T;won=False
        for re,rk,reg in [(.10,.025,.002),(.06,.015,.008),(.04,.008,.03),(.02,.005,.10),(.01,.002,.20)]:
            rhs=(np.where(curv,k*(1-rk),e*(1-re))-vals)/scale
            def fun(y):
                v=H@y+reg*y
                return .5*np.dot(v,y)+np.dot(rhs,y),v+rhs
            ans=minimize(fun,np.zeros(len(rhs)),jac=True,method='L-BFGS-B',bounds=[(0,None)]*len(rhs),options={'maxiter':600,'ftol':1e-14,'gtol':1e-10})
            dc=(-J.T@ans.x).reshape(c.shape)
            for a in (1.,.65,.4,.25,.15,.08,.04,.02,.01,.005):
                trial=c+a*dc;test=[]
                for grid in g:
                    obs=grid.evaluate(trial)
                    if obs['peak']>=e*(1-1e-6) or obs['K']>k*(1-1e-7) or obs['min_det']<.005:break
                    test.append(obs)
                if len(test)!=3:continue
                c=trial;rec=test;won=True;sha=hashlib.sha256(c.tobytes()).hexdigest();stored+=1
                np.savez(out/'checkpoint.tmp.npz',c=c,keep=13,sha=sha,level=level);(out/'checkpoint.tmp.npz').replace(out/'latest.npz')
                emit(dict(step=step,alpha=a,re=re,rk=rk,ridge=reg,rows=len(J),iters=ans.nit,sha=sha,reports=[release.compact(r) for r in rec],max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss));break
            if won:break
        del J,H
        if not won:break
    return stored

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('parent');p.add_argument('out');p.add_argument('--level',nargs=3,type=int,default=[32,8,4]);p.add_argument('--steps',type=int,default=16);o=p.parse_args()
    if fit(o):
        observer=load('2f975-closure-bearing-observer');print(json.dumps(dict(stage='independent',**observer.observe(o.manifest,Path(o.out)/'latest.npz',[31,71,15],.871))),flush=True)
