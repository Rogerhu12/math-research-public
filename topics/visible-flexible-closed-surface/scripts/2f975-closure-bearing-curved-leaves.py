"""Price nonlinear meridian shear fibers on actual closed bearing offsets."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

s=importlib.util.spec_from_file_location('centers',Path(__file__).with_name('2f975-closure-bearing-leaf-centers.py'));centers=importlib.util.module_from_spec(s);s.loader.exec_module(centers)


def contact_data(X,n,offset,core,order,powers):
    Y=X+offset*n;rho=np.linalg.norm(Y[:,:2],axis=1);theta=np.arctan2(Y[:,1],Y[:,0]);rad=np.sum(Y[:,:2]*n[:,:2],axis=1)/rho;nz=n[:,2];d=rho-core
    # W=d*e_r+[z-B+d B_r]*e_z. For B=a_d d^j/(1-j), W_z adds -a_d d^j.
    wave=np.stack([np.sin((4*m+2)*theta) for m in range(order+1)],axis=1)
    F=np.concatenate([nz[:,None]*(d**j)[:,None]*wave for j in powers],axis=1)
    return F,d*rad+Y[:,2]*nz


def roll(A,h,limit):
    n=A.shape[1];ix=set(np.argsort(h)[:40].tolist());cost=[0.]*n+[-1.]
    for it in range(120):
        sel=np.array(sorted(ix));cols=np.column_stack((A[sel],np.ones(len(sel))));res=linprog(cost,A_ub=cols,b_ub=h[sel],bounds=[(-limit,limit)]*n+[(None,None)],method='highs',options={'threads':1})
        if not res.success:raise ValueError(res.message)
        rem=A@res.x[:-1]+res.x[-1]-h;top=np.argsort(-rem)[:15]
        if rem[top[0]]<1e-8:return res.x[:-1],float(np.min(h-A@res.x[:-1])),float(rem[top[0]]),it+1
        ix.update(top.tolist())
    raise ValueError('incomplete pricing')


def run(o):
    z=np.load(o.field,allow_pickle=False);c=z['c'];lev=z['level'];sha=hashlib.sha256(c.tobytes()).hexdigest()
    if sha!=str(z['sha']) or int(z['keep'])!=13:raise ValueError('field identity')
    f=centers.release.ReleasedFamily(o.manifest,13);recs=[]
    for t in o.times:
        two=[centers.sections(f,c,lev,n,m,t,x) for n,m,x in [(21,48,.27),(29,67,.719)]]; X=np.concatenate([p[0] for p in two]);n=np.concatenate([p[1] for p in two]);obs=centers.sections(f,c,lev,37,89,t,.439)
        for offset in o.offsets:
            best=None
            for core in o.cores:
                A,h=contact_data(X,n,offset,core,o.order,o.powers);coef,val,gap,it=roll(A,h,o.limit);B,b=contact_data(*obs,offset,core,o.order,o.powers);other=float(np.min(b-B@coef));r=dict(t=t,s=offset,R=core,merged_rows=len(h),observer_rows=len(b),min_fit=val,independent=other,iters=it,pricing_gap=gap,coef=coef.tolist())
                if best is None or min(val,other)>min(best['min_fit'],best['independent']):best=r
            recs.append(best);print(json.dumps(best),flush=True)
    Path(o.out).write_text(json.dumps(dict(field=sha,powers=o.powers,order=o.order,limit=o.limit,records=recs),indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('field');p.add_argument('out');p.add_argument('--times',type=float,nargs='+',default=[1.]);p.add_argument('--offsets',type=float,nargs='+',default=[-.37]);p.add_argument('--cores',type=float,nargs='+',default=[.83,.89,.95,1.01]);p.add_argument('--order',type=int,default=3);p.add_argument('--powers',type=int,nargs='+',default=[0,2,3,4]);p.add_argument('--limit',type=float,default=6.);run(p.parse_args())
