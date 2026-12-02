"""Fixed 53d closed waist: simultaneous projection of all sampled 2x2 Gram tensors.

The local Cartesian model uses one coefficient vector for all radial and angular
nodes in every training mesh. The ADMM metric projection is the exact nearest
matrix in a two-sided spectral ball in Frobenius norm. True nonlinear geometry
and a separately timed/material observer decide which trials to save.
"""
import argparse
import hashlib
import importlib
from pathlib import Path
import json
import os

import numpy as np
from scipy.linalg import cho_solve_banded

D = importlib.import_module('3f95_strong_waist_r410_modal_gauss_newton')
A = D.A
REF = '53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d'


def project(z, cap):
    # Stored components (11,sqrt(2)*12,22) have Euclidean Frobenius norm.
    a, b, c = np.moveaxis(z, -1, 0)
    mid = (a+c)/2
    r = np.hypot((a-c)/2,b/D.SQRT2)
    hi = np.clip(mid+r, -cap, cap)
    lo = np.clip(mid-r, -cap, cap)
    m = (hi+lo)/2
    scale = np.divide((hi-lo)/2,r,out=np.zeros_like(r),where=r>0)
    return np.stack((m+scale*(a-mid), scale*b, m+scale*(c-mid)),axis=-1)


def spectral_peak(values):
    return max(np.max(abs(x[...,0]+x[...,2])/2+
                      np.hypot((x[...,0]-x[...,2])/2,x[...,1]/D.SQRT2)) for x in values)


def solve():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('parent','reference','out'):
        p.add_argument(key,type=Path)
    p.add_argument('--spans',type=int,default=256)
    p.add_argument('--degree',type=int,default=91)
    p.add_argument('--angles',type=int,default=99)
    p.add_argument('--steps',type=int,default=5)
    p.add_argument('--inner',type=int,default=40)
    p.add_argument('--target',type=float,default=.85)
    p.add_argument('--damping',type=float,default=1e-5)
    p.add_argument('--material',type=float,default=.1852)
    p.add_argument('--grid-mult',type=int,default=1)
    p.add_argument('--observer-radial',type=int)
    p.add_argument('--observer-angles',type=int)
    p.add_argument('--observer-shift',type=float,default=.7291)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    F=A.W.Waist(a.parent,a.reference)
    if F.metric_id!=REF:
        raise ValueError('requires the original fixed 53d reference')
    s=A.N.Eq.space(A.N.A,F.m,a.spans,np.arange(1,a.degree+1),3)
    phy=A.N.Physical(s)
    raw=A.N.Eq.load(a.parent,s)
    c=A.unpack(phy,raw)
    if not np.array_equal(phy.pack(c),raw):raise ValueError('inexact symmetry transfer')
    def write(path,coeff):
        scratch=path.with_suffix('.tmp.npz')
        np.savez(scratch,c=phy.pack(coeff),spans=s.spans,ks=s.ks,eps=F.m.eps,
                 roots=F.m.bs,equator_multiplicity=3)
        os.replace(scratch,path)
    grids=[A.Grid(F,s,phy,a.spans*a.grid_mult+i,a.angles+k,shift)
           for i,k,shift in [(0,0,0.),(0,3,.5),(12,6,.217)]]
    observer=A.Grid(F,s,phy,a.observer_radial or a.spans*2+9,
                    a.observer_angles or a.angles+26,a.observer_shift)
    save=a.out/'field.npz'
    write(save,c)
    materials=lambda field:A.Witness.compute(field)['decimal_lower_down']
    mat=materials(save)
    other=observer.score(c)[0]
    A.emit('spectral-split-start',field=F.field_id,reference=F.metric_id,unknowns=c.size,
           observer=other,mat=mat)
    for step in range(a.steps):
        before=[g.score(c)[0] for g in grids]
        parents=[x['peak'] for x in before]
        op=D.System(grids,c,6.,a.damping)
        _,check,sc,fac=op.solve_banded(return_factor=True)
        def inv(rhs):
            return (sc*cho_solve_banded((fac,True),sc*rhs.ravel(),check_finite=False)).reshape(c.shape)
        normal=phy.constraint.reshape(c.shape)
        material_direction=inv(normal)
        sigma=(normal*material_direction).sum()
        if sigma<=0:raise ArithmeticError('material projection')
        caps=[]
        for g,old in zip(grids,parents):
            caps.extend([a.target*old]*len(g.records))
        residual=op.target
        z=[project(x,cap) for x,cap in zip(residual,caps,strict=True)]
        dual=[np.zeros_like(x) for x in z]
        best=None
        for it in range(1,a.inner+1):
            dx=inv(op.back([zi-di-ri for zi,di,ri in zip(z,dual,residual,strict=True)]))
            gap=a.material+1.e-6-mat-(normal*dx).sum()
            if gap>0:dx=dx+(gap/sigma)*material_direction
            linear=[ri+v for ri,v in zip(residual,op.forward(dx),strict=True)]
            for i,(li,di,cap) in enumerate(zip(linear,dual,caps,strict=True)):
                value=li+di
                z[i]=project(value,cap)
                dual[i]=value-z[i]
            if it not in (1,4,12,24,a.inner):continue
            if spectral_peak(linear)>1.10*max(parents):continue
            for scale in (1.,.7,.4,.18,.07,.025):
                trial=c+scale*dx
                rows=[]
                for g,old in zip([*grids,observer],[*parents,other['peak']]):
                    r=g.score(trial)[0]
                    if (r['peak']>=old or r['K']>=2.700 or r['rho']<=.4 or r['D']>=3.70
                            or r['support']<=.370 or r['offset']>=1.8):break
                    rows.append(r)
                if len(rows)!=4:continue
                gain=max(r['peak']/old for r,old in zip(rows,[*parents,other['peak']]))
                if best is not None and gain>=best[0]:continue
                write(a.out/'trial.npz',trial)
                newmat=materials(a.out/'trial.npz')
                if newmat>a.material:
                    best=(gain,trial,rows,newmat,it,scale,float(spectral_peak(linear)))
        if best is None:
            A.emit('spectral-split-stop',step=step,old=parents,observer=other,normal=check)
            break
        gain,c,rows,mat,it,scale,linear=best
        other=rows[-1];write(save,c);write(a.out/f'step-{step+1}.npz',c)
        A.emit('spectral-split-accepted',step=step+1,ratio=gain,rows=rows,material=mat,
               iter=it,scale=scale,linear=linear,normal=check,
               field=hashlib.sha256(phy.pack(c).tobytes()).hexdigest(),
               archive=hashlib.sha256(save.read_bytes()).hexdigest())


if __name__=='__main__':solve()
