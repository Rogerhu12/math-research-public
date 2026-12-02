"""Locate continuous-variable principal-curvature and Gram contacts on the actual five-time C3 position."""
import argparse
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

F=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-columns')
T,A,S=F.T,F.A,F.S

def geom(y,g):
    p=np.moveaxis(y,0,-2)
    ev,_,k,*_=A.evaluate(p,g[...,0,0],g[...,1,1])
    return ev,k

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('native','reference','overlay','field','out'):p.add_argument(n,type=Path)
    p.add_argument('--radial',type=int,default=51);p.add_argument('--angles',type=int,default=67)
    p.add_argument('--phases',type=int,default=19);p.add_argument('--refine',type=int,default=6)
    a=p.parse_args();f=F.load(a.native,a.reference,a.overlay,a.field)
    u=2*np.pi/3*np.arange(a.angles)/a.angles;phases=np.linspace(0,np.pi/3,a.phases);best={}
    az=[F.harmonics(f.phy,u,k) for k in range(3)]
    for j in (5,0,4,1):
        t=np.unique(np.r_[np.linspace(0,1,a.radial),np.linspace(.01,.115,49),np.linspace(.885,.99,49)])
        if j in (4,1):t=t[f.m.base(j,t)[0]>f.m.ri]
        for i in range(0,len(t),8):
            x=t[i:i+8];base=f.base.base.six(j,x,u,0.);rb=T.radial(f.s,f.ix,f.base,j,x)
            g=f.base.original.geometry(j,x,np.array([0.]))[0]
            for k,h in enumerate(phases):
                rot=T.rot(h);y=f.base.warp(base@rot)@rot.T;c=F.mix(f.c,h)
                for jet,(n,m) in enumerate(A.W.JET):y[jet]+=np.einsum('ri,id,udk->ruk',rb[n],c,az[m],optimize=True)
                ev,curve=geom(y,g)
                for label,v in (('upper',ev[...,0]),('lower',ev[...,1]),('curvature',curve)):
                    ii,uu=np.unravel_index(v.argmax(),v.shape)
                    row=[float(v[ii,uu]),int(j),float(x[ii]),float(u[uu]),float(h),label]
                    key=(j,k,label)
                    if key not in best or row[0]>best[key][0]:best[key]=row
    def literal(j,q,label):
        x,w,h=q
        y=f.six(j,np.array([x]),np.array([w+h]),h)
        g=f.metric(j,np.array([x]),np.array([w+h]));ev,curve=geom(y,g)
        return float(curve[0,0] if label=='curvature' else ev[0,0,int(label=='lower')])
    top={};actual={}
    for group in ('Gram','curvature'):
        rows=sorted((r for r in best.values() if (r[-1]=='curvature')==(group=='curvature')),reverse=True)
        top[group]=rows[:24];chosen=[];actual[group]=[]
        for row in rows:
            v,j,x,w,h,label=row
            if any(j==r[1] and label==r[-1] and abs(x-r[2])<.006 and abs(w-r[3])<.10 and abs(h-r[4])<.10 for r in chosen):continue
            chosen.append(row)
            if len(chosen)>=a.refine:break
        for v,j,x,w,h,label in chosen:
            start=np.array([x,w,h]);check=literal(j,start,label)
            if abs(check-v)>2e-11:raise ArithmeticError(('literal/rotating coordinate disagreement',v,check))
            simp=np.stack((start,start+[.0008,0,0],start+[0,.012,0],start+[0,0,.014 if h<.98 else -.014]))
            res=minimize(lambda z:-literal(j,z,label),start,method='Nelder-Mead',bounds=[(0,1),(w-.18,w+.18),(0,np.pi/3)],
                         options={'initial_simplex':simp,'maxiter':95,'fatol':2e-12,'xatol':4e-8})
            row=[float(-res.fun),j,*map(float,res.x),label];actual[group].append(row)
            print(json.dumps(dict(polished=row)),flush=True)
        actual[group].sort(reverse=True)
    a.out.write_text(json.dumps(dict(field=f.physical,metric=f.metric_id,source=S.sha(__file__),
        radial=a.radial,angles=a.angles,phases=a.phases,seeded=top,polished=actual)))
if __name__=='__main__':main()
