"""Observe inverse harmonic Q3 material coordinates against the actual endpoint tangents.

The exact harmonic coordinates are smooth under the stated metric regularity. The
sampled Q3 diagnostic uses piecewise polynomials and claims no C2 smoothing.
"""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np

E=importlib.import_module('3f95_r262_conformal_period_energies')


def cardinal(v):
    t=3*v
    vals=[];ders=[]
    for i in range(4):
        nodes=[v for v in range(4) if v!=i]
        a,b,c=(t-k for k in nodes)
        den=np.prod([i-k for k in nodes])
        vals.append(a*b*c/den)
        ders.append(3*(a*b+b*c+c*a)/den)
    return np.stack(vals,axis=1),np.stack(ders,axis=1)


class Coordinates:
    def __init__(self,z,nr,nu):
        self.sizes=np.array([6*nr,nu])
        self.z=z.reshape(18*nr,3*nu,2)

    def at(self,y):
        size=self.sizes
        t=y*size
        seg=np.floor(t).astype(int)
        a,b=cardinal(t[:,0]-seg[:,0])
        c,d=cardinal(t[:,1]-seg[:,1])
        left=(3*seg[:,0,None]+np.arange(4))%(3*size[0])
        right=(3*seg[:,1,None]+np.arange(4))%(3*size[1])
        values=self.z[left[:,:,None],right[:,None,:]]
        def val(x,y):
            return np.einsum('ni,nj,nijc->nc',x,y,values,optimize=True)
        origin=y+val(a,c)
        J=np.stack([val(b,c)*size[0],val(a,d)*size[1]],axis=-1)+np.eye(2)
        return origin,J

    def inverse(self,target,seed):
        y=seed.copy()
        worst=np.inf
        for k in range(22):
            val,J=self.at(y);res=val-target
            worst=float(np.abs(res).max())
            if worst<3e-14:return y,J,worst,k
            step=np.linalg.solve(J,res[...,None])[...,0]
            new=y-step
            # Keep the periodic lift (including all integer translations) and
            # find a residual-decreasing Newton step separately for each label.
            old=np.max(abs(res),axis=1)
            for _ in range(12):
                current=np.max(abs(self.at(new)[0]-target),axis=1)
                failed=(current>old)&(old>2e-14)
                if not np.any(failed):break
                new[failed]=(new[failed]+y[failed])/2
            y=new
        raise RuntimeError(('inverse harmonic trial failed',worst))


def physical(f,q,h,shift):
    p=np.empty((len(q),3));J=np.empty((len(q),3,2))
    label=np.mod(q,1.)
    ids=np.floor(6*label[:,0]).astype(int)
    for j in range(6):
        indices=np.flatnonzero(ids==j)
        for k in range(0,len(indices),16):
            use=indices[k:k+16]
            six=f.six(j,6*label[use,0]-j,2*np.pi*label[use,1]+shift,h)
            z=np.arange(len(use))
            p[use]=six[0,z,z]
            J[use,:,0]=6*six[1,z,z];J[use,:,1]=2*np.pi*six[2,z,z]
    return p,J


def rms(a,b):
    a=a-a.mean(axis=0);b=b-b.mean(axis=0)
    u,_,vt=np.linalg.svd(a.T@b)
    return float(np.sqrt(np.mean(np.sum((a@u@vt-b)**2,axis=1))))


def observed(f,src,dst,nu,nr,gauge):
    h=np.pi/3
    q=np.stack(np.meshgrid((np.arange(6*nr)+.381)/(6*nr),(np.arange(nu)+.293)/nu,indexing='ij'),axis=-1).reshape(-1,2)
    # Include the exact same six material labels used by the equator witness.
    extra=np.column_stack([np.zeros(6),np.arange(6)/6])
    q=np.concatenate([q,extra])
    p0,v0=physical(f,q,0.,0.)
    w,J0=src.at(q)
    y,J1,worst,it=dst.inverse(w+np.asarray(gauge),q+np.asarray(gauge))
    p1,v1=physical(f,y,h,h)
    reg=np.linalg.solve(J1,J0);v1=v1@reg
    K0=v0.swapaxes(1,2)@v0;K1=v1.swapaxes(1,2)@v1
    chol=np.linalg.inv(np.linalg.cholesky(K0))
    ratio=np.linalg.eigvalsh(chol@K1@chol.swapaxes(1,2))
    anis=np.sqrt(ratio[:,1]/ratio[:,0])-1
    density=np.sqrt(ratio.prod(axis=1))
    return dict(gauge=list(gauge),points=len(q),inverse_maximum=worst,Newton_iterations=it,
                registration_jacobian_minimum=float(np.linalg.det(reg).min()),
                all_O3_equator_RMS=rms(p0[-6:],p1[-6:]),all_O3_all_labels_RMS=rms(p0,p1),
                anisotropy_excess_maximum=float(anis.max()),anisotropy_median=float(np.median(anis)),
                marked_relative_Gram=float(np.abs(ratio-1).max()),
                area_density_ratio=[float(density.min()),float(density.max())])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--factory',required=True,type=Path)
    p.add_argument('--inputs',nargs='+',type=Path,required=True)
    p.add_argument('--potentials',required=True,type=Path)
    p.add_argument('--radial',default=5,type=int);p.add_argument('--angles',default=24,type=int)
    a=p.parse_args()
    with TemporaryDirectory(prefix='harmonic-registration-') as work:
        orig=sys.argv
        try:
            sys.argv=[*orig,'--out',work]
            f=E.read_module(a.factory).load_family(*a.inputs)
        finally:sys.argv=orig
    with np.load(a.potentials,allow_pickle=False) as z:
        if str(z['physical'])!=f.physical or int(z['degree'])!=3 or z['shift_rate']!=1:
            raise ValueError('different finite marked-harmonic trials')
        at=[Coordinates(z[k],int(z['radial']),int(z['angles'])) for k in ('z0','z1')]
    for gauge in [(0.,0.),(0.,-1/12),(0.,-1/6)]:
        o=observed(f,*at,a.angles,a.radial,gauge)
        print(json.dumps(dict(physical=f.physical,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                              finite_Q3=True,continuous_jacobian_certificate=False,**o),allow_nan=False),flush=True)
