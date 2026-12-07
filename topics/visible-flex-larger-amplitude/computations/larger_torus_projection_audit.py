"""Representation audit of a fixed complete cubic torus input.

The analytical cubic body is fixed in each amplitude. Fourier truncations are
compared with its actual angular Gram defect. This is not frozen-g refinement
of an exact isometric family; a nonzero formal remainder is explicitly retained.
"""
import argparse, importlib.util, json
import numpy as np
from larger_torus_spectral_chord import SpectralChord


def main():
    p=argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("--samples",type=int,default=8192)
    p.add_argument("--ns",type=int,nargs="+",default=[48,64,96,128,192,256])
    p.add_argument("--amplitudes",type=float,nargs="+",default=[.01,.04])
    a=p.parse_args()
    if a.samples<=2*max(a.ns):raise ValueError("Fourier sampling must exceed twice every order")
    spec=importlib.util.spec_from_file_location("torus_input",a.input)
    inp=importlib.util.module_from_spec(spec);spec.loader.exec_module(inp)
    model=inp.model();s=2*np.pi*np.arange(a.samples)/a.samples
    r,b,U,V,W,u,v,h,u2,v2,z2,u6,v6,z6=model.complete(s)
    for mu in a.amplitudes:
        fields=np.zeros((a.samples,3,4))
        fields[:,0,0]=r+mu*mu*b;fields[:,2,0]=model.Z*np.sin(s)
        fields[:,0,1]=mu*U+mu**3*u2;fields[:,1,1]=mu*V+mu**3*v2;fields[:,2,1]=mu*W+mu**3*z2
        fields[:,0,2]=mu*mu*u;fields[:,1,2]=mu*mu*v;fields[:,2,2]=mu*mu*h
        fields[:,0,3]=mu**3*u6;fields[:,1,3]=mu**3*v6;fields[:,2,3]=mu**3*z6
        maximum=0.
        for q in 2*np.pi*np.arange(128)/128:
            co=np.cos(2*np.arange(4)*q);si=np.sin(2*np.arange(4)*q)
            values=np.stack([fields[:,0]@co,fields[:,1]@si,fields[:,2]@co],axis=1)
            maximum=max(maximum,float(np.max(np.sum(values*values,axis=1))))
        scale=.99999*1.375/np.sqrt(maximum)
        transform=np.fft.rfft(fields,axis=0)/a.samples
        for ns in a.ns:
            m=SpectralChord(ns,4);x=np.empty(m.count)
            for i,(c,n,j) in enumerate(m.modes):
                odd=(j%2==1) if c<2 else (j%2==0)
                coeff=(-2*transform[n,c,j].imag) if odd else (1 if n==0 else 2)*transform[n,c,j].real
                x[i]=scale*coeff
            m.choose_mark(x)
            print(json.dumps(dict(amplitude=mu,ns=ns,scale=scale,metrics=m.assess(x))),flush=True)


if __name__=="__main__":main()
