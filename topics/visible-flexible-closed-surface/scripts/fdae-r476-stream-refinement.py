"""Memory-bounded Fourier representation of the true physical base jets for all C3 grids."""
import importlib
import importlib.util
import json
from pathlib import Path
import resource
import sys

import numpy as np
from scipy.sparse import csr_matrix
from scipy.linalg import cholesky_banded


def near(options):
    for name in options:
        p=Path(__file__).resolve().with_name(name)
        if p.is_file():break
    else:raise FileNotFoundError(options)
    sp=importlib.util.spec_from_file_location('stream_'+p.stem,p)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m


def rss():return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024


class Records:
    def __init__(self,grid):self.grid=grid
    def __iter__(self):
        for j,x,rb,co,E,G in self.grid.blocks:
            yield j,x,rb,self.grid.decode(co),E,G


class Grid:
    def __init__(self,ax,rel,w,coeff,nr,na,off):
        F=rel.F;A=ax.A;s=rel.s
        self.s=s;self.blocks=[];self.ax=ax
        half=np.unique(np.r_[0.,np.pi/3,np.pi/3*(np.arange(na)+off)/na])
        self.u=np.unique(np.r_[half,2*np.pi/3-half])
        self.harm=[rel.phy.angular(self.u,k) for k in range(3)]
        # After removing e^(iu) from the horizontal components, Cartesian
        # threefold-equivariant jets have only multiples of 3 in every channel.
        k=max(len(F.real.s.ks),len(F.original.field[0].ks),4)
        bound=(k+3)//3;nwork=2*bound+1
        up=np.arange(nwork)*2*np.pi/(3*nwork)
        m=np.rint(np.fft.fftfreq(nwork)*nwork).astype(int)
        self.angle=np.exp(3j*m[:,None]*self.u)
        self.turn=np.exp(1j*self.u)
        targets=np.unique(np.r_[0.,.5,1.,(np.arange(nr)+off)/nr])
        cap=F.real.base.cap;fl=F.m.rf-cap
        errs=np.zeros(6)
        for j in (4,5,0,1):
            ends=A.qpos(F.real.s,j,np.array([0.,1.]))
            qs=targets[(targets>=ends[0])&(targets<=ends[1])]
            qs=np.clip(np.unique(np.r_[qs,np.clip(ends,0,1)]),0,1)
            lo=np.zeros_like(qs);hi=np.ones_like(qs)
            for _ in range(52):
                mid=(lo+hi)/2;left=A.qpos(F.real.s,j,mid)<qs
                lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
            x=np.unique(np.r_[(lo+hi)/2,[1.] if j in (4,5) else [0.]])
            for start in range(0,len(x),32):
                t=x[start:start+32];z=coeff[[4,1,5,0].index(j)]
                if j in (4,1):
                    r=1+F.m.flat*t if j==4 else F.m.rf-F.m.flat*t
                    v=(r-cap)/fl;vp=F.m.flat/fl*(1 if j==4 else -1)
                    vc=np.clip(v,0,1);base=[w.b(vc,k)@z for k in range(3)]
                    for b in base:b[(v<0)|(v>1)]=0.
                else:
                    v=t if j==5 else 1-t;vp=1 if j==5 else -1;base=[b@z for b in w.jets(v)]
                xx=t+base[0]/vp;d1=1+base[1];d2=base[2]*vp
                def actual(angles):
                    jets=F.real.jets(j,xx,angles,0.)
                    p,V,U,B,M,H=np.moveaxis(jets,-2,0)
                    return np.stack([p,V*d1[:,None,None],U,B*d1[:,None,None]**2+V*d2[:,None,None],M*d1[:,None,None],H],axis=-2)
                yy=actual(up)
                horizontal=(yy[...,0]+1j*yy[...,1])*np.exp(-1j*up)[None,:,None]
                hz=np.fft.fft(horizontal,axis=1)/nwork;zz=np.fft.fft(yy[...,2],axis=1)/nwork
                co=(hz.transpose(0,2,1).copy(),zz.transpose(0,2,1).copy())
                if start==0:
                    ix=np.unique(np.array([0,len(self.u)//4,len(self.u)//2,3*len(self.u)//4,len(self.u)-1]))
                    check=self.decode(co,ix=ix)-actual(self.u[ix])
                    errs=np.maximum(errs,np.max(np.abs(check),axis=(0,1,3)))
                rb=[csr_matrix(b) for b in rel.radial(j,xx,d1,d2)]
                nref=max(4,len(F.original.reference[0].ks));refangles=np.arange(2*nref+3)*2*np.pi/(2*nref+3)
                yt=F.original._jets(j,t,refangles,0.,F.original.reference,False)
                E=A.dd(yt[...,1,:],yt[...,1,:]).mean(axis=1)[:,None];G=A.dd(yt[...,2,:],yt[...,2,:]).mean(axis=1)[:,None]
                self.blocks.append((j,t,rb,co,E,G))
        if max(errs)>2.e-11:raise ArithmeticError(('compressed physical jets',errs))
        self.records=Records(self)
        print(json.dumps(dict(stage='compressed-grid',nr=nr,na=na,off=off,absolute_jet_checks=errs.tolist(),max_rss_MiB=rss())),flush=True)
    def decode(self,co,idx=None,ix=None):
        az=self.angle if ix is None else self.angle[:,ix]
        turn=self.turn if ix is None else self.turn[ix]
        xy,z=co
        if idx is not None:xy=xy[:,idx:idx+1];z=z[:,idx:idx+1]
        horizontal=(xy@az)*turn
        return np.stack([horizontal.real,horizontal.imag,(z@az).real],axis=-1).transpose(0,2,1,3)
    def score(self,c,pricing=False):return self.ax.A.Grid.score(self,c,pricing)


def grids(ax,rel,w,coeff,extras=()):
    cfg=[(256,89,0.),(256,92,.5),(268,95,.217),(256,103,0.),(256,106,.5),(268,109,.217),
         (521,129,.7291),(601,143,.3511),(757,157,.417),(887,193,.913)]+list(extras)
    return [Grid(ax,rel,w,coeff,*spec) for spec in cfg],cfg


def main():
    legacy='--reproduce-first-refined-step' in sys.argv
    if legacy:sys.argv.remove('--reproduce-first-refined-step')
    base=near(['r476_chiral_release.py','fdae-r476-chiral-release.py'])
    base.D.registration_grid=grids
    old=base.nearby
    def hook(names):
        mod=old(names)
        if hasattr(mod,'SpectralEnvelope'):
            class LowMemoryEnvelope(mod.SpectralEnvelope):
                def __init__(self,grids):
                    self.grids=grids;self.saved=None
                    if legacy:self.saved=[(r1,r0,u,v,X.copy(),Y.copy(),e,g) for r1,r0,u,v,X,Y,e,g in self.blocks()]
                @property
                def parts(self):return self.saved if self.saved is not None else self.blocks()
                def blocks(self):
                    for gr in self.grids:
                        a,b=gr.harm[:2]
                        for _,_,rb,co,E,G in gr.blocks:
                            V=gr.decode(co,1)[:,:,0,:];U=gr.decode(co,2)[:,:,0,:]
                            yield rb[1],rb[0],a,b,V,U,1/np.sqrt(E)[:,:,None],1/np.sqrt(G)[:,:,None]
            mod.SpectralEnvelope=LowMemoryEnvelope
        return mod
    def inverse(s,ell):
        nodes,weights=np.polynomial.legendre.leggauss(6)
        x=((np.arange(s.spans)[:,None]+(nodes+1)/2)/s.spans).ravel()
        w=np.tile(weights,s.spans)/(2*s.spans)
        bands=[]
        for d in range(3):
            h=np.zeros((6,s.nr))
            for j in range(0,len(x),32):
                rr=s.bs(x[j:j+32],d)/s.L**d
                for k in range(6):
                    h[k,:s.nr-k]+=np.einsum('ti,t,ti->i',rr[:,k:],w[j:j+32],rr[:,:s.nr-k],optimize=True)
            bands.append(h)
        return [(cholesky_banded(bands[0]*az**2+2*ell**2*az*bands[1]+ell**4*bands[2],lower=True),True)
                for az in (1+(ell*k)**2 for k in range(len(s.ks)+1))]
    path=sys.argv[sys.argv.index('--scripts')+1];sys.path.insert(0,path)
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial')
    if not legacy:ax.A.inverse=inverse
    base.nearby=hook;base.main()


if __name__=='__main__':main()
