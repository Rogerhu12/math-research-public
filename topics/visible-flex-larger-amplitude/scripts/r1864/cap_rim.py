"""Floating six-jet lookup for the fixed R1878 north cap. q is material angle, x=16/5."""
import os
from functools import lru_cache
import numpy as np
from scipy.interpolate import BarycentricInterpolator
os.environ.setdefault("WORD","0")
os.environ.setdefault("PART","waist")
import fixed_dirichlet_cap as cap

class CapRim:
    def __init__(self, archive="holonomy-cap.npz", nq=257):
        with np.load(archive) as old:
            j,m=map(int,old["orders"])
            ts=old["time"].copy()
            controls=old["coeff"].reshape(len(ts),-1).copy()
        if (j,m,len(ts))!=(23,36,13):raise ValueError("expected the original high-order height")
        weights=(-1.)**np.arange(len(ts));weights[[0,-1]]*=.5
        self.coeff=BarycentricInterpolator(ts,controls,axis=0,wi=weights)
        self.q=cap.periodic_q(nq)
        self.rim=cap.Disk(np.array([1.]),self.q,j,m)
        nodes,w=np.polynomial.legendre.leggauss(80);self.w=w/2
        self.axis=cap.Disk((nodes+1)/2,np.array([0.]),j,m)
        self.freq=np.fft.fftfreq(nq,1/nq)

    @lru_cache(maxsize=12)
    def _grid(self,t,gauge):
        c=self.coeff(t)
        if gauge=="pole":
            a=self.axis
            _,u,v,*_=a.fields(a.base(t),c)
            zs=v/np.sqrt(a.G);o=np.sqrt(a.E-a.F**2/a.G)
            zd=-(u-a.F*v/a.G)/o
            x0=cap.R*np.dot(self.w,o*np.sqrt(1-zs**2-zd**2)/np.sqrt(1-zs**2))
        elif gauge=="rim":x0=0.
        else:raise ValueError("choose pole or rim gauge")
        jets,diagnostic=cap.boundary(self.rim,t,c,x0)
        return np.fft.fft(jets,axis=1)/len(self.q),diagnostic

    def __call__(self,q,t,gauge="rim"):
        if not 0<=t<=1:raise ValueError("t outside [0,1]")
        fc,_=self._grid(float(t),gauge)
        return np.einsum("...k,akd->a...d",np.exp(1j*np.asarray(q)[...,None]*self.freq),fc).real
    def diagnostics(self,t,gauge="rim"):
        return self._grid(float(t),gauge)[1]
