"""Enclose both original quintic derivative selections with five-dimensional dual stencils."""
from fractions import Fraction
import json
import math
from pathlib import Path
import sys

import numpy as np

from r596_full_physical_trial_load import NAMES, HASH
from r628_correlated_meridian_model_errors import unique, weighted_controls
from r628_joint_nonlinear_meridian_source import DT, digest, restrict, mappath
from r628_joint_first_weak_variation import restrict_quadratic
from r607_join_weak_quadratic import MANIFEST
from r508_material_scalar import Ball

UP=1.000000001
TINY=1.e-145
MASS=np.where(np.arange(47),.5,1.)
MODES=3*np.arange(47)
RESERVES=(4.79154174e-10,2.43e-10)


def inverse(A):
    n=len(A)
    w=[[Fraction(x) for x in row]+[Fraction(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=max(range(j,n),key=lambda m:abs(w[m][j]))
        w[k],w[j]=w[j],w[k]
        pivot=w[j][j]
        w[j]=[z/pivot for z in w[j]]
        for i in range(n):
            if i!=j:
                a=w[i][j];w[i]=[s-a*t for s,t in zip(w[i],w[j])]
    C=[[float(x) for x in row[n:]] for row in w]
    E=[[float(abs(Fraction(c)-v))*UP+TINY for c,v in zip(cr,row[n:])] for cr,row in zip(C,w)]
    return np.array(C,DT),np.array(E,DT)


def bounds_at(k,grid,fields,anchor):
    """All columns and field frequencies separately, with both original solves included."""
    lo,hi=(0,anchor) if k<anchor else (anchor,len(grid)-1)
    if k==anchor:raise ValueError("the four windows exclude the joint averaged slope")
    start=max(lo,min(k-2,hi-4));ix=np.arange(start,start+5)
    z=grid[ix]-grid[k];h=np.max(abs(z));x=z/h
    if not np.all(abs(x)<=1) or not np.all((grid[ix]/2<=grid[k])&(grid[k]/2<=grid[ix])):
        raise ValueError("Sterbenz geometry")
    # Identical design as the original binary64 driver. The accepted R596
    # perturbation of this whole matrix is retained on the other four rows.
    A=np.vstack([x**j for j in range(5)])
    if not(np.all(A[0]==1) and A[0,0]==1 and np.max(abs(A[:,0]))<=1):
        raise ArithmeticError("original first-column pivot criterion")
    B,E=inverse(A);ab=np.abs(B)+E
    norm=np.max(ab.sum(axis=1))*UP
    if norm*1e-11>.01:raise ArithmeticError("original five-point solve")
    y=fields[ix].astype(DT);mid=fields[k].astype(DT)
    dy=y-mid
    ddy=(abs(y)+abs(mid))*5e-18+TINY
    Y=dy.reshape(5,-1);EY=ddy.reshape(5,-1)
    # Write the constant exactly as a separate polynomial. The term at x=0
    # sets q0 to y_k identically in A^T q=y.
    g=(abs(B.T@Y)+(E.T+2e-17*ab.T)@abs(Y)+ab.T@EY).reshape((5,)+mid.shape)*UP
    g[0]=abs(mid)
    scales=[]
    for m,b in ((1,1/h),(2,2/h**2)):
        wc=B[:,m]*DT(b);be=abs(b)*3e-14
        W=(np.max(abs(wc)+E[:,m]*abs(b))+norm*be)/(1-norm*1e-11)*UP
        wm=(abs(wc)+E[:,m]*abs(b)+norm*(1e-11*W+be))*UP
        common=1e-11*W
        resid=np.full(5,common,dtype=DT);resid[m]+=be
        # Uniform in all five-by-five partial-pivot choices; this first
        # certificate uses only the original uniform R596 row bound.
        no_pivot=np.einsum('i,ijk->jk',resid,g)
        # All possible pivots: |L|<=1+2u and max|U_{ij}|<2^i*1.000001.
        # The first input row is exact ones, regardless of power evaluation.
        # Include both triangular solves and the LU residual in gamma_50.
        rho50=32*50*2**-53/(1-50*2**-53)
        resid[0]=min(common,rho50*wm.sum()*UP)
        any_pivot=np.einsum('i,ijk->jk',resid,g)
        # If IDAMAX obeys its published first-maximum contract, the all-ones
        # row stays first throughout. Forward substitution yields zero here.
        # The unit diagonal of U makes its back-substitution row a 5-term sum.
        resid[0]=min(resid[0],16*2**-53/(1-16*2**-53)*wm.sum()*UP)
        first=np.einsum('i,ijk->jk',resid,g)
        dot=np.einsum('i,ijk->jk',wm,abs(y))*3e-15+TINY
        scales.append(2*(np.stack((no_pivot,any_pivot,first))+dot)*UP+TINY)
    return scales


def read_fields(root,grid):
    dst=[]
    for name,want in zip(NAMES,HASH):
        p=unique(root,name+'.bin')
        if digest(p)!=want:raise ValueError('input '+name)
        dst.append(np.fromfile(p,dtype='<f8')[:-2].reshape(len(grid),47))
    return np.stack(dst,axis=-1)



def arithmetic_price(root,side,trial,weak,tau):
    """Pure center arithmetic; the complete projected density error stays in its L2 form."""
    cache=root/'cache';base=json.loads((cache/side/'reference.json').read_text())
    raw=mappath(cache/'reference.bin');t=trial['trial'];starts=[v[0] for v in t]
    n=np.arange(355);co=np.zeros((2,355),DT)
    nterms=np.zeros(2,int)
    for l,r,fields in base['pieces']:
        i=int(l>=tau[1]);h=tau[i+1]-tau[i];nterms[i]+=1
        v=[]
        for off,m,e,_ in fields:
            z=raw[off//8:off//8+13*(m+1)].reshape(13,m+1).astype(DT)
            v.append((np.sum(abs(z))*UP+TINY,np.sum(abs(z[1:]))*UP+TINY,z[0,0],e))
        if max(base['pr'])>1e-12 or max(max(d) for d in base['rad'])>1e-12:return np.full((2,7,355),1e100)
        F,W,X,C,M,p,a,wi,u,k=v
        if W[3]+W[0]*1e-9>.01 or W[1]>.5:return np.full((2,7,355),1e100)
        # The signed physical center at time zero has W>=.613 - .01.
        # The recurrence for 1/sqrt(W) has factors (2r-j)/(2r)<=1.
        iw=1.000001/(.60-1.000001*W[1]);isq=1.000001/math.sqrt(.60)/(1-1.000001*W[1]/.60)
        if wi[2]<=1.00001*wi[1]:return np.full((2,7,355),1e100)
        w2=1.00001/(wi[2]-1.00001*wi[1]);J=1.00001*isq**3;K=k[0]*wi[0]*1.00001
        V2=W[0]+wi[0]*(p[0]**2+a[0]**2)*1.00001
        N=1.00001*F[0]*w2*J; vf=2*w2*K*J+3*N*iw
        vm=N*(1+3*V2*iw)+2*w2*J*(X[0]+C[0]+K*V2)
        L,R,coeff=t[np.searchsorted(starts,l,'right')-1]
        H=[]
        for deriv,fa in ((0,0),(1,0),(0,1)):
            Hs=[]
            for j in (0,2,4):
                z,e=restrict(coeff[j],deriv,l,r,L,R)
                Hs.append(np.sum(np.sum(abs(z),axis=0)*(MODES**fa))*UP+TINY)
            H.append(2*Hs[1]+Hs[0]+Hs[2])
        v0,vs,va=H
        # |g|<1.236; Bernstein extraction from the three physical samples.
        eta=4*max(abs(x)+e for x,e in trial['eta'])*1.236*UP
        P=J*(M[0]*va+C[0]*vs);A=J*(M[0]*vs+X[0]*va)
        V=N+vf*v0+vm*eta
        co[i]+=(r-l)*(2*P/h+3*n*A+V)*1.0001
    if max(nterms)>64:raise ValueError("different four-cell arithmetic count")
    # 13-term coefficient dot, conversion of rational shapes, <=64 time
    # increments and binary64 output; the shared projected errors were
    # ALL charged in modelSquared. This bounds only the frozen center.
    integ=2e-14*co[:,None,:]
    part=trial['cells'][0]*32//4119
    Qdir=unique(root/('quarter-%d'%part),'summary.json').parent
    rec=json.loads((Qdir/'summary.json').read_text())
    if tuple(MANIFEST[part])!=(rec['files']['body.npy'],rec['files']['bounds.npz']):raise ValueError("Cartan data")
    for nm in ('body.npy','rounding.npy'):
        if digest(Qdir/nm)!=rec['files'][nm]:raise ValueError("Cartan center/rounding")
    ids=np.array(trial['cells'])-rec['first']
    Q=np.load(Qdir/'body.npy',mmap_mode='r')[ids];E=np.load(Qdir/'rounding.npy',mmap_mode='r')[ids]
    qb=restrict_quadratic([Ball(Q[...,i],E[...,i]) for i in range(5)])
    qp=np.max([b.r for b in qb],axis=0)
    km=unique(root/'strong'/side,'physical-joint-moments.npz')
    with np.load(km) as f:
        kk=[Ball(f['kappaCenter'][...,i],f['kappaRounding'][...,i]) for i in (0,2,4)]
        kset=[kk[0],2*kk[1]-(kk[0]+kk[2])*.5,kk[2]]
        kp=np.max([b.r for b in kset],axis=0)
        kval=np.max([b.mag() for b in kset],axis=0)
    # Recover absolute bounds for the OLD original quadratic controls from
    # its computed values on the inner interval. 1+1/r+2/r^2<6 at r>.78.
    centers=np.stack([weak['center%d'%i] for i in range(5)]).astype(DT)
    diffs=np.stack([weak['source-minus-three-%d'%i] for i in range(5)]).astype(DT)
    old=7*np.max(abs(centers-diffs)+1e-13*(abs(centers)+abs(diffs)),axis=0)*UP+TINY
    plus=np.max([b.mag() for b in qb],axis=0)
    return np.broadcast_to((integ+kp+qp+2e-12*(co[:,None,:]+kval+plus+old))*UP+TINY,(2,7,355))

def check(root,out):
    if np.finfo(DT).eps>=DT('2e-19'):raise ArithmeticError("extended arithmetic")
    out.mkdir(parents=True,exist_ok=True)
    h=json.loads(unique(root/'model','directional-head.json').read_text())
    grid=np.array(h['grid']);anchor=h['anchor'];ys=read_fields(root/'five',grid)
    controls=np.stack([x.mag() for x in weighted_controls()])
    packed=[]
    def en(z):return np.sqrt(np.sum(z*z*MASS)*UP)*UP+TINY
    for side in ('south','north'):
        p=root/'cache'/side/'physical-trial.json';t=json.loads(p.read_text())
        original=np.asarray(t['firstJetIdentity'])
        win=root/'obs'/side
        q=np.load(win/'joint-weak-meridian.npz')
        cert=json.loads((win/'joint-weak-meridian.json').read_text())
        if digest(root/'cache'/'reference.bin')!=cert['sourceMembers']['reference']:
            raise ValueError('reference identity')
        w=np.asarray(t['principal'],DT);ns=np.array(t['node3'])
        if list(q['cells'])!=t['cells'] or not np.array_equal(q['nodes'],ns):raise ValueError('meridian elements')
        result=np.zeros((3,)+original.shape,DT);pts={}
        for j,(L,R,_) in enumerate(t['trial']):
            i=int(np.searchsorted(grid,L))
            if (grid[i],grid[i+1])!=(L,R):raise ValueError('physical fine cell')
            for k in (i,i+1):
                if k not in pts:pts[k]=bounds_at(k,grid,ys,anchor)
            width=R-L
            pp=np.maximum(pts[i][0],pts[i+1][0]);qq=np.maximum(pts[i][1],pts[i+1][1])
            for mode in range(3):
                for c,co in enumerate(controls):
                    d=pp[mode]@co;e=qq[mode]@co
                    v=(2*width*d+width**2*e)*UP
                    result[mode,j,c]=[en((20*d+8*width*e)*UP),en(MODES*v),en(v)]
        ratio=np.max(result/original[None,:,:,:],axis=(1,3))*UP
        # A common per-control scalar works through every positive three-slot
        # comparison, independent of interpolation inside either measured cell.
        fr=np.sqrt(q['frameSquared'])*UP;ar=np.sqrt(q['modelSquared'])*UP
        mm=np.asarray(q['qModel'],DT);fk=np.asarray(q['frozenFrame'],DT)
        pure=arithmetic_price(root,side,t,q,ns)
        used=[];common=[];other=[]
        for mode in range(3):
            a,b,c=np.moveaxis(fr*ratio[mode]+ar,-1,0)
            ring=np.stack([a,(a+b)/2,(a+4*b+c)/6,(b+c)/2,c])*UP
            ring=ring+mm
            cc=np.stack([np.sqrt(np.sum(ring**2/(w[None,:,:]/34+rho),axis=(1,2))*UP)+
                         np.sqrt(np.sum(fk*fk)*UP)/np.sqrt(rho) for rho in RESERVES],axis=1)*UP
            # Reconstruct the positive nominal contribution directly. Never
            # subtract two outward bounds on the old weighted functional.
            nom=[]
            mass=np.where(np.arange(355),.5,1.); ds=np.diff(ns)
            for j in range(5):
                rr=q['source-minus-three-radius-%d'%j];vc=q['source-minus-three-%d'%j]
                rr=np.minimum(rr,pure)
                node=Ball(vc[0,1],rr[0,1])+Ball(vc[1,0],rr[1,0])
                rad=np.concatenate((rr[:,2:].reshape(10,355),np.broadcast_to(node.r,(1,355))))
                mag=np.abs(q['closedLinearDifference'][j])+rad
                v=[]
                for rho in RESERVES:
                    wp=(w[:,0]/34+rho)*(1-1e-12)
                    g=np.stack([4*wp[i]*mass/(ds[i]*(2*k-1)) for i in range(2) for k in range(2,7)]+[mass*np.sum(wp/ds)])
                    v.append(float(np.sqrt(np.sum(mag*mag/g)*UP)*UP))
                nom.append(v)
            common.append(cc);other.append(nom)
            used.append((cc+nom+1.344e-26/np.sqrt(RESERVES))*UP)
        report=dict(side=side,cells=t['cells'],baseline=cert['compactDifferenceDual'],
                    ratio=ratio.astype(float).tolist(),frameOrdinaryMax=(np.max(np.sqrt(np.sum(fr*fr,axis=(0,1)))[None,:]*ratio,axis=1)*UP).astype(float).tolist(),
                    common=np.max(common,axis=1).astype(float).tolist(),individualCenterBoundAvailable=bool(np.max(pure)<1e90),nominal=np.max(other,axis=1).astype(float).tolist(),
                    compact=np.max(used,axis=1).astype(float).tolist(),stencils=len(pts))
        np.savez_compressed(out/(side+'-quintic-identities.npz'),nodes=ns,sourceCells=t['cells'],
            gridEnds=np.array([[v[0],v[1]] for v in t['trial']]),firstJetIdentity=np.asarray(result*UP,dtype='<f8')*UP,
            old=original,pureArithmetic=pure,ratio=np.asarray(ratio*UP,dtype='<f8')*UP,common=common,nominal=other,compact=used)
        print('ORIGINAL_QUINTIC_STENCIL_PRICE',json.dumps(report),flush=True);packed.append(report)
    (out/'four-cell-original-stencils.json').write_text(json.dumps(packed)+'\n')


if __name__=='__main__':check(Path(sys.argv[1]),Path(sys.argv[2]))
