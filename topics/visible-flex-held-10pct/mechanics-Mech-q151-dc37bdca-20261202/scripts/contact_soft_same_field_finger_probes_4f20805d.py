"""Resolve a probe-scale switch at a measured two-spring point, using the saved full spectrum and the actual contact gradient."""
from contact_F15_30deg_fine_4f20805d import check
from contact_loaded_tangent_4f20805d import assemble_loaded, validate_loaded
import numpy as np


def refine_measured(prior, cp, x, theta, d, penalty, W, stiffness, step, gtol, guard):
    seed=prior['classification']
    result=dict(original_classification=seed,original_full_dimension=prior['dimension'],
                original_complete_matrix_lambda=prior['active_side_lowest'],original_tolerance=prior['tolerance'],
                final_classification=seed,probes=[],scope='Current double-precision finite set of material nodes, two free finger travels and no finite displacement neighborhood.')
    if seed not in ('inconclusive_active_set_switch_at_probe','inconclusive_contact_tangent_calibration'):
        return result
    check(stiffness>0 and prior['dimension']==W.shape[1]+2 and prior['proper_pose'] and prior['projected_inf']<=gtol,
          'Different compliant-finger spectrum or nonstationary field')
    baseline=prior['original_contact_gradient_validation']
    kinds={p['direction']:p for p in baseline['probes']}
    check(set(kinds)=={'random_0','random_1','finger_0','finger_1','lowest_total_mode'},'Different original contact probe set')
    failed={name for name,p in kinds.items() if not p['half_step_consistent']}
    if not all(baseline[k] for k in ('base_and_perturbed_active_counts_match','base_energy_matches','base_gradient_matches')):
        result['reason']='The centered energy, gradient or material counts failed the original calibration.'
        return result
    if seed=='inconclusive_contact_tangent_calibration':
        if (not failed or not failed.issubset({'finger_0','finger_1'}) or
            any(kinds[n]['active_set_unchanged_at_both_steps'] for n in failed) or
            any(not kinds[n]['active_set_unchanged_at_both_steps'] for n in ('random_0','random_1','lowest_total_mode'))):
            result['reason']='The retained failure is not confined to a changed contact set on pure finger travel.'
            return result
    elif not baseline['all_probed_HVPs_consistent']:
        result['reason']='The original active-set classification has a separate failed HVP.'
        return result
    result['original_failed_calibration_directions']=sorted(failed)
    result['original_switch_directions']=[n for n,p in kinds.items() if not p['active_set_unchanged_at_both_steps']]
    result['old_lowest_probe_unchanged']=kinds['lowest_total_mode']['active_set_unchanged_at_both_steps']
    if not result['old_lowest_probe_unchanged'] or prior['active_side_lowest']<=prior['tolerance']:
        result['reason']='The original lowest probe crossed activity or its curvature lacks the required margin.'
        return result
    hc,g,active,a=assemble_loaded(cp,x,theta,d,penalty,W,spring_stiffness=stiffness,guard=guard)
    old=prior['contact_assembly']
    check(all(a[k]==old[k] for k in ('active_set_sha256','active_material_nodes','allowed_dimension','shell_directions','finger_directions'))
          and a['finger_directions']==2 and np.isclose(a['potential_with_springs_Nmm'],old['potential_with_springs_Nmm'],rtol=2.e-8,atol=2.e-9),
          'The measured soft contact matrix belongs to a different state')
    result['actual_center']={k:a[k] for k in ('active_set_sha256','active_material_nodes','boundary_band_mm',
        'nodes_within_contact_boundary_band','min_abs_overlap_among_screened_candidates_mm','potential_with_springs_Nmm')}
    if a['nodes_within_contact_boundary_band'] or a['min_abs_overlap_among_screened_candidates_mm'] is None:
        result['reason']='At least one center node is numerically at first touch or no screened gap exists.'
        return result
    check(a['boundary_band_mm']==1.e-8 and a['min_abs_overlap_among_screened_candidates_mm']>a['boundary_band_mm'],
          'The centered contact branch has an inconsistent reported clearance')
    for j in range(1,8):
        h=step/(2**j)
        v=validate_loaded(cp,x,theta,d,penalty,W,hc,g,active,a,h,spring_stiffness=stiffness,guard=guard)
        names=[p['direction'] for p in v['probes']]
        check(names==['random_0','random_1','finger_0','finger_1'],'Wrong actual shell and spring probe set')
        resolved=all(p['tests'][1]['action_l2']>p['comparison_tolerance'] for p in v['probes'])
        result['probes'].append(dict(step=h,half=h/2,directions=names,count=len(names),all_actions_resolved=resolved,
            all_actual_HVPs_consistent=v['all_probed_HVPs_consistent'],all_actual_active_sets_fixed=v['all_probed_active_sets_unchanged'],
            readings=[dict(direction=p['direction'],active_fixed=p['active_set_unchanged_at_both_steps'],
               half_step_consistent=p['half_step_consistent'],half_step_error=p['tests'][1]['centered_error_l2'],
               centered_actions_step_half_l2_difference=p['coarse_to_half_l2'],
               predicted_action_l2=p['tests'][1]['action_l2'],
               floating_floor_by_step=[j['floating_floor'] for j in p['tests']],
               error_tolerance=p['comparison_tolerance']) for p in v['probes']]))
        if resolved and v['all_probed_HVPs_consistent'] and v['all_probed_active_sets_unchanged']:
            result['final_classification']='resolved_positive_at_measured_two_spring_same_field_probes'
            result['measured_active_side_lowest']=prior['active_side_lowest']
            result['active_side_lowest_minus_original_tolerance']=prior['active_side_lowest']-prior['tolerance']
            result['numerical_basis']='No centered node within the original 1e-8 mm band. The complete active-branch matrix and lowest-vector checks are those already measured at this x,d. The four recalibrated directions keep the same active nodes after step refinement.'
            break
    return result
