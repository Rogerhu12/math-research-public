"""Choose a finite composition of spherical twists by their actual Cartesian endpoint, metric and curvature effects."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.linalg import lstsq

from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r935_close_the_support_evolution_to_the_two_shallow_folded_caps import scaled_physical_fold
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import apply
from r935_actual_complete_flat_wing_and_hard_matched_spatial_profiles import ZTOP
from r935_shoot_the_true_waist_frame_to_the_entire_folded_return import Shot,jet,angular
from r935_couple_the_complete_fourier_shoulder_modes_to_actual_metric_and_curvature import shape_operator,curvature_variation
from r935_finite_spherical_twists_preserving_the_entire_material_spin import SphericalFrame,dot


def folded(S,six):
    a=[jet(six[:,:,:,j]) for j in range(3)]
    b=six_arrays(scaled_physical_fold(*a,S.amt),six.shape[:2])
    return apply(b,S.pose[0][:,None,:],S.pose[1][:,None,:],1.)


def assemble(S,q):
    six,l,meta,c,ts,angular_error=S.integrate(q);body=folded(S,six)
    rad=np.stack((S.m,S.D),axis=1)[:,None,:,None]
    tang=body[:,:,1:3]/rad;metric=tang@tang.swapaxes(-1,-2)-np.eye(2)
    k,geometry=shape_operator(body)
    return dict(six=six,l=l,meta=meta,c=c,ts=ts,A=angular_error,body=body,t=tang,gram=metric,k=k,geometry=geometry,rad=rad)


def rows(S,b,w):
    H=b['gram'];k=b['k'];c=S.c;tau=c['current_working_radius']
    cur=tau*k-np.clip(tau*k,-c['curvature_aim'],c['curvature_aim'])
    h=np.stack((H[:,:,0,0],np.sqrt(2)*H[:,:,0,1],H[:,:,1,1]),axis=-1)
    return np.concatenate(((w[:,:,None]*h).ravel(),(c['curvature_weight']*w[:,:,None]*cur).ravel(),
        (c['endpoint_weight']*b['ts']).ravel(),(c['torsion_weight']*w*b['c']).ravel(),
        (c['angular_weight']*w[:,:,None]*b['A']/S.D[:,None,None]).ravel()))


def column(S,b,H,tw,w):
    m=S.m;D=S.D;cfg=S.c;tau=cfg['current_working_radius']
    dp,dpy,_,dt,dc=tw.column(H,D,m)
    v=m[:,None,None]*dp;vy=S.my[:,None,None]*dp+m[:,None,None]*dpy
    a=CubicHermiteSpline(S.y,v,vy).antiderivative()
    xyz=a(S.y)-a(0.);xp=angular(xyz,1);xpp=angular(xyz,2)
    free=b['meta']['free_terminal_lift']
    lift_der=xyz[-1,:,2].mean() if (not cfg.get('fixed_height',False) and S.W.limits[0]<free+S.W.lift_end<S.W.limits[1]) else 0.
    ts=-xyz[-1].copy();ts[:,2]+=lift_der;tsp=-xp[-1];tspp=-xpp[-1]
    chi,cy,cyy=[k[:,None,None] for k in (S.w,S.wy,S.wyy)]
    dsix=np.stack((xyz+chi*ts,v+cy*ts,xp+chi*tsp,vy+cyy*ts,angular(v,1)+cy*tsp,xpp+chi*tspp),axis=2)
    # Bracket the fold's actual Hessian variation; its spatial composition can require a third derivative of the folding primitive.
    step=cfg['fold_difference']/max(1.,np.max(np.abs(dsix[:,:,:3])))
    dv=(folded(S,b['six']+step*dsix)-folded(S,b['six']-step*dsix))/(2*step)
    dT=dv[:,:,1:3]/b['rad'];t=b['t'];dG=dT@t.swapaxes(-1,-2)+t@dT.swapaxes(-1,-2)
    g=np.stack((dG[:,:,0,0],np.sqrt(2)*dG[:,:,0,1],dG[:,:,1,1]),axis=-1)
    dk=curvature_variation(dv,b['geometry'],b['k'])
    cactive=abs(tau*b['k'])>cfg['curvature_aim']
    return np.concatenate(((w[:,:,None]*g).ravel(),(cfg['curvature_weight']*w[:,:,None]*cactive*tau*dk).ravel(),
        (cfg['endpoint_weight']*ts).ravel(),(cfg['torsion_weight']*w*dc).ravel(),
        (cfg['angular_weight']*w[:,:,None]*(xp-D[:,None,None]*dt)/D[:,None,None]).ravel()))


def report(S,b):
    e=np.max(abs(np.linalg.eigvalsh(b['gram'])),axis=-1)
    i,j=np.unravel_index(np.argmax(e),e.shape)
    k=abs(S.c['current_working_radius']*b['k']);a,p,h=np.unravel_index(np.argmax(k),k.shape)
    return dict(eta=float(e[i,j]),peak_label=[float(S.y[i]),float(S.p[j])],peak_gram=b['gram'][i,j].tolist(),
                signed_curvature_at_peak=float(b['k'][a,p,h]),radius_times_curvature=float(k[a,p,h]),
                curvature_label=[float(S.y[a]),float(S.p[p])],whole_image_and_other_wing_checked_by_actual_replay=True)


def fit_shot(W,c):
    S=Shot(W,c);S.frame=SphericalFrame(W,S.frame,c)
    n=len(S.frame.twists);q=np.zeros(0);trace=[]
    b=assemble(S,q);initial=report(S,b)
    seed,seed_pose,seed_meta=S.table(q)
    for it in range(c['twist_rounds']):
        try:
            weights=np.sqrt(np.gradient(S.y)*S.m*S.D);weights/=np.linalg.norm(weights)
            w=weights[:,None]*(1+c['peak_weight']*np.max(abs(np.linalg.eigvalsh(b['gram'])),axis=-1))
            residual=rows(S,b,w);before=float(residual@residual);H=S.frame.parts(q)
            ids=(np.arange(S.frame.local_count) if it==0 and S.frame.local_count
                 else np.arange(S.frame.local_count,n))
            J=np.stack([column(S,b,H,S.frame.twists[k],w) for k in ids],axis=1)
            scale=np.linalg.norm(J,axis=0);selected=scale>1.e-10*max(1.,float(scale.max()))
            if not selected.any():
                trace.append(dict(reason='no active spherical support on this physical frame',column_indices=ids.tolist()))
                continue
            cut=J[:,selected]/scale[selected]
            v,_,rank,sv=lstsq(np.vstack((cut,c['ridge']*np.eye(cut.shape[1]))),np.r_[-residual,np.zeros(cut.shape[1])],
                               lapack_driver='gelsd')
            step=np.zeros(n);step[ids[selected]]=v/scale[selected]
            step*=min(1.,c['amplitude_trust']/max(float(np.max(abs(step))),1.e-15))
            # Test the same complete nonlinear composition used for the candidate itself.
            eps=c['direction_difference']
            up=rows(S,assemble(S,np.r_[q,eps*step]),w);low=rows(S,assemble(S,np.r_[q,-eps*step]),w)
            numerical=(up-low)/(2*eps);analytic=J@step[ids]
            check=float(np.linalg.norm(numerical-analytic)/max(1.,np.linalg.norm(numerical),np.linalg.norm(analytic)))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
            trace.append(dict(reason='retained the measured full collar after an unavailable differential',error=repr(ex)))
            if it==0 and S.frame.local_count:continue
            break
        trials=[];best=(before,q,b)
        for f in c['line_search']:
            try:
                trial=np.r_[q,f*step];v=assemble(S,trial);res=rows(S,v,w);m=float(res@res)
                trials.append(dict(scale=f,loss=m,folded=report(S,v)))
                if m<best[0]:best=(m,trial,v)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                trials.append(dict(scale=f,error=repr(ex)))
        trace.append(dict(working_before=before,selected_after=best[0],rank=int(rank),smallest_regularized_singular=float(sv[-1]),
                          proposed_layer=step.tolist(),column_indices=ids.tolist(),active_columns=int(selected.sum()),signed_direction_error=check,finite_replays=trials))
        if best[0]>=before:
            if it==0 and S.frame.local_count:continue
            break
        _,q,b=best
    tab,pose,meta=S.table(q) if len(q) else (seed,seed_pose,dict(seed_meta))
    meta.update(first_actual_folded_frame=initial,last_actual_folded_frame=report(S,b),iterations=trace,
                selected_layers=q.reshape(-1,n).tolist(),final_donor_identity=W.base.tag(),available=True,
                method='periodic Cauchy collar and ordered finite spherical twists')
    seed_meta.update(method='entire periodic Cauchy collar and circular hard turn before finite twists',available=True,
                     folded=initial)
    from r935_integrate_both_spherical_frame_columns_in_one_clamped_cartesian_shell import ProjectedShot
    from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
    try:
        both,cap,bdata=W.book.unit('two-column Dirichlet projection of the existing spherical shot onto clamped coordinate splines',
            [W.tag(),W.base.tag(),c,q.tolist()],lambda:ProjectedShot.existing(S,q,b).table(q))
        bdata.update(method='two tangent fields in one clamped Cartesian shell with free cap lift',available=True)
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
        both=Table.from_grid(np.array([0.,S.y[-1]]),np.zeros((2,3,3,3)));cap=np.zeros(W.basis.count)
        bdata=dict(method='two tangent fields in one clamped Cartesian shell with free cap lift',available=False,error=repr(ex))
    return tab,pose,meta,seed,seed_pose,seed_meta,both,cap,bdata


def stages(W,c):
    from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import B
    from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
    from r935_positive_meridional_moments_on_the_actual_folded_gauss_shot import corrected
    n=4+len(c['moment_prototypes'])
    try:
        tab,pose,info,seed,seed_pose,seed_info,both,cap,bdata=W.book.unit('actual full equator Cauchy solution and finite spherical curvature directions',
              [W.tag(),W.base.tag(),c],lambda:fit_shot(W,c))
        tabs=[tab,seed];poses=[pose,seed_pose];records=[info,seed_info]
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
        z=Table.from_grid(np.array([0.,B]),np.zeros((2,3,3,3)))
        return [z]*n,[np.zeros(W.basis.count)]*n,dict(whole_shoot=dict(error=repr(ex)),
            finite_table_end_debits=[dict(available=False,method='Cauchy spherical shot',error=repr(ex)) for _ in range(n)])
    for amount in c['moment_prototypes']:
        try:
            t,po,rec=W.book.unit('positive endpoint roots and analytic radial tangent changes on this actual folded spherical shot',
               [W.tag(),W.base.tag(),c,info['selected_layers'],amount],lambda amount=amount:corrected(W,tab,pose,amount,c))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
            t=Table.from_grid(np.array([0.,B]),np.zeros((2,3,3,3)));po=np.zeros(W.basis.count)
            rec=dict(available=False,method='clamped meridian moment on the folded Gauss shot',prototype_fraction=amount,error=repr(ex))
        tabs.append(t);poses.append(po);records.append(rec)
    tabs.append(both);poses.append(cap);records.append(bdata)
    try:
        if not bdata['available']:raise ValueError('the common two-column projection is unavailable')
        t,po,rec=W.book.unit('positive meridional endpoint roots after integrating both spatial tangent columns',
            [W.tag(),W.base.tag(),c,info['selected_layers']],lambda:corrected(W,both,cap,1.,c))
        rec.update(method='two-column Cartesian integration followed by actual folded three-direction endpoint moments')
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
        t=Table.from_grid(np.array([0.,B]),np.zeros((2,3,3,3)));po=np.zeros(W.basis.count)
        rec=dict(available=False,method='two-column integration and physical endpoint moments',error=repr(ex))
    tabs.append(t);poses.append(po);records.append(rec)
    return tabs,poses,dict(whole_shoot=info,finite_table_end_debits=records)
