"""Joint real coefficient rotations for several Cartesian observations at several physical times."""
import numpy as np
from scipy.linalg import eigh
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def matrix_size(a):
    return float(np.linalg.norm(a,2)) if a.size else 0.


def minimum_completion(c,observations,change,max_gain=1.,tolerance=2.e-11):
    """Complete a common true scalar/Cartesian readout matrix without changing temporal Gram products."""
    C=np.asarray(c,float);A=np.asarray(observations,float);E=np.asarray(change,float)
    d,k=C.shape
    if A.ndim!=2 or A.shape[1]!=d or E.shape!=(A.shape[0],k) or max_gain<=0:
        raise ValueError('incompatible multitime data')
    if not all(np.isfinite(x).all() for x in (C,A,E)):
        raise ValueError('nonfinite reachability data')
    scales=np.linalg.norm(A,axis=1)
    if np.any((scales==0)&(np.linalg.norm(E,axis=1)>tolerance)):
        return None,dict(reason='nonzero request on a zero evaluation row')
    live=scales>0.
    if not np.any(live):return None,dict(reason='no nonconstant observations')
    J=A[live]/scales[live,None];B=E[live]/scales[live,None]
    U,s,Vt=np.linalg.svd(J,full_matrices=True);rank=int(np.sum(s>tolerance*s[0]))
    V=Vt.T;Q,Z=V[:,:rank],V[:,rank:];L=U[:,:rank]
    target=Q@((L.T@B)/s[:rank,None])
    inconsistency=np.linalg.norm(J@target-B)
    info=dict(rank=rank,dimension=d,times=k,nullity=Z.shape[1],singular_values=s,
              scaled_observation_range_error=float(inconsistency),original_row_scales=scales)
    if inconsistency>2.e-7*(1.+np.linalg.norm(B)):
        return None,dict(info,reason='raw desired jets have incompatible row relations')
    if Z.shape[1]<k:
        return None,dict(info,reason='this monotone implementation needs at least k free components')
    old=C.T@C;M0=Q@(Q.T@C);tol=tolerance*max(1.,matrix_size(old))
    def at(g):
        M=M0+g*target;S=old-M.T@M;v,V=eigh((S+S.T)/2)
        return M,v,V
    lo=0.;hi=float(max_gain)
    if at(hi)[1][0]>=0.:lo=hi
    else:
        for _ in range(46):
            mid=(lo+hi)/2
            if at(mid)[1][0]>=-tol:lo=mid
            else:hi=mid
    if lo<1.e-8:return None,dict(info,reason='no positive resolved joint gain',cutoff=lo)
    M,v,V=at(lo);positive=v>0.;W=np.sqrt(v[positive])[:,None]*V[:,positive].T
    if not W.size:Y=M.copy()
    else:
        L,sv,Rt=np.linalg.svd((Z.T@C)@W.T,full_matrices=False)
        Y=M+Z@((L@Rt)@W)
    residual=A@(Y-C)-lo*E;gram=matrix_size(Y.T@Y-old)
    info.update(gain=lo,residual_spectrum=v,actual_time_Gram_residual=gram,
        actual_max_raw_observation_error=float(np.max(abs(residual),initial=0.)),
        actual_max_raw_row_norm=float(np.max(np.linalg.norm(residual,axis=1),initial=0.)),
        minimum_squared_coefficient_change=float(np.sum((Y-C)**2)))
    if gram>1.e-7*(1.+matrix_size(old)) or np.linalg.norm(residual)>4.e-7*(1.+lo*np.linalg.norm(E)):
        return None,dict(info,reason='the realized unscaled observations or actual temporal Gram matrix did not match')
    return Y,info


class JointPlanes:
    def __init__(self,e,h,angles):
        self.e=np.asarray(e);self.h=np.asarray(h);self.angles=np.asarray(angles)
        self.norm=float(np.sum(abs(self.angles)))

    def apply(self,u,c):
        y=np.array(c,copy=True)
        if u==0.:return y
        for e,h,w in zip(self.e,self.h,self.angles,strict=True):
            co=-2*np.sin(.5*u*w)**2;si=np.sin(u*w);x=e@y;z=h@y
            y+=(co*x-si*z)*e+(si*x+co*z)*h
        return y


def implement(C,Y,tolerance=3.e-8):
    d,k=C.shape;previous=[];es=[];hs=[];angles=[]
    scale=max(1.,matrix_size(C));tol=tolerance*scale
    if np.linalg.matrix_rank(C)>=d:return None,dict(reason='no unused direction for an orientation-preserving completion')
    def perpendicular(x):
        x=x.copy()
        if previous:
            B=np.stack(previous,axis=1)
            x-=B@(B.T@x);x-=B@(B.T@x)
        return x
    for i in range(k):
        op=JointPlanes(es,hs,angles);x=perpendicular(op.apply(1.,C[:,i]));y=perpendicular(Y[:,i])
        a=np.linalg.norm(x);b=np.linalg.norm(y)
        if a<tol and b<tol:continue
        if min(a,b)<tol or abs(a-b)>tol:
            return None,dict(reason='unresolved nearly dependent physical time columns',index=i,lengths=(a,b))
        e=x/a;v=y/b;c=float(np.clip(e@v,-1.,1.));h=v-c*e;z=np.linalg.norm(h)
        if z>1.e-12:
            es.append(e);hs.append(h/z);angles.append(float(np.arctan2(z,c)))
        elif c<0.:
            B=np.stack(previous+[e],axis=1);diag=1.-np.sum(B**2,axis=1)
            u=np.zeros(d);u[int(np.argmax(diag))]=1.;h=perpendicular(u);h-=e*(e@h);h=perpendicular(h);h-=e*(e@h)
            z=np.linalg.norm(h)
            if z<tol:return None,dict(reason='antipodal direction unresolved in available complement')
            es.append(e);hs.append(h/z);angles.append(float(np.pi))
        previous.append(v)
    if not angles:return None,dict(reason='the prescribed multitime coefficient columns are unchanged')
    op=JointPlanes(es,hs,angles);found=np.column_stack([op.apply(1.,C[:,j]) for j in range(k)])
    error=float(np.linalg.norm(found-Y));gram=matrix_size(found.T@found-C.T@C)
    if error>8*tol or not np.isfinite([error,gram]).all():
        return None,dict(reason='actual finite plane product failed direct multi-column replay',error=error)
    return op,dict(plane_angles=op.angles,plane_count=len(op.angles),physical_column_error=error,
                   replayed_all_time_inner_product_error=gram)


@measured('B11_joint_several_times_finite_energy_completion_and_real_coefficient_plane_product')
def solve_joint(C,A,E,max_gain=1.):
    Y,fit=minimum_completion(C,A,E,max_gain)
    if Y is None:return None,fit
    operator,measure=implement(C,Y)
    return operator,dict(completion=fit,plane_product=measure)


@measured('B11_separate_reachable_positive_time_observations_connected_by_true_finite_spatial_rotation_windows')
def solve_free_times(C,A,E,z):
    if len(z)!=C.shape[1] or np.any(np.diff(z)<=0) or not 0<z[0]:
        raise ValueError('increasing positive geometric parameter values required')
    offers=[]
    for j in range(len(z)):
        if np.linalg.norm(E[:,j])==0:offers.append(1.);continue
        y,score=minimum_completion(C[:,j:j+1],A,E[:,j:j+1])
        if y is None:return None,dict(reason='unresolved individual time target',time=j,details=score)
        offers.append(score['gain'])
    gain=min(offers);ops=[];observations=[]
    for j in range(len(z)):
        previous=C[:,j].copy()
        for op in ops:previous=op.apply(1.,previous)
        target=A@C[:,j]+gain*E[:,j]
        wanted=(target-A@previous)[:,None]
        if np.linalg.norm(wanted)<1.e-12:
            op=JointPlanes([],[],[]);report=dict(already_matched=True)
        else:
            y,fit=minimum_completion(previous[:,None],A,wanted)
            if y is None or fit['gain']<1.-1.e-6:
                return None,dict(reason='transported time target did not retain its individual gain',time=j,details=fit)
            op,check=implement(previous[:,None],y)
            if op is None:return None,dict(reason='transported target failed finite rotation',time=j,details=check)
            report=dict(fit=fit,replay=check)
        ops.append(op)
        after=op.apply(1.,previous);report['true_unscaled_max_error']=float(np.max(abs(A@after-target),initial=0.))
        observations.append(report)
    return ops,dict(individual_gains=offers,common_design_gain=gain,actual_rotation_windows=list(zip([0.,*z[:-1]],z,strict=True)),
                    achieved=observations)
