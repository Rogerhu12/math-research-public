"""New physical Hessian-regularized positions from the paid full-frame transforms, with separate nonlinear guards."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r938_refit_paid_full_frame_data_with_covariant_hessian_energy_and_open_hard_collars import (
    refit_hessian,CachedPosition,MultiRitzField,combine)
from r938_project_full_registered_tangent_frames_into_complete_clamped_cartesian_positions import RitzField,exact_direction_bounds
from r938_test_complete_cartesian_ritz_positions_of_both_registered_small_core_frames import work_layouts,guards
from r938_construct_new_normal_moment_sources_and_a_positive_gauss_chart_on_the_whole_small_core_world import RetainedPosition
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import (
    FixedReciprocalClock,FrozenLapseField,PoseField)
from r938_move_the_complete_small_core_image_with_two_hard_rim_cartesian_forcing import final_report
from r938_continue_the_saved_smaller_exact_core_with_all_interior_spatial_modes_and_a_new_outer_clock import restore_seed
from r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric import arrays,verify,plain
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import archive,norm

def constrained_direction(work,z,readings,cfg):
    n=len(z);mats=[];rhs=[];families=[]
    incoming=guards(readings)
    caps=dict(actual_gauss_upper=max(x[1]['actual_gauss_upper']['excess'] for x in readings),
              actual_gauss_lower=max(x[1]['actual_gauss_lower']['excess'] for x in readings),
              common_negative_second_form=max(x[1]['common_negative_second_form']['excess'] for x in readings))
    tol=cfg['separate_guard_tolerances']
    def add(J,v,name,cap=None):
        v=np.asarray(v);a=np.zeros((len(v),n+1));a[:,:n]=J
        if cap is None:a[:,-1]=-1.;b=-v
        else:b=cap-v
        mats.append(a);rhs.append(b);families.append(dict(name=name,rows=len(v),ceiling=cap))
    for L in work:
        X,G,v=L.values(z)
        for kind in range(5):
            obs=v[kind].ravel();ids=np.argsort(obs,kind='stable')[-min(L.count,len(obs)):]
            cap=None if kind<2 else incoming[1]+tol[1] if kind<4 else incoming[3]+tol[3]
            add(L.shape_row(kind,ids,X,G),obs[ids],('metric_up','metric_down','kappa_up','kappa_down','radius')[kind],cap)
        gauss,negative=L.extra(G)
        for sign,name in ((1.,'actual_gauss_upper'),(-1.,'actual_gauss_lower')):
            obs=sign*L.gauss_weight*gauss;ids=np.argsort(obs,kind='stable')[-min(L.count,len(obs)):]
            add(sign*L.gauss_weight*L.gauss_row(ids,X,G),obs[ids],name,caps[name]+cfg['hessian_extra_guard_tolerance'])
        allowed=np.flatnonzero(L.target_K>0)
        if len(allowed):
            obs=L.sign_weight*negative[allowed];ids=allowed[np.argsort(obs,kind='stable')[-min(L.count,len(obs)):]]
            add(L.sign_weight*L.shape_row(2,ids,X,G),L.sign_weight*negative[ids],
                'common_negative_second_form',caps['common_negative_second_form']+cfg['hessian_extra_guard_tolerance'])
        _,vball,Jball=L.ball_rows(X,G,True)
        add(Jball,vball,'ordered_balls',incoming[2]+tol[2])
        height=(L.f.cfg['minimum_free_height']-X[0,...,2]).ravel()/L.radius
        ids=np.argsort(height,kind='stable')[-min(L.count,len(height)):]
        weights=np.zeros((6,len(ids),3));weights[0,:,2]=-1/L.radius
        add(L.row(ids,weights),height[ids],'positive_height',0.)
    trust=cfg['hessian_coefficient_trust'];lo,hi=cfg['hessian_control_bounds']
    box=[(max(-trust,lo-x),min(trust,hi-x)) for x in z]+[(0.,incoming[0]+tol[0])]
    fit=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(mats),b_ub=np.concatenate(rhs),bounds=box,method='highs')
    return fit,dict(families=families,total_rows=sum(x['rows'] for x in families),incoming= incoming,
                    extra_ceilings=caps,objective='Minimize the actual normalized Gram upper bound while the other whole-grid guards have individual ceilings.')

def derivative_check(work,z,direction):
    eps=1e-6;err=[];mag=[]
    for L in work:
        X,G,_=L.values(z);ids=np.unique(np.linspace(0,L.size-1,29,dtype=int))
        _,plus,vp=L.values(z+eps*direction);_,minus,vm=L.values(z-eps*direction)
        for kind in range(5):
            fd=(vp[kind].ravel()[ids]-vm[kind].ravel()[ids])/(2*eps)
            exact=L.shape_row(kind,ids,X,G)@direction
            err.append(float(np.max(abs(fd-exact))));mag.append(float(np.max(abs(fd))))
        kp=plus['k'].reshape(-1,2);km=minus['k'].reshape(-1,2)
        fd=L.radius**2*(np.prod(kp[ids],axis=-1)-np.prod(km[ids],axis=-1))/(2*eps)
        exact=L.gauss_row(ids,X,G)@direction
        err.append(float(np.max(abs(fd-exact))));mag.append(float(np.max(abs(fd))))
    if max(err)>3e-5*(1+max(mag)):raise ValueError('The new physical mixed-profile direction has inconsistent derivatives')
    return dict(error=err,magnitude=mag,step=eps)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,released,core,selected,paid,out=map(Path,sys.argv[2:9]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',new_refits=[],new_joint_steps=[],
        old_PDE=0,old_FFT=0,old_frame_construction=0,old_radial_Ritz_solves=0,old_LP=0,old_amplitudes=0,new_metric_choices=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        verify(selected/cfg['selected_state']['name'],cfg['selected_state'])
        for obj in cfg['paid_ritz_levels']:verify(paid/obj['name'],obj)
        original,metadata=restore_seed(cfg,shoulder,old,released,core,doc)
        state=arrays(selected/cfg['selected_state']['name'])
        g=FixedReciprocalClock(metadata['new_metric_windows'][cfg['take_profile']],state,cfg)
        parent=FrozenLapseField(original,g)
        restored=[]
        for obj in cfg['selected_held']:
            verify(selected/obj['name'],obj);d=arrays(selected/obj['name'])
            ir=np.arange(0,len(d['r']),17);iu=np.arange(0,len(d['u']),19)
            X=parent.jets(d['r'][ir],d['u'][iu],state['position_control'])
            G=positive_spectra(X,g.geometry(d['r'][ir])[0])
            read=dict(position=float(np.max(norm(X[0]-d['xyz'][ir[:,None],iu[None,:]]))),
                      Gram=float(np.max(abs(G['I']-d['gram'][ir[:,None],iu[None,:]]))),
                      curvature=float(np.max(abs(G['k']-d['principal'][ir[:,None],iu[None,:]]))))
            restored.append(read)
            if max(read.values())>2e-7:raise ValueError('The same original spatial parent was not restored')
        posed=PoseField(parent,state['position_control'],np.eye(3),0.,np.asarray(cfg['hessian_pole']),cfg)
        current=CachedPosition(RetainedPosition(posed,[]))
        doc.update(fixed_target=cfg['selected_state'],restoration_checks=restored,pole=cfg['hessian_pole'],
                   source_frame=cfg['hessian_frame'],source_preferred_height=cfg['hessian_frame_preferred_height'])
        profiles=[];objects=[];best=None
        for index,case0 in enumerate(cfg['hessian_cases']):
            row=dict(index=index,definition=case0,levels=[],pure_trials=[]);doc['new_refits'].append(row);save()
            pair=[]
            for level,obj in enumerate(cfg['paid_ritz_levels']):
                case=dict(case0,source_object_sha256=obj['sha256'],source_angles=obj['angular_count'])
                profile,rec=refit_hessian(paid/obj['name'],g,case,cfg,out,'whole-frame-hessian-refit-'+str(index)+'-'+str(level))
                row['levels'].append(rec);pair.append(profile);save()
            row['coarse_fine_coefficient_max']=float(np.max(abs(pair[1].c-pair[0].c)))
            profile=pair[1];profiles.append(profile);objects.append(row['levels'][1]['object'])
            field=RitzField(current,profile,cfg);work=work_layouts(field,cfg);zero=np.zeros(field.n)
            bounds,boundread=exact_direction_bounds(profile,g,field.groups)
            row['whole_displacement_bounds']=boundread
            readings=[L.assess(zero) for L in work];incoming=guards(readings);score=max(x[0] for x in readings)
            row.update(initial=[x[1] for x in readings],initial_guards=incoming,initial_merit=score)
            if best is None:best=(score,-1,0.)
            for amount in cfg['hessian_pure_amplitudes']:
                trial=dict(amount=amount);row['pure_trials'].append(trial);save()
                try:
                    z=np.full(field.n,amount);rr=[L.assess(z) for L in work];ss=max(x[0] for x in rr);gg=guards(rr)
                    passed=bool(np.all(gg<=incoming+np.asarray(cfg['separate_guard_tolerances'])))
                    trial.update(regular=True,guards=gg,merit=ss,full_guard_pass=passed,
                                 working=[x[1] for x in rr],whole_displacement_six_upper=bounds@abs(z))
                    if passed and ss<best[0]-cfg['actual_improvement']:best=(ss,index,amount)
                except (ValueError,np.linalg.LinAlgError) as e:trial.update(regular=False,error=str(e))
                save()
            row['selected_as_best_so_far']=best[1]==index;save()
            del work,field
        field=MultiRitzField(current,profiles,cfg);work=work_layouts(field,cfg);ng=len(field.groups)
        score,index,amount=best;z=np.zeros(field.n)
        if index>=0:z[index*ng:(index+1)*ng]=amount
        doc['initial_combination']=dict(refit=index,amplitude=amount,merit=score);save()
        for step in range(cfg['hessian_joint_steps']):
            readings=[L.assess(z) for L in work];incoming=guards(readings);score=max(x[0] for x in readings)
            fit,setup=constrained_direction(work,z,readings,cfg)
            row=dict(index=step,setup=setup,status=fit.message,before=score,trials=[]);doc['new_joint_steps'].append(row);save()
            if not fit.success:break
            raw=fit.x[:-1];full=combine(profiles,field.groups,raw)
            bounds,boundread=exact_direction_bounds(full,g,[tuple(range(full.degree+1))])
            upper=bounds[:,0];scale=min(1.,1/max(float(np.max(upper/np.asarray(cfg['hessian_six_trust']))),1e-30))
            direction=scale*raw
            row.update(predicted_metric=fit.x[-1],combined_exact_direction=boundread,raw_six_upper=upper,
                       trust_scale=scale,direction=archive(out,'whole-frame-hessian-direction-'+str(step),control=z,direction=direction))
            if step==0:row['new_physical_derivative_check']=derivative_check(work,z,direction)
            chosen=(score,z.copy(),0.)
            for t in cfg['hessian_joint_amplitudes']:
                trial=dict(amount=t);row['trials'].append(trial);save()
                try:
                    q=z+t*direction;rr=[L.assess(q) for L in work];ss=max(x[0] for x in rr);gg=guards(rr)
                    extra=max(max(x[1]['actual_gauss_upper']['excess'] for x in rr)-setup['extra_ceilings']['actual_gauss_upper'],
                              max(x[1]['actual_gauss_lower']['excess'] for x in rr)-setup['extra_ceilings']['actual_gauss_lower'],
                              max(x[1]['common_negative_second_form']['excess'] for x in rr)-setup['extra_ceilings']['common_negative_second_form'])
                    passed=bool(np.all(gg<=incoming+np.asarray(cfg['separate_guard_tolerances'])) and
                                extra<=cfg['hessian_extra_guard_tolerance'])
                    trial.update(regular=True,guards=gg,merit=ss,extra_guard_increase=extra,
                                 full_guard_pass=passed,working=[x[1] for x in rr])
                    if passed and ss<chosen[0]-cfg['actual_improvement']:chosen=(ss,q.copy(),t)
                except (ValueError,np.linalg.LinAlgError) as e:trial.update(regular=False,error=str(e))
                save()
            score,z,amount=chosen;row.update(after=score,selected_amount=amount)
            if amount==0:
                row['stop']='Every amplitude of this new direction failed its own full guards; no unchanged direction is repeated.'
                save();break
            row['accepted_state']=archive(out,'whole-frame-hessian-accepted-'+str(step),control=z);save()
        whole=combine(profiles,field.groups,z)
        obj=archive(out,'complete-hessian-controlled-ritz-position',knots=whole.knots,coefficients=whole.c,
            radial_degree=np.array(5),metric_sha256=np.array(cfg['selected_state']['sha256']))
        doc['selected_position']=obj
        doc['selected_mixture']=archive(out,'selected-hessian-controlled-full-world',control=z,
            pole=field.pole,O=field.posed.O,material_phase=np.array(field.posed.omega),
            profile_sha256=np.array(obj['sha256']),source_position_control=state['position_control'],
            fixed_target_sha256=np.array(cfg['selected_state']['sha256']),
            component_sha256=np.array([x['sha256'] for x in objects]))
        canonical=RitzField(current,whole,cfg);ones=np.ones(canonical.n)
        rr=np.array([field.r0,.43,.68,.93,1.]);uu=np.array([.13,1.21,2.54,4.37])
        delta=float(np.max(abs(field.jets(rr,uu,z)-canonical.jets(rr,uu,ones))))
        if delta>1e-9:raise ValueError('Canonical combined position changed the actual final map')
        doc['canonical_combination_difference']=delta
        doc['final_working']=[L.assess(z)[1] for L in work]
        doc['final']=final_report(canonical,ones,cfg,out)
        doc['status']='complete_actual_hessian_controlled_positions_from_paid_frame_data'
        doc['scope']='All proposed fields are whole Cartesian positions on the same finite target with complete two-end jets. '
        doc['scope']+='Open hard collars, physical Hessian costs and individual actual spatial guards are explicit. '
        doc['scope']+='The old source transforms and old radial Ritz problems are never recomputed. No exact carrier or reach lower bound is inferred from finite measurements.'
    finally:
        save()
        print('HESSIAN_RITZ_RESULT',json.dumps(plain({k:v for k,v in doc.items() if k not in ('new_refits','new_joint_steps')}),allow_nan=False),flush=True)
        for row in doc['new_refits']:print('HESSIAN_RITZ_REFIT',json.dumps(plain(row),allow_nan=False),flush=True)
        for row in doc['new_joint_steps']:print('HESSIAN_RITZ_STEP',json.dumps(plain(row),allow_nan=False),flush=True)
if __name__=='__main__':main()
