"""Exploit the exact half-turn and equatorial symmetries of enriched subspaces."""
import numpy as np
from q151_ritz import components


class ReducedGrid:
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
        val=self.spec*np.exp(-1j*self.k*a)[None,None,:,None]
        def ev(y):
            folded=y.reshape(6,len(self.q),self.ss,self.rawN,3).sum(axis=2)
            real=np.fft.ifft(folded,axis=2).real[:,:,self.jj,:]*self.rawN
            return components(real,self.u,True)
        self.last=(a,self.y0 if abs(a)<1e-14 else ev(val),ev(val*(-1j*self.k[None,None,:,None])))
        return self.last[1:]
