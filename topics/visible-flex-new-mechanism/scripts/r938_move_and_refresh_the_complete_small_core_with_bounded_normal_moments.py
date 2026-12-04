"""Move a complete retained position using newly fitted normal moments and refreshed actual normals."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r938_construct_new_normal_moment_sources_and_a_positive_gauss_chart_on_the_whole_small_core_world import (
    BoundedMomentFit,reconstruct_delta,NormalMomentField,restore_paid_force)
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import FixedReciprocalClock,FrozenLapseField
from r938_move_the_complete_small_core_image_with_two_hard_rim_cartesian_forcing import working,final_report
from r938_continue_the_saved_smaller_exact_core_with_all_interior_spatial_modes_and_a_new_outer_clock import restore_seed
from r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric import arrays,verify,plain
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import TAU,norm,archive

def guard_values(reads):
    data=[v[1] if isinstance(v,tuple) else v for v in reads]
    def peak(*keys):return max(d[k]['excess'] for d in data for k in keys)
    return np.array([peak('metric_upper','metric_lower'),
        peak('positive_curvature','negative_curvature'),
        peak('normal_balls'),peak('enclosing_radius')])

def accepted(reads,incoming,baseline_merit,cfg):
    values=guard_values(reads);merit=max(v[0] for v in reads)
    ok=np.all(values<=incoming+np.asarray(cfg['separate_guard_tolerances']))
    return bool(ok and merit<baseline_merit-cfg['actual_improvement']),values,merit

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,released,core,selected,paid,out=map(Path,sys.argv[2:9]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',stages=[],old_PDE=0,old_FFT=0,old_pose_search=0,
        old_source_fit=0,old_LP=0,old_amplitudes=0,new_scalar_target_choices=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        verify(selected/cfg['selected_state']['name'],cfg['selected_state'])
        for f in cfg['paid_force_objects']:verify(paid/f['name'],f)
        original,metadata=restore_seed(cfg,shoulder,old,released,core,doc)
        state=arrays(selected/cfg['selected_state']['name'])
        g=FixedReciprocalClock(metadata['new_metric_windows'][cfg['take_profile']],state,cfg)
        parent=FrozenLapseField(original,g)
        force=arrays(paid/cfg['paid_force_profile']['name']);control=arrays(paid/cfg['paid_force_control']['name'])
        current=restore_paid_force(parent,state['position_control'],force,control,cfg)
        checks=[]
        for f in cfg['paid_force_held']:
            d=arrays(paid/f['name']);ir=np.arange(0,len(d['r']),17);iu=np.arange(0,len(d['u']),19)
            X=current.base(d['r'][ir],d['u'][iu]);G=positive_spectra(X,g.geometry(d['r'][ir])[0])
            check=dict(position=float(np.max(norm(X[0]-d['xyz'][ir[:,None],iu[None,:]]))),
                gram=float(np.max(abs(G['I']-d['gram'][ir[:,None],iu[None,:]]))),
                principal=float(np.max(abs(G['k']-d['principal'][ir[:,None],iu[None,:]]))))
            checks.append(check)
            if max(check.values())>2e-7:raise ValueError('Direct profile collapse did not restore the paid full position')
        doc.update(restoration_checks=checks,fixed_target=cfg['selected_state'],
            restore_scope='Read the old world coefficients and the paid full low-mode force polynomials directly. No boundary FFT, old pose, source fit, LP or force amplitude is replayed.')
        save()
        final_field=None;final_z=None
        for stage in range(cfg['normal_moment_stages']):
            row=dict(index=stage,new_sources=[],new_amplitudes=[],new_LP_steps=[])
            doc['stages'].append(row);save();profiles=[]
            for kind,tangent in cfg['normal_source_cases']:
                item=dict(kind=kind,tangent_width=tangent);row['new_sources'].append(item);save()
                try:
                    fit=BoundedMomentFit(current,cfg,kind,tangent,stage);item['fit']=fit.read
                    item['dual']=archive(out,'normal-source-dual-'+str(stage)+'-'+str(len(profiles)),
                        theta=fit.theta,frame=fit.direction.frame,r=fit.C.r,y=fit.C.y,mass=fit.C.mass)
                    save()
                    profile,read=reconstruct_delta(fit,cfg,out,'normal-source-position-'+str(stage)+'-'+str(len(profiles)))
                    item['construction']=read
                    if read['maximum_endpoint_clamp']>cfg['reconstruction_end_tolerance']:
                        raise ValueError('The new reconstructed source misses a homogeneous endpoint')
                    profiles.append(profile)
                except (ValueError,np.linalg.LinAlgError) as e:item.update(status='candidate_source_failed',error=str(e))
                save()
            if not profiles:
                row['status']='all_new_source_cases_failed';save();break
            field=NormalMomentField(current,profiles,cfg);work=working(field,cfg);z=np.zeros(field.n)
            baseline=[L.assess(z) for L in work];incoming=guard_values(baseline);merit=max(v[0] for v in baseline)
            row.update(initial_working=[v[1] for v in baseline],incoming_separate_guards=incoming,initial_merit=merit)
            r=np.unique(np.r_[np.linspace(field.r0,1,cfg['force_trust_layout'][0]),field.breaks,
                (field.breaks[:-1]+field.breaks[1:])/2])
            u=TAU*(np.arange(cfg['force_trust_layout'][1])+.431)/cfg['force_trust_layout'][1]
            factors=field.factors(r,u);limits=np.asarray(cfg['six_force_trust'])
            best=(merit,z.copy(),None,None)
            for family in range(len(profiles)):
                direction=np.zeros(field.n);direction[family*len(field.groups):(family+1)*len(field.groups)]=1.
                effects=np.einsum('arucj,j->aruc',factors,direction,optimize=True)
                peak=np.max(norm(effects),axis=(1,2));scale=min(1.,1/max(float(np.max(peak/limits)),1e-30))
                for amount in cfg['normal_source_amplitudes']:
                    q=amount*scale*direction
                    trial=dict(family=family,amount=amount,full_six_scale=scale,raw_six_peak=peak)
                    try:
                        reads=[L.assess(q) for L in work];ok,guards,value=accepted(reads,incoming,merit,cfg)
                        trial.update(regular=True,guard_pass=ok,guards=guards,merit=value,working=[v[1] for v in reads])
                        if ok and value<best[0]:best=(value,q.copy(),family,amount)
                    except (ValueError,np.linalg.LinAlgError) as e:trial.update(regular=False,error=str(e))
                    row['new_amplitudes'].append(trial);save()
            merit,z,family,amount=best
            row['selected_pure_source']=dict(family=family,amount=amount,merit=merit)
            save();checked=False
            for step in range(cfg['normal_mix_steps']):
                readings=[L.assess(z,True) for L in work]
                v=np.concatenate([a[2][0] for a in readings]);J=np.vstack([a[2][1] for a in readings])
                bounds=[(max(-cfg['force_coefficient_trust'],cfg['force_control_bounds'][0]-x),
                    min(cfg['force_coefficient_trust'],cfg['force_control_bounds'][1]-x)) for x in z]+[(0,None)]
                res=linprog(np.r_[np.zeros(field.n),1.],A_ub=np.c_[J,-np.ones(len(v))],b_ub=-v,bounds=bounds,method='highs')
                rec=dict(index=step,status=res.message,before=merit,trials=[]);row['new_LP_steps'].append(rec);save()
                if not res.success:break
                raw=res.x[:-1];effects=np.einsum('arucj,j->aruc',factors,raw,optimize=True)
                peak=np.max(norm(effects),axis=(1,2));scale=min(1.,1/max(float(np.max(peak/limits)),1e-30))
                dz=scale*raw
                rec.update(raw_six_peak=peak,full_six_scale=scale,predicted=res.x[-1],
                    object=archive(out,'normal-source-new-direction-'+str(stage)+'-'+str(step),control=z,direction=dz))
                if not checked:
                    errors=[];magnitudes=[];eps=1e-6
                    for L in work:
                        X,G,_=L.values(z);ids=np.unique(np.linspace(0,L.size-1,29,dtype=int))
                        _,_,plus=L.values(z+eps*dz);_,_,minus=L.values(z-eps*dz)
                        for kind in (0,1,2,3,4):
                            fd=(plus[kind].ravel()[ids]-minus[kind].ravel()[ids])/(2*eps)
                            exact=L.shape_row(kind,ids,X,G)@dz
                            errors.append(float(np.max(abs(fd-exact))));magnitudes.append(float(np.max(abs(fd))))
                    rec['new_derivative_check']=dict(errors=errors,magnitudes=magnitudes)
                    if max(errors)>1e-4*(1+max(magnitudes)):raise ValueError('New moment-position derivatives disagree with the physical direction')
                    checked=True
                candidate=(merit,z.copy(),0.)
                for amplitude in cfg['force_step_amplitudes']:
                    q=z+amplitude*dz;trial=dict(amount=amplitude)
                    try:
                        reads=[L.assess(q) for L in work];ok,guards,value=accepted(reads,incoming,merit,cfg)
                        trial.update(regular=True,guard_pass=ok,merit=value,guards=guards,working=[a[1] for a in reads])
                        if ok and value<candidate[0]:candidate=(value,q.copy(),amplitude)
                    except (ValueError,np.linalg.LinAlgError) as e:trial.update(regular=False,error=str(e))
                    rec['trials'].append(trial);save()
                merit,z,amount=candidate;rec.update(after=merit,selected_amount=amount,
                    state=archive(out,'normal-source-control-'+str(stage)+'-'+str(step),control=z))
                save()
                if amount==0:
                    rec['stop']='Every actual amplitude of this unchanged direction was rejected; no identical LP is repeated.'
                    save();break
            row['selected']=archive(out,'normal-moment-complete-stage-'+str(stage),
                r=field.breaks,profiles=np.stack([p.c for p in field.profiles]),control=z)
            row['final_working']=[L.assess(z)[1] for L in work]
            row['accepted_any_change']=bool(np.max(abs(z))>0);row['status']='actual_stage_complete'
            final_field=field;final_z=z.copy();save()
            if not row['accepted_any_change']:break
            current=field.retain(z)
            # A later stage computes a genuinely new normal field of this new whole position.
        if final_field is None:raise ValueError('No complete new source-position family was constructed')
        doc['final']=final_report(final_field,final_z,cfg,out)
        doc['final_state']=doc['stages'][-1]['selected']
        doc['status']='complete_new_normal_moment_positions_on_the_same_reciprocal_metric'
        doc['scope']='All finite force fits, negative and positive target-curvature charts, endpoint corrections, full physical directions, rejected amplitudes and restored shapes are distinguished. Current actual normals are refreshed after accepted positions. Correct Gauss density of the unmixed proposed chart does not establish the produced position, transition Gauss density, full tube, or fixed-metric isometry. Full original high modes and all hard pieces are retained.'
    finally:
        save()
        print('NORMAL_MOMENT_RESULT',json.dumps(plain({k:v for k,v in doc.items() if k!='stages'}),allow_nan=False),flush=True)
        for r in doc['stages']:print('NORMAL_MOMENT_STAGE',json.dumps(plain(r),allow_nan=False),flush=True)
if __name__=='__main__':main()
