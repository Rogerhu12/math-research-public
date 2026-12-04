"""Two angularly marked energy trials, their exact boundary pairing, and stresses acting on actual Cartesian slices."""
from fractions import Fraction as Q
import numpy as np
import r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations as base

class UnitInterval:
    """Exact base for the radial trial; its two endpoint means are exactly zero and one."""
    @staticmethod
    def map(x,order=0):
        x=np.asarray(x)
        if order==0:return x
        if order==1:return np.ones_like(x)
        return np.zeros_like(x)

class MeanBoundaryBasis(base.Basis):
    def active(self,locked=False):
        if locked:raise ValueError('mixed-mean trial space does not use locked endpoints')
        n=self.nr*self.na
        keep=np.ones(n,dtype=bool)
        keep[[0,(self.nr-1)*self.na]]=False
        return np.flatnonzero(keep),np.arange(1,n)

def boundary_pair(b,coeff):
    # Integral in units of 2pi. The true finite trial h has endpoint means zero and one.
    C=coeff.reshape(b.nr,b.na,2);m=(b.na-1)//2
    pair=Q(1)
    for side,sign in ((0,-1),(-1,1)):
        h=C[side,:,0];a=C[side,:,1]
        for k in range(1,m+1):
            pair+=sign*Q(k,2)*(Q(float(h[k]))*Q(float(a[k+m]))-Q(float(h[k+m]))*Q(float(a[k])))
    return pair

def read(W,L,b,radial,coeff,lam):
    P,I,inv,A=base.geometry(W,L);value=base.coordinates(b,radial,coeff)
    gh=value[1:3,:,0].T;ga=value[1:3,:,1].T
    eH=base.energy(A,b.weights,gh);eA=base.energy(A,b.weights,ga)
    norm=2*np.pi
    pair=boundary_pair(b,coeff)
    q=(A@gh[:,:,None])[:,:,0]*lam
    rest=ga/lam-np.column_stack((-q[:,1],q[:,0]))
    err=base.energy(A,b.weights,rest)
    frac=(lam*lam*eH+eA/(lam*lam))/(2*norm)
    exactpair=float(pair)
    upper=exactpair+err/(2*norm)
    common=dict(radial_energy=eH,angle_energy=eA,product_ratio=eH*eA/norm**2,
        sample_obstruction=float(np.sqrt(max(0.,1-eH*eA/norm**2))),
        squared_residual=err,permitted_residual=2*norm*(1-exactpair),
        pairing_over_two_pi=dict(numerator=pair.numerator,denominator=pair.denominator),
        quadrature_pairing_error=float(frac-upper),from_boundary_and_residual=float(np.sqrt(max(0.,1-upper**2))))
    # d E = tr(stress^T dP) in original normalized x,v.
    stresses=[]
    for g in (gh,ga):
        v=(inv@g[:,:,None])[:,:,0];d=(g*v).sum(axis=1)
        ray=np.einsum('ni,nij->nj',v,P)
        stresses.append(b.weights[:,None,None]*np.sqrt(np.linalg.det(I))[:,None,None]*(
            d[:,None,None]*(inv@P)-2*v[:,:,None]*ray[:,None,:]))
    return common,stresses,value

class Pair:
    def __init__(self,W,L,b,radial):
        self.h=base.Harmonic(W,L,b,radial)
        self.coeff=self.h.coeff
        self.lam=(self.h.dual*2*np.pi/self.h.cap)**.25
        self.report,self.stresses,self.values=read(W,L,b,radial,self.coeff,self.lam)
    def logproduct_gradient(self,dP):
        return sum(np.sum(s*dP)/self.report[n] for s,n in zip(self.stresses,('radial_energy','angle_energy')))

def bump(g):
    w=np.maximum(1-g*g,0.)
    return w**3,-6*g*w*w,-6*w*w+24*g*g*w

def patch(x,v,x0,v0,width,arc,paired=False):
    """C2 compact physical scalar, normalized to radial second derivative one at the center."""
    if not paired:x,v=np.meshgrid(x,v,indexing='ij')
    x,v=np.broadcast_arrays(x,v)
    t=(x-x0)/width
    angle=(v-v0+np.pi)%(2*np.pi)-np.pi
    a,ax,axx=bump(t);b,bv,bvv=bump(angle/arc)
    # t²/2 times the compact radial bump gives zero position and slope at its center.
    c=.5*t*t*a;cx=t*a+.5*t*t*ax;cxx=a+2*t*ax+.5*t*t*axx
    return np.array([width**2*c*b,width*cx*b,width**2*c*bv/arc,cxx*b,width*cx*bv/arc,width**2*c*bvv/arc**2])
