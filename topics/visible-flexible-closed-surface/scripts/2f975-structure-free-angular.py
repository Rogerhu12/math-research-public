"""Nonzero angular Gram modes of the real co-rotating 707d waist.

The averaging rows use equal midpoint angles on a full reflection sector. The
off-diagonal has odd reflection parity. Fit and independently score against the
candidate's own complete rotational mean, retaining its static physical marks.
"""
import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded

A = importlib.import_module('3f95_strong_waist_r410_span_exchange')
EXPECTED = '707d7b491b947f2e9b62bd5058b78718b06fbf4a40e5f5223625f5bfabd2a8e6'


def digest(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()


def emit(**row):
    print(json.dumps(row, allow_nan=False), flush=True)


def midpoint_mean(a):
    return a[:,1:-1].mean(axis=1,keepdims=True)


def record(g, c, entry):
    j,t,rb,base,oldE,oldG=entry
    V=base[...,1,:]+np.einsum('rk,ukd->rud',rb[1]@c,g.harm[0],optimize=True)
    U=base[...,2,:]+np.einsum('rk,ukd->rud',rb[0]@c,g.harm[1],optimize=True)
    Em=midpoint_mean(A.dd(V,V)); Gm=midpoint_mean(A.dd(U,U))
    x=V/np.sqrt(Em)[:,:,None]; y=U/np.sqrt(Gm)[:,:,None]
    a=A.dd(x,x); b=A.dd(x,y); d=A.dd(y,y)
    residual=np.stack([a-1,np.sqrt(2)*b,d-1],axis=-1)
    norm=(abs(a+d-2)+np.hypot(a-d,2*b))/2
    return residual,norm,x,y,Em,Gm


def score(grid,c):
    peak=0.;ss=0.;n=0
    for entry in grid.records:
        z,op,*_=record(grid,c,entry)
        peak=max(peak,op.max());ss+=np.sum(z*z);n+=op.size
    return dict(peak=float(peak), rms=float(np.sqrt(ss/n)))


def linearize(grid,c,nm,peak):
    nr=c.shape[0]; band=np.zeros((6*nm,nr*nm))
    rhs=np.zeros(nr*nm)
    H=grid.harm[0][:,:nm,:]; D=grid.harm[1][:,:nm,:]
    for entry in grid.records:
        z,norm,x,y,Em,Gm=record(grid,c,entry)
        rb=entry[2]
        for i in range(len(z)):
            r0,r1=rb[0][i],rb[1][i]
            ids=np.flatnonzero((r0!=0)|(r1!=0))
            if not len(ids):continue
            def coeff(tangent, angular, radial, divisor):
                base=np.einsum('ud,ukd->uk',tangent,angular)/np.sqrt(divisor)
                return (base[:,None,:]*radial[None,ids,None]).reshape(len(base),-1)
            p=2*coeff(x[i],H,r1,Em[i,0]); g=2*coeff(y[i],D,r0,Gm[i,0])
            mix=(coeff(y[i],H,r1,Em[i,0])+coeff(x[i],D,r0,Gm[i,0]))*np.sqrt(2)
            pm=p[1:-1].mean(axis=0); gm=g[1:-1].mean(axis=0)
            p-=(1+z[i,:,0,None])*pm; g-=(1+z[i,:,2,None])*gm
            mix-=z[i,:,1,None]*(pm+gm)*.5
            jac=np.stack([p,mix,g],axis=1)
            weight=np.sqrt(.1+.9*(norm[i]/peak)**6)
            wjac=(jac*weight[:,None,None]).reshape(-1,jac.shape[-1])
            r,cold=np.tril_indices(jac.shape[-1]);block=wjac.T@wjac
            idx=(ids[:,None]*nm+np.arange(nm)).ravel()
            band[idx[r]-idx[cold],idx[cold]]+=block[r,cold]
            rhs[idx]-=wjac.T@(z[i]*weight[:,None]).ravel()
    return band,rhs


def main():
    opt=argparse.ArgumentParser(description=__doc__)
    opt.add_argument('parent',type=Path);opt.add_argument('reference',type=Path)
    opt.add_argument('out',type=Path)
    opt.add_argument('--fit',type=int,default=256);opt.add_argument('--angles',type=int,default=61)
    opt.add_argument('--nm',type=int,default=15);opt.add_argument('--steps',type=int,default=3)
    opt.add_argument('--damping',type=float,default=2e-5)
    opt.add_argument('--restart',type=Path)
    o=opt.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    F=A.W.Waist(o.parent,o.reference)
    if F.field_id!=EXPECTED:raise ValueError('different initial field')
    s=A.N.Eq.space(A.N.A,F.m,256,np.arange(1,92),3)
    phy=A.N.Physical(s)
    raw=A.N.Eq.load(o.restart or o.parent,s);c=A.unpack(phy,raw)
    if not np.array_equal(phy.pack(c),raw):raise ValueError('lost D3 parity')
    if o.angles<32 or not 1<=o.nm<=c.shape[1]:raise ValueError('bad mode resolution')
    grids=[A.Grid(F,s,phy,nr,nu,.5) for nr,nu in
           [(o.fit,o.angles),(o.fit+37,o.angles+14),(o.fit*2+9,o.angles+30)]]
    for g in grids:
        angles=g.u[1:-1]
        if not np.allclose(angles,(np.arange(len(angles))+.5)*np.pi/(3*len(angles)),rtol=0,atol=1e-15):
            raise ValueError('non-midpoint quadrature')
    def save(name,co):
        dest=o.out/name;tmp=dest.with_suffix('.tmp.npz')
        np.savez(tmp,c=phy.pack(co),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
        os.replace(tmp,dest)
        return dest
    prev=[score(g,c) for g in grids]; step=0
    emit(stage='initial',field=digest(phy.pack(c)),grids=prev,unknowns=c.shape[0]*o.nm)
    for step in range(1,o.steps+1):
        Bs=[];Rs=[]
        for g,m in zip(grids[:2],prev[:2]):
            B,R=linearize(g,c,o.nm,m['peak']);Bs.append(B);Rs.append(R)
        B=Bs[0]+Bs[1];rhs=Rs[0]+Rs[1]
        B[0]+=np.maximum(B[0],1e-16)*o.damping
        scale=1/np.sqrt(B[0]);B[0]*=scale**2
        for k in range(1,len(B)):B[k,:-k]*=scale[k:]*scale[:-k]
        ch=cholesky_banded(B,lower=True,overwrite_ab=True,check_finite=False)
        dx=(scale*cho_solve_banded((ch,True),rhs*scale,check_finite=False)).reshape(-1,o.nm)
        for fraction in [1.,.5,.25,.125,.0625,.03125,.015625]:
            trial=c.copy();trial[:,:o.nm]+=fraction*dx
            obs=[score(g,trial) for g in grids]
            if any(z['peak']>=old['peak'] for z,old in zip(obs,prev)):continue
            physical=grids[-1].score(trial)[0]
            if physical['K']>=2.70 or physical['support']<=.370 or physical['D']>=3.70 or physical['rho']<=.4 or physical['offset']>=1.8:continue
            mat=A.Witness.compute(save('trial.npz',trial))['triangle_rms_lower']
            from fractions import Fraction
            if Fraction(mat)<=Fraction('.1852'):continue
            c=trial;prev=obs
            path=save(f'free-{step}.npz',c)
            emit(stage='accepted',step=step,fraction=fraction,field=digest(phy.pack(c)),
                 archive=hashlib.sha256(path.read_bytes()).hexdigest(),grids=obs,
                 geometry_samples=physical,triangle_lower=mat)
            break
        else:
            emit(stage='no-descent',step=step,grids=prev);break


if __name__=='__main__':
    main()
