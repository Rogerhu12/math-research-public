"""Release the central C2 spline jet with an exact zero equatorial value trace."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import sys
import numpy as np


def tensor_id(a):
    return hashlib.sha256(a.tobytes()).hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('scripts','native','reference','overlay','warp','warm','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--allow-warm',required=True);ap.add_argument('--angles',type=int,default=513)
    ap.add_argument('--ridge',type=float,default=1e-6);ap.add_argument('--gain',type=float,default=1.)
    ap.add_argument('--quant-bits',type=int,default=48);ap.add_argument('--side-spans',type=int,default=2)
    ap.add_argument('--angular-degree',type=int,required=True)
    a=ap.parse_args();sys.path[:0]=[str(Path(__file__).resolve().parent),str(a.scripts)]
    def mod(n):return importlib.import_module(n if Path(__file__).with_name(n+'.py').is_file() else 'fdae-'+n.replace('_','-'))
    M=mod('r476_chiral_release');ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial')
    J=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-circle-proof');T=J.T;A=ax.A;dd=A.dd
    F=ax.CurvedFamily(a.native,a.reference,a.overlay)
    with np.load(a.warp) as z:wid=tensor_id(z['coeff'])
    with np.load(a.warm) as z:
        pack={k:z[k] for k in z.files};raw=pack['temporal'];n=int(z['spans']);mu=int(z['equator_multiplicity'])
        if tensor_id(raw)!=a.allow_warm or str(z['overlay'])!=F.field_id or str(z['warp'])!=wid or str(z['metric'])!=F.metric_id:raise ValueError('unmatched field, map or target')
        old=M.Chiral(A,F,n,len(z['ks']));incoming=np.stack([old.phy.unpack(c) for c in raw])
        if a.angular_degree<len(z['ks']):raise ValueError('frequency prolongation cannot discard native modes')
        rel=M.Chiral(A,F,n,a.angular_degree);cs=np.zeros((len(raw),rel.s.nr,rel.phy.n));cs[:,:,:old.phy.n]=incoming
        pack['ks']=np.arange(1,a.angular_degree+1,dtype=z['ks'].dtype)
        if any(not np.array_equal(old.phy.pack(c[:,:old.phy.n]),y) for c,y in zip(cs,raw,strict=True)):raise ArithmeticError('inexact input prolongation')
    if mu!=3 or n%2 or n!=512:raise ValueError('use the verified central cardinal knot pattern')
    nodes=[Q(i,5) for i in range(6)]
    inv=T.inv_q([[math.comb(5,i)*v**i*(1-v)**(5-i) for i in range(6)] for v in nodes])
    knot=n//2;W=T.six_weights(knot,inv,n,mu);inds=np.arange(knot+mu-1-3,knot+mu-1+3)
    b0=W[0];b1=[5*n*(r-l) for l,r in zip(W[0],W[1])];b2=[20*n*n*(z-2*y+x) for x,y,z in zip(W[0],W[1],W[2])]
    core=(2,-1,2,0,0,0);odd=(1,0,-1,0,0,0);dot=lambda x,y:sum(q*r for q,r in zip(x,y,strict=True))
    if any((dot(b0,core),dot(b1,core),dot(b0,odd),dot(b2,odd))) or not dot(b2,core) or not dot(b1,odd):raise ArithmeticError('bad exact trace kernel')
    if any(np.any(cs[:,int(i)]) for i in inds[:3]):raise ValueError('this first release requires the literal locked parent at the three central rows')
    profile=np.zeros(rel.s.nr);profile[inds]=core
    if a.side_spans:
        # The additional rows have all two-jets zero at the central knot. Extend
        # the packet by minimizing its complete sampled third-derivative energy.
        span=a.side_spans;left=inds[0];right=inds[2]
        extra=np.r_[np.arange(left-span,left),np.arange(right+1,right+1+span)]
        from numpy.polynomial.legendre import leggauss
        nodes,w=leggauss(4);q=((np.arange(knot-span-7,knot+span+7)[:,None]+(nodes+1)/2)/n).ravel()
        samp=rel.s.bs(q,3)*np.sqrt(np.tile(w,len(q)//len(w)))[:,None]
        sol=np.linalg.lstsq(samp[:,extra],-samp@profile,rcond=None)[0];profile[extra]=sol
    angles=2*np.pi*np.arange(a.angles)/(3*a.angles);refU=2*np.pi*np.arange(2*len(F.original.reference[0].ks)+3)/(2*len(F.original.reference[0].ks)+3)
    def target(j,x):
        _,V,U,B,M,H=np.moveaxis(F.original._jets(j,x,refU,0.,F.original.reference,False),-2,0)
        E=dd(V,V).mean();G=dd(U,U).mean();de=2*dd(V,B).mean();dg=2*dd(U,M).mean();d2g=2*(dd(M,M)-dd(B,H)).mean()
        return (de*dg/E+dg**2/G-2*d2g)/(4*E*G)
    def sample(c,theta):
        rel.c=c;x=np.array([1.]);j=5
        _,V,U,B,M,H=np.moveaxis(rel._jets(j,x,theta,0.,None,False)[0],-2,0)
        nn=np.cross(V,U);det=dd(nn,nn);ll=dd(nn,B);mm=dd(nn,M);hh=dd(nn,H)
        K=(ll*hh-mm**2)/det**2;g=target(j,x)
        rad=rel.radial(j,x)[2][0]@profile;harm=rel.phy.angular(theta,0)
        design=(hh/det**2)[:,None]*np.einsum('ud,umd->um',nn,harm)*rad
        if np.min(abs(hh))<1e-9:raise ValueError('angular second form near zero')
        normal_target=nn*((g-K)*det/hh)[:,None]
        physical=(rad*harm).transpose(0,2,1).reshape(-1,rel.phy.n)
        return g,K,physical,normal_target.reshape(-1)
    g,K,design,wanted=sample(cs[0],angles)
    U,d,Vh=np.linalg.svd(design,full_matrices=False);lam=a.ridge*d[0]
    amp=a.gain*Vh.T@((d/(d*d+lam*lam))*(U.T@wanted))
    if a.quant_bits<24 or a.quant_bits>52:raise ValueError('unsupported dyadic quantization')
    amp=np.ldexp(np.rint(np.ldexp(amp,a.quant_bits)),-a.quant_bits)
    delta=profile[:,None]*amp
    cc=cs+delta[None,:,:];check=2*np.pi*(np.arange(2*a.angles+5)+.314159)/(3*(2*a.angles+5))
    g,old,_,_=sample(cs[0],check);_,new,_,_=sample(cc[0],check)
    if abs(new-g).max()>=abs(old-g).max():raise ArithmeticError('candidate did not improve the held-out complete angular sector')
    output=np.stack([rel.phy.pack(c) for c in cc]);pack['temporal']=output
    # Checking packed coefficients also covers both planar components of each
    # cyclic Fourier polarization. Each identity holds as an exact dyadic sum.
    buf=output.reshape(len(cc),rel.s.nr,rel.s.nu,3)
    for i,v in enumerate(buf):
        for row in v[inds[:3]].reshape(3,-1).T:
            f=[Q(float(x)) for x in row]
            if f[0]+4*f[1]+f[2] or f[0]!=f[2]:raise ArithmeticError('nonzero exact central position or first jet')
    a.out.mkdir(parents=True,exist_ok=True);dst=a.out/'released.npz';tmp=a.out/'release.tmp.npz';np.savez_compressed(tmp,**pack);os.replace(tmp,dst)
    receipt=dict(parent=a.allow_warm,field=tensor_id(output),archive=hashlib.sha256(dst.read_bytes()).hexdigest(),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 angular_degree=a.angular_degree,normal_fit_residual=float(np.max(abs(design@amp-wanted))),target=g,equator_rows=inds.tolist(),value=list(map(str,b0)),first=list(map(str,b1)),second=list(map(str,b2)),kernel=core,
                 other_trace_kernel=odd,active_profiles=[[int(i),float(profile[i])] for i in np.flatnonzero(profile)],
                 extrema_before=[float(old.min()),float(old.max())],extrema_after=[float(new.min()),float(new.max())],
                 max_gap_before=float(abs(old-g).max()),max_gap_after=float(abs(new-g).max()),largest_scalar=float(abs(delta).max()),
                 analytic_rank=int(np.sum(d>d[0]*1e-11)),settings={k:str(v) for k,v in vars(a).items()})
    tmp=a.out/'receipt.tmp';tmp.write_text(json.dumps(receipt));tmp.replace(a.out/'receipt.json');print(json.dumps(receipt),flush=True)


if __name__=='__main__':main()
