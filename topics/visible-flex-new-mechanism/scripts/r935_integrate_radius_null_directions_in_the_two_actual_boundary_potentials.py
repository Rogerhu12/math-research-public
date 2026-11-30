"""Project selected complete-radius null directions onto actual scalar potentials and release the two port constants."""
from copy import copy
import numpy as np
from r935_genuine_free_cap_flux_and_two_rim_harmonic_reconstruction import OpenFields,free_routes
from r935_weighted_harmonic_height_angle_and_actual_boundary_ports import radial_certificate


class SimultaneousFields(OpenFields):
    def __init__(self,S,C,params):
        self.seed=S;self.force_vectors=[];self.force_coefs=[]
        super().__init__(C,params['cells'],params['modes'],params['quadrature_order'],params['quadrature_angles'],0)

    def weighted_solve(self,j,stiff,rhs,ay,ap):
        from r935_null_directions_of_a_spatial_radius_and_full_scalar_hessian_recovery import circulation
        if j==0:
            y,p=self.xy;yr=y.reshape(-1,self.angles);pr=p.reshape(-1,self.angles)
            ys,restore=np.unique(yr[:,0],return_inverse=True);ps=pr[0]
            if not np.all(yr==yr[:,:1]) or not np.all(pr==ps[None]):
                raise ValueError('Dirichlet assembly and whole-circle transport have different material coordinates')
            self.transport,al,be=circulation(self.seed,self.C,self.C.r,ys,ps,return_fields=True)
            self.force_vectors=[v.reshape(len(ys),len(ps),2)[restore].reshape(-1,2) for v in (al,be)]
        target=self.force_vectors[j]
        forcing=ay.T@target[:,0]+ap.T@target[:,1]
        all_values=np.linalg.solve((stiff+stiff.T)/2,np.column_stack((-rhs,forcing)))
        self.force_coefs.append(all_values[:,2].copy())
        return all_values[:,:2]


def fit_forms(S,C,params,A):
    y,p=A.xy;alpha,beta=A.force_vectors;transport=A.transport
    P=copy(A);P.coef=[u.copy() for u in A.coef];by=A.basis(y,p,1,0);bp=A.basis(y,p,0,1)
    opt=[];projection=[]
    for j,target in enumerate((alpha,beta)):
        G=A.inv*(A.w*A.area*(A.rad if j else 1/A.rad))[:,None,None]
        P.coef[j][:,0]+=A.force_coefs[j]
        dh=np.stack((np.full_like(y,1/A.length)+by@A.coef[j][:,1],bp@A.coef[j][:,1]),axis=1)
        flux=float(np.einsum('ni,nij,nj->',dh,G,target))
        opt.append((flux-A.flux[j])/A.capacity[j]);projection.append(flux)
    P.opt=np.array(opt)
    if not np.isfinite(P.opt).all():raise ArithmeticError('nonfinite integrated null-direction constants')
    def measured(shift):
        d=np.stack([P.values(j,y,p,dy,dp,shift[j]) for j in (0,1) for dy,dp in ((1,0),(0,1))],axis=1).reshape(-1,2,2)
        v=d.copy();v[:,0]-=alpha;v[:,1]-=beta;v[:,1]*=A.rad[:,None]
        D,_,_,m,_=S.base.radial_data(y)
        scale=np.stack((m,D),axis=1)
        rho=np.linalg.svd(v/scale[:,None,:],compute_uv=False)[:,0]
        t=np.stack([C.r.values(y,p,1,0),C.r.values(y,p,0,1)],axis=1)/scale
        Q=d/scale[:,None,:];Q[:,1]*=A.rad[:,None]
        actual=Q.transpose(0,2,1)@Q+t[:,:,None]*t[:,None,:]-np.eye(2)
        eig=np.linalg.eigvalsh(actual);j=int(np.argmax(rho))
        return dict(sampled_spectral_coframe_error=float(max(rho)),sampled_corresponding_gram_bound=float(np.max(2*rho+rho*rho)),
                    sampled_actual_relative_gram=float(np.max(abs(eig))),worst_projection_label=[float(y[j]),float(p[j])],
                    weighted_stationary_projection_fluxes=projection,reference_unforced_constants=A.opt.tolist(),
                    selected_unit_direction_constants=P.opt.tolist(),transport=transport)
    return P,measured


def all_routes(S,C,params,profiles,limits):
    A=SimultaneousFields(S,C,params)
    fact=radial_certificate(C.r,params['depth'])
    P,verify=fit_forms(S,C,params,A)
    ret=free_routes(S,params,profiles,limits,C=C,fact=fact,A=P)
    for t,d,m in ret:
        m['selected_coframe_projection']=verify(np.asarray(m['physical_shift']))
        m['unforced_conjugacy_optimum']=A.opt.tolist()
        m['projected_free_constants']=m.pop('unclipped_capacity_root')
        m['method']='weighted projection of the selected real null directions'
        m['unclipped_capacity_root']=A.opt.tolist()
        # The inherited comparison fields name Dirichlet constants. These particular auxiliary solves are forced.
        for v in [m['harmonic'],*m['same_fresh_radius_reference'].values()]:
            v['projected_constants']=v.pop('free_Dirichlet_constants')
    if params.get('unforced_comparison',False):
        other=free_routes(S,params,profiles,limits,C=C,fact=fact,A=A)
        for t,d,m in other:m['method']='unforced conjugacy with physically free upper port'
        ret+=other
    return ret
