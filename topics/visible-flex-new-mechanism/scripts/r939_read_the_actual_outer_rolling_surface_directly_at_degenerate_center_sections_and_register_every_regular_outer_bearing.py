"""Evaluate an outer parallel from its support potential even when the inner offset is singular."""
import numpy as np
from scipy.spatial import cKDTree
import r939_linearize_the_complete_outer_material_tensors_the_total_physical_area_and_both_registered_mirror_lengths_of_the_moving_supports as coupled

entry=coupled.entry;bearing=coupled.bearing;PER=2*np.pi

def actual(H,z,phi,r):
    h,p,k,hp,b,rho=H;a=np.hypot(1,p);E=1-r*k/a**3
    qphi=b/a**3
    n=np.c_[np.cos(phi),np.sin(phi),np.zeros_like(phi)];e=np.c_[-n[:,1],n[:,0],n[:,2]]
    v=n*p[:,None];v[:,2]=1.;C=h[:,None]*n+hp[:,None]*e;C[:,2]=z
    N=n/a[:,None];N[:,2]=-p/a
    T=np.stack((E[:,None]*v+b[:,None]*e,(rho+r/a)[:,None]*e-(r*qphi)[:,None]*v),axis=1)
    dn=np.stack((-(k/a**3)[:,None]*v,e/a[:,None]-qphi[:,None]*v),axis=1)
    I=T@T.transpose(0,2,1);II=T@dn.transpose(0,2,1)
    D=E*(rho+r/a)+r*b*b/a**3
    det=(a*D)**2
    if np.min(abs(D))<1e-15:raise ArithmeticError('The actual outer support develops a focal point')
    trace=(I[:,0,0]*II[:,1,1]+I[:,1,1]*II[:,0,0]-2*I[:,0,1]*II[:,0,1])/det
    Gauss=-k/(a**4*D)
    disc=np.sqrt(np.maximum(0.,trace*trace-4*Gauss))
    extreme=.5*(trace+np.where(trace>=0,disc,-disc))
    smaller=np.divide(Gauss,extreme,out=np.zeros_like(Gauss),where=extreme!=0)
    return dict(X=C+r*N,N=N,T=T,I=I,K=np.sort(np.stack((extreme,smaller),axis=1),axis=1),center=C,
                upper_turn=k/a**3,outer_z_order=E,double_z_order=1-2*r*k/a**3,H=H,
                oriented_area=a*D,outer_horizontal_radius=np.divide(D,E,out=np.full_like(D,np.nan),where=E!=0))

class Outer(bearing.Outer):
    outer_geometry=staticmethod(actual)
    def __init__(self,w):
        self.w=w;self.p=w.p;self.r=w.p.r;self.maxerr=np.zeros(2);self.calls=0
        self.lo=w.z[0]-w.smooth[1];self.hi=w.z[-1]+w.smooth[1]
        extra=w.smooth[0]*np.array([-5,-3,-1,-.7,-.4,-.16,0,.16,.4,.7,1,3,5])
        zz=np.unique(np.clip(np.r_[np.linspace(self.lo,self.hi,97),w.raw_breaks,(w.z[:,None]+extra).ravel()],self.lo,self.hi))
        u=PER*np.arange(160)/160
        z,u=np.meshgrid(zz,u,indexing='ij');z=z.ravel();u=u.ravel()
        H=w.support(z,u);F=actual(H,z,u,self.r)
        self.order=F['outer_z_order'].min()
        if self.order<=0 or np.min(F['oriented_area'])<=0 or np.min(H[0]+self.r/np.hypot(1,H[1]))<=0:
            raise ArithmeticError(f"Actual outer graph fails: E={self.order}, density={np.min(F['oriented_area'])}")
        X=F['X'];beta=np.arctan2(X[:,1],X[:,0]);self.sz=z;self.su=u
        self.tree=cKDTree(np.c_[X[:,2],np.cos(beta),np.sin(beta)])
