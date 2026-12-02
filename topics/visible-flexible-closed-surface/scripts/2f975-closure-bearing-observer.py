"""Observe all six charts on an offset grid without a dense position basis."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

spec=importlib.util.spec_from_file_location('release',Path(__file__).with_name('2f975-closure-bearing-release.py'))
release=importlib.util.module_from_spec(spec);spec.loader.exec_module(release)


def observe(manifest,field,grid,shift=.487):
    with np.load(field,allow_pickle=False) as z:
        c=z['c'];lev=z['level'];keep=int(z['keep'])
        if str(z['sha'])!=hashlib.sha256(c.tobytes()).hexdigest():raise ValueError('wrong field')
    f=release.ReleasedFamily(manifest,keep);end=release.physical.END
    nr,nu,nt=grid;ts=.5-.5*np.cos(np.pi*np.arange(nt)/(nt-1))
    times=np.polynomial.chebyshev.chebvander(1-2*ts,lev[2]);u=np.unique(np.r_[2*np.pi*(np.arange(nu)+shift)/nu,0.,.001,2*np.pi/3,4*np.pi/3])
    peak=kap=cone=wing=0.;detmin=float('inf');points=0
    for j in range(6):
        extra=([1-end,.25,.38] if j==0 else [end,.75,.62] if j==5 else [.11/.12,.108/.12] if j==1 else [.01/.12,.012/.12] if j==4 else [])
        x=np.unique(np.r_[0.,1.,(np.arange(nr)+shift)/nr,extra]);r,az=f.basis(j,x,u,*lev[:2]);g,_,kg=f.original.geometry(j,x,u);wh=np.linalg.inv(np.linalg.cholesky(g))
        fix=(j==0)&(x<=1-end+1e-14)|(j==5)&(x>=end-1e-14)
        for it,t in enumerate(ts):
            ct=np.tensordot(times[it],c,axes=(0,0));six=f.six(j,x,u,t*np.pi/3)
            for h,(a,b) in enumerate(release.physical.JETS):six[h]+=np.einsum('xi,uf,ifc->xuc',r[a],az[b],ct,optimize=True)
            _,v,w,A,M,D=six;J=np.stack((v,w),axis=-2);I=J@J.swapaxes(-1,-2);n=np.cross(v,w);area=np.linalg.norm(n,axis=-1);n/=area[...,None]
            II=np.stack([np.sum(z*n,axis=-1) for z in (A,M,M,D)],axis=-1).reshape(I.shape);W=np.linalg.inv(np.linalg.cholesky(I))
            k=np.linalg.eigvalsh(W@II@W.swapaxes(-1,-2));K=np.max(abs(k),axis=-1);err=np.max(abs(np.linalg.eigvalsh(wh@(I-g)@wh.swapaxes(-1,-2))),axis=-1)
            if err.max()>peak:
                a,b=np.unravel_index(np.argmax(err),err.shape);peak=float(err[a,b]);ep=[it,j,float(x[a]),float(u[b])]
            if K.max()>kap:
                a,b=np.unravel_index(np.argmax(K),K.shape);kap=float(K[a,b]);kp=[it,j,float(x[a]),float(u[b])]
            if np.any(fix):wing=max(wing,float(err[fix].max()))
            if np.any(kg>1e-7):cone=max(cone,float(np.minimum(-k[...,0],k[...,1])[kg>1e-7].max()))
            detmin=min(detmin,float(np.min(area**2)));points+=err.size
    return dict(field=hashlib.sha256(c.tobytes()).hexdigest(),grid=grid,points=points,peak=peak,peak_at=ep,K=kap,K_at=kp,indefinite_debt=cone,min_det=detmin,retained_wings_sample_peak=wing)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('field');p.add_argument('--grid',type=int,nargs=3,default=[29,65,13]);o=p.parse_args();print(json.dumps(observe(o.manifest,o.field,o.grid)))
