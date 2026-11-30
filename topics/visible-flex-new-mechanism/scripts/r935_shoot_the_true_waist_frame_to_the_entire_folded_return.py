"""Integrate one full registered Cartesian frame and shoot its free tilt and area modes to a measured folded return."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid

from r859_material_two_jets_with_variations import Jet,variable
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r935_actual_complete_flat_wing_and_hard_matched_spatial_profiles import ZTOP
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import A,B
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import apply
from r935_close_the_support_evolution_to_the_two_shallow_folded_caps import ramp_numpy,vertical_speed,scaled_physical_fold,ramp
from r935_registered_equatorial_Gauss_frame_on_both_parts_of_the_shoulder import Equator,directions,Z
from r935_couple_the_complete_fourier_shoulder_modes_to_actual_metric_and_curvature import shape_operator


def angular(x,order):
    k=np.arange(x.shape[1]//2+1)
    return np.fft.irfft(np.fft.rfft(x,axis=1)*(1j*k[None,:,None])**order,n=x.shape[1],axis=1)


def measure_nodes(F,c):
    anchors=list(B-(B-A)*F.metric_turn.u)
    anchors[0]=B;anchors[-1]=A;anchors.append(0.)
    for val in [*np.linspace(0,A,c['radial']),*np.linspace(A,B,c['outer_radial']),*c.get('witness_radii',[])]:
        if 0<val<B and all(abs(x-val)>1.e-11 for x in anchors):anchors.append(float(val))
    p=2*np.pi*np.arange(c['angles'])/c['angles']
    if len(p)%2==0:raise ValueError('a real two-sided angular interpolation needs an odd grid')
    return np.array(sorted(anchors)),p


def jet(a):
    return Jet(coefficients={(0,0,0):a[:,:,0],(1,0,0):a[:,:,1],(0,1,0):a[:,:,2],
                             (2,0,0):a[:,:,3]/2,(1,1,0):a[:,:,4],(0,2,0):a[:,:,5]/2})


class Shot:
    def __init__(self,W,c):
        self.W=W;self.c=c;y,p=measure_nodes(W.base,c);self.y=y;self.p=p
        yy,pp=np.meshgrid(y,p,indexing='ij')
        self.actual=W.orbit(yy,pp,0.)['six'];self.rim=self.actual[0]
        self.frame=Equator(W,y,p);self.n,self.t=directions(p)
        self.D,self.Dy,self.Dyy,self.m,self.my,z,zy=vertical_speed(W.base,y)
        up=CubicHermiteSpline(y,z,zy).antiderivative()
        self.up=[up(y)-up(0.),up(y,1),up(y,2)]
        center=self.rim[:,0,:2].mean(axis=0);self.cz=float(self.rim[:,0,2].mean())
        self.azimuth=float(np.arctan2(-center[1],-center[0]))
        self.pose=W.basis.motions(y,W.q)
        self.pose_delta=np.zeros(W.basis.count)
        self.w,self.wy,self.wyy=ramp_numpy(y,*c['join'])
        self.amt=ramp(variable(y[:,None],(1,0,0)),*c['fold'])

    def integrate(self,q):
        y=self.y;D,Dy,Dyy=self.D,self.Dy,self.Dyy;m=self.m;f=self.frame
        P,Py,Pp,T,c,N,meta=f.frames(q,self.azimuth)
        n,t=self.n,self.t
        circular=f.d[:,:,None]*n+f.b[:,:,None]*Z
        circular_y=f.dy[:,:,None]*n+f.by[:,:,None]*Z
        v=m[:,None,None]*(P-circular)
        vy=self.my[:,None,None]*(P-circular)+m[:,None,None]*(Py-circular_y)
        spline=CubicHermiteSpline(y,v,vy).antiderivative()
        extra=spline(y)-spline(0.)
        r=self.rim
        def col(x):return x[:,None,None]
        old_xyz=r[None,:,0]+col(D-D[0])*n+col(self.up[0])*Z+extra
        old_p=r[None,:,2]+col(D-D[0])*t+angular(extra,1)
        old_pp=r[None,:,5]-col(D-D[0])*n+angular(extra,2)
        old_y=col(Dy)*n+col(self.up[1])*Z+v
        old_yp=col(Dy)*t+angular(v,1)
        old_yy=col(Dyy)*n+col(self.up[2])*Z+vy
        end=float(old_xyz[-1,:,2].mean())
        new_lift=float(np.clip(self.W.lift_end+end-ZTOP,*self.W.limits)-self.W.lift_end)
        if self.c.get('fixed_height',False):new_lift=0.
        ts=D[-1]*n+(ZTOP+new_lift)*Z-old_xyz[-1]
        tsp=D[-1]*t-old_p[-1];tspp=-D[-1]*n-old_pp[-1]
        w,wy,wyy=map(col,(self.w,self.wy,self.wyy))
        six=np.stack((old_xyz+w*ts,old_y+wy*ts,old_p+w*tsp,
                      old_yy+wyy*ts,old_yp+wy*tsp,old_pp+w*tspp),axis=2)
        original_error=old_p-D[:,None,None]*T
        integral=cumulative_trapezoid((m[:,None]*c)[:,:,None]*N,y,axis=0,initial=0.)
        meta.update(trapezoid_normal_integral_reconstruction_debit=float(np.max(np.linalg.norm(original_error-integral,axis=-1))),
                    controls=list(map(float,q)),uncorrected_terminal_rms=float(np.sqrt(np.mean(ts*ts))),
                    uncorrected_terminal_max=float(np.max(np.linalg.norm(ts,axis=-1))),
                    exact_frame_normal_compatibility_peak_on_grid=float(np.max(abs(c))),
                    measured_angular_vector_discrepancy=float(np.max(np.linalg.norm(original_error,axis=-1))),
                    sampled_frame_E_error=float(np.max(abs(np.sum(P*P,axis=-1)-1))),
                    free_terminal_lift=end-ZTOP,actual_incremental_cap_lift=new_lift)
        return six,new_lift,meta,c,ts,original_error

    def defect(self,q,diagnostic=False):
        six,l,meta,c,ts,A=self.integrate(q)
        t=six[:,:,1:3]/np.stack((self.m,self.D),axis=1)[:,None,:,None]
        gram=t@t.swapaxes(-1,-2)-np.eye(2)
        k,_=shape_operator(six);tau=self.c['current_working_radius']
        rows=np.stack((gram[:,:,0,0],np.sqrt(2)*gram[:,:,0,1],gram[:,:,1,1]),axis=-1)
        worst=np.max(abs(np.linalg.eigvalsh(gram)),axis=-1)
        weights=np.sqrt(np.gradient(self.y)*self.m*self.D)
        weights/=np.sqrt(np.sum(weights**2))
        inp=self.c
        physical=tau*k-np.clip(tau*k,-inp['curvature_aim'],inp['curvature_aim'])
        objective=np.concatenate(((weights[:,None,None]*rows).ravel(),(inp['curvature_weight']*weights[:,None,None]*physical).ravel(),
               (inp['endpoint_weight']*ts).ravel(),(inp['torsion_weight']*c*weights[:,None]).ravel(),
               (inp['angular_weight']*A*weights[:,None,None]/self.D[:,None,None]).ravel()))
        if not np.isfinite(objective).all():raise ArithmeticError('nonfinite spatial shooting functional')
        if diagnostic:
            i,j=np.unravel_index(np.argmax(worst),worst.shape)
            meta.update(squared_objective=float(objective@objective),unfolded_grid_eta=float(worst[i,j]),
                unfolded_peak_at=[float(self.y[i]),float(self.p[j])],unfolded_peak_Gram=gram[i,j].tolist(),
                unfolded_curvature_radius_ratio=float(np.max(abs(tau*k))))
            return objective,meta
        return objective

    def table(self,q):
        W=self.W;c=self.c
        six,angle,meta,_,_,_=self.integrate(q)
        a=[jet(six[:,:,:,j]) for j in range(3)]
        body=six_arrays(scaled_physical_fold(*a,self.amt),six.shape[:2])
        body=apply(body,self.pose[0][:,None,:],self.pose[1][:,None,:],1.)
        pose=self.pose_delta.copy();pose[W.basis.n+c['pose_slot']]=angle
        _,delta=W.basis.motions(self.y,pose)
        a=body-self.actual
        for i,j in ((0,0),(1,1),(3,2)):a[:,:,i,2]-=delta[:,j,None]
        debit=np.max(abs(a[[0,-1]]),axis=(1,3))
        if not np.isfinite(debit).all() or debit.max()>c['endpoint_tolerance']:
            raise ValueError('the Gauss shoulder fails the physical endpoint six: '+repr(debit.tolist()))
        coeff=a[:,:,[0,1,3],:].transpose(0,2,1,3).copy();coeff[[0,-1]]=0.
        table=Table.from_grid(self.y,coeff)
        meta.update(endpoint_six_before_roundoff=debit.tolist(),angular_nodes=len(self.p),radial_nodes=len(self.y),
                    measured_true_folded_body_and_cap_both_required=True)
        return table,pose,meta


def build(W,c,tau):
    c=dict(c,current_working_radius=tau);S=Shot(W,c)
    peak=S.frame.maximum
    scale=np.array([peak*c['harmonic_scale'],peak*c['harmonic_scale'],peak*c['tilt_scale'],c['azimuth_scale']])
    init=np.array(c['start'],float)
    def score(x):return S.defect(x*scale)
    residual,baseline=S.defect(init*scale,True)
    def guarded(x):
        try:return score(x)
        except (ValueError,ArithmeticError,np.linalg.LinAlgError):return np.full_like(residual,1.e4+np.linalg.norm(x))
    fit=least_squares(guarded,init,bounds=(-1.,1.),max_nfev=c['evaluations'],diff_step=c['diff_step'],
                      ftol=c['ftol'],xtol=c['ftol'],gtol=c['ftol'])
    _,after=S.defect(fit.x*scale,True)
    if after['squared_objective']>baseline['squared_objective']:
        x=init;which=baseline
    else:x=fit.x;which=after
    tbl,pose,rec=S.table(x*scale)
    rec.update(initial_model=baseline,selected_model=which,iteration_count=int(fit.nfev),solver_status=fit.message,
               continuous_frame_and_finite_material_interpolation_are_distinct=True)
    return tbl,pose,rec


def stages(W,c):
    # Each spatial table is fitted once. Its two complementary radial parts reuse that very table.
    def shot():
        return build(W,c,c['current_working_radius'])
    try:
        tab,pose,rec=W.book.unit('shoot the actual tilted equatorial Gauss frame to the centered folded rim',
                                  [W.tag(),W.base.tag(),c],shot)
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
        y,p=measure_nodes(W.base,c)
        tab=Table.from_grid(y,np.zeros((len(y),3,len(p),3)));pose=np.zeros(W.basis.count)
        rows=[dict(method=name,available=False,error=repr(exc)) for name in ('whole Gauss shot','waist part','terminal part')]
        return [tab]*3,[pose]*3,dict(finite_table_end_debits=rows,whole_shoot=dict(error=repr(exc)),
                                        actual_shape_read_on_complete_return=False,common_endpoints=[float(y[0]),float(y[-1])])
    y=tab.y;p=2*np.pi*np.arange(c['angles'])/c['angles']
    yy,pp=np.meshgrid(y,p,indexing='ij')
    xl=tab.values(yy,pp,0,0);xl_y=tab.values(yy,pp,1,0);xl_yy=tab.values(yy,pp,2,0)
    _,delta=W.basis.motions(y,pose)
    for a,k in ((xl,0),(xl_y,1),(xl_yy,2)):a[:,:,2]+=delta[:,None,k]
    gate,first,second=ramp_numpy(y,*c['divide'])
    def part(before):
        w,wy,wyy=(1-gate,-first,-second) if before else (gate,first,second)
        w,wy,wyy=(k[:,None,None] for k in (w,wy,wyy))
        z=np.stack((w*xl,wy*xl+w*xl_y,wyy*xl+2*wy*xl_y+w*xl_yy),axis=1)
        if not before:
            for i in range(3):z[:,i,:,2]-=delta[:,None,i]
        z[[0,-1]]=0.
        return Table.from_grid(y,z)
    tables=[tab,part(True),part(False)];poses=[pose,np.zeros_like(pose),pose]
    items=[dict(method='whole end-matched Gauss frame',available=True,shoot=rec)]
    for name in ('waist to central part of the same spatial shot','central to folded shoulder and real translated cap'):
        items.append(dict(method=name,available=True,original_shot=0,partition=c['divide']))
    return tables,poses,dict(finite_table_end_debits=items,actual_shape_read_on_complete_return=True,
           common_endpoints=[float(y[0]),float(y[-1])],whole_shoot=rec)
