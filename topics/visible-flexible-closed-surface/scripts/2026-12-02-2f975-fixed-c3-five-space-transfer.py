"""Knot insertion and two-angular-phase column transfer for the five-time physical field."""
import argparse
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline

F=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-columns')
T=F.T

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('native','reference','overlay','previous','out'):p.add_argument(k,type=Path)
    p.add_argument('--spans',type=int,default=256);p.add_argument('--degree',type=int,default=22)
    a=p.parse_args();old=F.load(a.native,a.reference,a.overlay,a.previous)
    news,nphy,nix=T.space(old.base,a.spans,a.degree)
    if a.spans%old.s.spans or nphy.n<old.phy.n:raise ValueError('non-nested spline or Fourier basis')
    oldcoef=np.zeros((old.s.nr,5,2*old.phy.n-1));oldcoef[old.ix]=np.moveaxis(old.c,0,1)
    co=np.pad(oldcoef,((3,3),(0,0),(0,0)))
    spl=BSpline(old.s.bs.t,co,5)
    for t in np.unique(news.bs.t):
        while np.sum(spl.t==t)<np.sum(news.bs.t==t):spl=spl.insert_knot(t)
    if not np.array_equal(spl.t,news.bs.t):raise ValueError('radial knots mismatch')
    raw=spl.c[3:-3]
    if np.any(raw[~nix]):raise ValueError('old compact support lost')
    rr=np.moveaxis(raw[nix],1,0);n=old.phy.n;nn=nphy.n
    c=np.zeros((5,int(nix.sum()),2*nn-1));c[:,:,:n]=rr[:,:,:n];c[:,:,nn:nn+n-1]=rr[:,:,n:]
    new=F.Family(old.base,a.spans,a.degree,c)
    q=np.linspace(0,1,309);u=np.linspace(-.24,2.36,77)
    error=[]
    for order in (0,1,2):
        a0=old.s.bs(q,order)[:,old.ix];an=news.bs(q,order)[:,nix]
        err=0.
        for fiber in range(5):
            for b in range(3-order):
                z0=np.einsum('ri,id,udk->ruk',a0,old.c[fiber],F.harmonics(old.phy,u,b),optimize=True)
                zn=np.einsum('ri,id,udk->ruk',an,c[fiber],F.harmonics(nphy,u,b),optimize=True)
                err=max(err,float(np.max(abs(zn-z0))))
        error.append(err)
    if max(error)>1e-9:raise ArithmeticError(('transfer exceeded jet tolerance',error))
    tmp=a.out.with_suffix('.tmp.npz')
    np.savez(tmp,c=c,spans=a.spans,degree=a.degree,k=old.base.k,metric=new.metric_id,physical=new.physical)
    tmp.replace(a.out)
    print(json.dumps(dict(parent=old.physical,child=new.physical,metric=new.metric_id,
         old_controls=old.c.size,controls=c.size,source=F.S.sha(__file__),archive=F.S.sha(a.out),jet_error=error)),flush=True)
if __name__=='__main__':main()
