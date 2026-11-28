"""Uneliminated material and cap equations, hard geometry, and actual fixed-grip support witnesses."""
from types import SimpleNamespace
import numpy as np
from r703_material_geometry_observer import cones,barrier,ActualPose
from r683_proper_phase_metric_transport_20261128 import shell,shell_ok
from r761_unrestricted_frame_and_solid import cap_fields,projected_geodesic_rows
from r773_quadratic_height_and_modes import equation,measured_balance
from r773_single_actual_material_surface import MaterialSurface
from r773_true_double_valley_height_space import A,END,MC,RIM,RHO,L0,mesh,Prepared,integral_weights,matter
from r773_whole_native_cap_bounds import cost,one

def peak(x):return float(np.max(abs(np.asarray(x).real)))


def rigid_and_shell(r,phi,six,x,ctx,full):
    C=ctx['center'];th=x[0];eta=ctx['E'];st=abs(np.sin(th));ct=np.cos(th)
    npos,ten=cones(six,th);a,b,c,g,ii,jj,kk=ten
    mean=(c*ii-2*b*jj+a*kk)/(2*g);cur=abs(mean)+np.sqrt(np.maximum(0.,mean**2-(ii*kk-jj**2)/g))
    F=six[0];center=F.mean(axis=1);center[0]=C;center[-1]=0
    profile=SimpleNamespace(r=r,b=.22,theta=abs(th));pose=ActualPose(profile,center)
    sh=shell(pose,None,dict(r=r,q=np.zeros_like(r)),dict(U=(F-center[:,None])/r[:,None,None]),
             dict(actual_center=[float(np.hypot(*C[:2])),float(C[2])],min_outer_normal=float(npos[4].min()),
                  min_inner_normal=float(npos[5].min()),max_abs_curvature=float(cur.max())))
    zerr=ctx['source_z_quadrature_error_bound']
    sh['sampled_side_margin']-=2.914*zerr
    sh['sampled_whole_support_dominance']-=zerr
    sh['sampled_whole_D_upper_estimate']+=2*zerr
    z,w=a/eta[:,None]-1,c-1
    re=abs((z+w)/2)+np.sqrt(((z-w)/2)**2+b*b/eta[:,None]);ie=np.unravel_index(re.argmax(),re.shape)
    out=dict(shell=sh,elliptic_shape_bounds=[float(v.min()) for v in npos[:4]],
             eta=float(re[ie]),eta_at=[float(r[ie[0]]),float(phi[ie[1]])],
             curvature=float(cur.max()),curvature_at=[float(t) for t in (r[np.unravel_index(cur.argmax(),cur.shape)[0]],
             phi[np.unravel_index(cur.argmax(),cur.shape)[1]])],cap_sectors=full)
    if not all(z['available'] for z in full):
        out.update(shell_pass=False,depth_pass=False);return out
    rad=max(float(np.max(np.linalg.norm(F[...,:2],axis=-1))),*[float(v['max_radius_upper']) for v in full])
    lo=min(float(F[...,2].min()),*[float(v['minimum_z_lower']) for v in full])-zerr
    hi=max(float(F[...,2].max()),*[float(v['maximum_z_upper']) for v in full])+zerr
    off=float(np.hypot(*C[:2]));Z=float(C[2]);s=float(st);co=float(ct)
    pieces=[(rad,lo,hi),(off+.075+.0336*s,Z-.075*s-zerr,Z+.0336*co+.075*s+zerr),
            (off+.043+.28*s,Z-.043*s-zerr,Z+.28*co+.043*s+zerr)]
    radius=max(z[0] for z in pieces);zlo=min(z[1] for z in pieces);zhi=max(z[2] for z in pieces)
    diam=max(sh['sampled_whole_D_upper_estimate'],np.hypot(2*radius,zhi-zlo),
             *(.04501+np.hypot(q+k,max(abs(v-o),abs(h-o))) for q,v,h in pieces for k,o in ((.285,-.045),(.56,-.335))))
    # The eccentric outer cap stays stationary in the outer-world frame. In the
    # one fixed material grip frame the two real support directions are n0,npi.
    weak=.335*co-.56*s+.04499
    dominance=min(sh['sampled_whole_support_dominance'],*(weak-s*q+co*v for q,v,h in pieces))
    displacement=1.12*s
    out.update(depth_pass=True,diameter=float(diam),both_true_outer_cap_support_margin_estimate=float(dominance),
        fixed_grip_support_difference_if_dominant=displacement,macro_margin=float(displacement-.3*diam),
        full_material_hold_diameter_lower=.201,center_xyz=C.tolist(),
        shell_pass=bool(shell_ok(sh) and dominance>0 and diam<1),continuous_interior_bound=False)
    out['eta']=max(out['eta'],*[float(z['normalized_metric_operator_upper']) for z in full])
    out['curvature']=max(out['curvature'],*[float(z['principal_curvature_upper']) for z in full])
    return out


class Field:
    def __init__(self,profiles,space,seeds,stage,opt,detail,book,donor):
        self.sp=space;self.depth=stage['depths'][detail];self.detail=detail
        self.rq=mesh(space.spans,self.depth,stage['splits'][detail])
        po=opt['vertical_primitive_orders'][detail]
        def actual_preparation():
            prepared=Prepared(profiles,space,self.rq,po,seeds)
            return {k:v for k,v in vars(prepared).items() if k not in ('rq','space')}
        key=f'prepared_{space.k}_{space.spans}_{self.depth}_{stage["splits"][detail]}_{po}'
        data=book.once(key,'material_points',actual_preparation)
        self.p=Prepared.__new__(Prepared);vars(self.p).update(data);self.p.space=space;self.p.rq=self.rq
        self.r=self.p.r;self.phi=np.arange(stage['angles'][detail])*2*np.pi/stage['angles'][detail]
        if len(self.phi)<4*space.k+1:raise ValueError('All product modes require 4K+1 or more real angles.')
        self.opt=opt;self.w=integral_weights(self.r)
        self.bounds={s:book.once(f'deep_modes_{s}_{self.depth}','native_envelope',
                 lambda s=s:cost(profiles,s,self.depth,donor)) for s in (-1,1)}
        n=opt['balance_inner_positive_cell'];l=RIM[-1]+RHO[-1]*L0/(2**n);h=RIM[1]-L0/(2**n)
        self.slice=slice(self.rq.index(l),self.rq.index(h)+1);self.mid=self.rq.index(MC)
    def shape(self,x):
        ctx=self.p.evaluate(x,self.phi)
        surf=MaterialSurface(self.r,self.phi,ctx['u'],ctx['E'],ctx['Ep'],x[0],ctx['center'],(.105,.175))
        return ctx,surf,surf.read(self.r,ctx['u'],ctx['E'],ctx['Ep'])
    def balance(self,c,x):
        p=self.p;sub=self.slice;rc=self.r[sub];wk=integral_weights(rc)
        w=c['w'];wp=c['wp'];d=c['d'];qw,_=matter(p.qpack,x[4:6]);qr=p.qpack[0];grp=p.qw.shape
        qi=p.qw/(qr.reshape(grp)**2*qw.reshape(grp));area=qi.sum(axis=1)
        p0,p1=sub.start,sub.stop-1
        test=np.r_[-np.cumsum(area[p0:self.mid][::-1])[::-1],0.,np.cumsum(area[self.mid:p1])]
        modes={j:p.mode[m,:,sub] for m,j in enumerate((2,3))}
        f=measured_balance(rc,w[sub],wp[sub],{ij:q[sub] for ij,q in d.items()},self.sp.k,wk,test,modes)
        first=f['first']
        return f,first['cut_first_height_over_r_difference']-first['cut_tw_difference']-first['quadratic_angle']

    def scalar_angle_moment(self,x,s):
        z=x.copy();z[0]=np.arcsin(s)
        ctx=self.p.evaluate(z,self.phi)
        return self.balance(ctx,z)[1]

    def read(self,x,obs=True,other_surface=None,assembled=None):
        th=x[0]
        if abs(th.real)>=.284 or max(abs(x[4:6].real))>=14.:
            raise FloatingPointError('Outside the declared R745 positive-graph/thick material design box.')
        if assembled is not None:c,surf,out=assembled
        elif other_surface is None:c,surf,out=self.shape(x)
        else:
            c=self.p.evaluate(x,self.phi);surf=other_surface
            if not np.array_equal(surf.phi,self.phi):raise ValueError('Same material angles needed for an inter-knot read.')
            out=surf.read(self.r,c['u'],c['E'],c['Ep'])
        d=c['d'];E=c['E'];w=c['w'];wp=c['wp'];r=self.r;phi=self.phi
        eq=equation(r,w,wp,d);g=out['actual_Gram'];a,b,v=g
        err=a*a+2*b*b+v*v;scale=1+err/self.opt['peak_scale']**2
        ww=np.sqrt((self.w*r*np.sqrt(E))/np.sum(self.w*r*np.sqrt(E)))[:,None]/np.sqrt(len(phi))
        rows=[(ww*q).ravel() for q in [a*scale,np.sqrt(2)*b*scale,v*scale,
              self.opt['darboux_weight']*(r*r)[:,None]*eq['darboux']]]
        ps,ten=cones(out['actual_six'],0.);normal=np.cross(out['actual_six'][1],out['actual_six'][2])
        normal/=np.sqrt(ten[3])[...,None];ps[-1]=normal[...,2]*np.cos(th)+normal[...,0]*np.sin(th)
        for i,p in enumerate(ps):
            threshold=self.opt['cone_guard'] if i<4 else self.opt['normal_guard']
            rows.append((ww*self.opt['shape_weight']*barrier(threshold-p,.003)).ravel())
        f,mom=self.balance(c,x);first=f['first']
        rows.append(self.opt['first_moment_weight']*mom)
        for j in (2,3):
            k=f['kernel'][j]
            # Positive old peak scale defines a row scale only; it never changes the equation.
            rows.append(self.opt['kernel_weight']*(k['nonlinear']+k['actual_test_defect']+k['two_end_boundary']))
        for name,wt in [('raw_rotation_inner',1.),('raw_inner_outer_position',8.)]:
            jump=out[name]
            if jump.ndim==3:jump=jump[0]
            rows.append(self.opt['raw_pose_weight']*wt*jump.ravel()/np.sqrt(len(phi)))
        allrows=np.concatenate(rows)
        if not np.all(np.isfinite(allrows)):raise FloatingPointError('Nonfinite finite material residual.')
        if not obs:return allrows
        full=[one(s,self.sp,x,self.p,self.depth,self.bounds[s],c['center']) for s in (-1,1)]
        sh=rigid_and_shell(r,phi,out['actual_six'],x,c,full)
        six=out['actual_six'];rims=[]
        for ix,angle,center in ((0,th,c['center']),(-1,0.,np.zeros(3))):
            er,et,_=cap_fields(phi,angle);rr=r[ix]
            ref=[center+rr*er,er,et,np.zeros_like(er),et/rr,-er/rr]
            rims.append([peak(q[ix]-p) for q,p in zip(six,ref)])
        S=c['target_length'];_,marg=projected_geodesic_rows(S-c['source_z_quadrature_error_bound'],c['center'],16,16,1.,th)
        sh.update(sin_theta=float(np.sin(th)),theta=float(th),target_radial_length=float(S),
           true_pose_length_margin_estimate=marg-c['source_z_quadrature_error_bound'],rim_six=rims,gram_components=[peak(q) for q in g],
           complete_Darboux_peak=peak(eq['darboux']),first_angle_moment_mismatch=mom.tolist(),
           actual_two_first_flux=first['quadratic_flux'].tolist(),angle_quadrature_check=first['quadrature_angle_identity_error'].tolist(),
           projected_two_kernel_costs={j:{k:v.tolist() for k,v in row.items()} for j,row in f['kernel'].items()},
           physical_rotation_and_position_raw=[peak(out['raw_rotation_inner']),peak(out['raw_inner_outer_position'][0])],
           physical_horizontal_slope_defects=[peak(q) for q in out['real_horizontal_integrator_slopes']],
           vertical_primitive_deep_absolute=c['source_z_deep_absolute_bound'],
           vertical_primitive_full_quadrature_bound=c['source_z_quadrature_error_bound'],
           local_norm=float(np.linalg.norm(allrows)))
        return dict(rows=allrows,norm=sh['local_norm'],read=sh)
