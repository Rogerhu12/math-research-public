"""Minimum-coefficient correction of literal off-grid principal-curvature contacts on the five-time C3 family."""
import argparse
import gc
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,hstack,vstack

F=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-columns')
R=importlib.import_module('2026-12-02-2f975-fixed-c3-five-contact-solve')
C,T,A,G,S=F.C,F.T,F.A,F.G,F.S

def point(f,j,x,w,h):
    g=A.Grid.__new__(A.Grid);u=np.array([w]);t=np.array([x]);g.u=u
    g.harm=[F.harmonics(f.phy,u,k) for k in range(3)]
    rb=T.radial(f.s,f.ix,f.base,j,t)
    g0=f.base.original.geometry(j,t,np.array([0.]))[0]
    y=f.six(j,t,u+h,h)@T.rot(-h)
    g.records=[(j,t,rb,np.moveaxis(y,0,-2),g0[...,0,0],g0[...,1,1])]
    return g

def tensor(J,h):
    return hstack([p*J for p in F.weights(h)],format='csr')

def least_change(J,b):
    norms=np.sqrt(J.multiply(J).sum(axis=1).A1)
    nz=norms>1e-15
    A0=J[nz].multiply((1/norms[nz])[:,None]).tocsr();bb=b[nz]/norms[nz]
    x=np.zeros(J.shape[1]);active=set()
    for _ in range(8):
        v=bb-A0@x
        if v.max()<1e-10:break
        viol=np.flatnonzero(v>1e-10);selected=viol[np.argsort(-v[viol])[:18]]
        active.update(selected.tolist());ii=np.array(sorted(active));L=A0[ii]
        mat=(L@L.T).toarray();mats=(mat+mat.T)/2
        # Variables are scaled to keep objective values well above floating ftol.
        scale=max(float(np.max(abs(bb[ii]))),1e-12);rhs=bb[ii]/scale
        def fun(q):
            g=mats@q-rhs
            return .5*float((g-rhs)@q),g
        res=minimize(fun,np.zeros(len(ii)),jac=True,method='L-BFGS-B',bounds=[(0,None)]*len(ii),
                     options={'maxiter':1200,'ftol':1e-17,'gtol':1e-10})
        x=(L.T@res.x)*scale
    return x,len(active),float(np.max(bb-A0@x))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('native','reference','overlay','parent','contacts','out'):p.add_argument(k,type=Path)
    p.add_argument('--target',type=float,default=2.685)
    a=p.parse_args();f=F.load(a.native,a.reference,a.overlay,a.parent)
    c=f.c;s,phy,ix=f.s,f.phy,f.ix;zero=np.zeros_like(c[0]);n=zero.shape[1]
    specs=[(256,103,0.,0.,False),(256,106,.5,0.,False),(268,109,.217,0.,False),
          (521,129,.7291,0.,False),(601,143,.3511,0.,False),(757,157,.417,0.,False),
          (257,108,.411,np.pi/9,True),(287,107,.333,np.pi/6,True),(311,119,.283,np.pi/3,True),
          (369,127,.619,np.pi/14,True),(411,137,.517,0.,True),(313,113,.862,5*np.pi/18,True),
          (383,131,.118,np.pi/18,True),(339,121,.781,2*np.pi/9,True),
          (581,133,.529,7*np.pi/36,True),(471,139,.269,11*np.pi/36,True)]
    grids=[];phase=[x[3] for x in specs]
    for sp in specs:
        g=T.grid(f.base,s,phy,ix,*sp);g.harm=[F.harmonics(phy,g.u,k) for k in range(3)]
        F.install(g,F.mix(c,sp[3]));grids.append(R.compact(g,zero));del g;gc.collect()
    hp=json.loads(a.contacts.read_text());extra={}
    for label in ('Gram','curvature'):
        for _,j,x,w,h,kind in hp['seeded'][label]+hp['polished'][label]:
            extra[(j,x,w,h)]=None
        if label=='curvature':
            for _,j,x,w,h,kind in hp['polished'][label]:
                for dx in (-.0035,-.0015,0.,.0015,.0035):
                    for dw,dh in ((0.,0.),(-.035,0.),(.035,0.),(0.,-.035),(0.,.035)):
                        extra[(j,x+dx,w+dw,float(np.clip(h+dh,0,np.pi/3)))]=None
    for j,x,w,h in extra:
        grids.append(point(f,j,x,w,h));phase.append(h)
    def observe(d):
        rs=[g.score(F.mix(d,h))[0] for g,h in zip(grids,phase,strict=True)]
        return max(y['peak'] for y in rs),max(y['K'] for y in rs),rs
    old,oldk,rows=observe(0*c);phase2=sorted(set(x[3] for x in specs))
    bands=[]
    for h in phase2:
        b=C.band(f.base,s,phy,ix,h,17,227)
        b.blocks=[(r,[t[:,:n] for t in hh],y) for r,hh,y in b.blocks];bands.append(b)
    minband=lambda y:min(v for b,h in zip(bands,phase2,strict=True) for v in b.data(F.mix(y,h)))
    before=minband(c);allJ=[];rhs=[]
    for g,h in zip(grids,phase,strict=True):
        gap,J=G.curvature_constraints([g],zero,a.target)
        idx=np.flatnonzero(gap<.035)
        if len(idx):allJ.append(tensor(J[idx],h));rhs.append(-gap[idx])
    for b,h in zip(bands,phase2,strict=True):
        low,val,J=b.data(F.mix(c,h),True)
        inds=np.argsort(val)[:24];allJ.append(tensor(J[inds],h));rhs.append(.00020-val[inds])
    J=vstack(allJ,format='csr');b=np.concatenate(rhs);del allJ
    direction,num,res=least_change(J,b);direction=direction.reshape(c.shape)
    best=None
    for alpha in (1.,1.3,1.7,2.2,.8,.55,.35,.2):
        d=alpha*direction;lo=minband(c+d)
        if lo<min(.00018,.85*before):continue
        val,k,rs=observe(d)
        if val>1.45*old or k>=oldk:continue
        if min(r['support'] for r in rs)<=.370 or max(r['offset'] for r in rs)>=1.8 or max(r['D'] for r in rs)>=3.70:continue
        rank=(max(k-2.695,0),val)
        if best is None or rank<best[0]:best=(rank,d,lo,val,k,alpha)
    out=dict(parent=f.physical,metric=f.metric_id,source=S.sha(__file__),inputs=S.sha(a.contacts),
           prior_gram=old,prior_curvature=oldk,prior_branch=before,rows=J.shape[0],working_set=num,linear_miss=res,
           extra_points=len(extra),spatial_grid_count=len(specs))
    if best is not None:
        _,d,lo,val,k,alpha=best;cc=c+d;fnew=F.Family(f.base,s.spans,phy.n-1,cc)
        temp=a.out.with_suffix('.tmp.npz')
        np.savez(temp,c=cc,spans=s.spans,degree=phy.n-1,k=f.base.k,physical=fnew.physical,metric=f.metric_id)
        temp.replace(a.out)
        out.update(physical=fnew.physical,archive=S.sha(a.out),peak=val,maximum_curvature=k,band=lo,alpha=alpha)
    print(json.dumps(out),flush=True)
if __name__=='__main__':main()
