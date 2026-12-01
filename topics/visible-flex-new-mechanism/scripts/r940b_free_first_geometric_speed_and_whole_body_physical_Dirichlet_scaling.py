"""Actual free first geometric velocity at B11 and a strictly positive whole-body Dirichlet scale."""
import numpy as np
from r940b_energy_preserving_reduced_exact_form_rotations_on_the_returned_B11_positions import Rotor
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import sqrt_matrix
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def generator_at_zero(operator,c):
    if hasattr(operator,'matrix'):return operator.matrix@c
    if hasattr(operator,'e'):
        return operator.angle*((operator.e@c)*operator.h-(operator.h@c)*operator.e)
    if operator.norm==0:return np.zeros_like(c)
    raise ValueError('first derivative of the returned true operator is unavailable')


@measured('B11_solve_the_actual_free_first_geometric_velocity_in_all_three_metric_rows')
def first_velocity(m,atlas,original,regularized_total_energy=False):
    q0=m.nodes[0];P0=m.P[0]
    if np.any(q0) or np.max(abs(P0-np.eye(3)))>1.e-12:raise ValueError('the previous path has another first state')
    c=m.from0.ravel();r2=c@c
    if r2<=1.e-16:raise ValueError('zero first projected position has no angular coefficient freedom')
    cang=original.gain*generator_at_zero(original.a,c)
    dq=m.segments*(m.nodes[1]-q0);dS=.5*m.segments*(m.P[1]-P0)
    raw=atlas.delta(dq)+atlas.Y@dS+atlas.delta(m.lift@cang.reshape(-1,3))
    T=atlas.L@atlas.Y[:,1:3];V=atlas.L@raw[:,1:3]
    phi=atlas.L@np.stack([atlas.B[j]@m.lift for j in (1,2)],axis=1)
    dG=np.einsum('nik,njc->nijkc',phi,T);dG+=dG.swapaxes(1,2).copy()
    I=T@T.swapaxes(1,2);fixed=V@T.swapaxes(1,2)+T@V.swapaxes(1,2)
    E=float(np.einsum('n,nic,nic->',m.q.w,m.q.T,m.q.T))
    qraw=m.q.U@dq+m.q.T@dS+m.g@cang.reshape(-1,3)
    Ehalf=float(np.einsum('n,nic,nic->',m.q.w,m.q.T,qraw))
    gproj=np.einsum('n,nim,nic->mc',m.q.w,m.g,m.q.T)
    if regularized_total_energy:
        denominator=E*(1.+1.e-8)
        fixed-=2*(Ehalf/denominator)*I
        dG-=2*I[:,:,:,None,None]*gproj[None,None,None,:,:]/denominator
    elif getattr(original,'energy',None) is not None:
        # In this candidate the saved global scale remains fixed as a function of time.
        fixed-=2*(Ehalf/(original.energy.initial+original.energy.epsilon))*I
    P=np.eye(len(c))-np.outer(c,c)/r2
    scales=np.array([1.,np.sqrt(2.),1.]);idx=([0,0,1],[0,1,1])
    rhs=(fixed[:,idx[0],idx[1]]*scales).ravel()
    J=((dG[:,idx[0],idx[1]]*scales[None,:,None,None]).reshape(len(rhs),-1))@P
    norm=np.linalg.norm(rhs)
    if norm<=1.e-12:return [],dict(reason='measured first metric velocity already vanishes',initial_reference_energy=E)
    result=[];reports=[]
    for mu in (.005,.05):
        ridge=mu*max(1.e-9,np.linalg.norm(J,'fro')**2/J.shape[1])
        step=P@np.linalg.solve(J.T@J+ridge*np.eye(len(c)),-J.T@rhs)
        step*=min(1.,2*np.sqrt(r2)/max(np.linalg.norm(step),1.e-14))
        S=(np.outer(step,c)-np.outer(c,step))/r2
        actual=S@c
        report=dict(regularization=mu,old_metric_first_velocity_norm=float(norm),
                    fitted_metric_first_velocity_norm=float(np.linalg.norm(rhs+J@actual)),
                    total_energy_scaled=regularized_total_energy,original_energy_first_derivative=2*Ehalf,
                    physical_energy_derivative_after_rotation=float(2*(Ehalf+gproj.ravel()@actual)),
                    original_energy=E,absolute_free_first_velocity=float(np.linalg.norm(actual)),
                    realized_free_velocity_error=float(np.linalg.norm(actual-step)))
        result.append(Rotor(S));reports.append(report)
    return result,reports


class TrueEnergy:
    """A positive sum of squares for every geometric time, with an independent literal-jet replay."""
    @measured('B11_compress_only_the_defining_weighted_physical_gradient_energy_by_segment')
    def __init__(self,m):
        self.m=m;w=np.sqrt(m.q.w)[:,None,None];G=(w*m.g).reshape(-1,m.m)
        self.segments=[]
        left=(w*(m.q.T+m.q.U@m.nodes[0])).reshape(-1,3)
        for q in m.nodes[1:]:
            right=(w*(m.q.T+m.q.U@q)).reshape(-1,3)
            R=np.linalg.qr(np.column_stack((left,right-left,G)),mode='r')
            self.segments.append((R[:,:3],R[:,3:6],R[:,6:]))
            left=right
        self.initial=float(np.sum(self.segments[0][0]**2))
        if not self.initial>0:raise ValueError('no positive first-body energy')
        self.epsilon=1.e-8*self.initial

    def gradients(self,path,z):
        j=min(int(z*self.m.segments),self.m.segments-1);u=self.m.segments*z-j
        A,B,G=self.segments[j];_,S,dc=path.geometric(z)
        return (A+u*B)@S+G@dc

    def scale(self,path,z):
        if z==0.:return 1.
        T=self.gradients(path,z);energy=np.sum(T*T)
        return np.sqrt((self.initial+self.epsilon)/(energy+self.epsilon))

    def replay(self,path,z):
        q,S,dc=path.geometric(z);m=self.m
        T=(m.q.T+m.q.U@q)@S+m.g@dc;r=path.scale(z) if hasattr(path,'scale') else 1.
        E=float(np.einsum('n,nic,nic->',m.q.w,T,T));QR=float(np.sum(self.gradients(path,z)**2))
        actual=r*T
        if getattr(path,'wave',None) is not None:
            actual=actual+path.wave_gain*(m.q.U@path.wave.at(path.wave.C,z))
        total=float(np.einsum('n,nic,nic->',m.q.w,actual,actual))
        return dict(z=z,unscaled_rotation_energy=E,qr_energy_before_additive_field=QR,scale=r,
                    full_defining_energy_including_nonorthogonal_field=total,
                    relative_true_scaled_change_from_initial=total/self.initial-1.)
