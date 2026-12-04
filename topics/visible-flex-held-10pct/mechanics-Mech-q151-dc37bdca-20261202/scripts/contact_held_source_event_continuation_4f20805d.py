"""Continue a held path using source gradients, with stability measurements at physical events."""
from hashlib import sha256
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from contact_F15_30deg_fine_4f20805d import raw
from contact_source_predict_correct_4f20805d import candidate,certificate,source_comparison
from contact_stable_chronological_source_select_4f20805d import POSITIVE,physical_label,work_check

SELECTOR_SHA=sha256(Path(__file__).read_bytes()).hexdigest()
UNASSESSED='not_assessed_on_this_ordinary_stationary_field'


def registered_stability_events(events_by_index):
    """Adapt an input plan's explicit per-index reasons to the event callback."""
    def select(index, name, previous, x, d, observation, flags):
        reasons=events_by_index.get(str(index),[])
        if not isinstance(reasons,list) or any(not isinstance(reason,str) or not reason.strip() for reason in reasons):
            raise ValueError('Invalid stability reasons at path index '+str(index))
        return list(reasons)
    return select


def gradient_first(control,fine,x,d,save,guard,max_trials):
    """Try true fine-rule L-BFGS from the registered seed, then return its last accepted iterate."""
    if max_trials<0:
        raise ValueError('Invalid source evaluation budget')
    guard()
    initial=control.read(fine,x,d)
    audit=dict(max_trial_reads=max_trials,initial_gradient_inf=initial[2]['projected_inf'],trial_source_evaluations=0,
               accepted_steps=0,rejected_invalid_trial=False)
    base_x,base_d=x,d
    accepted=(x,d,initial)
    cached=(None,None)
    class Done(Exception):
        pass
    def evaluate(v):
        nonlocal cached
        if not np.any(v):
            return base_x,base_d,initial
        if cached[0] is not None and np.array_equal(v,cached[0]):
            return cached[1]
        if audit['trial_source_evaluations']>=max_trials:
            raise Done
        guard()
        tx,td=control.trial(base_x,base_d,v)
        audit['trial_source_evaluations']+=1
        try:
            val=control.read(fine,tx,td)
        except ValueError as exc:
            if str(exc)!='Degenerate or nonfinite fine-rule field':
                raise
            audit['rejected_invalid_trial']=True
            raise Done from exc
        if not (val[2]['proper_pose'] and val[2]['constraint_residual']<1.e-7
                and np.isfinite(val[0]) and np.isfinite(val[1]).all()):
            audit['rejected_invalid_trial']=True
            raise Done
        cached=(np.array(v,copy=True),(tx,td,val))
        return cached[1]
    def fg(v):
        return evaluate(v)[2][:2]
    def keep(v):
        nonlocal accepted
        tx,td,state=evaluate(v)
        if state[0]>accepted[2][0]:
            raise Done
        accepted=(tx,td,state)
        audit['accepted_steps']+=1
        save(tx,td,state[2])
        if control.allowed(state[2]):
            raise Done
    if not control.allowed(initial[2]) and max_trials:
        try:
            minimize(fg,np.zeros(len(initial[1])),jac=True,method='L-BFGS-B',callback=keep,
                     options=dict(maxiter=max_trials,maxls=max_trials,maxcor=12,gtol=control.p.gtol/4,ftol=2.e-15))
        except Done:
            pass
    tx,td,state=accepted
    audit.update(final_gradient_inf=state[2]['projected_inf'],initial_potential_J=initial[0]/1000.,
                 final_potential_J=state[0]/1000.,stationary=control.allowed(state[2]))
    return tx,td,dict(current=state,initial=initial[2],audit=audit)


def advance(control,predictor,fine,previous,native,theta_deg,index,flags,known,save,guard,restored=None,finish=None,*,stability_events,gradient_trials=8):
    """Keep the actual chronological parent. The caller supplies the physical event selection.

    stability_events(index, name, previous, x, d, observation, flags) returns the reasons for
    measuring stability at that particular equilibrium. Empty means the ordinary sampled path.
    gradient_trials is a source-evaluation budget for a predictor, independent of stationarity.
    Registrations bind the event function, its source inputs and this selector before continuation.
    """
    px,pd,pr=previous
    nx,nd,native_origin=native
    r=dict(index=index,theta_deg=theta_deg,source_predecessor=pr['endpoint'],native_origin=native_origin,
           operator_identity=control.operator_identity,initial_reasons=list(flags),candidates={})
    inputs={'source_predecessor':(px,pd),'same_control_native':(nx,nd)}
    for name,(x,d) in inputs.items():
        entry=dict(seed_x=raw(x),seed_d=raw(d))
        if name=='source_predecessor':
            entry['mixed_rule_at_seed']=control.read(predictor,x,d)[2]
        r['candidates'][name]=entry
    solutions={};restored=restored or {}
    def solve(name):
        x,d=inputs[name]
        entry=r['candidates'][name]
        signature=(control.operator_identity,raw(x),raw(d))
        saved=restored.get(name)
        if saved is not None:
            sx,sd,meta=saved
            if meta['operator_identity']!=signature[0] or meta['seed_x']!=signature[1] or meta['seed_d']!=signature[2]:
                raise ValueError('Saved source path candidate has different physical or seed identity')
            if meta['completed']:
                entry.update(meta['entry'])
                if raw(sx)!=entry['actual']['x_sha256'] or raw(sd)!=entry['actual']['d_sha256']:
                    raise ValueError('Completed candidate does not match its recorded field and travel')
                previous_proof=entry.get('spectrum',{})
                if previous_proof.get('classification')==UNASSESSED:
                    reasons=list(stability_events(index,name,previous,sx,sd,entry['actual'],flags))
                    if reasons or (signature[0],raw(sx),raw(sd)) in known:
                        entry['stability_reasons']=reasons
                        entry['spectrum']=certificate(control,fine,sx,sd,known,guard)
                        if finish is not None:finish(index,name,sx,sd,entry)
                solutions[signature]=(name,sx,sd,entry)
                return sx,sd,entry
            entry['resumed_iterate']=dict(x_sha256=raw(sx),d_sha256=raw(sd),stage=meta['rule'])
            x,d=sx,sd
        if signature in solutions:
            other,fx,fd,history=solutions[signature]
            entry.update(identical_seed_and_operator=other,actual=history['actual'],spectrum=history['spectrum'])
            if 'mixed_rule_at_seed' in history:entry['mixed_rule_at_seed']=history['mixed_rule_at_seed']
            return fx,fd,entry
        if 'mixed_rule_at_seed' not in entry:
            seed_x,seed_d=inputs[name]
            entry['mixed_rule_at_seed']=control.read(predictor,seed_x,seed_d)[2]
        def record(tx,td,ob):
            save(index,name,entry['seed_x'],entry['seed_d'],tx,td,ob)
        if name=='source_predecessor':
            x,d,quick=gradient_first(control,fine,x,d,record,guard,gradient_trials)
            entry['gradient_first']=quick['audit']
        else:
            quick=None
        if quick is not None and control.allowed(quick['current'][2]):
            observed=quick['current'][2]
            mixed=control.read(predictor,x,d)[2]
            fx,fd=x,d
            tr=dict(initial_fine=quick['initial'],final_fine=observed,
                    mixed_same_final_field=dict(projected_inf=mixed['projected_inf'],
                      projected_l2=mixed['projected_l2'],proper_pose=mixed['proper_pose'],
                      stationary=control.allowed(mixed),physics=source_comparison(mixed,observed)))
        elif hasattr(control,'solve_candidate'):
            fx,fd,tr=control.solve_candidate(predictor,fine,x,d,record,guard)
        else:
            fx,fd,tr=candidate(control,predictor,fine,x,d,record,guard)
        actual=tr['final_fine'];entry.update(trace=tr,actual=actual)
        if control.allowed(actual):
            # These shell gradients are still cached at the current candidate. Re-evaluate only
            # the inexpensive fixture terms to retain their actual adjacent-rule vector difference.
            _,gf,of=control.read(fine,fx,fd);_,gm,om=control.read(predictor,fx,fd)
            measure=tr['mixed_same_final_field']['physics']
            comparable=not measure['above_two_percent'] and all(measure['items'][k]['coarse']==0 for k in measure['zero_fine_denominator'])
            entry['measured_gradient_resolution']=dict(fine_l2=float(np.linalg.norm(gf)),
                    adjacent_difference_l2=float(np.linalg.norm(gm-gf)),fine_stationary=control.allowed(of),
                    adjacent_stationary=control.allowed(om),adjacent_physical_comparison_resolved=comparable)
            k=(control.operator_identity,raw(fx),raw(fd))
            reasons=list(stability_events(index,name,previous,fx,fd,actual,flags))
            if name=='same_control_native':
                reasons.append('alternate seed following failed stationarity or measured stability concern')
            entry['stability_reasons']=reasons
            if reasons or k in known:
                proof=certificate(control,fine,fx,fd,known,guard)
            else:
                proof=dict(method='full tangent not requested for this ordinary continuation point',
                           classification=UNASSESSED)
            entry['spectrum']=proof
            if proof['method']=='current complete G5x512 material and contact tangent':
                original=proof['spectrum']
                known[k]=dict(classification=physical_label(original),original_classification=original['classification'],dimension=original['dimension'],
                   lambda_min=original.get('same_discrete_field_refinement',{}).get('lower_bound',original['active_side_lowest']),tolerance=original['tolerance'],
                   source_index=index,candidate=name,x_sha256=k[1],d_sha256=k[2],operator_identity=k[0])
        else:
            entry['spectrum']=dict(method='not evaluated at a nonstationary candidate',classification='inconclusive_nonstationary')
        solutions[signature]=(name,fx,fd,entry)
        if finish is not None:finish(index,name,fx,fd,entry)
        return fx,fd,entry
    x,d,primary=solve('source_predecessor')
    need=[]
    r['recorded_original_control_flags']=list(flags)
    def classification(entry):
        cert=entry['spectrum']
        if 'spectrum' in cert:return physical_label(cert['spectrum'])
        if 'previous' in cert:return cert['previous']['classification']
        return cert['classification']
    primary_ok=control.allowed(primary['actual'])
    if primary_ok:
        w=work_check(pr,dict(theta_deg=theta_deg,actual=primary['actual']));r['work_check']=w
        w['native_seed_required_by_work']=False
        w['role']='Finite angle-step work diagnostic on the measured path. A trapezoidal discrepancy is not a stability or stationarity test.'
    else:need.append('actual source precursor did not lead to a stationary field')
    if primary_ok and classification(primary) not in (*POSITIVE,UNASSESSED):
        need.append('continuation spectrum unresolved or nonpositive')
    r['dual_seed_reasons']=need
    if need:
        ax,ad,alternative=solve('same_control_native')
        if control.allowed(alternative['actual']) and primary_ok:
            ap,bp=primary['actual'],alternative['actual']
            r['actual_same_control_comparison']=dict(coefficient_distance_l2=float(np.linalg.norm(x-ax)),
               original_finger_travel_distance_mm=float(np.linalg.norm(d-ad)),
               delta_M_Nm=bp['drive_torque_Nm']-ap['drive_torque_Nm'],delta_total_J=bp['total_potential_J']-ap['total_potential_J'],
               delta_C_over_C0=bp['C_over_C0']-ap['C_over_C0'],delta_amplitude_ratio=bp['amplitude_ratio']-ap['amplitude_ratio'],
               both_stationary=True,same_exact_field_and_travel=raw(x)==raw(ax) and raw(d)==raw(ad))
        if primary_ok and classification(primary)=='resolved_negative' and control.allowed(alternative['actual']) and classification(alternative) in POSITIVE:
            x,d,primary=ax,ad,alternative;r['selected_seed']='same_control_native'
            r['continuity']='The continued state has a resolved negative mode. A distinct stable equilibrium from the archived seed is selected as a restart; the transition path and its dynamics remain undetermined.'
        elif not primary_ok and control.allowed(alternative['actual']):
            x,d,primary=ax,ad,alternative;r['selected_seed']='same_control_native'
            r['continuity']='Explicit restart from the original native same-control seed after a failed source continuation.'
        else:
            r['selected_seed']='source_predecessor'
    else:
        r['selected_seed']='source_predecessor'
        r['candidates']['same_control_native']['status']='Held as an independent original seed. The continued source field met the original stationarity criterion.'
        r['candidates']['same_control_native']['mixed_seed_read_performed']=False
        if 'same_control_native' in restored:
            ax,ad,meta=restored['same_control_native']
            r['candidates']['same_control_native']['previously_saved_separate_candidate']=dict(
                  x_sha256=raw(ax),d_sha256=raw(ad),rule=meta['rule'],completed=meta['completed'],
                  role='Independent registered candidate retained with its own field and source.')
    if 'continuity' not in r:r['continuity']='Numerical continuation from the previous actual G5 equilibrium.'
    r['chronological_selector_sha256']=SELECTOR_SHA
    r['actual']=primary['actual'];r['selected_spectrum_classification']=classification(primary)
    if control.allowed(r['actual']):r['selected_work']=work_check(pr,dict(theta_deg=theta_deg,actual=r['actual']))
    r['stationary_on_fine_rule']=control.allowed(primary['actual'])
    label=r['selected_spectrum_classification']
    r['stable_on_fine_rule']=None if label==UNASSESSED else (r['stationary_on_fine_rule'] and label in POSITIVE)
    r['sampled_stationary_chain_from_declared_anchor']=bool(pr.get('sampled_stationary_chain_from_declared_anchor',True)
                  and r['stationary_on_fine_rule'] and r['selected_seed']=='source_predecessor')
    r['sampled_positive_chain_from_declared_anchor']=bool(pr.get('sampled_positive_chain_from_declared_anchor',True)
                  and r['stable_on_fine_rule'] and r['selected_seed']=='source_predecessor')
    r['complete_positive_chain_meaning']='True only if every sampled predecessor has an actual positive stability classification.'
    r['continuity_scope']='Only sampled equilibria and their selected initial conditions are recorded. Distinct stationary alternatives and finite-step work discrepancies remain explicit.'
    return x,d,r
