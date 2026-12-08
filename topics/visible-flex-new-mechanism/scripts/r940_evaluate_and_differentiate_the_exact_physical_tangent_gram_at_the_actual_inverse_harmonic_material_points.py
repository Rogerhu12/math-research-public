"""Use true physical tangents at each inverse harmonic point and retain all three registered Gram entries."""
import numpy as np
from harmonic_world import grid,wrapcoef,pull
from normal_density import Samples
from free_harmonic_density import HarmonicSamples,back
from soft_marks import stress_from_chart
import geometry as E
class RealWorldSamples(HarmonicSamples):
    def __init__(self,phase,h,translation,z):
        self.phase=phase;self.h=h;self.translation=translation;self.z=z
        self.o,self.T,self.L,self.dL,self.herr=phase.linear(h);o=self.o;sh=phase.sh
        raw=grid(*sh).reshape(-1,2);self.chart=wrapcoef(o.U.reshape(-1,2)-raw,*sh)
        self.x,self.DU=pull(self.chart,z-translation);self.b=E.Basis(self.x,*sh,2)
        self.Kinv=np.linalg.inv(self.DU);self.samples=Samples(phase.c,self.x,phase.n,phase.b)
        self.Wraw=self.samples.field(h);W=self.Wraw@self.L.T;T=W[:,1:3]
        self.scale=np.sqrt(phase.ref.A/o.density.mean())
        self.registered_tangents=self.Kinv.swapaxes(1,2)@T*self.scale
        self.worldG=self.registered_tangents@self.registered_tangents.swapaxes(1,2)
        self.log_density=np.linalg.slogdet(self.worldG)[1]/2
        self.ell=self.log_density-np.log(phase.ref.A)
        G=T@T.swapaxes(1,2);self.actual_tangent_dual=np.linalg.solve(G,T)
        H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
        U=self.b.jets(self.chart);Hc=U[:,[3,4,4,5]].reshape(-1,2,2,2)
        # Hc[p,j,a,i]=d_j d_a U_i. DU[p,i,j]=d_j U_i.
        self.gradx=np.einsum('pji,pjai->pa',self.actual_tangent_dual,H)-np.einsum('pji,pjai->pa',self.Kinv,Hc)
        self.gradz=np.linalg.solve(self.DU.swapaxes(1,2),self.gradx[...,None])[...,0]
    def adjoint(self,w):
        ph=self.phase;o=self.o;N=o.density.size
        g,m=self.samples.pull_load(w[:,None,None]*self.actual_tangent_dual,self.L,self.Wraw[:,1:3])
        g+=np.einsum('hij,ij->h',self.dL,m)
        fa=o.density[...,None,None]*(o.inverse@o.T)/(o.density.mean()*N)
        g-=w.sum()*ph.deriv(fa,self.L,self.dL,self.T)
        pin=-w[:,None]*self.gradz
        load=self.b.b[0].T@pin
        for j in range(2):
            # d log det DU = sum_{i,j}(DU^{-1})_{ji} d_j(delta U_i).
            load+=self.b.b[1+j].T@(-w[:,None]*self.Kinv[:,j,:])
        rhs=back(load.reshape(*ph.sh,2),ph.sh)*N
        g+=ph.deriv(2*stress_from_chart(o,rhs)@o.T/N,self.L,self.dL,self.T)
        return np.r_[g,pin.sum(0)]
def price_metric(sites):
    H=sites[0].phase.ref.H;H=H/np.sqrt(np.linalg.det(H));refA=sites[0].phase.ref.A
    ell=np.array([s.ell for s in sites]);ref=.5*(np.exp(ell.min(0))+np.exp(ell.max(0)))*refA
    common=ref[:,None,None]*np.linalg.inv(H)
    W=np.linalg.inv(np.linalg.cholesky(common));vals=np.linalg.eigvalsh(W[None]@np.array([s.worldG for s in sites])@W.swapaxes(-1,-2)[None])
    true_radius=max(1.-vals.min(),vals.max()-1.)
    G=np.array([s.worldG for s in sites]);unit=G/np.sqrt(np.linalg.det(G))[...,None,None]
    Q=np.linalg.cholesky(H);shear=np.linalg.eigvalsh(Q.T@unit@Q)
    return dict(actual_full_gram_extrema=[float(vals.min()),float(vals.max())],actual_full_gram_radius=float(true_radius),
       density_center_radius=float(np.tanh(.5*np.ptp(ell,0).max())),canonical_shape_log=float(abs(np.log(shear)).max()))
