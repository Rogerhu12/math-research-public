"""Follow both 145-point histories using the same registered source-event selector."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check, raw
from contact_held_source_event_continuation_4f20805d import advance, UNASSESSED
from contact_source_cycle_closure_4f20805d import configuration
from contact_source_path_history_4f20805d import encoded,put
from contact_source_path_material_fields_4f20805d import MaterialHistory


class AcceptedHistory(MaterialHistory):
    """Persist the current exact G5 shell gradient with the still-running candidate's atomic pointer."""
    def record(self,i,name,sx,sd,x,d,obs,*,entry=None):
        role=str(i)+'/'+name;before=self.doc['candidates'].get(role,{})
        previous=before.get('x_sha256');current=raw(x);old_material=[]
        if previous!=current and previous and not any(v.get('x_sha256')==previous for k,v in self.doc['candidates'].items() if k!=role):
            for slots in self.doc.get('same_field_material',{}).values():
                member=slots.pop(previous,None)
                if member:old_material.append(member)
        if entry is None:
            for r in self.material_rules:
                if r.name==obs['source_rule']:r.remember_current(x)
        super().record(i,name,sx,sd,x,d,obs,entry=entry)
        retained={m for tab in self.doc.get('same_field_material',{}).values() for m in tab.values()}
        for member in old_material:
            if member not in retained:(self.dir/member).unlink(missing_ok=True)

from contact_stable_chronological_source_select_4f20805d import POSITIVE, physical_label, work_check


def frozen_node(history, i, parent, native_tuple, control, x, d, actual, proof, provenance, *, publish=True):
    if publish and str(i) in history.doc['nodes']:
        sx,sd,state=history.restore(i)
        check(raw(sx)==raw(x) and raw(sd)==raw(d) and state['operator_identity']==control.operator_identity,
              'Different material-chart starting node')
        return sx,sd,state
    px,pd,previous=parent
    nx,nd,origin=native_tuple
    label=proof.get('previous',{}).get('classification',UNASSESSED)
    check(control.allowed(actual) and actual['operator_identity']==control.operator_identity,'Invalid inherited actual state')
    entry=dict(seed_x=raw(px),seed_d=raw(pd),actual=actual,spectrum=proof,origin=provenance)
    existing=history.candidates(i).get('source_predecessor')
    if existing is None:
        history.finish(i,'source_predecessor',x,d,entry)
    else:
        sx,sd,meta=existing
        check(meta['completed'] and raw(sx)==raw(x) and raw(sd)==raw(d) and meta['seed_x']==raw(px) and
              meta['seed_d']==raw(pd) and meta['operator_identity']==control.operator_identity,'Different imported first candidate')
    if not publish:return
    record=dict(index=i,theta_deg=origin['theta_deg'],operator_identity=control.operator_identity,source_predecessor=previous['endpoint'],
         native_origin=origin,selected_seed='source_predecessor',continuity=provenance['method'],initial_reasons=[],
         selected_spectrum_classification=label,stationary_on_fine_rule=True,stable_on_fine_rule=None if label==UNASSESSED else label in POSITIVE,
         sampled_stationary_chain_from_declared_anchor=True,
         sampled_positive_chain_from_declared_anchor=bool(previous.get('sampled_positive_chain_from_declared_anchor',False) and label in POSITIVE),
         dual_seed_reasons=[],candidates=dict(source_predecessor=entry,same_control_native=dict(seed_x=raw(nx),seed_d=raw(nd),
         status='Original stage is independently registered. It is not a second trajectory.')),actual=actual,
         selected_work=work_check(previous,dict(theta_deg=origin['theta_deg'],actual=actual)))
    return x,d,history.node(record)


def historical_proofs(history):
    known={}
    for candidate in history.doc['candidates'].values():
        if not candidate.get('completed'): continue
        e=json.loads(history.bytes(candidate['entry']))
        proof=e['spectrum'];source=proof.get('spectrum',proof.get('previous'))
        if source is None:continue
        label=physical_label(source) if 'spectrum' in proof else source['classification']
        k=candidate['operator_identity'],candidate['x_sha256'],candidate['d_sha256']
        check(k[1:]==(e['actual']['x_sha256'],e['actual']['d_sha256']),'Candidate matrix has a different source state')
        known[k]=dict(classification=label,original_classification=source.get('original_classification',source['classification']),
                      dimension=source['dimension'],lambda_min=source.get('active_side_lowest',source.get('lambda_min')),
                      tolerance=source['tolerance'],retained_entry=candidate['entry'],operator_identity=k[0],x_sha256=k[1],d_sha256=k[2])
    return known


def phase_indices(i):
    return i if i<=144 else i-144


def follow(history,control_at,low,high,native,native_seed,field_source,first_state,guard,requested_last,events,measure_block,release_milestone):
    previous=first_state;known=historical_proofs(history);last=int(previous[2]['index'])
    saved=history.out/'phase_history_status.json'
    summary=dict(model=history.model,first_five_degree_candidate_from_archived_multilevel_continuation=True,
                 schedule='0 to 360 to 0 in five-degree increments; second cycle from the actual first end',
                 requested_last_index=requested_last,last_index=last,completed_explicitly=[],exact_transition_replays=[])
    def persist():put(saved,encoded(summary))
    risk_path=history.out/'phase_path_measured_changes.json'
    risks={}
    def changes(i,prior,node):
        a=prior['actual'];b=node['actual']
        signed=dict(upper_torque_Nm=b['upper_drive_torque_Nm']-a['upper_drive_torque_Nm'],
              lower_torque_Nm=b['lower_drive_torque_Nm']-a['lower_drive_torque_Nm'],
              total_potential_J=b['total_potential_J']-a['total_potential_J'],
              amplitude_ratio=b['amplitude_ratio']-a['amplitude_ratio'])
        for j in range(2):signed['opening_reaction_'+str(j)+'_N']=b['finger_N'][j]-a['finger_N'][j]
        for key,v in signed.items():
            if key not in risks or abs(v)>abs(risks[key]['signed_change']):
                risks[key]=dict(index=i,previous_endpoint=prior['endpoint'],endpoint=node['endpoint'],
                    angles_deg=[prior['theta_deg'],node['theta_deg']],signed_change=v,
                    previous_class=prior.get('selected_spectrum_classification'),current_class=node['selected_spectrum_classification'])
        put(risk_path,encoded(dict(through=i,largest_observed_single_step_changes=risks,
                 scope='Measured finite control increments for retrospective branch and step-size checks. No scalar jump determines stability or a branch by itself.')))
    pending=[]
    def reasons(i,name,previous,x,d,obs,flags):
        reasons=list(events.get(str(phase_indices(i)),[]))
        old=np.asarray(previous[2]['actual']['finger_area_mm2'])
        new=np.asarray(obs['finger_area_mm2'])
        if np.any((old>0)!=(new>0)):
            reasons.append('Measured onset or loss of unilateral contact on an individual finger')
        return reasons
    persist()
    for i in range(last+1,requested_last+1):
        guard();j=phase_indices(i);before=previous[2]
        row=native['states'][j];deg=row['theta_deg'];ctrl=control_at(deg)
        check(abs(deg-5*min(j,144-j))<=4*np.spacing(max(1.,abs(deg))), 'Unexpected native loading angle')
        if str(i) in history.doc['nodes']:
            x,d,new=history.restore(i)
            check(new['source_predecessor']==previous[2]['endpoint'] and new['operator_identity']==ctrl.operator_identity,
                  'Broken restored temporal edge')
            previous=x,d,new
        else:
            nx,nd,origin=native_seed(j)
            alternate=(nx,nd,origin)
            record=None
            if i>144 and j>1:
                # The first 5-degree solution was obtained by an archived multilevel solve.
                # Replay later transitions only if both starting states and both controls are identical.
                source=history.doc['nodes'][str(j)]
                old=json.loads(history.bytes(source['detail']))
                former=old['candidates']['source_predecessor'];former_native=old['candidates']['same_control_native']
                exact=bool(old['operator_identity']==ctrl.operator_identity and
                           (former['seed_x'],former['seed_d'])==(raw(previous[0]),raw(previous[1])) and
                           (former_native['seed_x'],former_native['seed_d'])==(raw(nx),raw(nd)))
                if exact and not history.candidates(i):
                    for name,(tx,td,meta) in history.candidates(j).items():
                        if meta['completed']:history.finish(i,name,tx,td,meta['entry'])
                    x,d,_=history.restore(j);record=dict(old,index=i,source_predecessor=previous[2]['endpoint'],
                                      repeat_native_phase_index=j,reused_exact_original_transition=j)
                    record['selected_work']=work_check(previous[2],dict(theta_deg=deg,actual=record['actual']))
                    record['sampled_stationary_chain_from_declared_anchor']=bool(previous[2]['sampled_stationary_chain_from_declared_anchor']
                                           and record['stationary_on_fine_rule'] and record['selected_seed']=='source_predecessor')
                    record['sampled_positive_chain_from_declared_anchor']=bool(previous[2]['sampled_positive_chain_from_declared_anchor']
                                           and record['stable_on_fine_rule'] and record['selected_seed']=='source_predecessor')
                    summary['exact_transition_replays'].append(i)
            if record is None:
                flags=list(events.get(str(j),[]))
                x,d,record=advance(ctrl,low,high,previous,alternate,deg,i,flags,known,history.record,guard,
                                   history.candidates(i),history.finish,stability_events=reasons,gradient_trials=8)
                if not record['stationary_on_fine_rule']:
                    put(history.out/('source_unresolved_%03d.json'%i),encoded(record))
                    summary.update(stage='unresolved source equilibrium',unresolved_index=i,actual=record['actual']);persist()
                    return summary
                summary['completed_explicitly'].append(i)
                if i>144:record['repeat_native_phase_index']=j
            comparison=field_source(j)
            if comparison is not None:
                from contact_F15_ritz_source_correct_4f20805d import compare_values
                fx,fd,prior,origin=comparison
                record['independent_same_control_screen']=dict(origin=origin,old_field=raw(fx),measured=raw(x),
                    signed_d=raw(fd),measured_d=raw(d),coefficient_difference_l2=float(np.linalg.norm(fx-x)),
                    observables=compare_values(prior,record['actual']),
                    scope='Different initial history; comparison only, no spectrum transferred.')
            previous=x,d,history.node(record)
        summary.update(stage='actual chronological progress',last_index=i,last=previous[2]['actual'],
                       last_stability=previous[2]['selected_spectrum_classification'])
        if previous[2]['selected_spectrum_classification']=='resolved_negative':
            summary.update(stage='resolved negative equilibrium with no accepted stable restart',unresolved_index=i);persist();return summary
        if i in (144,288):
            base=history.restore(i-144)
            pair=configuration(base,previous,ctrl.shell,ctrl.cp)
            summary['first_cycle_end' if i==144 else 'second_cycle_end']=pair

        changes(i,before,previous[2]);pending.append(i)
        persist()
        if len(pending)>=4 or str(j) in events or i in (9,18,72,144,288) or i==requested_last:
            measure_block(pending);pending=[]
        if i in (9,18,72,144,288):
            summary['last_release_milestone']=dict(index=i,all_due_processes_finished=release_milestone(i))
            persist()
        if i==144:
            first=summary['first_cycle_end']
            same=bool(first['complete_pose_shape_and_travel_closed'] and first['periodic_hand_pose_equal'])
            summary['repetition_decision']=dict(first_complete=True,same_measured_shape_and_hand_at_arithmetic_resolution=same,
                second_requested_for_this_case=requested_last>144,
                reason='A fully closed first path needs no extra period to compare its endpoint. Residual fields or suspected distinct histories can be followed from this actual returned state.')
            persist()
            if requested_last>144 and same and all(history.restore(k)[2]['selected_seed']=='source_predecessor' for k in range(145)):
                summary['stage']='first actual cycle closed at arithmetic resolution';persist();return summary
    summary['stage']='requested actual chronological states complete';persist()
    return summary
