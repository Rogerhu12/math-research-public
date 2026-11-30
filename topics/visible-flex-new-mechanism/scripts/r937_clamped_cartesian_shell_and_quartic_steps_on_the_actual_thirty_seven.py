"""Physical correction fields on the true 37-step shape, including quartic directions from R935."""
from types import SimpleNamespace

import numpy as np
from scipy import sparse
from scipy.linalg import eigh,null_space
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import Space,ExactSpace,pullback
from r937_refined_positive_material_maps_at_the_two_hard_collars import CollarBasis
from r935_whole_core_sparse_cartesian_spline_differential import Differential
from r935_second_variation_and_finite_steps_of_the_registered_metric import form,polynomial,stationary_points


class Increment(Space):
    def __init__(self,base,exact,basis,q=None):
        super().__init__(base,basis,q);self.original=exact

    def with_q(self,q):
        return Increment(self.cap,self.original,self.b,np.asarray(q))

    def basis(self,t,p):
        return np.stack([self.columns(t,p,i) for i in range(6)],axis=1)

    def collapsed(self):
        return self,ExactSpace(self.original,self)


class RawMatrices:
    def __init__(self,surface):
        self.S=surface;self.size=surface.b.size

    def matrices(self,t,p):
        return tuple(sparse.csr_matrix(self.S.columns(t,p,j)) for j in range(6))


def quartic_steps(nets,S,C,M,obstacles):
    direct=[];basis=RawMatrices(S)
    for k,grid in enumerate(nets):
        t,p=grid.t,grid.p;blocks=[];ys=[]
        for lo in range(0,len(t),128):
            sl=slice(lo,lo+128)
            bl=pullback(C,M,t[sl],p[sl],actual=True);blocks.append(bl);ys.append(S.field(t[sl],p[sl]))
        L=np.linalg.cholesky(np.concatenate(blocks));Y=np.concatenate(ys);B=np.linalg.solve(L,Y[:,1:3])
        g=SimpleNamespace(y=t,p=p,L=L,B=B)
        direct.append(Differential(g,Y,basis))
    fields=np.vstack([o.jac for o in obstacles])
    fields=fields.reshape(len(fields),-1,3).transpose(0,2,1).reshape(len(fields),-1)
    allowed=np.concatenate([-o.value for o in obstacles])
    H,g,R,w=form(direct,(sparse.csr_matrix(fields),allowed),
                 dict(peak_power=3.,weight_floor=.08,bending=.18,physical_weight=2.,physical_band=.018))
    large=len(g)
    Z=null_space(g[None,:]) if np.linalg.norm(g)>1.e-12 else np.eye(large)
    A=Z.T@(H@Z);B=Z.T@(R@Z)
    val,vec=eigh((A+A.T)/2,(B+B.T)/2,subset_by_index=(0,min(4,len(B)-1)))
    info=[];directions=[]
    for k,lam in enumerate(val):
        if lam>=-1.e-12:
            info.append(dict(eigenvalue=float(lam)));continue
        flat=Z@vec[:,k];co=flat.reshape(3,-1).T.copy()
        co*=.02/max(1.e-14,np.max(np.linalg.norm(co,axis=1)))
        flat=co.T.ravel();coeff=polynomial(direct,co,w)
        error=max(abs(g@flat-coeff[1]),abs(flat@(H@flat)-2*coeff[2]))
        if not np.isfinite(coeff).all() or error>5.e-9*(1+np.linalg.norm(coeff)):
            raise ArithmeticError('R935 finite quartic did not reproduce actual R937 first/second variations')
        scales=np.asarray(stationary_points(coeff));energy=np.polynomial.polynomial.polyval(scales,coeff)
        record=dict(eigenvalue=float(lam),gradient_dot=float(g@flat),identity_error=float(error),
                    polynomial=coeff,scales=scales,energies=energy)
        for sign in (-1,1):
            inds=np.flatnonzero((sign*scales>0)&(energy<coeff[0]))
            if not len(inds):continue
            j=int(inds[np.argmin(energy[inds])]);v=scales[j]*co
            actual=sum(.5*np.einsum('n,nij,nij->',ww,res,res) for d,ww in zip(direct,w,strict=True)
                       for res in [d.gram(v)-np.eye(2)])
            if abs(actual-energy[j])>5.e-9*(1+abs(actual)):raise ArithmeticError('physical Cartesian quartic replay mismatch')
            directions.append(('quartic-'+str((k,sign)),v.ravel()))
        info.append(record)
    return directions,dict(columns=large,spectrum=info,full_gradient_constrained=bool(np.linalg.norm(g)>1.e-12),
                           stationary_discrete_energy=True)
