"""Price the nodal action by signed element averages and the independent Dirichlet-complement action by its polynomial Gram integral."""
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys

import numpy as np

NOTES=Path(__file__).parent
legacy=NOTES/'2026-12-06-e68bc6c3-R487-low-schur-ritz-residuals.py'
spec=importlib.util.spec_from_file_location('complete_ritz',legacy)
ritz=importlib.util.module_from_spec(spec)
spec.loader.exec_module(ritz)
FEE=5e-13
TINY=1e-270

def norms(density):
    return [math.nextafter(math.sqrt(math.fsum(col))+1e-240,math.inf)*(1+FEE)
            for col in density.T]

def observe(pc,pe,ie,left,right,grid,offset,local,weights):
    g=np.diff(grid)
    h=right-left
    if np.any(h<=0) or np.max(np.bincount(ie))>512:
        raise ValueError('unexpected element partition')
    n=len(g)
    # The target is a P1 test on each mother, so its derivative is constant.
    # Enclose its signed moment, including each child width, before taking moduli.
    centers=np.zeros((n,len(weights),4))
    errors=np.zeros_like(centers)
    for start in range(0,len(h),1024):
        ix=slice(start,min(start+1024,len(h)))
        coeff=pc[:,ix,:,:4].copy()
        coeff[0]-=offset[None,:,:4]
        mag=np.sum(np.abs(coeff),axis=0)+np.abs(pc[0,ix,:,:4])+np.abs(offset[None,:,:4])
        avg=sum(coeff[k]/(k+1) for k in range(0,len(coeff),2))
        width=h[ix,None,None]
        term=width*avg
        # A 5e-13 relative allowance dominates the rounding of at most 512
        # sequential additions in any one element, as well as all local operations.
        err=width*(pe[ix,:,:4]+FEE*(mag+TINY))+FEE*(np.abs(term)+TINY)
        np.add.at(centers,ie[ix],term)
        np.add.at(errors,ie[ix],err+FEE*np.abs(term))
    moment=(np.abs(centers)+errors)*(1+FEE)+TINY
    nodal=norms(np.sum(moment**2/weights[None,:,None],axis=1)/g[:,None]*(1+FEE)+TINY)

    # Arbitrary values of this offset are allowed independently on each mother
    # element for a zero-node test. Integrate the complete square on every child.
    squared=np.zeros((len(h),6))
    for start in range(0,len(h),512):
        ix=slice(start,min(start+512,len(h)))
        coeff=pc[:,ix,:,4:].copy()
        c=local[ie[ix],:,4:]
        coeff[0]-=c
        mag=np.sum(np.abs(coeff),axis=0)
        radius=pe[ix,:,4:]+FEE*(np.abs(pc[0,ix,:,4:])+np.abs(c)+mag+TINY)
        gram=np.zeros_like(radius)
        for k in range(len(coeff)):
            for l in range(k,len(coeff),2):
                gram+=coeff[k]*coeff[l]*((1 if k==l else 2)/(k+l+1))
        # The absolute sum of every Gram coefficient product is <= mag^2.
        gram=np.maximum(0,gram+FEE*(mag*mag+TINY))
        mode=(np.sqrt(gram)+radius)*(1+FEE)+TINY
        squared[ix]=np.sum(mode**2/weights[None,:,None],axis=1)*h[ix,None]*(1+FEE)+TINY
    zero=norms(squared)
    return dict(nodalDerivativeResidual=nodal,zeroNodalResidual=zero[:4],zeroNodalColumns=zero[4:],
                originalCells=len(g),coefficientSubcells=len(h),maxChildren=int(np.max(np.bincount(ie))))

def digest(a):
    return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').tobytes()).hexdigest()

def main():
    d=Path(sys.argv[1])
    head=json.loads((d/'directional-head.json').read_text())
    clock=np.asarray(json.loads((d/'ritz-clock.json').read_text()))
    stream=np.memmap(d/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(clock),8,31,4)
    design='59b1f3fc7f8a402ed0a980e02f1971308f00156f27cf79504b0c4e46bbc03f96'
    expected=('f3061ead7d9e6d93fcca8f66585e59421bcad975b4cac2f8422d4f8aac0d42ae',
              '8aaf9709a5efdb3e0b31619f41c2bdb2c05733a5fe1eaa7ddd5e012d1e710650')
    with np.load(d/'selected-physical-m15.npz') as f:
        right,left,sig=f['right'],f['left'],f['sig']
    if head['coefficientHash']!=design or (digest(right),digest(left))!=expected:
        raise ValueError('frames differ from the registered complete-cap observation')
    for i in range(0,8,2):
        np.savez(d/'selected-m15.npz',right=right[:,i:i+2],left=left[:,i:i+2])
        row=ritz.material_verify(d,15,sig[i:i+2],stream,clock,head,additional_observer=observe)
        print('SIXTEEN_NODAL_ACTION '+json.dumps(dict(first=i,**row),separators=(',',':')),flush=True)

if __name__=='__main__':
    main()
