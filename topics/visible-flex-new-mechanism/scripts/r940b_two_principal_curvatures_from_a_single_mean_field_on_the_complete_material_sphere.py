"""Closed-sphere mean curvature, its weak trace-free form and finite nonlinear Gauss correction."""
import numpy as np
from scipy.linalg import eigh, null_space
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import scalar_columns
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def unit_normal(y,sign):
    n=np.cross(y[:,1],y[:,2])
    v=np.linalg.norm(n,axis=1)
    if v.min()<1.e-10:raise ValueError('the actual immersion lost rank')
    return n*(sign/v)[:,None]


def second_form(y,sign,L):
    n=unit_normal(y,sign)
    b=np.einsum('nijd,nd->nij',y[:,[3,4,4,5]].reshape(-1,2,2,3),n)
    return L@b@L.swapaxes(1,2),n


def parts(A):
    H=(A[:,0,0]+A[:,1,1])/2
    return H,np.stack(((A[:,0,0]-A[:,1,1])/2,A[:,0,1]),axis=1)


def full(h,t):
    out=np.empty((len(h),2,2));out[:,0,0]=h+t[:,0];out[:,1,1]=h-t[:,0]
    out[:,0,1]=out[:,1,0]=t[:,1]
    return out


class MeanFields:
    @measured('B11_whole_sphere_fixed_metric_weak_Codazzi_factors_and_six_conformal_moments')
    def __init__(self,atlas,mass,sign,centres,widths,origin):
        self.a=atlas;y=atlas.Y;L=atlas.L;self.sign=sign;self.mass=mass/mass.sum()
        b,n=second_form(y,sign,L);self.b0=b;self.n=n;self.h0,self.t0=parts(b);self.K=np.linalg.det(b)
        select=np.arange(min(len(widths),36))
        shapes=scalar_columns(y,centres[select],widths[select],origin,atlas.D)
        v=shapes[0];d=L@np.stack(shapes[1:3],axis=1)
        ev,U=eigh((v*self.mass[:,None]).T@v)
        keep=ev>max(1.e-12,ev[-1]*1.e-8)
        M=U[:,keep]/np.sqrt(ev[keep]);v=v@M;d=d@M
        self.source_basis=M
        xf=L@y[:,1:3]
        # V_lj = phi_l grad_g(X0^j). First form rows are an oriented orthonormal pair
        # up to patch orientation. Tensor entries below are written in that same pair.
        tests=np.einsum('nl,nid->nild',v,xf).reshape(len(y),2,-1)
        D=np.einsum('nil,njd->nijld',d,xf)
        D+=np.einsum('nl,nij,nd->nijld',v,b,n)
        D=D.reshape(len(y),2,2,-1)
        div=D[:,0,0]+D[:,1,1]
        P=np.stack(((D[:,0,0]-D[:,1,1])/2,(D[:,0,1]+D[:,1,0])/2),axis=1)
        mm=np.einsum('nic,n,nib->cb',tests,self.mass,tests,optimize=True)
        ev,U=eigh(mm);keep=ev>max(1.e-12,ev[-1]*3.e-9)
        kernel=U[:,keep]/np.sqrt(ev[keep])
        Pv=P@kernel;dv=div@kernel
        stiff=2*np.einsum('nic,n,nib->cb',Pv,self.mass,Pv,optimize=True)
        e,A=eigh(stiff)
        # The first six finite vectors approximate the conformal Killing fields of this g.
        # They are not presumed to be a pointwise continuous nullspace.
        null_count=max(6,int(np.count_nonzero(e<=max(1.e-12,e[-1]*1.e-12))))
        Z=dv@A[:,:null_count];mom=(Z*self.mass[:,None]).T@v
        # Along smooth exact bending the integral of signed mean curvature is stationary.
        # Use this extra row for the smooth path proposal; it is separate from Codazzi.
        N=null_space(np.vstack((mom,self.mass@v)),rcond=1.e-9)
        if N.shape[1]<3:raise ValueError('insufficient compatible finite scalar modes')
        self.F=v@N
        high=A[:,null_count:]
        Tcoef=(high/e[null_count:])@(high.T@(dv*self.mass[:,None]).T@self.F)
        self.T=Pv@Tcoef
        self.weak=np.einsum('nic,n,nib->cb',Pv,2*self.mass,self.T,optimize=True)-(dv*self.mass[:,None]).T@self.F
        self.info=dict(input_scalar_rank=v.shape[1],active_scalar_count=N.shape[1],test_rank=len(e),
                       approximate_null_count=null_count,conformal_rates=e[:9],six_moment_singular_values=np.linalg.svd(mom,compute_uv=False),
                       retained_matrix_moment=float(abs((Z*self.mass[:,None]).T@self.F).max()),
                       area_mean_field_error=float(abs(self.mass@self.F).max()),finite_weak_residual=float(abs(self.weak).max()),whole_continuous_Codazzi=False)
    def actual_increment(self,q):
        y=self.a.Y+self.a.delta(q)
        b,_=second_form(y,self.sign,self.a.L)
        h,t=parts(b-self.b0);W=self.mass
        RHS=self.F.T@(W*h)+.35*np.einsum('nik,ni,n->k',self.T,t,W)
        gram=(self.F*W[:,None]).T@self.F+.35*np.einsum('nik,n,nij->kj',self.T,W,self.T,optimize=True)
        return np.linalg.solve(gram+.00005*np.eye(len(RHS)),RHS)
    def residual(self,c):
        h=self.h0+self.F@c;t=self.t0+self.T@c
        r=h*h-np.sum(t*t,axis=1)-self.K
        J=2*(h[:,None]*self.F-np.einsum('ni,nik->nk',t,self.T))
        return r,J,h,t
    def correct(self,seed,gain,cap,iterations):
        c=gain*seed
        if np.linalg.norm(c)<1.e-12:
            return c,dict(initial_peak=0.,final_peak=0.,max_shape_curvature=float(np.max(abs(np.linalg.eigvalsh(self.b0)))))
        anchor=c/np.linalg.norm(c);Z=null_space(anchor[None,:]);ref=c.copy()
        first=self.residual(c)[0];W=self.mass;D=self.a.D
        def data(v):
            r,J,h,t=self.residual(v);m=np.linalg.norm(t,axis=1);km=abs(h)+m
            kr=np.maximum(km-cap,0)
            dkm=np.sign(h)[:,None]*self.F+np.einsum('ni,nik->nk',t,self.T)/np.maximum(m,1.e-9)[:,None]
            peak=max(np.max(abs(r)),1.e-8);w=W*(.12+(abs(r)/peak)**2)
            f=np.r_[r*np.sqrt(w)*D,kr*np.sqrt(3*W),.01*(v-ref)]
            jac=np.vstack((J*(np.sqrt(w)*D)[:,None],dkm*((kr>0)*np.sqrt(3*W))[:,None],.01*np.eye(len(v))))
            merit=D*D*(W@(r*r))+3*(W@(kr*kr))+.0001*np.sum((v-ref)**2)
            return f,jac,merit,km
        for _ in range(iterations):
            f,J,score,_=data(c);jac=J@Z
            step=Z@np.linalg.solve(jac.T@jac+1.e-7*np.eye(jac.shape[1]),-jac.T@f)
            for s in (1.,.5,.2,.07):
                tmp=c+s*step
                if data(tmp)[2]<score:c=tmp;break
            else:break
        r,J,h,t=self.residual(c)
        return c,dict(initial_peak=float(np.max(abs(first))),final_peak=float(np.max(abs(r))),
                      final_rms=float(np.sqrt(W@(r*r))),max_shape_curvature=float(np.max(abs(h)+np.linalg.norm(t,axis=1))),
                      mean_constraint_error=float(abs(anchor@(c-ref))))
    def form(self,c):
        return full(self.F@c,self.T@c)
