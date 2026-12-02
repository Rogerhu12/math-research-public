"""Fit an independent toroidal section center per observed time and normal offset."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

p=Path(__file__).with_name('2f975-closure-bearing-release.py');spec=importlib.util.spec_from_file_location('release',p);release=importlib.util.module_from_spec(spec);spec.loader.exec_module(release)


def sections(f,c,lev,nr,nu,t,shift):
    u=2*np.pi*(np.arange(nu)+shift)/nu;ts=np.polynomial.chebyshev.chebvander(1-2*t,lev[2])[0];ct=np.tensordot(ts,c,axes=(0,0));world=[];normals=[]
    for j in range(6):
        x=np.unique(np.r_[0,1,(np.arange(nr)+shift)/nr,.15625,.28947,.13]);r,az=f.basis(j,x,u,*lev[:2]);xx=f.six(j,x,u,np.pi*t/3)
        for idx,(a,b) in enumerate(release.physical.JETS[:3]):xx[idx]+=np.einsum('xi,uf,ifc->xuc',r[a],az[b],ct,optimize=True)
        X,V,U=xx[:3];N=-np.cross(V,U);N/=np.linalg.norm(N,axis=-1)[...,None];world.append(X.reshape(-1,3));normals.append(N.reshape(-1,3))
    return np.concatenate(world),np.concatenate(normals)


def prices(X,N,s,order):
    Y=X+s*N;rho=np.linalg.norm(Y[:,:2],axis=1);theta=np.arctan2(Y[:,1],Y[:,0]);nr=np.sum(Y[:,:2]*N[:,:2],axis=1)/rho;nz=N[:,2]
    A=np.stack([nr*np.cos(4*m*theta) for m in range(order+1)]+[nz*np.sin((4*m+2)*theta) for m in range(order+1)]+[np.ones_like(rho)],axis=1)
    return A,rho*nr+Y[:,2]*nz,float(rho.min())


def optimize(A,h,order):
    # Include the original radius as the first direction for pricing. All physical
    # rows are repriced after every restricted LP, including both wings and walls.
    n=len(A[0]);ix=set(np.argsort(h-.975*A[:,0])[:25].tolist())
    for k in range(120):
        J=np.array(sorted(ix));res=linprog([0.]*(n-1)+[-1.],A_ub=A[J],b_ub=h[J],bounds=[(.35,1.25)]+[(-1.2,1.2)]*(n-2)+[(None,None)],method='highs',options={'threads':1})
        if not res.success:raise ValueError(res.message)
        rem=A@res.x-h;top=np.argsort(-rem)[:12]
        if rem[top[0]]<1e-8:return res.x,k+1,float(rem[top[0]])
        ix.update(top.tolist())
    raise ValueError('pricing did not finish')


def run(o):
    z=np.load(o.field,allow_pickle=False);c=z['c'];lev=z['level'];sha=hashlib.sha256(c.tobytes()).hexdigest()
    if sha!=str(z['sha']) or int(z['keep'])!=13:raise ValueError('field mismatch')
    f=release.ReleasedFamily(o.manifest,13);rows=[]
    for t in o.times:
        X,n=sections(f,c,lev,21,48,t,.27);Y,m=sections(f,c,lev,29,67,t,.719)
        for s in o.offsets:
            A,h,rho=prices(X,n,s,o.order);B,k,r2=prices(Y,m,s,o.order);lps=np.concatenate((A,B));rhs=np.concatenate((h,k));params,its,err=optimize(lps,rhs,o.order)
            row=dict(t=t,s=s,fit_points=len(A),guard_points=len(B),common_min=float(min(np.min(h-.975*A[:,0]),np.min(k-.975*B[:,0]))),optimized_min=float(np.min(rhs-lps[:,:-1]@params[:-1])),rho_min=min(rho,r2),iterations=its,pricing_gap=err,coefficients=params[:-1].tolist());rows.append(row);print(json.dumps(row),flush=True)
    Path(o.out).write_text(json.dumps(dict(field=sha,order=o.order,rows=rows),indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('field');p.add_argument('out');p.add_argument('--order',type=int,default=5);p.add_argument('--times',nargs='+',type=float,default=[0,.25,.5,.75,1]);p.add_argument('--offsets',nargs='+',type=float,default=[-.37,-.185,0,.185,.37]);run(p.parse_args())
