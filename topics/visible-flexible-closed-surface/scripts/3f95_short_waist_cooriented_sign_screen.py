"""Measure the two signed principal curvatures of the fitted position on elliptic target latitudes."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np


def mod(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


P=mod('3f95_short_waist_cooriented_priced')


def sign_mesh(mesh, ref):
    signs=[];curves=[];groups=[]
    for j,x in mesh.block:
        _,_,K=ref.geometry(j,x,[.37])
        curves.append(np.repeat(K[:,0],len(mesh.u)))
        count=len(x)*len(mesh.u)
        groups.extend([j]*count)
    return np.concatenate(curves),np.asarray(groups)


def scores(mesh,seed,actual,k,groups,threshold):
    n=len(mesh.u);old=seed.K.reshape(-1,n,2)
    # Each true positive-curvature parallel has a definite sign. The original 13b position selects the physical side.
    direction=np.repeat(np.sign(old.sum(axis=(1,2))),n)
    val=np.min(actual.K*direction[:,None],axis=1)
    sel=k>threshold
    worst=np.argmin(np.where(sel,val,np.inf))
    flipped=(sel&(val<=0))
    inverted=(sel&np.all(actual.K*direction[:,None]<0,axis=1))
    return dict(cells=int(sel.sum()),nondefinite_or_opposite=int(flipped.sum()),opposite=int(inverted.sum()),
                worst=float(val[worst]),targetK=float(k[worst]),at=mesh.labels[worst],
                by_chart=[int(np.sum(flipped&(groups==j))) for j in (5,0,1,4)])


if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('fields',nargs='+',type=Path);q.add_argument('--rad',type=int,default=129)
    q.add_argument('--angles',type=int,default=307);a=q.parse_args();ref=P.J.Waist()
    for path in a.fields:
        with np.load(path,allow_pickle=False) as f:
            assert str(f['physical_parent'])=='13b7ec9a' and str(f['target'])=='R395-original-angular-mean'
            c=f['c'];ns=int(f['spans']);ks=f['ks']
        par=P.X.C.Outer();space=P.real_space(par,ns,len(ks))
        mesh=P.X.Grid(space,par,a.rad,a.angles,.37,True)
        seed=P.P.Data(mesh,np.zeros_like(c));actual=P.P.Data(mesh,c)
        K,groups=sign_mesh(mesh,ref)
        print(json.dumps(dict(field=P.X.sha(c),metrics={str(t):scores(mesh,seed,actual,K,groups,t) for t in (1e-6,.001,.01)},
                              parent=scores(mesh,seed,seed,K,groups,.001))),flush=True)

