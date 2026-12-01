"""One positive physical scale and the free first geometric velocity on each B11 return."""
import numpy as np
from r940b_energy_preserving_reduced_exact_form_rotations_on_the_returned_B11_positions import Path,Rotor
from r940b_full_time_secants_and_physical_replay_of_the_measured_dirichlet_energy_orbit import SpatialRows,size
from r940b_continue_the_two_true_mean_paths_by_nonaffine_anchor_response_and_positive_physical_frames import label
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class ScaledMotion(Path):
    def __init__(self,model,a,b,gain,energy=None):
        super().__init__(model,a,b,gain)
        self.energy=energy;self.cache={}

    def scale(self,z):
        if self.energy is None or z==0.:return 1.
        if z not in self.cache:self.cache[z]=self.energy.scale(self,z)
        return self.cache[z]

    def derivative_bounds(self,j,v0,v1):
        n=self.model.segments;g=abs(self.gain);hi=(j+v1)/n
        a,b=self.a.norm,self.b.norm
        w0=min(2.,g*hi*(a+hi*b));w1=g*(a+2*hi*b)/n
        return w0,w1,w1*w1+2*g*b/n**2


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
        return dict(z=z,true_full_defining_energy=E,qr_energy=QR,scale=r,scaled_energy=r*r*E,
                    relative_true_scaled_change_from_initial=r*r*E/self.initial-1.)


def base_bounds(A,B,G,m,path,j,lo,hi):
    a,b=m.P[j:j+2];P0=(1-lo)*a+lo*b;P1=(1-hi)*a+hi*b
    dS=np.linalg.norm(b-a);r=np.sqrt(min(np.linalg.eigvalsh(P0)[0],np.linalg.eigvalsh(P1)[0]))
    if not r>0:raise ValueError('nonpositive measured physical frame')
    s=np.sqrt(max(np.linalg.eigvalsh(P0)[-1],np.linalg.eigvalsh(P1)[-1]));sd=dS/(2*r);sdd=sd**2/r
    u0=m.from0+m.fromq@m.nodes[j];du=m.fromq@(m.nodes[j+1]-m.nodes[j])
    q=max(np.linalg.norm(u0+lo*du),np.linalg.norm(u0+hi*du));dq=np.linalg.norm(du)
    c=q*s;cd=dq*s+q*sd;cdd=2*dq*sd+q*sdd
    u,v,w=path.derivative_bounds(j,lo,hi)
    t=np.maximum(size(A+lo*B),size(A+hi*B));tt=size(B);pp=size(G)
    return t*s+pp*u*c,tt*s+t*sd+pp*(v*c+u*cd),2*tt*sd+t*sdd+pp*(w*c+2*v*cd+u*cdd)


def scale_bounds(path,j,lo,hi):
    if path.energy is None:return 1.,0.,0.
    en=path.energy;a,b,g=en.segments[j]
    # size() is the Frobenius norm for both compressed energy factors and physical jets.
    v,d,h=base_bounds(a,b,g,path.model,path,j,lo,hi)
    mid=(j+(lo+hi)/2)/path.model.segments;central=np.linalg.norm(en.gradients(path,mid))
    low=max(0.,central-(hi-lo)*d/2)**2+en.epsilon
    scale=np.sqrt((en.initial+en.epsilon)/low)
    first=scale*v*d/low
    second=scale*(3*(v*d/low)**2+(d*d+v*h)/low)
    return scale,first,second


class AllTimeRows(SpatialRows):
    def read(self,path,t):
        z=self.m.clock(t)
        return super().read(path,t)*path.scale(z)

    def gram(self,path,z,j):
        return super().gram(path,z,j)*path.scale(z)

    @measured('B11_composed_whole_space_scale_and_Cayley_path_with_restricted_time_second_derivatives')
    def envelope(self,path,parts):
        peak=-1.;where=None;remainder=0.;n=self.m.segments
        for j in range(n):
            A=self.tangent[j];B=self.tangent[j+1]-A
            left=self.gram(path,j/n,j)
            for k in range(parts):
                lo,hi=k/parts,(k+1)/parts
                right=self.gram(path,(j+hi)/n,j)
                v,d,h=base_bounds(A,B,self.gradient,self.m,path,j,lo,hi)
                r,rd,rdd=scale_bounds(path,j,lo,hi)
                error=(r*h+2*rd*d+rdd*v)/(8*parts**2)
                remainder=max(remainder,float(np.max(error)))
                a=np.linalg.eigvalsh(left@left.swapaxes(1,2));b=np.linalg.eigvalsh(right@right.swapaxes(1,2))
                step=size(right-left);floor=np.minimum(a[:,0],b[:,0])-.25*step**2
                ceil=np.maximum(a[:,-1],b[:,-1])
                bound=np.maximum(ceil-1,1-floor)+2*np.sqrt(ceil)*error+error**2
                i=int(np.argmax(bound))
                if bound[i]>peak:
                    peak=float(bound[i]);where=dict(segment=j,subcell=(k,k+1,parts),
                        material=label(self.atlas.g,int(self.atlas.ids[i])),scale_upper=float(r),
                        scale_first=float(rd),scale_second=float(rdd))
                left=right
        return peak,where,remainder
