"""Chronological selection and independent native-seed records for q151 source path continuation."""
from hashlib import sha256
from pathlib import Path
import numpy as np
from contact_F15_30deg_fine_4f20805d import raw
from contact_source_predict_correct_4f20805d import candidate,certificate
from contact_held_signed_terminal_4f20805d import stability


SELECTOR_SHA=sha256(Path(__file__).read_bytes()).hexdigest()

POSITIVE=('resolved_positive','positive_by_same_field_matrix_bound',
          'resolved_positive_by_same_field_common_lower_bound','resolved_positive_at_refined_same_field_probes')


def physical_label(spectrum):
    if 'same_discrete_field_refinement' in spectrum:
        return stability(spectrum,spectrum['same_discrete_field_refinement'])
    return spectrum['classification']


def work_check(before,after):
    h=np.deg2rad(after['theta_deg']-before['theta_deg'])
    a,b=before['actual'],after['actual']
    du=b['total_potential_J']-a['total_potential_J']
    work=.5*(b['drive_torque_Nm']+a['drive_torque_Nm'])*h
    delta=abs(work-du);scale=max(abs(work),abs(du))
    roundoff=64*np.finfo(float).eps*(abs(a['total_potential_J'])+abs(b['total_potential_J'])+scale)
    return dict(delta_potential_J=du,trapezoidal_control_work_J=work,absolute_work_defect_J=delta,
                magnitude_for_branch_diagnostic_J=scale,roundoff_scale_J=roundoff,
                finite_step_defect_above_diagnostic_scale=bool(delta>max(.02*scale,roundoff)),
                role='Finite-step work comparison on the selected chronology, separately from stationarity and stability.')


def advance(control,predictor,fine,previous,native,theta_deg,index,flags,known,save,guard,restored=None,finish=None):
    """previous is an actual source field; native is the independently archived field at this control."""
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
                entry.update(meta['entry']);solutions[signature]=(name,sx,sd,entry)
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
        if hasattr(control,'solve_candidate'):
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
            proof=certificate(control,fine,fx,fd,known,guard)
            entry['spectrum']=proof
            k=(control.operator_identity,raw(fx),raw(fd))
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
    if classification(primary) not in POSITIVE:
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
        r['candidates']['same_control_native']['status']='Native seed retained. The stable chronological source predecessor determines this selected branch.'
        r['candidates']['same_control_native']['mixed_seed_read_performed']=False
        if 'same_control_native' in restored:
            ax,ad,meta=restored['same_control_native']
            r['candidates']['same_control_native']['previously_saved_separate_candidate']=dict(
                  x_sha256=raw(ax),d_sha256=raw(ad),rule=meta['rule'],completed=meta['completed'],
                  role='Original diagnostic candidate kept independently; not used to replace the stable source predecessor.')
    if 'continuity' not in r:r['continuity']='Numerical continuation from the previous actual G5 equilibrium.'
    r['chronological_selector_sha256']=SELECTOR_SHA
    r['actual']=primary['actual'];r['selected_spectrum_classification']=classification(primary)
    if control.allowed(r['actual']):r['selected_work']=work_check(pr,dict(theta_deg=theta_deg,actual=r['actual']))
    r['stationary_on_fine_rule']=control.allowed(primary['actual'])
    r['stable_on_fine_rule']=r['stationary_on_fine_rule'] and r['selected_spectrum_classification'] in POSITIVE
    r['sampled_stationary_chain_from_declared_anchor']=bool(pr.get('sampled_stationary_chain_from_declared_anchor',True)
                  and r['stationary_on_fine_rule'] and r['selected_seed']=='source_predecessor')
    r['sampled_positive_chain_from_declared_anchor']=bool(pr.get('sampled_positive_chain_from_declared_anchor',True)
                  and r['stable_on_fine_rule'] and r['selected_seed']=='source_predecessor')
    r['continuity_scope']='Only sampled equilibria and their selected initial conditions are recorded. Distinct stationary alternatives and finite-step work discrepancies remain explicit.'
    return x,d,r
