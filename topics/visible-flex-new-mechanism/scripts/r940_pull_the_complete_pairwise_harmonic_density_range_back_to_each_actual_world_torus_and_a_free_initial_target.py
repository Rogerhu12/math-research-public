"""Evaluate time-coupled harmonic densities and differentiate each entire physical shape using its inverse map."""
import numpy as np
from scipy.ndimage import spline_filter
from scipy.special import logsumexp,softmax
from harmonic_world import grid,wrapcoef,pull
from soft_marks import stress_from_chart,stable_witness
import geometry as E
import true_density as ds
import exact_periods as hp
from normal_density import Samples

def back(z,sh):
    return np.stack([spline_filter(z[:,:,i],order=5,mode='grid-wrap') for i in range(z.shape[-1])],axis=-1)
class HarmonicSamples:
    def __init__(self,phase,h,translation,z):
        self.phase=phase;self.h=h;self.translation=translation;self.z=z
        self.o,self.T,self.L,self.dL,self.herr=phase.linear(h);o=self.o
        sh=phase.sh;raw=grid(*sh).reshape(-1,2);U=wrapcoef(o.U.reshape(-1,2)-raw,*sh)
        self.x,self.DU=pull(U,z-translation)
        self.b=E.Basis(self.x,*sh,1)
        d=np.linalg.det(o.D)
        if d.min()<=0:raise ArithmeticError('negative harmonic determinant')
        self.ld=np.log(o.density/d/o.density.mean())
        v=self.b.jets(wrapcoef(self.ld,*sh))[...,0]
        self.ell=v[:,0];self.gradx=v[:,1:3]
    def adjoint(self,weights):
        # weights are derivatives of the scalar objective with respect to the site values, including canonical quadrature and temporal weights.
        w=weights;st=self.phase;sh=st.sh;o=self.o;N=o.density.size
        gs=self.b.b[0].T@w;gs=back(gs.reshape(*sh,1),sh)[...,0]*N
        ay=-np.linalg.solve(ds.transpose(self.DU),(w[:,None]*self.gradx)[...,None])[...,0]
        a=self.b.b[0].T@ay;source=back(a.reshape(*sh,2),sh)*N
        # log det of the harmonic derivative has derivative D^{-T}:delta D.
        cof=-gs[...,None,None]*ds.transpose(np.linalg.inv(o.D))
        rhs=np.stack([source[:,:,i]+hp.minusdiv(cof[:,:,:,i],o.k,o.l) for i in range(2)],axis=-1)
        vJ=gs/o.density-gs.mean()/o.density.mean()
        S=.5*(o.density*vJ)[...,None,None]*o.inverse+stress_from_chart(o,rhs)
        world=st.deriv(2*S@o.T/N,self.L,self.dL,self.T)
        return np.r_[world,ay.sum(axis=0)]
def range_objective(sites,beta=18.,gamma=11.,fourth=.13,loads=False):
    L=np.array([o.ell for o in sites]);nt,nz=L.shape
    # Every material phase, including the initial physical metric, can move. The range has no preferred reference density.
    p=softmax(beta*L,axis=0);m=softmax(-beta*L,axis=0)
    gap=(logsumexp(beta*L,axis=0)+logsumexp(-beta*L,axis=0)-2*np.log(nt))/beta
    z=logsumexp(gamma*gap);q=np.exp(gamma*gap-z)
    mean=L.mean(0);var=np.mean((L-mean)**2,axis=0)
    loss=(z-np.log(nz))/gamma+fourth*var.mean()
    d=(p-m)*q[None,:]+fourth*2*(L-mean)/(nt*nz)
    g=[v.adjoint(a) for v,a in zip(sites,d)] if loads else None
    raw=L.max(0)-L.min(0);ix=int(raw.argmax());u=int(L[:,ix].argmin());v=int(L[:,ix].argmax())
    center=(L.max(0)+L.min(0))/2
    return dict(loss=float(loss),worst_log_range=float(raw.max()),best_log_center_error=float(raw.max()/2),
                true_symmetric_center_relative=float(np.tanh(raw.max()/2)),active=[u,v,ix],rms_span=float(np.mean(raw**2)**.5)),g,center

def endpoints(x0,x1,rec,cap,side):
    from sections import signed_witness
    ph=side.phase;h=side.h;L=side.L;dL=side.dL;T=side.T;o=side.o
    idx=np.array(rec['labels'],int);w=np.array(rec['weights']);r=rec['lower']
    if r<=0:raise ArithmeticError('zero macro')
    rot=np.array(rec['T']);tr=np.array(rec['translation']);rr=x1[idx]-x0[idx]@rot-tr
    # Shape derivatives use the same active dual weights on the two endpoint tori.
    current=side.positions
    isfirst=side.isfirst;force=w[:,None]*((-rr@rot.T) if isfirst else rr)/(r*cap)
    scale=np.sqrt(ph.ref.A/o.density.mean());sample=Samples(ph.c,side.x[idx],ph.n,ph.b)
    W=sample.field(h);fa=o.density[...,None,None]*(o.inverse@o.T)/(o.density.mean()*o.density.size)
    dl=-.5*ph.deriv(fa,L,dL,T)
    g=np.sum((sample.basis.b[0].T@(force@L*scale))*ph.n,axis=-1)
    g+=np.einsum('hij,ij->h',dL,np.einsum('ai,aj->ij',force,W[:,0]*scale))
    g+=np.sum(force*current[idx])*dl
    gx=np.einsum('ai,aji->aj',force,W[:,1:3]@L.T)*scale
    pin=-np.linalg.solve(ds.transpose(side.DU[idx]),gx[...,None])[...,0]
    b=E.Basis(side.x[idx],*ph.sh,0).b[0]
    rhs=back((b.T@pin).reshape(*ph.sh,2),ph.sh)*o.density.size
    g+=ph.deriv(2*stress_from_chart(o,rhs)@o.T/o.density.size,L,dL,T)
    return np.r_[g,pin.sum(axis=0)]
def two_motions(first,last,cap,loads=True):
    from sections import signed_witness
    for s,f in [(first,True),(last,False)]:
        p=s.phase;s.isfirst=f
        s.positions=Samples(p.c,s.x,p.n,p.b).field(s.h)[:,0]@s.L.T*np.sqrt(p.ref.A/s.o.density.mean())
    v=[];g=[];recs=[]
    for sg in (1,-1):
        rec=stable_witness(first.positions,last.positions,sg)
        v.append(rec['lower']/cap);recs.append(rec)
        if loads:g.append([endpoints(first.positions,last.positions,rec,cap,p) for p in (first,last)])
    return np.array(v),np.array(g),recs
