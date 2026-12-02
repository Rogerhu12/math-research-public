"""Angular-mean discovery on the real 707d waist with curvature contact rows.

Retains the three original observers and independently evaluates a fourth one.
Mean-step and curvature penalties constrain the update. Neither fixes 53d.
"""
import argparse
import hashlib
import importlib
import os
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded

P = importlib.import_module('2f975-structure-free-angular')
A = P.A


def jets(grid, c, row):
    j,t,rb,base,*_ = row
    return np.stack([base[...,k,:]+np.einsum('rk,ukd->rud',rb[a]@c,grid.harm[b],optimize=True)
                     for k,(a,b) in enumerate(A.W.JET)],axis=-2)


def curvature_sites(grid, c):
    sites=[]
    meanE=[];meanG=[]
    for row in grid.records:
        j,t,rb,base,E,G=row
        Y=jets(grid,c,row)
        _,_,K,*_=A.evaluate(Y,E,G)
        ie=np.unravel_index(np.argmax(K),K.shape)
        sites.append((float(K[ie]),grid,row,ie,Y[ie],j,float(t[ie[0]]),float(grid.u[ie[1]])))
        V=Y[...,1,:];U=Y[...,2,:]
        meanE.extend((P.midpoint_mean(A.dd(V,V))/E).ravel())
        meanG.extend((P.midpoint_mean(A.dd(U,U))/G).ravel())
    return sites, [[float(min(v)),float(max(v))] for v in (meanE,meanG)]


def normal_increment(grid,c,nm,mean_step):
    nr=len(c); band=np.zeros((6*nm,nr*nm))
    for row in grid.records:
        _,_,rb,*_=row
        _,_,x,y,Em,Gm=P.record(grid,c,row)
        for i in range(len(x)):
            a,b=rb[0][i],rb[1][i]; rid=np.flatnonzero((a!=0)|(b!=0))
            if len(rid)==0:continue
            e=2*np.einsum('ud,ukd->k',x[i,1:-1],grid.harm[0][1:-1,:nm])/(len(grid.u)-2)/np.sqrt(Em[i,0])
            g=2*np.einsum('ud,ukd->k',y[i,1:-1],grid.harm[1][1:-1,:nm])/(len(grid.u)-2)/np.sqrt(Gm[i,0])
            h=np.stack([(b[rid,None]*e).ravel(),(a[rid,None]*g).ravel()])
            ix=(rid[:,None]*nm+np.arange(nm)).ravel()
            l,r=np.tril_indices(len(ix));gram=h.T@h*(len(grid.u)-2)*mean_step
            band[ix[l]-ix[r],ix[r]]+=gram[l,r]
    return band


def contact_vector(site, nm, nr):
    K,grid,row,(i,k),Y,*_=site
    _,V,U,VV,VU,UU=Y
    J=np.column_stack([V,U]); metric=J.T@J
    n=-np.cross(V,U);n/=np.linalg.norm(n)
    II=np.array([[n@VV,n@VU],[n@VU,n@UU]])
    from scipy.linalg import eigh
    eig,directions=eigh(II,metric)
    idx=np.abs(eig).argmax(); curv=eig[idx];v,w=directions[:,idx]
    if abs(abs(curv)-K)>1e-8:raise ArithmeticError('curvature mismatch')
    sec=v*v*VV+2*v*w*VU+w*w*UU; tang=v*V+w*U
    aa,bb=np.linalg.solve(metric,J.T@sec)
    coeff=[np.zeros(3),-aa*n-2*curv*v*tang,-bb*n-2*curv*w*tang,v*v*n,2*v*w*n,w*w*n]
    ans=np.zeros((nr,nm));rb=row[2]
    for vec,(a,b) in zip(coeff,A.W.JET):
        ans+=rb[a][i,:,None]*(grid.harm[b][k,:nm]@vec)
    return np.sign(curv)*ans.ravel()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('parent',type=Path);parser.add_argument('reference',type=Path)
    parser.add_argument('out',type=Path);parser.add_argument('--restart',type=Path)
    parser.add_argument('--nm',type=int,default=24);parser.add_argument('--steps',type=int,default=4)
    parser.add_argument('--mean-step',type=float,default=.02);parser.add_argument('--damping',type=float,default=.00005)
    parser.add_argument('--k-limit',type=float,default=2.700);parser.add_argument('--fourth-rad',type=int,default=731)
    o=parser.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    f=A.W.Waist(o.parent,o.reference)
    if f.field_id!=P.EXPECTED:raise ValueError('requires 707d')
    s=A.N.Eq.space(A.N.A,f.m,256,np.arange(1,92),3);phy=A.N.Physical(s)
    raw=A.N.Eq.load(o.restart or o.parent,s); c=A.unpack(phy,raw)
    if not np.array_equal(phy.pack(c),raw):raise ValueError('D3 required')
    grids=[A.Grid(f,s,phy,nr,nu,.5) for nr,nu in [(256,61),(293,75),(521,91),(o.fourth_rad,123)]]
    obs=[P.score(g,c) for g in grids]
    def dump(name,co):
        path=o.out/name; tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,c=phy.pack(co),spans=s.spans,ks=s.ks,eps=f.m.eps,roots=f.m.bs,equator_multiplicity=3)
        os.replace(tmp,path)
        return path
    for step in range(o.steps+1):
        sites=[];mean=[]
        for g in grids:
            samp,mean=curvature_sites(g,c)
            sites+=samp
        high=sorted(sites,key=lambda z:-z[0]);worst=high[0]
        P.emit(stage='physical',step=step,field=P.digest(phy.pack(c)),peaks=[i['peak'] for i in obs],
               fourth_mean_ratios_to_53d=mean,curvature=[worst[0],worst[5],worst[6],worst[7]])
        if step==o.steps:break
        B,R=P.linearize(grids[0],c,o.nm,obs[0]['peak'])
        B2,R2=P.linearize(grids[1],c,o.nm,obs[1]['peak']);B+=B2;R+=R2
        del B2,R2
        if o.mean_step:
            for g in grids[:2]:B+=normal_increment(g,c,o.nm,o.mean_step)
        B[0]+=o.damping*np.maximum(B[0],1e-16)
        sc=1/np.sqrt(B[0]);B[0]*=sc**2
        for i in range(1,len(B)):B[i,:-i]*=sc[i:]*sc[:-i]
        C=cholesky_banded(B,lower=True,overwrite_ab=True,check_finite=False)
        def inv(v):return sc*cho_solve_banded((C,True),sc*v,check_finite=False)
        direction=inv(R)
        active=[z for z in high if z[0]>2.52][:48]
        if active:
            J=np.stack([contact_vector(z,o.nm,len(c)) for z in active])
            Q=np.stack([inv(v) for v in J])
            limits=np.array([o.k_limit-.001-z[0] for z in active])
            alpha=np.zeros(len(active)); gram=J@Q.T
            for sweep in range(240):
                for i in range(len(active)):
                    if gram[i,i]<1e-20:continue
                    new=max(0,alpha[i]+(J[i]@direction-limits[i])/gram[i,i])
                    direction-=(new-alpha[i])*Q[i];alpha[i]=new
            P.emit(stage='linear-contact',step=step+1,wall_count=len(active),
                   residual=float(np.max(J@direction-limits)))
        delta=direction.reshape(-1,o.nm)
        for rate in [1.,.65,.4,.25,.15,.1,.06,.04,.02,.01,.005]:
            trial=c.copy();trial[:,:o.nm]+=rate*delta
            po=[P.score(g,trial) for g in grids]
            if any(new['peak']>=old['peak'] for new,old in zip(po,obs)):continue
            gg=[g.score(trial)[0] for g in grids]
            if any(r['K']>=o.k_limit or r['D']>=3.70 or r['offset']>=1.8 or r['rho']<=.4 or r['support']<=.370 for r in gg):continue
            candidate=dump('trial.npz',trial)
            m=A.Witness.compute(candidate)['triangle_rms_lower']
            if Fraction(m)<=Fraction('.1852'):continue
            c=trial;obs=po;path=dump(f'accepted-{step+1}.npz',c)
            P.emit(stage='accepted',step=step+1,fraction=rate,field=P.digest(phy.pack(c)),
                   archive=hashlib.sha256(path.read_bytes()).hexdigest(),fourth=gg[-1],triangle=m)
            break
        else:
            P.emit(stage='stopped',step=step+1);break


if __name__=='__main__':main()
