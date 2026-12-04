"""Use the retained unclocked material coordinates before a new globally positive two-label map.
Every position remains the same unless a separate actual ambient coefficient changes.
The inverse order is exactly the order used in the retained ClockedCurve definition.
"""
import numpy as np
from scipy.interpolate import BSpline
from r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets import pullback,TAU
from r938_guard_the_complete_two_label_chart_on_every_radial_bernstein_and_angular_cell import CellLabels
from r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world import Reference
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import radial_basis,angular_basis,ORD,dot,norm

def inverse_coordinate_pairs(q,u,clocks):
    q,u=np.broadcast_arrays(np.asarray(q),np.asarray(u));q=q.ravel();u=u.ravel()
    S=np.zeros((6,len(q),2));S[0,:,0]=q;S[0,:,1]=u;S[1,:,0]=1;S[2,:,1]=1
    for clock in reversed(clocks):
        A=clock.inverse(S[0,:,0],S[0,:,1])
        A[0,:,1]+=TAU*np.floor(S[0,:,1]/TAU)
        S=pullback(A,S)
    if np.linalg.det(S[1:3].transpose(1,0,2)).min()<=0:
        raise ArithmeticError('The retained natural material coordinates lost orientation')
    return S

def basis_at_pairs(S,nr,kmax,w):
    R,knots=radial_basis(S[0,:,0],nr,w);U=angular_basis(S[0,:,1],kmax)
    B=np.stack([(R[a][:,:,None]*U[b][:,None,:]).reshape(len(S[0]),-1) for a,b in ORD])
    return pullback(B,S),knots

def label_at_pairs(q,u,D,c,clocks):
    S=inverse_coordinate_pairs(q,u,clocks)
    B,unused=basis_at_pairs(S,c['label_radial_controls'],c['label_angular_modes'],c['hard_coordinate_width'])
    return S+(B.reshape(6*len(S[0]),-1)@D.reshape(-1,2)).reshape(S.shape)

class NaturalLabels(CellLabels):
    def __init__(self,q,u,c,clocks):
        super().__init__(q,u,c);self.clocks=clocks
        qq,uu=np.meshgrid(q,u,indexing='ij')
        self.S=inverse_coordinate_pairs(qq.ravel(),uu.ravel(),clocks)
        self.B,knots=basis_at_pairs(self.S,self.nr,c['label_angular_modes'],c['hard_coordinate_width'])
        if not np.array_equal(knots,self.knots):raise ArithmeticError('Natural chart and global guard use different knots')
        # Each positive clock has determinant equal to its changed diagonal derivative.
        # Its derivative is between 1-a+a*rho_min/rho_max and 1-a+a*rho_max/rho_min.
        upper=[1-z.amplitude+z.amplitude*z.density.D.max()/z.density.D.min() for z in clocks]
        self.base_determinant_lower=float(1/np.prod(upper))
        dq=np.empty(len(q));dq[0]=(q[1]-q[0])/2;dq[-1]=(q[-1]-q[-2])/2
        dq[1:-1]=(q[2:]-q[:-2])/2
        jac=np.linalg.det(self.S[1:3].transpose(1,0,2))
        weights=np.repeat(dq,len(u))*jac
        self.integration_weights=weights/weights.sum()
        self.local_weights=np.sqrt(self.n*self.integration_weights)
    def values(self,D):
        return (self.B.reshape(6*self.n,-1)@D.reshape(-1,2)).reshape(6,self.n,2)
    def adjoint(self,A):
        return (self.B.reshape(6*self.n,-1).T@A.reshape(6*self.n,2)).reshape(self.nr,self.na,2)
    def evaluate(self,D):return self.S+self.values(D)
    def guard(self,D):
        out=super().guard(D)
        if hasattr(self,'base_determinant_lower'):
            out.update(guard_kind='positive_outer_map_on_every_natural_cell_composed_with_three_positive_inverse_clocks',
                determinant_lower_applies_to='outer T in the original smooth seed coordinates',
                inverse_clock_composition_determinant_lower=self.base_determinant_lower,
                complete_composition_determinant_lower=out['determinant_lower']*self.base_determinant_lower,
                positive_clock_count=len(self.clocks))
        return out

class NaturalReference(Reference):
    def __init__(self,c,seed):
        super().__init__(c,seed)
        if 'metric_interior_knots' in c:
            w=c['hard_coordinate_width'];inside=np.array(c['metric_interior_knots'])
            if len(inside)!=self.ng or inside[0]<=w or inside[-1]>=1-w or np.any(np.diff(inside)<=0):
                raise ValueError('Invalid nonuniform metric basis')
            knots=np.r_[np.full(6,w),inside,np.full(6,1-w)]
            self.sp=BSpline(knots,np.eye(len(knots)-6),5,extrapolate=False)

def fit_natural_reference(labels,reference,W,c):
    zero=np.zeros((labels.nr,labels.na,2));z=labels.material(W,zero);Z=z['Z']
    q=z['M'][0,:,0];R=reference.evaluate(q,np.zeros((reference.ng,3)))
    E=dot(Z[1],Z[1]);F=dot(Z[1],Z[2]);G=dot(Z[2],Z[2])
    lapse=np.sqrt(np.maximum(E-F*F/G,1e-24));radius=np.sqrt(G);a=F/G
    target=np.column_stack((np.log(lapse/c['end_radial_rate']),np.log(radius/R['p']),a))
    B=R['B'][0];w=np.sqrt(labels.integration_weights)
    matrix=np.vstack((B*w[:,None],c['initial_reference_ridge']*np.eye(reference.ng)))
    rhs=np.vstack((target*w[:,None],np.zeros((reference.ng,3))))
    fitted=np.linalg.lstsq(matrix,rhs,rcond=1e-12)[0]
    lo=np.array(c['metric_lower'])+.05;hi=np.array(c['metric_upper'])-.05
    clipped=np.clip(fitted,lo,hi)
    report=dict(new_natural_reference_fit=True,old_metric_refits_repeated=0,
        unclipped_coefficient_range=[fitted.min(axis=0).tolist(),fitted.max(axis=0).tolist()],
        clipped_coefficients=int(np.count_nonzero(fitted!=clipped)),
        true_point_lapse_range=[float(lapse.min()),float(lapse.max())],
        true_point_radius_range=[float(radius.min()),float(radius.max())],
        old_working_to_natural_determinant_range=[
            float(np.linalg.det(labels.S[1:3].transpose(1,0,2)).min()),
            float(np.linalg.det(labels.S[1:3].transpose(1,0,2)).max())])
    return clipped,report,target


from r938_fit_true_world_shape_two_material_labels_and_one_metric_in_the_same_jacobian import JointObjective

class NaturalJointObjective(JointObjective):
    def prepare(self,x):
        if self.cache is not None and np.array_equal(x,self.cache['x']) and self.cache.get('natural_integration_applied'):
            return self.cache
        z=super().prepare(x);w=self.labels.local_weights;n=self.grid.n
        z['residual'][:z['local_count']]=(z['residual'][:z['local_count']].reshape(-1,n)*w[None]).ravel()
        for name in ('w','l','g'):z[name]*=w[None,None,:,None]
        z['natural_integration_applied']=True
        return z
    def summary(self,x):
        out=super().summary(x);z=self.prepare(x);U,V=z['U'],z['V']
        H=np.stack((dot(U,U),dot(U,V),dot(U,V),dot(V,V)),axis=1).reshape(-1,2,2)
        ev=np.linalg.eigvalsh(H);j=int(np.argmin(ev[:,0]))
        out.update(most_compressed_material=z['chart']['M'][0,j].tolist(),
            most_compressed_working=[float(self.grid.q[j//len(self.grid.u)]),float(self.grid.u[j%len(self.grid.u)])],
            most_compressed_world=z['physical']['W'][0,j].tolist(),
            original_material_at_most_compressed_point=self.labels.S[0,j].tolist(),
            most_compressed_relative_eigenvalues=ev[j].tolist(),
            determinant_of_outer_map_at_working_points_min=float(np.min(z['chart']['det']/np.linalg.det(self.labels.S[1:3].transpose(1,0,2)))),
            integration_weight_range=[float(self.labels.integration_weights.min()),float(self.labels.integration_weights.max())])
        return out
