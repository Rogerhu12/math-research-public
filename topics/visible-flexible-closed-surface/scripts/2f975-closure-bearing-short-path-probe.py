"""Numerical search for short chords whose material paths exceed the comparison cutoff."""
import argparse
import hashlib
import importlib.util
import json
from math import gcd
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree


def probe(o):
    p=Path(__file__).with_name('2f975-closure-bearing-release.py')
    spec=importlib.util.spec_from_file_location('release',p)
    R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R)
    with np.load(o.field,allow_pickle=False) as z:
        c=z['c'];level=z['level'];sha=str(z['sha'])
        if int(z['keep'])!=13 or hashlib.sha256(c.tobytes()).hexdigest()!=sha:raise ValueError('field')
    f=R.ReleasedFamily(o.manifest,13);ns,nu,nt=o.grid
    x0=np.linspace(0,1,1025);edges=[0.];lengths=[]
    for j in range(6):
        v=f.profile(j,x0)[1];arc=cumulative_trapezoid(np.hypot(*v),x0,initial=0.)
        lengths.append(arc);edges.append(arc[-1]+edges[-1])
    L=edges[-1];a=np.arange(2*ns)*L/(2*ns);u=np.arange(2*nu)*np.pi/nu
    groups=[]
    for j in range(6):
        keep=(a>=edges[j])&(a<edges[j+1]);x=np.interp(a[keep]-edges[j],lengths[j],x0)
        r,az=f.basis(j,x,u,*level[:2]);speed=np.hypot(*f.profile(j,x)[1])
        groups.append((j,np.where(keep)[0],x,r,az,speed))
    i,k=np.indices((ns,nu));src=(i*nu+k).ravel();near=2*o.r
    dirs=[(da,du) for da in range(0,o.order+1) for du in range(-o.order,o.order+1)
          if (da or du>0) and gcd(da,abs(du))==1]
    allout=[]
    for it,t in enumerate(.5-.5*np.cos(np.pi*np.arange(nt)/(nt-1))):
        tw=np.polynomial.chebyshev.chebvander(1-2*t,int(level[2])).ravel();ct=np.tensordot(tw,c,axes=(0,0))
        fine=np.empty((3,2*ns,2*nu,3))
        for j,index,x,r,az,speed in groups:
            six=f.six(j,x,u,t*np.pi/3)[:3].copy()
            for h,(d,b) in enumerate(R.physical.JETS[:3]):
                six[h]+=np.einsum('xi,uf,ifc->xuc',r[d],az[b],ct,optimize=True)
            six[1]/=speed[:,None,None];fine[:,index]=six
        X=fine[0,::2,::2].reshape(-1,3);tree=cKDTree(X);W=[];P=[];Q=[]
        for da,du in dirs:
            ia=(i+da)%ns;ku=(k+du)%nu;dst=(ia*nu+ku).ravel()
            vec=fine[1]*(da*L/ns)+fine[2]*(du*2*np.pi/nu)
            vel=np.linalg.norm(vec,axis=-1);distance=(vel[2*i,2*k]+4*vel[(2*i+da)%(2*ns),(2*k+du)%(2*nu)]+vel[2*ia,2*ku])/6
            P.extend([src,dst]);Q.extend([dst,src]);W.extend([distance.ravel(),distance.ravel()])
        G=coo_matrix((np.concatenate(W),(np.concatenate(P),np.concatenate(Q))),shape=(len(X),len(X))).tocsr()
        pairs=0;missing=0;worst=None;cut=np.pi/o.K
        # Each finite path uses Simpson-quadrature lengths for the true derivatives.
        # These values and their maxima locate candidates for an interval verifier.
        sources=np.arange((it%o.stride),len(X),o.stride)
        for start in range(0,len(sources),20):
            ss=sources[start:start+20];path=dijkstra(G,directed=False,indices=ss,limit=2*cut)
            for source,ds,ids in zip(ss,path,tree.query_ball_point(X[ss],near)):
                ids=np.asarray(ids,dtype=int);ids=ids[ids!=source]
                if not len(ids):continue
                pairs+=len(ids);missing+=int(np.count_nonzero(ds[ids]>cut))
                q=ids[np.argmax(ds[ids])];length=float(ds[q])
                if worst is None or length>worst['path']:
                    def label(v):return [float((v//nu)*L/ns),float((v%nu)*2*np.pi/nu)]
                    worst=dict(path=length,chord=float(np.linalg.norm(X[q]-X[source])),p=label(source),q=label(q))
        allout.append(dict(t=float(t),pairs=pairs,uncovered=missing,worst=worst))
    return dict(field=sha,grid=o.grid,stride=o.stride,order=o.order,meridian_period=L,cutoff=np.pi/o.K,
                diameter_cut=near,slices=allout)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('field')
    p.add_argument('--grid',nargs=3,type=int,default=[64,64,5]);p.add_argument('--order',type=int,default=3)
    p.add_argument('--stride',type=int,default=8);p.add_argument('--K',type=float,default=2.71)
    p.add_argument('--r',type=float,default=.3685);args=p.parse_args();print(json.dumps(probe(args)))
