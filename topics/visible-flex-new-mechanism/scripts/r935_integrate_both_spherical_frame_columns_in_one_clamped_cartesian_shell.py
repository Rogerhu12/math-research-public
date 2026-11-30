"""Project the two tangent columns of one complete spherical-frame shot into the same three Cartesian coordinates."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq

from r935_shoot_the_true_waist_frame_to_the_entire_folded_return import Shot


def trapezoid(y):
    h=np.diff(y)
    if not np.all(np.isfinite(h)) or not np.all(h>0):raise ValueError('unordered radial interpolation sites')
    return np.r_[h[0]/2,(h[:-1]+h[1:])/2,h[-1]/2]


def grid_basis(y,m,D,number):
    """Quintics in the original material coordinate, with breaks distributed by conformal length."""
    if number<2 or number+7>=len(y):raise ValueError('too few radial sites for the chosen spline order')
    v=m/D;h=np.diff(y);x=np.r_[0.,np.cumsum(h*(v[1:]+v[:-1])/2)]
    interior=np.interp(np.linspace(0.,x[-1],number+1)[1:-1],x,y)
    breaks=np.r_[np.repeat(y[0],6),interior,np.repeat(y[-1],6)]
    n=len(breaks)-6;basis=BSpline(breaks,np.eye(n)[:,3:-3],5)
    jets=[basis(y,nu=k) for k in range(3)]
    if any(np.any(v[[0,-1]]!=0) for v in jets):raise ArithmeticError('failed clamping of the six boundary traces')
    return jets,interior


def project(y,p,m,D,six,frame,join,lift,limits,settings):
    Y,Yy,Yp,Yyy,Yyp,Ypp=np.moveaxis(six,2,0)
    P,T=frame[:2];n=len(p)
    if n%2!=1 or np.any(m<=0) or np.any(D<=0):raise ValueError('expected a positive metric and an odd periodic grid')
    w=trapezoid(y);wr=np.sqrt(w*D/m);wa=np.sqrt(w*m/D)
    E=m[:,None,None]*P-Yy;F=D[:,None,None]*T-Yp
    def fft(v):return np.fft.rfft(v,axis=1)/n
    def ifft(v):return np.fft.irfft(v*n,n=n,axis=1)
    er=fft(E);ep=fft(F);B,internal=grid_basis(y,m,D,settings['radial_cells'])
    kmax=min(settings['angular_order'],n//2)
    if kmax<1:raise ValueError('at least one nonzero meridional harmonic is needed')
    c=np.zeros((B[0].shape[1],1+n//2,3),complex)
    K=np.arange(1+n//2)[None,:,None]
    j,jy,jyy=join
    unit=np.r_[wr*jy,wa*0.]
    delta=0.;rank=[];ratios=[];response=0.;pivot=None
    for k in range(kmax+1):
        A=np.vstack((wr[:,None]*B[1],(1j*k*wa)[:,None]*B[0]))
        rhs=np.vstack((wr[:,None]*er[:,k],wa[:,None]*ep[:,k]))
        if k==0:rhs=np.column_stack((rhs,unit))
        v,_,rk,sv=lstsq(A,rhs,cond=settings['relative_cutoff'],lapack_driver='gelsd')
        rank.append(int(rk));ratios.append(float(sv[-1]/sv[0]))
        c[:,k]=v[:,:3]
        if k==0 and limits[0]!=limits[1]:
            r=rhs[:,2]-A@v[:,2]
            z=unit-A@v[:,3];response=float(np.vdot(z,z).real)
            if response<=0:raise ArithmeticError('constant cap lift is indistinguishable from end-clamped gradients')
            unconstrained=float(np.vdot(z,r).real/response)
            delta=float(np.clip(unconstrained,limits[0]-lift,limits[1]-lift))
            c[:,0,2]-=delta*v[:,3];pivot=unconstrained
    def value(i,order):
        g=np.einsum('ij,jkc->ikc',B[i],c,optimize=True)
        return ifft(g*(1j*K)**order)
    Z,Zy,Zp,Zyy,Zyp,Zpp=[value(i,k) for i,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    for a,z in ((j,Z),(jy,Zy),(jyy,Zyy)):z[:,:,2]+=delta*a[:,None]
    out=six+np.stack((Z,Zy,Zp,Zyy,Zyp,Zpp),axis=2)
    def measure(ry,rp):
        energy=float(np.sum((wr[:,None,None]*ry)**2+(wa[:,None,None]*rp)**2)/n)
        e=ry/m[:,None,None];f=rp/D[:,None,None];mat=np.stack((e,f),axis=2)
        rr=float(np.max(np.linalg.svd(mat,compute_uv=False)))
        return dict(weighted_pair_energy=energy,maximum_normalized_tangent_residual=rr,implied_sample_gram_bound=2*rr+rr*rr)
    before=measure(E,F);after=measure(E-Zy,F-Zp)
    info=dict(before=before,after=after,radial_breaks=internal.tolist(),highest_angular_mode=kmax,mode_ranks=rank,
          smallest_to_largest_singular_ratios=ratios,actual_additional_cap_lift=delta,unconstrained_cap_lift=pivot,
          reduced_cap_response=response,max_end_clamped_angular_two_jet=float(max(np.max(abs(v[[0,-1]])) for v in (Zp,Zyp,Zpp))),
          method='one end-clamped Cartesian potential per spatial coordinate for both spherical tangent columns')
    return out,lift+delta,info


class ProjectedShot(Shot):
    @classmethod
    def existing(cls,shot,q,assembled):
        obj=cls.__new__(cls)
        obj.__dict__.update(shot.__dict__)
        obj.source=(assembled['six'],assembled['l'],dict(assembled['meta']),assembled['c'],assembled['ts'],assembled['A'])
        obj.q_key=np.ascontiguousarray(q,dtype=float).tobytes()
        obj.saved=None
        return obj

    def integrate(self,q):
        key=np.ascontiguousarray(q,dtype=float).tobytes()
        if key!=self.q_key:raise ValueError('the projected shot was formed for different actual controls')
        if self.saved is not None:return self.saved
        six,lift,meta,c,ts,old_angular=self.source
        limits=np.asarray(self.W.limits)-self.W.lift_end
        if self.c.get('fixed_height',False):limits=np.array([lift,lift])
        H=self.frame.parts(q)
        out,lift2,rec=project(self.y,self.p,self.m,self.D,six,H,(self.w,self.wy,self.wyy),lift,limits,self.c['polar_integration'])
        rec['original_meridional_endpoint_vector_rms']=float(np.sqrt(np.mean(ts*ts)))
        rec['original_angular_vector_error']=float(np.max(np.linalg.norm(old_angular,axis=-1)))
        meta.update(two_column_cartesian_integration=rec,actual_incremental_cap_lift=lift2)
        result=(out,lift2,meta,c,ts,out[:,:,2]-self.D[:,None,None]*H[1])
        self.saved=result;return result
