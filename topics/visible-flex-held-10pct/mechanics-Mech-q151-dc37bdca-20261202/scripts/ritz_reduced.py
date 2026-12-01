"""Exploit the exact half-turn and equatorial symmetries of enriched subspaces."""
from pathlib import Path
import numpy as np
from q151_ritz import Grid,D,components


class ReducedGrid:
    @classmethod
    def from_cache(cls,cache,nr,nt,width=.05,ss=2,quadrant=False):
        path=Path(cache)/f'ritzgrid6_{nr}_{nt}_{width:.5f}_{ss}.npz'
        if not path.exists():return cls(Grid(cache,nr,nt,width,ss),quadrant)
        with np.load(path) as data:
            class Source:
                def __getattr__(self,key):return data[key]
            src=Source();src.u=np.arange(nt)*2*np.pi/nt
            src.nr=nr;src.ss=ss;src.width=width*D
            return cls(src,quadrant)

    def __init__(self,full,quadrant=False):
        # Keep upper hemisphere; integrals of the invariant energy density
        # and derivatives along invariant directions are doubled exactly.
        ii=np.flatnonzero(full.side==1)
        N=len(full.u)
        if N%4:raise ValueError('an angular grid divisible by four is required')
        self.jj=np.arange(N//4+1 if quadrant else N//2)
        self.u=full.u[self.jj]
        self.uw=np.full(len(self.jj),(8 if quadrant else 4)*np.pi/N)
        if quadrant:self.uw[[0,-1]]*=.5
        self.q=full.q[ii];self.w=2*full.w[ii]
        for key in 'd dq dqq side polar polq polqq'.split():setattr(self,key,getattr(full,key)[ii])
        self.y0=full.y0[:,ii,:,:][:,:,self.jj,:].copy()
        self.yr=full.yr[:,ii,:,:][:,:,self.jj,:].copy()
        self.nr=full.nr;self.nt=len(self.jj);self.width=full.width
        self.rawN=N;self.ss=full.ss
        samples=full.samples[:,ii,:,:]
        self.spec=np.fft.fft(samples,axis=2)/samples.shape[2]
        self.k=np.fft.fftfreq(samples.shape[2],d=1/samples.shape[2])
        self.last=None
        self.eqRepresentative=1

    def phase(self,a):
        if self.last is not None and self.last[0]==a:return self.last[1:]
        phase=np.exp(-1j*self.k*a)
        def eval_batches(factor):
            out=np.empty_like(self.y0)
            for start in range(0,len(self.q),16):
                sl=slice(start,start+16)
                z=self.spec[:,sl,:,:]*factor[None,None,:,None]
                folded=z.reshape(6,z.shape[1],self.ss,self.rawN,3).sum(axis=2)
                real=np.fft.ifft(folded,axis=2).real[:,:,self.jj,:]*self.rawN
                out[:,sl]=components(real,self.u,True)
            return out
        self.last=(a,self.y0 if abs(a)<1e-14 else eval_batches(phase),eval_batches(-1j*self.k*phase))
        return self.last[1:]
