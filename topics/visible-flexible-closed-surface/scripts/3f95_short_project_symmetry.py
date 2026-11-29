"""Orthogonally project W040 finite collar spectra to the exact D3 subspace."""
import argparse
import hashlib
from pathlib import Path
import numpy as np


def project(coeff):
    p=np.zeros_like(coeff)
    k=np.arange(coeff.shape[-2]);p[...,::3,2]=coeff[...,::3,2].real
    for mod,sign in ((1,-1),(2,1)):
        m=(k%3==mod)
        x=(coeff[...,m,0].real+sign*coeff[...,m,1].imag)/2
        p[...,m,0]=x;p[...,m,1]=sign*1j*x
    if (2*(len(k)-1))%6:
        raise ValueError('The even angular grid must be divisible by six')
    return p


def main():
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args()
    with np.load(a.source,allow_pickle=False) as z:
        key='coefficients' if 'coefficients' in z else 'deltaSpectrum'
        spectrum=z[key];data={k:z[k] for k in z.files if k!=key}
    sym=project(spectrum)
    delta=np.max(abs(spectrum-sym),axis=(-1,-2))
    data[key]=sym
    data['unprojectedSHA']=hashlib.sha256(a.source.read_bytes()).hexdigest()
    data['symmetry']='D3-R120-reflect-x-axis-exact-binary'
    with a.out.open('xb') as h:np.savez_compressed(h,**data)
    print('Max spectral correction by radial jet',delta.max(axis=0))
    print('State SHA256',hashlib.sha256(a.out.read_bytes()).hexdigest())


if __name__=='__main__':main()
