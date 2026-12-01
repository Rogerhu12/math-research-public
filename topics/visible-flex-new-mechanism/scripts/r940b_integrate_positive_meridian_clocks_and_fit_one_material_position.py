"""Construct meridian data and fit a single smooth space-time position on the entire material sphere."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_positive_arclength_and_three_displacement_moments_on_a_fixed_tangent_indicatrix import density,smooth,background
from r940b_moment_preserving_speed_changes_and_transverse_material_strains import solve_curve,relax
from r940b_two_cap_flux_weights_and_the_full_relative_center_ellipsoid import round_chart
from r940b_material_cap_poses_and_one_periodic_meridian_completion import original
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import LENGTH,TUBE0,TUBE1
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1.e-15)


class Data:
    @measured('B1_actual_fixed_meridian_lengths_donor_tangents_and_open_cap_boundaries')
    def __init__(self,shell,src,model,times,radial,angles,offset):
        self.model=model;self.times=times
        width=LENGTH-1.16-.32
        caps=[0.,.012,.024,.11,.89,.976,.988,1.]
        internal=[(TUBE0-.32)/width,(TUBE1-.32)/width]
        self.u=np.unique(np.r_[np.linspace(0.,1.,radial),caps,internal]);self.p=2.*np.pi*(np.arange(angles)+offset)/angles
        u,p=np.meshgrid(self.u,self.p,indexing='ij');S=round_chart(u.ravel(),p.ravel());self.S=S
        self.X=original(shell,S);self.cap,self.b=model.fields(S);self.shape=(len(self.u),len(self.p))
        self.l=np.linalg.norm(self.X[:,1],axis=1).reshape(self.shape)
        self.T={}
        for t in times:
            P=moved(S,t,src.mp) if src.mp else S
            self.T[t]=src.raw(P,t).reshape(*self.shape,6,3)
        self.free=smooth((self.u-.024)/.09)*smooth((1.-.024-self.u)/.09)
        self.q=np.diff(np.r_[self.u[0],.5*(self.u[1:]+self.u[:-1]),self.u[-1]])
        if np.min(self.l)<=0. or np.min(self.q)<=0.:raise ArithmeticError('bad native meridian speed or positive trapezoidal weights')

    @measured('B1_complete_actual_clamped_meridians_with_one_physical_initial_metric_and_full_spatial_indicatrices')
    def fit(self,pose,radius,spin,strict):
        u,p=self.u,self.p;model=self.model;N=model.k*model.nt;r=self.shape[0]
        normal=np.zeros((N,N));rhs=np.zeros((N,3));trace=[]
        for t in self.times:
            old=self.T[t];raw=model.mantle(self.X,self.cap,t,pose).reshape(*self.shape,6,3)
            full=[];status={};res=[];clock_errors=[];good=[];solved={}
            for j in range(len(p)):
                l=self.l[:,j];A=raw[0,j,0];B=raw[-1,j,0];d=B-A
                base=unit(raw[:,j,1]);guide=unit(old[:,j,1])
                if spin:
                    ch=np.linalg.norm(d)
                    if ch>1.e-12:
                        e=d/ch;up=old[0,j,2]-e*(e@old[0,j,2])
                        if np.linalg.norm(up)<1.e-8:up=old[-1,j,2]-e*(e@old[-1,j,2])
                        if np.linalg.norm(up)<1.e-8:
                            up=np.eye(3)[np.argmin(abs(e))];up-=e*(up@e)
                        up=unit(up);side=np.cross(e,up);angle=2.*np.pi*u+spin*.38*np.sin(p[j])
                        goal=np.clip(ch/(self.q@l),.08,.99)
                        c=np.clip(goal+spin*.24*np.sin(2.*np.pi*u+p[j]),-.88,.99)
                        hat=c[:,None]*e+np.sqrt(1.-c*c)[:,None]*(np.cos(angle)[:,None]*up+np.sin(angle)[:,None]*side)
                        guide=unit(.22*guide+.78*hat)
                T=base*(1.-self.free[:,None])+guide*self.free[:,None];sz=np.linalg.norm(T,axis=1)
                if sz.min()<2.e-7:
                    w=None;meta=dict(status='unresolved_tangent_interpolation')
                else:
                    T=T/sz[:,None];dt=np.gradient(T,u,axis=0,edge_order=2);turn=np.linalg.norm(dt-T*np.sum(T*dt,axis=1)[:,None],axis=1)
                    w,meta=density(T,self.q,l,turn,self.free,d,float(self.q@l),radius,strict)
                flag=meta['status'];status[flag]=status.get(flag,0)+1
                if w is not None:
                    Y,ds=solve_curve(u,l,w,T,A);good.append(j);res.append(meta['endpoint_residual'])
                    solved[j]=(T,w,w-background(l,turn,self.free,radius,strict),A)
                    clock_errors.append(float(np.max(abs(np.linalg.norm(ds,axis=1)/l-1.))))
                    full.append((Y,ds))
                else:
                    # A failed displacement system provides no new target at that angular label.
                    # A low-weight guide keeps the least-squares completion periodic across all angular gaps.
                    full.append((old[:,j,0],old[:,j,1]))
            raw_fixed=self.X.reshape(*self.shape,6,3)
            if solved:full,transverse=relax(u,p,self.q,self.l,raw_fixed,full,solved)
            else:transverse=dict(accepted=False,reason='no_completed_meridians')
            ok=np.zeros(len(p),bool);ok[good]=True
            Y=np.stack([v[0] for v in full],axis=1).reshape(-1,3);ds=np.stack([v[1] for v in full],axis=1).reshape(-1,3)
            b=model.system(self.b,t);A=raw.reshape(-1,6,3)
            w=np.sqrt(np.tile(np.where(ok,1.,.035),r)*np.repeat(self.q,len(p))/len(p))
            for row,tar,factor in ((0,Y-A[:,0],1.),(1,ds-A[:,1],.095)):
                J=b[:,row]*(w*factor)[:,None];normal+=J.T@J;rhs+=J.T@(tar*(w*factor)[:,None])
            trace.append(dict(time=t,positive_moment_status=status,transverse_finite_step=transverse,resolved_angular_indices=good,
                maximum_quadrature_endpoint_error=max(res,default=None),maximum_interpolated_clock_speed_relative_defect=max(clock_errors,default=None)))
        if not any(v['resolved_angular_indices'] for v in trace):return None,dict(times=trace,no_completed_meridian=True)
        mass=np.maximum(np.sqrt(normal.diagonal()),.0005*model.D)
        A=normal/mass[:,None]/mass[None,:]+.016**2*np.eye(N)
        co=cho_solve(cho_factor(A,lower=True),rhs/mass[:,None])/mass[:,None]
        return co.reshape(model.nt,model.k,3),dict(times=trace,positive_radii_requested=bool(strict),
            auxiliary_spin=spin,number_of_global_spatial_columns=3*N,uniform_radial_Gram_identity_certified=False)


def compact_rule(pose,co):
    return dict(cap_coefficients=pose.tolist(),spatial_norm=float(np.linalg.norm(co)))
