"""Sample the two tangent balls at each physical point on a time slice."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree


def run(manifest,field,grid,radius):
    script=Path(__file__).with_name('2f975-closure-bearing-release.py')
    spec=importlib.util.spec_from_file_location('release',script)
    release=importlib.util.module_from_spec(spec);spec.loader.exec_module(release)
    with np.load(field,allow_pickle=False) as z:
        c=z['c'];level=z['level'];sha=str(z['sha'])
        if int(z['keep'])!=13 or hashlib.sha256(c.tobytes()).hexdigest()!=sha:raise ValueError('foreign field')
    f=release.ReleasedFamily(manifest,13)
    nr,nu,nt=grid
    xs=np.unique(np.r_[0.,1.,(np.arange(nr)+.387)/nr])
    us=2*np.pi*(np.arange(nu)+.183)/nu
    basis=[f.basis(j,xs,us,*level[:2]) for j in range(6)]
    out=[];total=0;top=None
    for it,t in enumerate(.5-.5*np.cos(np.pi*np.arange(nt)/(nt-1))):
        tw=np.polynomial.chebyshev.chebvander(1-2*t,int(level[2])).ravel()
        ct=np.tensordot(tw,c,axes=(0,0));X=[];N=[]
        for j,(r,az) in enumerate(basis):
            six=f.six(j,xs,us,t*np.pi/3)
            for k,(a,b) in enumerate(release.physical.JETS[:3]):
                six[k]+=np.einsum('xi,uf,ifc->xuc',r[a],az[b],ct,optimize=True)
            x,v,w=six[:3];n=np.cross(v,w);n/=np.linalg.norm(n,axis=-1)[...,None]
            X.append(x.reshape(-1,3));N.append(n.reshape(-1,3))
        X=np.vstack(X);N=np.vstack(N);tree=cKDTree(X);hits=[]
        def label(index):
            j,rem=divmod(int(index),len(xs)*len(us));i,k=divmod(rem,len(us))
            return [j,float(xs[i]),float(us[k])]
        for side in [-1,1]:
            dist,ind=tree.query(X+side*radius*N,k=1,workers=1);delta=X[ind]-X
            d2=np.einsum('ki,ki->k',delta,delta);projection=abs(np.einsum('ki,ki->k',N,delta))
            ok=(dist<radius-1e-9)&(d2>1e-9)&(projection>1e-12)
            for lo in [0,.05,.15,.3,.5]:
                ids=np.flatnonzero(ok&(d2>lo*lo))
                if not len(ids):continue
                rr=d2[ids]/(2*projection[ids]);k=np.argmin(rr);i=ids[k]
                hits.append(dict(side=side,min_chord=lo,r=float(rr[k]),chord=float(np.sqrt(d2[i])),ball_deficit=float(radius-dist[i]),
                                 t=float(t),p=label(i),q=label(ind[i])))
        total+=len(X)
        for x in hits:
            if top is None or top['r']>x['r']:top=x
        out.append(dict(it=it,hits=hits))
    return dict(field=sha,grid=grid,radius=radius,point_count=total,minimum=top,slices=out)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('field')
    p.add_argument('--grid',nargs=3,type=int,default=[48,118,17]);p.add_argument('--radius',type=float,default=.37)
    a=p.parse_args();print(json.dumps(run(a.manifest,a.field,a.grid,a.radius)))
