"""Compare Fourier moments of the normalized area in marked harmonic torus coordinates.

All moments here use quadrature on the actual six-chart family and its conforming
periodic Q3 trials. The stability inequality in the note is exact; these numerical
integrals do not bound the errors in the harmonic coordinates.
"""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import sys
from importlib import import_module

import numpy as np
from numpy.polynomial.legendre import leggauss

C=import_module('3f95_r262_trial_harmonic_material_map')
E=C.E


def moments(f,coord,h,order,kmax):
    nr,nu=coord.sizes//np.array([6,1])
    ms=[(i,k) for k in range(kmax+1) for i in range(-kmax,kmax+1) if k or i>0]
    indices=np.array(ms)
    a,w=leggauss(order)
    terms=np.zeros(len(ms),dtype=complex);area=mass2=0.
    mindet=np.inf
    for j in range(6):
        for av,aw in zip((1+a)/2,w/2):
            x=(np.arange(nr)+av)/nr
            for bv,bw in zip((1+a)/2,w/2):
                y=(np.arange(nu)+bv)/nu
                labels=np.stack(np.meshgrid((j+x)/6,y,indexing='ij'),axis=-1).reshape(-1,2)
                mapped,J=coord.at(labels)
                det=np.linalg.det(J)
                if min(det)<=0:raise ValueError(('nonpositive sample Jacobian',j,min(det)))
                six=f.six(j,x,2*np.pi*y+h,h)
                density=12*np.pi*np.linalg.norm(np.cross(six[1],six[2]),axis=-1).ravel()
                wt=aw*bw/(6*nr*nu)
                area+=wt*sum(density)
                mass2+=wt*sum(density**2/det)
                mindet=min(mindet,min(det))
                # Separate the powers along both marked period generators.
                z=np.exp(2j*np.pi*mapped[:,0]);c=np.exp(2j*np.pi*mapped[:,1])
                zx=z[:,None]**np.arange(-kmax,kmax+1)
                cy=c[:,None]**np.arange(kmax+1)
                block=zx.T@(cy*(wt*density)[:,None])
                terms+=block[indices[:,0]+kmax,indices[:,1]]
    return dict(indices=indices,coef=terms/area,area=area,density_l2=np.sqrt(mass2)/area,min_det=mindet)


def calculate(a):
    with TemporaryDirectory(prefix='marked-characters-') as work:
        orig=sys.argv
        try:
            sys.argv=[*orig,'--out',work]
            f=E.read_module(a.factory).load_family(*a.inputs)
        finally:sys.argv=orig
    o=json.loads(next(l for l in a.observation.read_text().splitlines() if l.startswith('{"stage": "finite conformal-period')))
    with np.load(a.potentials,allow_pickle=False) as z:
        if (str(z['physical'])!=f.physical or o['physical']!=f.physical or int(z['degree'])!=3 or z['shift_rate']!=1
            or list(z['phases'])!=[0.,float(np.pi/3)]):raise ValueError('wrong period trial or endpoint')
        pair=[]
        for i in range(2):
            q=z['z'+str(i)]
            if hashlib.sha256(q.astype('<f8').tobytes()).hexdigest()!=o['potential_sha'][i]:raise ValueError('trial digest mismatch')
            pair.append(C.Coordinates(q,int(z['radial']),int(z['angles'])))
    z0,z1=[moments(f,co,h,a.order,a.modes) for co,h in zip(pair,[0.,np.pi/3])]
    H0,H1=[np.array(z) for z in o['observed_trial_matrices']]
    # Treat only these observed ingredients as numerical. R>=1 gives
    # a conservative geometric form without any numerical period gap.
    B=np.sqrt(np.max(np.linalg.eigvalsh(H1))/np.min(np.linalg.eigvalsh(H0)))*z0['density_l2']
    norm=np.linalg.norm(z0['indices'],axis=1)
    difference=np.abs(np.abs(z1['coef'])-np.abs(z0['coef']))
    def upper(eps):
        # K+1/K-2=(K-1)^2/K, with K-1 evaluated without cancellation.
        K=np.sqrt((1+eps)/(1-eps));q=2*eps/((1-eps)*(K+1))
        return 2*q/(K+1)+norm*B*q/np.sqrt(K)
    lo=np.zeros_like(norm);hi=np.minimum(np.ones_like(norm)*.2,difference*2+1e-12)
    for _ in range(45):
        mid=(lo+hi)/2;sm=upper(mid)<difference
        lo=np.where(sm,mid,lo);hi=np.where(sm,hi,mid)
    ids=np.argsort(-lo)[:6]
    summary=[dict(k=z0['indices'][i].tolist(),abs0=float(abs(z0['coef'][i])),abs1=float(abs(z1['coef'][i])),
          amplitude_difference=float(difference[i]),dimensionless_tolerance_model=float(lo[i])) for i in ids]
    print(json.dumps(dict(physical=f.physical,order=a.order,wave_numbers=len(norm),actual_area=[z0['area'],z1['area']],
          harmonic_density_L2=[z0['density_l2'],z1['density_l2']],metric_constant=B,
          minimum_coordinate_determinants=[z0['min_det'],z1['min_det']],top=summary,continuous_enclosure=False)),flush=True)
    if a.save is not None:
        np.savez_compressed(a.save,physical=f.physical,k=z0['indices'],c0=z0['coef'],c1=z1['coef'],B=B,order=a.order)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('factory','potentials','observation'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True)
    p.add_argument('--modes',type=int,default=6);p.add_argument('--order',type=int,default=7)
    p.add_argument('--save',type=Path)
    calculate(p.parse_args())
