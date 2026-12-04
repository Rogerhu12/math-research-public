"""Compare complete held configurations and follow one additional actual period when the first one stays open."""
import json

import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_history_4f20805d import encoded,put


def configuration(left,right,sh,cp):
    """Both coefficient vectors use the same complete signed chart and constrained pose convention."""
    from contact_waist_4f20805d import SIGNS,rotate_z
    x0,d0,a=left;x1,d1,b=right
    check(x0.shape==x1.shape==(sh.size,) and d0.shape==d1.shape==(2,),'Different complete held charts')
    eps=64*np.finfo(float).eps
    la,lb=float(a['theta_deg']),float(b['theta_deg'])
    # The hand returns to its prescribed orientation after every integer full rotation.
    # Reduce the controls before the sine/cosine evaluation, and also retain their original values.
    angles=np.deg2rad(np.remainder([la,lb],360.))
    Q0,Q1=(rotate_z(np.eye(3),angle).T for angle in angles)
    points=[];magnitudes=[]
    for d,Q in ((d0,Q0),(d1,Q1)):
        centers=cp.rest_centers.copy();centers[:,1]+=SIGNS*d
        # World-fixed finger centers in the rotating driven-patch coordinates.
        points.append(centers@Q);magnitudes.append(np.linalg.norm(centers,axis=1))
    center_error=np.linalg.norm(points[1]-points[0],axis=1)
    rot_error=float(np.max(abs(Q1-Q0)))
    dx=x1-x0
    jets=sh.basis.apply(dx)
    jet_error=np.max(np.linalg.norm(jets,axis=-1),axis=(1,2))
    scale=np.maximum(1.,np.max(np.linalg.norm(sh.grid.y0,axis=-1),axis=(1,2)))
    coordinate_equal=bool(np.all(abs(dx)<=eps*np.maximum(1.,np.maximum(abs(x0),abs(x1)))))
    fingers_equal=bool(np.all(abs(d1-d0)<=eps*np.maximum(1.,np.maximum(abs(d0),abs(d1)))))
    pose_equal=bool(rot_error<=eps and np.all(center_error<=eps*np.maximum(1.,np.maximum(*magnitudes))))
    shape_equal=bool(np.all(jet_error<=eps*scale) and coordinate_equal)
    exact=bool(np.array_equal(x0,x1) and np.array_equal(d0,d1))
    return dict(left_index=a['index'],right_index=b['index'],left_x_sha256=raw(x0),right_x_sha256=raw(x1),
                left_finger_sha256=raw(d0),right_finger_sha256=raw(d1),controls_deg=[la,lb],
                same_stored_shape_and_fingers=exact,coordinate_max_abs=float(np.max(abs(dx))),
                coordinate_l2=float(np.linalg.norm(dx)),jet_order=['X','Xq','Xu','Xqq','Xqu','Xuu'],
                native_six_jet_max_vector_norm=jet_error.tolist(),native_reference_jet_scale=scale.tolist(),
                signed_natural_metric_difference_Nmm=float(.5*dx@(sh.reference_stiffness()@dx)),
                finger_travel_abs_mm=abs(d1-d0).tolist(),finger_centers_in_driven_frame_delta_mm=center_error.tolist(),
                relative_hand_rotation_entry_max_abs=rot_error,periodic_hand_pose_equal=pose_equal,
                complete_retained_shape_equal_at_arithmetic_resolution=shape_equal,
                complete_pose_shape_and_travel_closed=bool(pose_equal and fingers_equal and shape_equal),
                roundoff_factor_in_machine_eps=64,
                role='Full retained coefficients, six native material jets, both labeled finger centers/travel and the driven hand rotation decide duplicate configurations. Reduced scalar energies and harmonic amplitudes do not enter this decision.')


def select_releases(history,sh,cp,measured_repeat=None):
    ids=set(map(int,history.doc['nodes']))
    reasons={};aliases={};cache={}
    def source(i):
        if i not in cache:cache[i]=history.restore(i)
        return cache[i]
    def include(i,reason):
        for previous in reasons:
            if i==previous:reasons[i].append(reason);return
            a=source(previous)[2];b=source(i)[2]
            if not np.isclose(np.remainder(a['theta_deg']-b['theta_deg']+180.,360.)-180.,0.,rtol=0.,atol=1.e-12):continue
            tests=configuration(source(previous),source(i),sh,cp)
            if tests['complete_pose_shape_and_travel_closed']:
                aliases[str(i)]=dict(physical_release_parent=previous,reason=reason,full_configuration=tests)
                return
        reasons[i]=[reason]
    for i in (9,18,72):
        if i in ids:include(i,'original outward angle '+str(source(i)[2]['theta_deg']))
    complete=set(range(145))<=ids
    for first,last,label in ((0,144,'first'),(144,288,'second')):
        if not all(i in ids for i in range(first,last+1)):continue
        rows=range(first,last+1)
        maximum=max(rows,key=lambda i:source(i)[2]['actual']['total_potential_J'])
        minimum=min(rows,key=lambda i:source(i)[2]['actual']['amplitude_ratio'])
        include(maximum,label+' complete sampled cycle maximum potential')
        include(minimum,label+' complete sampled cycle minimum two-component amplitude')
        include(last,label+' actual returned zero-degree configuration')
    if complete and measured_repeat and measured_repeat['stage'].startswith('second continuation rejoined existing'):
        last=measured_repeat['last_actual_index']
        for field,order,which in (('total_potential_J',max,'maximum potential'),('amplitude_ratio',min,'minimum two-component amplitude')):
            key=lambda i:source(i)[2]['actual'][field]
            first=order(range(145),key=key);new=order(range(145,last+1),key=key)
            if order((first,new),key=key)==new:include(new,'measured second continuation changed the first-cycle '+which)
    return reasons,complete,aliases


def excursions(history,sh):
    saved=history.doc.get('cycle_excursions')
    if saved:return json.loads(history.bytes(saved))
    base,travel,first=history.restore(0)
    jets=np.zeros(6);coord=0.;finger=np.zeros(2);center_force=np.zeros(2);torque=0.
    for i in range(145):
        x,d,point=history.restore(i)
        u=sh.basis.apply(x-base)
        jets=np.maximum(jets,np.max(np.linalg.norm(u,axis=-1),axis=(1,2)))
        coord=max(coord,float(np.linalg.norm(x-base)))
        finger=np.maximum(finger,abs(d-travel))
        center_force=np.maximum(center_force,abs(np.asarray(point['actual']['finger_N'])-first['actual']['finger_N']))
        torque=max(torque,abs(point['actual']['drive_torque_Nm']-first['actual']['drive_torque_Nm']))
    s=dict(native_six_field_excursions=jets.tolist(),full_coefficient_excursion_l2=coord,
           per_finger_travel_mm=finger.tolist(),per_finger_force_N=center_force.tolist(),torque_Nm=torque,
           reference_index=0,observed_nodes=145,physical_model=history.model)
    history.doc['cycle_excursions']=history.obj(encoded(s),'.json');history.flush();return s


def numerical_join(history,first,other,sh,cp,control_at,fine,mixed,scale,qr,guard):
    """Establish an empirical same-branch resolution using the two actual fields and their own operators."""
    from scipy.linalg import qr as factor,solve_triangular
    from contact_loaded_tangent_4f20805d import visit
    from contact_source_path_select_4f20805d import POSITIVE
    from contact_source_predict_correct_4f20805d import source_comparison
    left,right=history.restore(first),history.restore(other)
    report=configuration(left,right,sh,cp);report['same_branch_at_numerical_resolution']=False
    if report['complete_pose_shape_and_travel_closed']:
        report.update(same_branch_at_numerical_resolution=True,decision='complete configuration agrees at arithmetic resolution');return report
    x0,d0,a=left;x1,d1,b=right
    ctrl=control_at(a['theta_deg'])
    rot_eps=64*np.finfo(float).eps
    if report['relative_hand_rotation_entry_max_abs']>rot_eps:
        report['decision']='different driven-hand orientation';return report
    # These measured cycle excursions cap a numerical identification of two nearby states.
    # They are separate from the adjacent-discretization relative-to-fine quantities.
    delta=np.r_[report['native_six_jet_max_vector_norm'],report['finger_travel_abs_mm'],
                abs(np.asarray(a['actual']['finger_N'])-b['actual']['finger_N']),
                abs(a['actual']['drive_torque_Nm']-b['actual']['drive_torque_Nm']),report['coordinate_l2']]
    size=np.r_[scale['native_six_field_excursions'],scale['per_finger_travel_mm'],
               scale['per_finger_force_N'],scale['torque_Nm'],scale['full_coefficient_excursion_l2']]
    cap=.02*size+rot_eps*np.maximum(1.,size)
    report['observed_excursion_check']=dict(delta=delta.tolist(),excursion=size.tolist(),within_two_percent=(delta<=cap).tolist(),
        order=['X','Xq','Xu','Xqq','Xqu','Xuu','finger travel plus','finger travel minus',
               'finger force plus','finger force minus','drive torque','complete coefficient L2'])
    if np.any(delta>cap):
        report['decision']='full field, hand travel or reactions differ on the measured excursion scale';return report
    if not (a['stable_on_fine_rule'] and b['stable_on_fine_rule']):
        report['decision']='no resolved stable endpoint on both actual fields';return report
    if 'factor' not in qr:qr['factor']=factor(ctrl.W,mode='economic',check_finite=False)
    Q,R=qr['factor'];diff=x1-x0
    step=solve_triangular(R,Q.T@diff,check_finite=False)
    check(np.linalg.norm(ctrl.W@step-diff)<=1.e-8*max(1.,np.linalg.norm(diff)), 'Unmatched signed allowed-coordinate displacement')
    if ctrl.soft:step=np.r_[step,d1-d0]
    separation=float(np.linalg.norm(step));report['complete_admissible_distance_l2']=separation
    # Both signed current gradients and the separately evaluated adjacent-rule derivative enter
    # a local linear resolution estimate. This is not a bound for all nonlinear fields between them.
    errors=[];active=[];radii=[]
    for i,x,d,row in ((first,x0,d0,a),(other,x1,d1,b)):
        name=history.doc['nodes'][str(i)]['selected']
        entry=history.candidates(i)[name][2]['entry'];proof=entry['spectrum']
        mat=proof.get('spectrum',proof.get('previous',{}))
        if row['selected_spectrum_classification'] not in POSITIVE:break
        ev=mat.get('active_side_lowest',mat.get('lambda_min'))
        cutoff=mat.get('tolerance')
        ref=mat.get('same_discrete_field_refinement',{})
        if ref.get('final_classification') in POSITIVE:ev=ref.get('lower_bound',ev)
        if ev is None or cutoff is None or ev<=cutoff:break
        g=entry.get('measured_gradient_resolution')
        if g is None:
            guard();_,gf,of=ctrl.read(fine,x,d);_,gm,om=ctrl.read(mixed,x,d)
            measures=source_comparison(om,of)
            comparable=not measures['above_two_percent'] and all(measures['items'][key]['coarse']==0 for key in measures['zero_fine_denominator'])
            g=dict(fine_l2=float(np.linalg.norm(gf)),adjacent_difference_l2=float(np.linalg.norm(gf-gm)),
                   fine_stationary=ctrl.allowed(of),adjacent_stationary=ctrl.allowed(om),adjacent_physical_comparison_resolved=comparable)
        if not (g['fine_stationary'] and g['adjacent_stationary'] and g.get('adjacent_physical_comparison_resolved',False)):break
        radius=(g['fine_l2']+g['adjacent_difference_l2'])/(ev-cutoff)
        radii.append(radius);errors.append(dict(index=i,measured=g,lowest_resolved=ev,tolerance=cutoff,
                                                estimated_local_coordinate_radius=radius))
        # The same material inequality is re-evaluated at the same actual control on both fields.
        active.append(visit(cp,x,ctrl.theta,d,ctrl.p.penalty,0.,None,guard=guard)[0])
    report['individual_resolution_estimates']=errors
    if len(radii)!=2:
        report['decision']='insufficient same-state force or curvature resolution';return report
    report['active_set_symmetric_difference']=len(active[0]^active[1])
    if active[0]!=active[1]:
        report['decision']='resolved contact material nodes differ';return report
    if separation>sum(radii)+rot_eps:
        report['decision']='complete allowed-coordinate difference exceeds measured local resolution';return report
    guard();mid_x=(x0+x1)*.5;mid_d=(d0+d1)*.5
    middle=ctrl.read(fine,mid_x,mid_d)[2]
    ma,ms=visit(cp,mid_x,ctrl.theta,mid_d,ctrl.p.penalty,0.,None,guard=guard)
    report['midpoint_same_control_check']=dict(projected_inf=middle['projected_inf'],projected_l2=middle['projected_l2'],
             proper_pose=middle['proper_pose'],constraint_residual=middle['constraint_residual'],
             same_active_nodes=ma==active[0],active_set_sha256=ms['active_set_sha256'])
    if ctrl.allowed(middle) and ma==active[0]:
        report.update(same_branch_at_numerical_resolution=True,
            decision='resolved-positive endpoints and an independently evaluated stationary intervening field are indistinguishable at the measured local force and full-field resolution')
    else:report['decision']='intervening full-field force or contact set distinguishes the two endpoints'
    return report

def repeat(history,sh,cp,control_at,mixed,fine,known,native,nx,nd,embed_native,native_id,guard):
    from contact_source_path_select_4f20805d import advance
    path=history.out/'source_cycle_closure.json'
    out=dict(schema='q151-held-full-configuration-cycle-comparison-v1',second_new_transitions=0,
             second_exact_transition_replays=0,second_restored_transitions=0)
    def flush():put(path,encoded(out))
    if not all(str(i) in history.doc['nodes'] for i in range(145)):
        out['stage']='first sampled cycle incomplete';flush();return out
    scale=excursions(history,sh);qr={}
    first=numerical_join(history,0,144,sh,cp,control_at,fine,mixed,scale,qr,guard)
    first_rows=[history.restore(i)[2] for i in range(145)]
    out.update(first_cycle_closure=first,first_cycle_excursions=scale,
               all_first_sampled_steps_stable=all(k['stable_on_fine_rule'] for k in first_rows),
               all_first_steps_continued_from_source_predecessor=all(k['selected_seed']=='source_predecessor' for k in first_rows))
    if first['same_branch_at_numerical_resolution']:
        out['stage']='first complete configuration closed';out['additional_cycle_required']=False;flush();return out
    out.update(stage='continuing second cycle from actual first terminal',additional_cycle_required=True,
               second_start_index=144,second_start_endpoint=history.restore(144)[2]['endpoint'])
    flush()
    previous=history.restore(144);aggregate={};work=0.;stable=bool(previous[2]['stable_on_fine_rule']);chronological=True
    for j in range(1,145):
        guard();i=144+j
        if str(i) in history.doc['nodes']:
            result=history.restore(i);out['second_restored_transitions']+=1
        else:
            source_node=history.doc['nodes'][str(j)]
            prior=json.loads(history.bytes(source_node['detail']))
            first_candidates=history.candidates(j)
            px,pd,pr=previous
            row=native['states'][j];angle=row['theta_deg'];ctrl=control_at(angle)
            check(prior['operator_identity']==ctrl.operator_identity,'Repeated control has a different physical operator')
            # Reuse a complete transition only when both original input seeds and the operator match.
            # The second loop still records its own parent, branch selections and chain of stable states.
            prev_source=prior['candidates']['source_predecessor']
            original_native=embed_native(nx[j])
            old_native=prior['candidates']['same_control_native']
            same=(prev_source['seed_x']==raw(px) and prev_source['seed_d']==raw(pd) and
                  old_native['seed_x']==raw(original_native) and old_native['seed_d']==raw(nd[j]))
            if same:
                for name,(_,_,old_meta) in first_candidates.items():
                    saved=history.doc['candidates'].get(str(i)+'/'+name,{})
                    if saved.get('completed') and old_meta['completed'] and (saved['x_sha256'],saved['d_sha256'])!=(old_meta['x_sha256'],old_meta['d_sha256']):
                        same=False
            for name in ('same_control_native','source_predecessor'):
                if name=='source_predecessor' and not same:continue
                if name not in first_candidates:continue
                fx,fd,meta=first_candidates[name]
                saved=history.doc['candidates'].get(str(i)+'/'+name,{})
                if saved.get('completed'):continue
                if meta['completed']:
                    check(meta['operator_identity']==ctrl.operator_identity,'Wrong signed candidate operator')
                    history.finish(i,name,fx,fd,meta['entry'])
            if same:
                record=dict(prior);record.update(index=i,source_predecessor=pr['endpoint'],
                    reused_exact_original_transition=j,repeat_native_phase_index=j)
                record['sampled_stationary_chain_from_declared_anchor']=bool(pr.get('sampled_stationary_chain_from_declared_anchor',True)
                    and record['stationary_on_fine_rule'] and record['selected_seed']=='source_predecessor')
                record['sampled_positive_chain_from_declared_anchor']=bool(pr.get('sampled_positive_chain_from_declared_anchor',True)
                    and record['stable_on_fine_rule'] and record['selected_seed']=='source_predecessor')
                from contact_source_path_select_4f20805d import work_check
                record['selected_work']=work_check(pr,dict(theta_deg=angle,actual=record['actual']))
                out['second_exact_transition_replays']+=1
            else:
                origin=dict(index=j,theta_deg=angle,direction=row['direction'],raw_x_sha256=raw(nx[j]),raw_d_sha256=raw(nd[j]),
                            archive=native_id['zip'],repeat_index=i)
                flags=list(prior.get('initial_reasons',[]))
                if j in (1,144):flags.append('second cycle segment endpoint')
                fx,fd,record=advance(ctrl,mixed,fine,previous,(original_native,nd[j],origin),
                         angle,i,flags,known,history.record,guard,history.candidates(i),history.finish)
                record['repeat_native_phase_index']=j
                if not record['stationary_on_fine_rule']:
                    put(history.out/('source_unresolved_'+str(i)+'.json'),encoded(record))
                    out.update(stage='second cycle unresolved fine stationarity',unresolved_index=i);flush();return out
                out['second_new_transitions']+=1
            history.node(record);result=history.restore(i)
        x,d,state=result;ref=history.restore(j)
        check(state['source_predecessor']==previous[2]['endpoint'],'Repeated cycle lost its actual predecessor')
        test=configuration(ref,result,sh,cp)
        metrics=dict(maximum_mid_surface_displacement_mm=test['native_six_jet_max_vector_norm'][0],
                     maximum_finger_relative_center_change_mm=max(test['finger_centers_in_driven_frame_delta_mm']),
                     maximum_full_coordinate_difference=test['coordinate_max_abs'])
        for key in ('drive_torque_Nm','total_potential_J','C_over_C0','amplitude_ratio'):
            metrics[key+'_absolute_difference']=abs(state['actual'][key]-ref[2]['actual'][key])
        metrics['per_finger_force_max_absolute_difference_N']=float(np.max(abs(np.asarray(state['actual']['finger_N'])-ref[2]['actual']['finger_N'])))
        for key,value in metrics.items():
            if key not in aggregate or value>aggregate[key]['value']:aggregate[key]=dict(value=value,first_cycle_index=j,second_cycle_index=i)
        work+=state['selected_work']['trapezoidal_control_work_J']
        stable=stable and bool(state['stable_on_fine_rule']);chronological=chronological and state['selected_seed']=='source_predecessor'
        previous=result;out.update(last_actual_index=i,second_period_signed_work_J=work,
                                   corresponding_phase_largest_measured_changes=aggregate);flush()
        exact_at_control=test['same_stored_shape_and_fingers'] and test['periodic_hand_pose_equal']
        suffix_stable=first_rows[j]['stable_on_fine_rule'] and all(q['stable_on_fine_rule'] and q['selected_seed']=='source_predecessor' for q in first_rows[j+1:])
        if j<144 and (exact_at_control or (state['stable_on_fine_rule'] and suffix_stable)):
            joined=numerical_join(history,j,i,sh,cp,control_at,fine,mixed,scale,qr,guard)
            if joined['same_branch_at_numerical_resolution']:
                suffix_status='stable suffix' if suffix_stable else 'registered suffix with unresolved stability or restarts'
                out.update(stage='second continuation rejoined existing '+suffix_status,join_comparison=joined,
                    original_suffix_stable_and_continuous=bool(suffix_stable),
                    original_unresolved_or_restarted_suffix_indices=[k for k in range(j,145) if not first_rows[k]['stable_on_fine_rule'] or (k>j and first_rows[k]['selected_seed']!='source_predecessor')],
                    second_last_measured_phase_index=j,first_stable_suffix_indices=[j,144],
                    recorded_prefix_quasistatic_work_J=work,second_prefix_stable=stable,
                    second_prefix_continued_from_actual_terminal=chronological,
                    reused_exact_suffix=joined['complete_pose_shape_and_travel_closed'] and joined['same_stored_shape_and_fingers'],
                    original_suffix_final_field_sha256=first_rows[-1]['actual']['x_sha256'],
                    scope='The second prefix is measured from the actual first terminal. The remaining reference suffix belongs to the registered first-cycle continuation with its own reported stability and restarts. An approximate join does not transfer a matrix or count new second-cycle suffix equilibria.')
                flush();return out
    last=numerical_join(history,144,288,sh,cp,control_at,fine,mixed,scale,qr,guard)
    du=previous[2]['actual']['total_potential_J']-history.restore(144)[2]['actual']['total_potential_J']
    out.update(stage='second actual cycle complete',second_cycle_closure=last,second_period_delta_potential_J=du,
               second_period_work_minus_delta_potential_J=work-du,all_second_sampled_steps_stable=stable,
               all_second_steps_continued_from_source_predecessor=chronological,
               second_start_and_end_repeat_to_stated_resolution=last['same_branch_at_numerical_resolution'],
               scope='A closed sampled cycle permits replay of that numerical branch under the same controls. Two observed open cycles leave repeatability unresolved; no infinite-cycle or fatigue claim is made.')
    flush();return out
