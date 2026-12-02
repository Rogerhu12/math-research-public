"""Nested free-metric position solve, retaining every 256-span observer.

The original four grids are always priced, alongside dense fit and an additional
untrained dense grid. Rejected curvature trials contribute their material sites
back to the linear contact solve, which uses derivatives at the true parent.
"""
import argparse
import hashlib
import importlib
import os
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded

C=importlib.import_module('2f975-structure-free-angular-curvature')
P=C.P
A=P.A


def rows(grid,c):
    out=[];hiK=0;loS=1e6;hiD=0;hiO=0;loR=1e6
    for j,rec in enumerate(grid.records):
        Y=C.jets(grid,c,rec); E,G=rec[-2:]
        _,_,K,support,offset,rho=A.evaluate(Y,E,G)
        for i in range(len(K)):
            k=int(K[i].argmax());out.append((float(K[i,k]),j,i,k))
        hiK=max(hiK,float(np.max(K)));loS=min(loS,float(np.min(support)))
        hiD=max(hiD,float(2*np.max(np.linalg.norm(Y[...,0,:],axis=-1))))
        hiO=max(hiO,float(np.max(offset)));loR=min(loR,float(np.min(rho)))
    return sorted(out,reverse=True),dict(K=hiK,support=loS,D=hiD,offset=hiO,rho=loR)


def build_site(grid, coefficient, loc):
    _,r,i,k=loc
    rec=grid.records[r];Y=C.jets(grid,coefficient,rec)
    _,_,K,*_=A.evaluate(Y,rec[-2],rec[-1])
    return float(K[i,k]),grid,rec,(i,k),Y[i,k],rec[0],float(rec[1][i]),float(grid.u[k])


def batch_scans(grids,c):
    peaks=[P.score(g,c)['peak'] for g in grids]
    z=[rows(g,c) for g in grids]
    return peaks,z


def main():
    p=argparse.ArgumentParser()
    for s in ('parent','reference','restart','out'): p.add_argument(s,type=Path)
    p.add_argument('--spans',type=int,default=512)
    p.add_argument('--nm',type=int,default=30);p.add_argument('--degree',type=int,default=107)
    p.add_argument('--steps',type=int,default=10);p.add_argument('--mean-step',type=float,default=.015)
    p.add_argument('--damping',type=float,default=.00004);p.add_argument('--k',type=float,default=2.700)
    p.add_argument('--fit-old',action='store_true');p.add_argument('--lift-only',action='store_true')
    o=p.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    F=A.W.Waist(o.parent,o.reference)
    if F.field_id!=P.EXPECTED:raise ValueError('707d baseline required')
    s=A.N.Eq.space(A.N.A,F.m,o.spans,np.arange(1,o.degree+1),3);phy=A.N.Physical(s)
    c=A.unpack(phy,A.N.Eq.load(o.restart,s))
    def write(fname,z):
        f=o.out/fname;t=f.with_suffix('.partial.npz')
        np.savez(t,c=phy.pack(z),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
        os.replace(t,f);return f
    write('lift.npz',c)
    nr=o.spans
    mesh=[(256,61),(293,75),(521,91),(731,123),(nr+7,89),(nr+47,101),(2*nr+17,147)]
    grids=[A.Grid(F,s,phy,r,k,.5) for r,k in mesh]
    peaks,scans=batch_scans(grids,c)
    def record(step,c,peaks,scans):
        P.emit(stage='physical',step=step,physical=P.digest(phy.pack(c)),meshes=mesh,peaks=peaks,
               geometry=[g for q,g in scans])
    record(0,c,peaks,scans)
    if o.lift_only:return
    fit=([0,1,4,5] if o.fit_old else [4,5])
    for step in range(1,o.steps+1):
        B,R=P.linearize(grids[fit[0]],c,o.nm,peaks[fit[0]])
        for i in fit[1:]:
            BF,RF=P.linearize(grids[i],c,o.nm,peaks[i]);B+=BF;R+=RF
        if o.mean_step:
            for i in fit:B+=C.normal_increment(grids[i],c,o.nm,o.mean_step)
        B[0]+=o.damping*np.maximum(B[0],1e-17)
        sc=1/np.sqrt(B[0]);B[0]*=sc**2
        for k in range(1,len(B)):B[k,:-k]*=sc[k:]*sc[:-k]
        fac=cholesky_banded(B,lower=True,overwrite_ab=True,check_finite=False)
        def inv(v):return sc*cho_solve_banded((fac,True),sc*v,check_finite=False)
        free=inv(R)
        def tol(old):return max(o.k,old-1e-8)
        # Each dense scanner contributes its own top sites. Additional sites
        # from nonlinear pricing stay in the dictionary for all retries.
        pool={}
        for i,(ordered,g) in enumerate(scans):
            for loc in ordered[:5]:
                if loc[0]>o.k-.08:pool[i,*loc[1:]]=loc
        result=None
        for pricing in range(4):
            sites=[build_site(grids[key[0]],c,loc) for key,loc in pool.items()]
            dc=free.copy()
            if sites:
                J=np.stack([C.contact_vector(z,o.nm,len(c)) for z in sites]); Q=np.stack([inv(r) for r in J])
                limits=np.array([o.k-.001-z[0] for z in sites]);gram=J@Q.T
                alpha=np.zeros(len(J))
                for _ in range(160):
                    for k in range(len(J)):
                        if gram[k,k]<1e-22:continue
                        new=max(0,alpha[k]+(J[k]@dc-limits[k])/gram[k,k])
                        dc-=(new-alpha[k])*Q[k];alpha[k]=new
            candidate_sites={}
            for rate in [1.,.7,.45,.3,.2,.13,.08,.045,.025,.012,.006,.003]:
                trial=c.copy();trial[:,:o.nm]+=rate*dc.reshape(len(c),o.nm)
                new=[P.score(g,trial)['peak'] for g in grids]
                if max(new)>=max(peaks):continue
                rs=[]
                for i,g in enumerate(grids):
                    ordered,state=rows(g,trial);rs.append((ordered,state))
                    if state['support']<=.370 or state['D']>=3.70 or state['offset']>=1.8 or state['rho']<=.4:break
                    if state['K']>tol(scans[i][1]['K']):
                        for loc in ordered[:4]:
                            if loc[0]>o.k-.001:candidate_sites[i,*loc[1:]]=loc
                        break
                else:
                    m=A.Witness.compute(write('trial.npz',trial))['triangle_rms_lower']
                    if Fraction(m)>Fraction('.1852'):
                        result=trial,new,rs,m,rate,pricing;break
            if result is not None:break
            added=set(candidate_sites)-set(pool)
            if not added:break
            pool.update(candidate_sites)
        if result is None:P.emit(stage='stop',step=step,sites=len(pool));break
        c,peaks,scans,m,rate,pricing=result
        f=write(f'step-{step}.npz',c)
        P.emit(stage='accepted',step=step,rate=rate,pricing=pricing,sites=len(pool),mat=m,
               archive=hashlib.sha256(f.read_bytes()).hexdigest())
        record(step,c,peaks,scans)


if __name__=='__main__':main()
