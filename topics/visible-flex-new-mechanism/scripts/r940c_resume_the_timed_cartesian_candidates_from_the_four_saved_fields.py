"""Resume the untested C24 space-time neighbourhoods from four archived physical coefficient arrays."""
import argparse,json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter_ns
import numpy as np

from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import (
    ID,SCIENCE,STACK,listify,measured,current,Meridian,BaseRules,GreenReturn,ForceParent,StrongReturn,Correction,
    Gallery,site,keys,RULES,NEW,signed_moves,normal_fields,common_value_modes,pose_knots,RegisteredReference,
    shear_proposals,pooled_diameters,small_with_windings,observe_floor,keeps_earned,union_view,MODES,
    metric_and_material_union,score,useful,held_material_record,conditional_material)
from r940c_exact_material_galleries_for_the_four_returned_spacetime_fields import union_labels,restore_active,wave_slices


def main(orig,child,screw,disk,shoulder,boost,green,force,strong,partial,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(parent=46558820235,original_partial_strong_run=46543301636,fixed_metric=ID,complete=False,proposals=[],full=[],updates=[],
        continuous_metric_verified=False,continuous_material_verified=False,reach_verified=False,
        positive_unlabelled_rigid_gap_verified=False)
    run_clock={}
    def save():
        start=perf_counter_ns();frame=STACK[-1] if STACK else None
        try:
            st['science']=SCIENCE
            settled=sum(x['exclusive_ns'] for x in SCIENCE.values())
            open_ns=max(0,start-run_clock['start']-frame[0]) if frame is not None and frame is run_clock.get('frame') else 0
            st['settled_exclusive_scientific_ns']=settled
            st['open_outer_exclusive_ns_at_checkpoint']=open_ns
            st['exclusive_scientific_ns']=settled+open_ns
            f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
            f=out/'field.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'timed-hermite-positions.npz')
        finally:
            if frame is not None:frame[0]+=perf_counter_ns()-start
    try:
        source_arrays=next(partial.rglob('timed-hermite-positions.npz'))
        prior=json.loads(source_arrays.with_name('summary.json').read_text())
        if (prior['parent']!=46558820235 or prior['fixed_metric']!=ID or prior['complete'] or prior['updates'] or
            prior['stage']!='four physical Cartesian jet requests solved' or len(prior['seed_fields'])!=4):
            raise ValueError('the received partial is not the four saved C24 fields')
        with np.load(source_arrays,allow_pickle=False) as saved:
            arrays.update({k:saved[k] for k in ('sites','times','field_0','field_1','field_2','field_3')})
        st.update(previous_partial_run=46578465338,previous_partial_science_ns=prior['exclusive_scientific_ns'],
                  previous_partial_stage=prior['stage'],original_two_rules_before_new_physical_fields=prior['original_two_rules_before_new_physical_fields'],
                  training_pooled_initial_diameter=prior['training_pooled_initial_diameter'],seed_fields=prior['seed_fields'],
                  active_nodes=prior['active_nodes'],active_contacts=prior['active_contacts'],active_signed_chords=prior['active_signed_chords'])
        hp=next(strong.rglob('true-tangential-force.npz'));hs=json.loads(hp.with_name('summary.json').read_text())
        if not hs['complete'] or hs['parent']!=46532535492 or hs.get('resumed_partial_run')!=46543301636 or hs['fixed_metric']!=ID:
            raise ValueError('wrong completed continuation of the marked strong-force field')
        with np.load(hp,allow_pickle=False) as z:qold=z['accepted'] if hs['updates'] else None
        fp=next(force.rglob('normal-force-position.npz'));fr=json.loads(fp.with_name('summary.json').read_text())
        gp=next(green.rglob('whole-sphere-green.npz'));gr=json.loads(gp.with_name('summary.json').read_text())
        if not fr['complete'] or not gr['complete'] or gr['updates'] or fr['fixed_metric']!=ID:raise ValueError('physical parent mismatch')
        retained=None;gain=0.
        if fr['updates']:
            v=fr['updates'][0];gain=v['step']
            with np.load(fp,allow_pickle=False) as z:retained=z[f"profile_{v['index']}"]
        base=json.loads(next(shoulder.rglob('summary.json')).read_text())
        with np.load(next(boost.rglob('boosts.npz')),allow_pickle=False) as z:previous={k:z[k] for k in z.files}
        @measured('R940C_exclusive_remaining_timed_jet_scientific_work_including_all_nonnodal_gallery_candidates')
        def compute(directory):
            run_clock.update(start=perf_counter_ns(),frame=STACK[-1])
            mer=Meridian();w,*_=current(orig,child,screw,disk,mer);hot=union_labels(prior)
            cp=[(keys(a),keys(b),int(c)) for a,b,c in prior['ordered_pairs']]
            dp=[keys(v) for v in prior['diameter_labels']];D=float(prior['old_D'])
            st.update(physical_parent_count=hs['physical_parent_count']+len(hs['updates']),material_sites=hot,
                      ordered_pairs=cp,diameter_labels=dp,old_D=D)
            raw_rules=BaseRules(w,hot,base,previous,directory)
            st['reused_original_rules_in_this_job']=raw_rules.reused
            def mesh(rule):
                n,k,off,_=rule;raw=raw_rules.build(n,k,off)
                b=ForceParent(GreenReturn(raw,mer,gr['basis_degree'],None,0.),mer,fr['basis_degree'],retained,gain)
                d=Correction(StrongReturn(b,mer,hs['centres'],qold),mer)
                d.hot=np.array([site(d.names,d.material,v) for v in hot],int)
                d.oldpair=np.array([site(d.names,d.material,v) for v in dp],int)
                d.contact=[(site(d.names,d.material,i),site(d.names,d.material,j),s) for i,j,s in cp]
                found=float(np.linalg.norm(np.diff(d.base(d.oldpair,0)[:,0],axis=0)))
                if abs(found-D)>1.e-8:raise ArithmeticError('true old diameter endpoints lost')
                d.old_d=found;d.located=True;return d
            zero=np.zeros(1);tids=(0,6);train=[mesh(RULES[i]) for i in tids]
            # The original phase tables were temporary. One extended table serves the pending galleries,
            # wave requests, rigid pose fit and the first full measurement on this same enlarged grid.
            train[1].prepare_parent(RULES[6][3])
            active,rules,recovered=restore_active(train[1],train,prior,arrays)
            st['actual_recovery']=recovered
            st['stage']='four original fields resumed on the union of their true source labels';save()
            offers=[];outcomes=[]
            for index in (0,2):
                kernel,coef,info=rules[index];gal=Gallery(train[1],active,kernel,coef)
                modes,norms=active.split_requests(kernel,info);extra,rep=gal.mix(kernel,modes,norms,info['nominal_RKHS_norm_budget'])
                if extra is not None:
                    actual_norm=float(np.sum(extra.reshape(-1,3)*(kernel.matrix@extra.reshape(-1,3))))
                    a=kernel.width**-2;B=np.sqrt(max(0.,actual_norm));m1=np.sqrt(a);m2=np.sqrt(a+3*a*a);m3=np.sqrt(a+15*a*a+15*a**3)
                    enriched=dict(spatial_width=kernel.width,periodic_time_width=kernel.clock,exactly_fixed_initial_body=kernel.fixed_initial,
                        norm_squared=actual_norm,physical_neighborhood_program=rep,derivative_norm_model=[B,B*m1,B*m2],
                        spatial_Hessian_variation_rate=B*(4.5*m3+2*m1/3),time_Hessian_variation_rate=B*m2/kernel.clock)
                    rules.append((kernel,extra,enriched))
                    arrays[f'field_{len(rules)-1}']=extra;st.setdefault('seed_cone_models',[]).append(enriched);save()
            # New physical proposals on the very same broad repair. Each uses a common kernel norm for both material endpoints.
            kernel,base_curve,initial=rules[2]
            for budget in (.12*active.D,.40*active.D):
                actual=signed_moves(active,kernel,base_curve,active.D,budget)
                if actual:
                    extra,info=actual[0];a=kernel.width**-2;B=np.sqrt(max(0.,info['full_RKHS_norm_squared']))
                    m1=np.sqrt(a);m2=np.sqrt(a+3*a*a);m3=np.sqrt(a+15*a*a+15*a**3)
                    rules.append((kernel,extra,dict(spatial_width=kernel.width,periodic_time_width=kernel.clock,
                        exactly_fixed_initial_body=kernel.fixed_initial,norm_squared=info['full_RKHS_norm_squared'],
                        two_physical_endpoint_moment=info,derivative_norm_model=[B,B*m1,B*m2],
                        spatial_Hessian_variation_rate=B*(4.5*m3+2*m1/3),time_Hessian_variation_rate=B*m2/kernel.clock)))
            wave_rules,wave_reports=normal_fields(train[1],wave_slices(train[1],active.D,RULES[6][3]),active.D)
            together=common_value_modes(wave_rules,kernel,base_curve,.58*active.D)
            if together is not None:
                vk,modes,norms,fit=together
                gallery=Gallery(train[1],active,vk,modes[0])
                mixed,rep=gallery.mix(vk,modes,norms,.58*active.D)
                if mixed is not None:
                    rr=dict(kind='joint physical normal waves and a broad shoulder repair',fit_of_broad_repair=fit,
                        source_norms=norms,actual_neighborhood_program=rep,
                        norm_squared=float(np.sum(mixed[:,0]*(vk.matrix@mixed[:,0]))),
                        exactly_fixed_initial_body=False,spatial_width=vk.width,periodic_time_width=vk.clock)
                    wave_rules.append((vk,mixed,rr));wave_reports.append(rr)
            rules.extend(wave_rules)
            knots,rot,trans,logs,pose_data=pose_knots(train[1],active.D)
            arrays.update(reference_pose_angles=knots,reference_pose_rotations=rot,reference_pose_translations=trans,
                          reference_pose_log_increments=logs)
            st['reference_pose_knots_and_actual_residuals']=pose_data
            repair,repair_co,_=rules[2]
            for locked in (False,True):
                op=RegisteredReference(knots,rot,trans,logs,locked,repair,repair_co)
                pure=np.eye(len(op.names))[0]
                data=dict(kind='registered whole fixed reference plus optional measured broad repair',
                          actual_reference_P1_P2='analytic sphere six, material chart and one proper spatial pose per time',
                          rotations_and_translations='persisted closing relative logs and globally C2 quintic phase interpolation',
                          broad_repair_field=2,exactly_fixed_initial_body=locked,actual_weight_functions=op.names,
                          phase_weight='(1-cos(beta))/2' if locked else '1')
                rules.append((op,pure,dict(data,whole_reference_coefficients=pure)))
                gal=Gallery(train[1],active,op,pure)
                proposal,report=gal.mix(op,np.eye(len(op.names)),np.ones(len(op.names)),1.)
                if proposal is not None:
                    rules.append((op,proposal,dict(data,whole_reference_coefficients=proposal,neighborhood_program=report)))
            rules.extend(shear_proposals(active))
            st['unusable_individual_transverse_proposals']=active.transverse_rejected
            st['widths_and_curvatures_of_the_sampled_moving_physical_wave_supports']=wave_reports
            st['stage']='all physical direction families constructed'
            for i,(_,co,_) in enumerate(rules):arrays[f'field_{i}']=co
            save()
            for i,(kernel,coef,info) in enumerate(rules):
                arrays[f'field_{i}']=coef
                if getattr(kernel,'finite_composition',False):
                    arrays[f'transverse_world_layers_{i}']=kernel.serial()
                elif hasattr(kernel,'physical_delta'):
                    arrays[f'broad_repair_for_reference_{i}']=kernel.recovery
                arrays[f'kernel_sphere_{i}']=np.array([c[0] for c in kernel.centres])
                arrays[f'kernel_phase_{i}']=kernel.phases
                gal=Gallery(train[1],active,kernel,coef);before=gal.read(0.)
                row=dict(index=i,interpolation=info,neighborhood_label_counts=gal.sizes,baseline=before,trial=[])
                # A true composition uses gain one; damping already occurs inside each physical factor.
                gains=(1.,) if getattr(kernel,'finite_composition',False) else (.001,.004,.016,.06,.20,.55,1.,-.025)
                for s in gains:
                    g=gal.read(s);row['trial'].append((s,g))
                    if np.isfinite([g[z] for z in ('eta','curvature','ball','ratio')]).all() and (before['curvature']>1. or g['curvature']<=1.) and (before['ball']>1.e-8 or g['ball']<=1.e-8):
                        offers.append((score(g)-score(before),i,s))
                st['stage']='actual spatial and temporal neighborhoods on the original bodies';st['proposals'].append(row);outcomes.append((kernel,coef));save()
            offers.sort();ranked=[]
            for delta,i,s in offers:
                if all(k!=i for k,_ in ranked):ranked.append((i,s))
            def family(i):
                kernel=outcomes[i][0]
                if getattr(kernel,'finite_composition',False):return 'ambient_shear'
                if hasattr(kernel,'physical_delta'):return 'whole_reference'
                if type(kernel).__name__=='ValueKernel':return 'moving_wave'
                return 'timed_hermite'
            # Evaluate a complete candidate from every available construction before spending the run on similar widths.
            selected=[]
            for kind in ('ambient_shear','whole_reference','moving_wave','timed_hermite'):
                pair=next((key for key in ranked if family(key[0])==kind),None)
                if pair is not None:selected.append(pair)
            for key in ranked:
                if len(selected)>=5:break
                if key not in selected:selected.append(key)
            st['shortlist']=selected;st['ranked_gallery_without_full_measurement']=[k for k in ranked if k not in selected];save()
            survivors=list(selected);res={k:[] for k in selected}
            common=pooled_diameters(mesh,(*RULES,NEW),selected,outcomes,dict(zip(tids,train,strict=True)))
            st['initial_pooled_diameters']=[dict(choice=key,D=v[0],labels=v[1]) for key,v in common.items()]
            parent={}
            for j in (6,0,5,1,3,2,4):
                # Unchanged physical parent remains a new, fully relabelled candidate when every spatial trial has failed.
                if j in tids:d=train[tids.index(j)]
                else:d=mesh(RULES[j])
                parent[j]=small_with_windings(observe_floor(d,zero,RULES[j][3],True,common[None][0]))
                st['measured_parent_on_augmented_grids']=[(k,parent[k]) for k in sorted(parent)]
                save();keep=[]
                for key in survivors:
                    i,s=key;d.set(*outcomes[i]);r=small_with_windings(observe_floor(d,np.array([s]),RULES[j][3],True,common[key][0]))
                    res[key].append((j,r));ok=keeps_earned(r,parent[j])
                    st['full'].append(dict(index=i,gain=s,grid=j,measure=r,kept_earned_physical_bounds=bool(ok)))
                    if ok:keep.append(key)
                    save()
                survivors=keep;st.setdefault('batched_time_kernel_literal_comparisons',[]).append((j,d.kernel_comparisons))
                d.discard_tables();save()
            st['measured_parent_on_augmented_grids']=[(j,parent[j]) for j in sorted(parent)]
            st['unrequested_grids_after_all_rejections']=[j for j in range(len(RULES)) if j not in parent]
            best=None;chosen_winding=0
            orig_union=union_view(parent.values(),common[None][0]);st['parent_union']=orig_union;st['sampled_unions']=[]
            for key in [None,*survivors]:
                readings=parent.values() if key is None else [r for j,r in res[key]]
                for winding in (0,*MODES):
                    if key is None and winding==0:continue
                    candidate=metric_and_material_union(readings,common[key][0],winding)
                    change=score(candidate)-score(orig_union)
                    ok=useful(candidate,orig_union) and keeps_earned(candidate,orig_union)
                    st['sampled_unions'].append(dict(choice=key,winding=winding,measure=candidate,passed=bool(ok)))
                    if ok and (best is None or change<best[0]):best=(change,key);chosen_winding=winding
            held=mesh(NEW)
            if best is None or best[1] is None:q=zero;floor=common[None][0]
            else:
                i,s=best[1];q=np.array([s]);held.set(*outcomes[i]);arrays['accepted']=outcomes[i][1]
                floor=common[(i,s)][0];st['updates']=[dict(index=i,gain=s,spatial=True,material=False,
                    fixed_initial_shape=outcomes[i][0].fixed_initial,physical_kernel_width=outcomes[i][0].width,
                    periodic_kernel_width=outcomes[i][0].clock,accepted_basis_sphere_key=f'kernel_sphere_{i}',
                    accepted_basis_time_key=f'kernel_phase_{i}',field_definition=rules[i][2],
                    bulk_reference_keys=(['reference_pose_angles','reference_pose_rotations','reference_pose_translations',
                        'reference_pose_log_increments',f'broad_repair_for_reference_{i}']
                        if hasattr(outcomes[i][0],'recovery') else []),
                    transverse_world_layer_key=f'transverse_world_layers_{i}' if getattr(outcomes[i][0],'finite_composition',False) else None,
                    observations=[r for j,r in sorted(res[(i,s)])])]
            held_record=observe_floor(held,q,NEW[3],True,floor)
            st['held_out_before_material_rotation']=small_with_windings(held_record)
            held_material=held_material_record(held,q,held_record,chosen_winding)
            st['chosen_material_winding']=int(chosen_winding)
            st['accepted_material_updates']=int(chosen_winding!=0)
            st['selected_material_family']='physical_state(beta, radial, azimuth + winding * beta)'
            st['positive_unlabelled_rigid_gap_verified']=False
            st['held_out']=small_with_windings(held_record)
            if chosen_winding:
                ww=held_material['selected_winding_held_out']
                st['held_out'].update(eta=ww['eta'],metric_location=ww['eta_storage_label'],
                    metric_material_label=ww['eta_label'],metric_winding=chosen_winding,lower=ww['lower'],
                    upper=ww['finite_upper_on_same_labels'],ratio=ww['lower']/held_record['D'])
            st['reference_meridian_conditional_material_witness']=conditional_material(held,q,held_material)
            st['reference_meridian_conditional_material_witness']['winding']=chosen_winding
            st['held_kernel_comparisons']=held.kernel_comparisons;held.discard_tables();st['complete']=True
        with TemporaryDirectory(prefix='r940c-registered-base-') as scratch:compute(scratch)
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('parent','physical_parent_count','complete','error','updates','chosen_material_winding','accepted_material_updates','held_out','exclusive_scientific_ns')},
                               default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('orig','child','screw','disk','shoulder','boost','green','force','strong','partial','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.orig,a.child,a.screw,a.disk,a.shoulder,a.boost,a.green,a.force,a.strong,a.partial,a.out)
