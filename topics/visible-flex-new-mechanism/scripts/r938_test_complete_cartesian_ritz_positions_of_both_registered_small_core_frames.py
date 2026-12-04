"""Construct and test actual complete worlds from the two paid registered tangent-frame definitions."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r938_project_full_registered_tangent_frames_into_complete_clamped_cartesian_positions import (
    project_frame,RitzField,exact_direction_bounds)
from r938_join_positive_longitude_densities_separately_on_each_attained_intrinsic_curvature_branch import BranchTransport
from r938_carry_the_first_short_turn_and_vary_the_complete_longitude_by_period_preserving_angular_functions import Shear
from r938_construct_new_normal_moment_sources_and_a_positive_gauss_chart_on_the_whole_small_core_world import RetainedPosition
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import (
    FixedReciprocalClock,FrozenLapseField,PoseField,ForceLayout)
from r938_move_the_complete_small_core_image_with_two_hard_rim_cartesian_forcing import final_report
from r938_continue_the_saved_smaller_exact_core_with_all_interior_spatial_modes_and_a_new_outer_clock import restore_seed
from r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric import arrays,verify,plain
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import TAU,norm,archive

def guards(readings):
    data=[x[1] for x in readings]
    def peak(*keys):return max(row[k]['excess'] for row in data for k in keys)
    return np.array([peak('metric_upper','metric_lower'),peak('positive_curvature','negative_curvature'),
        peak('normal_balls'),peak('enclosing_radius')])

def work_layouts(field,cfg):
    ans=[];p=field.breaks
    for k,(nr,nu) in enumerate(cfg['ritz_working_layouts']):
        fractions=np.asarray((.2113248654051871,.5,.7886751345948129) if k==0 else (.1127016653792583,.3872983346207417,.8872983346207417))
        r=np.unique(np.r_[np.linspace(.00032,field.r0,11),np.linspace(field.r0,1,nr),p,
            (p[:-1,None]+np.diff(p)[:,None]*fractions).ravel(),.997,.9997,.99998])
        u=np.unique(np.r_[TAU*(np.arange(nu)+(.173,.617)[k])/nu,0,np.pi/2,np.pi,3*np.pi/2])
        ans.append(ForceLayout(field,r,u,cfg))
    return ans

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,released,core,selected,framefolder,transportfolder,periodicfolder,out=map(Path,sys.argv[2:11]);out.mkdir(exist_ok=True)
    inputs={'transport':transportfolder,'periodic':periodicfolder}
    started=time.perf_counter_ns();doc=dict(status='entered',new_frames=[],new_mix_steps=[],
        old_PDE=0,old_FFT=0,old_pose_search=0,old_normal_moment_fit=0,old_Green_integral=0,
        old_LP=0,old_amplitudes=0,new_metric_choices=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        verify(selected/cfg['selected_state']['name'],cfg['selected_state'])
        verify(framefolder/cfg['frame_definition']['name'],cfg['frame_definition'])
        for case in cfg['ritz_frames']:verify(inputs[case['folder']]/case['object']['name'],case['object'])
        original,metadata=restore_seed(cfg,shoulder,old,released,core,doc)
        state=arrays(selected/cfg['selected_state']['name'])
        g=FixedReciprocalClock(metadata['new_metric_windows'][cfg['take_profile']],state,cfg)
        parent=FrozenLapseField(original,g);restored=[]
        for f in cfg['selected_held']:
            verify(selected/f['name'],f);d=arrays(selected/f['name'])
            ir=np.arange(0,len(d['r']),17);iu=np.arange(0,len(d['u']),19)
            X=parent.jets(d['r'][ir],d['u'][iu],state['position_control']);G=positive_spectra(X,g.geometry(d['r'][ir])[0])
            rr=dict(position=float(np.max(norm(X[0]-d['xyz'][ir[:,None],iu[None,:]]))),
                Gram=float(np.max(abs(G['I']-d['gram'][ir[:,None],iu[None,:]]))),
                principal=float(np.max(abs(G['k']-d['principal'][ir[:,None],iu[None,:]]))))
            restored.append(rr)
            if max(rr.values())>2e-7:raise ValueError('The unforced complete parent has changed')
        doc.update(restoration_checks=restored,fixed_target=cfg['selected_state'],
            base_scope='The original complete f566 position on the retained59903 material is restored directly. Neither the 472943 Green profile nor the failed 472986 profile nor the later repaired primitive is added. The true complete receiver is translated to each explicit admitted height before the new Ritz fit.')
        save();best=None
        for number,case in enumerate(cfg['ritz_frames']):
            row=dict(index=number,label=case['label'],source=case['object'],pole=case['pole'],levels=[],actual_amplitudes=[])
            doc['new_frames'].append(row);save()
            loader={'branch':BranchTransport,'periodic':Shear}[case['kind']]
            frame=loader.load(framefolder/cfg['frame_definition']['name'],inputs[case['folder']]/case['object']['name'])
            if not (np.array_equal(frame.g.qcontrol,g.qcontrol) and np.array_equal(frame.g.jcontrol,g.jcontrol)
                    and np.array_equal(frame.g.co,g.co)):
                raise ValueError('The frame and complete spatial parent have different targets')
            posed=PoseField(parent,state['position_control'],np.eye(3),0.,np.asarray(case['pole']),cfg)
            current=RetainedPosition(posed,[])
            coarse=None;fine=None
            for level,(quadrature,angles) in enumerate(cfg['ritz_integration_levels']):
                profile,read=project_frame(current,frame,cfg,out,'complete-frame-ritz-'+case['label']+'-'+str(level),
                    quadrature,angles)
                row['levels'].append(read);save()
                if coarse is None:coarse=profile
                fine=profile
            row['coarse_fine_coefficient_max']=float(np.max(abs(fine.c-coarse.c)))
            field=RitzField(current,fine,cfg)
            bounds,bound_read=exact_direction_bounds(fine,g,field.groups)
            row['exact_direction_bounds']=bound_read;row['physical_columns_six_upper']=bounds;save()
            work=work_layouts(field,cfg);zero=np.zeros(field.n)
            initial=[L.assess(zero) for L in work];incoming=guards(initial);merit=max(v[0] for v in initial)
            row.update(initial=[v[1] for v in initial],initial_merit=merit,initial_separate_guards=incoming)
            candidate=(merit,zero.copy(),0.,[v[1] for v in initial])
            for amount in cfg['ritz_pure_amplitudes']:
                z=np.full(field.n,amount);trial=dict(amount=amount);row['actual_amplitudes'].append(trial);save()
                try:
                    values=[L.assess(z) for L in work];value=max(v[0] for v in values);guard=guards(values)
                    ok=bool(np.all(guard<=incoming+np.asarray(cfg['separate_guard_tolerances'])))
                    trial.update(regular=True,working=[v[1] for v in values],merit=value,separate_guards=guard,
                        full_guard_pass=ok,whole_displacement_six_upper=bounds@abs(z))
                    if ok and value<candidate[0]-cfg['actual_improvement']:
                        candidate=(value,z.copy(),amount,[v[1] for v in values])
                except (ValueError,np.linalg.LinAlgError) as e:trial.update(regular=False,error=str(e))
                save()
            value,z,amount,read=candidate
            row.update(selected_pure_amplitude=amount,selected_pure_merit=value)
            if best is None or value<best[0]:
                best=(value,field,z.copy(),work,number,row['levels'][-1]['object'],bounds)
            save()
        value,field,z,work,index,profile_object,bounds=best
        doc.update(selected_frame_index=index,selected_profile=profile_object);save()
        tested=False
        for step in range(cfg['ritz_mix_steps']):
            readings=[L.assess(z,True) for L in work];v=np.concatenate([x[2][0] for x in readings])
            J=np.vstack([x[2][1] for x in readings]);merit=max(x[0] for x in readings);incoming=guards(readings)
            n=field.n
            box=[(max(-cfg['ritz_coefficient_trust'],cfg['ritz_control_bounds'][0]-x),
                min(cfg['ritz_coefficient_trust'],cfg['ritz_control_bounds'][1]-x)) for x in z]+[(0.,None)]
            fit=linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[J,-np.ones(len(v))],b_ub=-v,bounds=box,method='highs')
            row=dict(index=step,status=fit.message,before=merit,trials=[])
            doc['new_mix_steps'].append(row);save()
            if not fit.success:break
            raw=fit.x[:-1];upper=bounds@abs(raw);limit=np.asarray(cfg['six_force_trust'])
            scale=min(1.,1/max(float(np.max(upper/limit)),1e-30));direction=scale*raw
            row.update(predicted=fit.x[-1],raw_exact_displacement_six_upper=upper,complete_six_scale=scale,
                direction=archive(out,'new-frame-ritz-direction-'+str(step),control=z,direction=direction))
            if not tested:
                err=[];mag=[];eps=1e-6
                for L in work:
                    X,G,_=L.values(z);ids=np.unique(np.linspace(0,L.size-1,23,dtype=int))
                    _,_,plus=L.values(z+eps*direction);_,_,minus=L.values(z-eps*direction)
                    for kind in range(5):
                        fd=(plus[kind].ravel()[ids]-minus[kind].ravel()[ids])/(2*eps)
                        exact=L.shape_row(kind,ids,X,G)@direction
                        err.append(float(np.max(abs(fd-exact))));mag.append(float(np.max(abs(fd))))
                row['new_direction_derivative_check']=dict(error=err,magnitude=mag)
                if max(err)>2e-5*(1+max(mag)):raise ValueError('The new Ritz complete-space derivative is inconsistent')
                tested=True
            candidate=(merit,z.copy(),0.)
            for amount in cfg['ritz_mix_amplitudes']:
                trial=dict(amount=amount);row['trials'].append(trial)
                try:
                    q=z+amount*direction;values=[L.assess(q) for L in work];value=max(v[0] for v in values);guard=guards(values)
                    ok=bool(np.all(guard<=incoming+np.asarray(cfg['separate_guard_tolerances'])))
                    trial.update(regular=True,working=[v[1] for v in values],merit=value,separate_guards=guard,full_guard_pass=ok)
                    if ok and value<candidate[0]-cfg['actual_improvement']:candidate=(value,q.copy(),amount)
                except (ValueError,np.linalg.LinAlgError) as e:trial.update(regular=False,error=str(e))
                save()
            value,z,amount=candidate;row.update(after=value,selected_amount=amount);save()
            if amount==0:
                row['stop']='All amplitudes of this unchanged Ritz direction were rejected. No identical next LP is run.'
                save();break
        doc['selected']=archive(out,'selected-complete-registered-frame-ritz-world',
            control=z,pole=field.pole,O=field.posed.O,material_phase=np.array(field.posed.omega),
            profile_sha256=np.array(profile_object['sha256']),source_position_control=state['position_control'],
            fixed_target_sha256=np.array(cfg['selected_state']['sha256']))
        doc['final_working']=[L.assess(z)[1] for L in work]
        doc['final']=final_report(field,z,cfg,out)
        doc['status']='complete_full_registered_frame_ritz_positions_on_one_fixed_material'
        doc['scope']='Two paid full N/U definitions generate new actual Cartesian positions through independent radial/Fourier variational solves. The whole original high angular complement, shoulder, posed core and both complete homogeneous end jets are retained. Finite source energy, numerical quadrature differences, exact displacement derivative bounds, actual metric/shape readings and ordered-pair upper reach obstructions are reported separately. No static thick carrier or family is claimed.'
    finally:
        save()
        print('FRAME_RITZ_RESULT',json.dumps(plain({k:v for k,v in doc.items() if k not in ('new_frames','new_mix_steps')}),allow_nan=False),flush=True)
        for row in doc['new_frames']:print('FRAME_RITZ_FRAME',json.dumps(plain(row),allow_nan=False),flush=True)
        for row in doc['new_mix_steps']:print('FRAME_RITZ_STEP',json.dumps(plain(row),allow_nan=False),flush=True)

if __name__=='__main__':main()
