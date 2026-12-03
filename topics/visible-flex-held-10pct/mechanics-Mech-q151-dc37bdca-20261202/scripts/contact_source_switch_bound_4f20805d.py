"""Reassess an actual contact probe switch using its measured full-matrix lowest eigenvalue and the same physical tangent."""
import numpy as np
from contact_F15_30deg_fine_4f20805d import check


def local_bound(cp, x, theta, d, penalty, W, keys, guard):
    """Lower envelope of centered finite-model unilateral tangents with the marked nodes allowed to switch."""
    from contact_loaded_tangent_4f20805d import visit, keys_for, local_tangent, projected_jets
    n = W.shape[1]
    near_mm = 1.e-8
    widths = (1.e-5, 1.e-3, .1, 1.)
    for width in widths:
        found = set()
        selected = set()
        normal = np.zeros((n,n))
        geometry = 0.
        counts = [0,0]
        max_gap = 0.
        def collect(band,r,u,factor,take,finger,p,q,nu,jac,offset,direction,distance,gap,kw,axis,near):
            nonlocal geometry, max_gap
            ids = keys_for(band, r[take], u[take], finger)
            marked = np.array([key in keys or abs(v)<=near_mm for key,v in zip(ids,gap)])
            if not marked.any():return
            loc = np.flatnonzero(marked)
            cur = projected_jets(band,r,u,factor,take[loc],W,finger,False)
            args = (p[loc],q[loc],nu[loc],jac[loc],offset[loc],direction[loc],distance[loc])
            _,K0 = local_tangent(*args,np.zeros(len(loc)),kw[loc],axis)
            _,Kp = local_tangent(*args,abs(gap[loc]),kw[loc],axis)
            for j,h in enumerate(loc):
                key = ids[h]
                selected.add(key)
                if key in keys:found.add(key)
                J = cur[j]
                if gap[h]>0:
                    normal[:] += J.T @ ((K0[j]+K0[j].T)/2) @ J
                    counts[0] += 1
                else:
                    counts[1] += 1
                # QR preserves all nonzero eigenvalues of the allowed-coordinate pressure-curvature part.
                R = np.linalg.qr(J.T,mode='r')
                G = Kp[j]-K0[j]
                geometry += float(np.linalg.norm(R@((G+G.T)/2)@R.T,2))
                max_gap = max(max_gap,abs(float(gap[h])))
        _,base=visit(cp,x,theta,d,penalty,width,collect,guard=guard)
        if found==keys:
            loss=float(np.linalg.eigvalsh((normal+normal.T)/2)[-1]) if counts[0] else 0.
            return normal,dict(all_measured_switched_nodes_located=True,original_switch_count=len(keys),
                        included_near_or_switched=len(selected),initially_active=counts[0],initially_inactive=counts[1],
                        center_near_zero_band_mm=near_mm,max_participating_abs_gap_mm=max_gap,
                        minimum_material_abs_gap_mm=base['min_abs_overlap_among_screened_candidates_mm'],
                        removable_normal_PSD_operator_norm=max(0.,loss),pressure_curvature_operator_allowance=geometry,
                        scope='Numerical lower estimate for the marked center nodes on this one discrete double-precision geometry. The 1e-8 mm near-node selection and measured absolute gaps are numerical diagnostics. The calculation supplies no enclosure of a continuum geometry error or of a finite displacement neighborhood.')
    return None,dict(all_measured_switched_nodes_located=False,missing_count=len(keys-found))


def refine(prior, cp, x, theta, d, penalty, W, step, gtol, guard, full=None):
    from contact_loaded_tangent_4f20805d import assemble_loaded, validate_loaded, visit
    result=dict(original_classification=prior['classification'],original_full_dimension=prior['dimension'],
                original_complete_matrix_lambda=prior['active_side_lowest'],original_tolerance=prior['tolerance'],
                final_classification=prior['classification'])
    if prior['classification']!='inconclusive_active_set_switch_at_probe':return result
    check(prior['proper_pose'] and prior['projected_inf']<=gtol and prior['dimension']==W.shape[1],
          'The stored matrix must belong to this stationary point in the complete admissible chart')
    old=prior['original_contact_gradient_validation']
    check(old['all_probed_HVPs_consistent'],'An activity-only refinement cannot resolve a different original failure')
    hc,g,active,asm=assemble_loaded(cp,x,theta,d,penalty,W,guard=guard)
    orig=prior['contact_assembly']
    check(orig['active_set_sha256']==asm['active_set_sha256'] and orig['allowed_dimension']==W.shape[1]
          and abs(orig['contact_energy_Nmm']-asm['contact_energy_Nmm'])<=1.e-9+1.e-8*abs(orig['contact_energy_Nmm']),
          'The actual parent contact field, admissible map, or energy disagrees')
    result['actual_contact']={k:asm[k] for k in ('active_material_nodes','active_set_sha256',
        'min_abs_overlap_among_screened_candidates_mm','nodes_within_contact_boundary_band','boundary_switch_operator_scale')}
    result['numerical_scope']='One measured double-precision discrete state and its saved full admissible matrix; no validated geometry error or finite neighborhood bound.'
    result['original_contact_probes']=[dict(name=row['direction'],unchanged=row['active_set_unchanged_at_both_steps'],
        per_step=[dict(step=z['step'],plus_added=z['plus']['added_relative_to_center'],plus_removed=z['plus']['removed_relative_to_center'],
                       minus_added=z['minus']['added_relative_to_center'],minus_removed=z['minus']['removed_relative_to_center'])
                  for z in row['tests']]) for row in old['probes']]
    base_lambda=prior['active_side_lowest'];cut=prior['tolerance']
    if base_lambda<=cut:return result
    rng=np.random.default_rng(151883)
    directions=[(f'random_{i}',rng.standard_normal(W.shape[1])) for i in range(2)]
    lowest=next(v for v in old['probes'] if v['direction']=='lowest_total_mode')
    if not lowest['active_set_unchanged_at_both_steps']:
        if full is None:
            result['reason']='The stored lowest probe also switched and its direction was not archived. A matrix is required to reproduce its material IDs.'
            return result
        eigen,V=np.linalg.eigh((full+full.T)/2)
        check(abs(eigen[0]-base_lambda)<=1.e-8+1.e-7*abs(base_lambda),'The replayed full active-side eigenvalue differs')
        directions.append(('lowest_total_mode',V[:,0]))
    result['material_ID_probes']=[name for name,_ in directions]
    result['material_ID_probe_count']=len(directions)
    result['original_lowest_active_history_used_without_retesting']=lowest['active_set_unchanged_at_both_steps']
    keys=set()
    for _,v in directions:
        dx=W@(v/np.linalg.norm(v))
        for h in (step,-step,step/2,-step/2):
            measured,_=visit(cp,x+h*dx,theta,d,penalty,0.,None,guard=guard)
            keys.update(measured^active)
    P,bound=local_bound(cp,x,theta,d,penalty,W,keys,guard)
    result['common_tangent']=bound
    if P is not None:
        margin=base_lambda-bound['removable_normal_PSD_operator_norm']-bound['pressure_curvature_operator_allowance']
        bound['weyl_lower']=float(margin)
        if full is not None:
            lower=float(np.linalg.eigvalsh((full+full.T)/2-P)[0])-bound['pressure_curvature_operator_allowance']
            bound['direct_full_downdate_lower']=lower
            margin=max(margin,lower)
        if margin>cut:
            result['final_classification']='resolved_positive_by_same_field_common_lower_bound'
            result['lower_bound']=float(margin)
            return result
    trials=[]
    extra=[t for t in directions if t[0]=='lowest_total_mode']
    for exponent in range(1,8):
        h=step/2**exponent
        test=validate_loaded(cp,x,theta,d,penalty,W,hc,g,active,asm,h,directions=extra,guard=guard)
        trials.append(dict(step=h,half=h/2,probed_directions=[a['direction'] for a in test['probes']],
                      probed_count=len(test['probes']),includes_lowest_total_mode=any(a['direction']=='lowest_total_mode' for a in test['probes']),
                      all_tested_gradient_checks=test['all_probed_HVPs_consistent'],
                      active_sets_fixed=test['all_probed_active_sets_unchanged'],
                      probes=[dict(name=a['direction'],unchanged=a['active_set_unchanged_at_both_steps'],
                               consistent=a['half_step_consistent'],half_absolute_HVP_error=a['tests'][1]['centered_error_l2'],
                               finite_difference_floor=a['tests'][1]['floating_floor']) for a in test['probes']]))
        if test['all_probed_HVPs_consistent'] and test['all_probed_active_sets_unchanged']:
            # Account for centered nodes still numerically indistinguishable from first touch.
            near,edge=local_bound(cp,x,theta,d,penalty,W,set(),guard)
            if near is not None:
                safe=base_lambda-edge['removable_normal_PSD_operator_norm']-edge['pressure_curvature_operator_allowance']
                result['center_near_node_bound']=dict(lower=float(safe),**edge)
                if safe>cut:
                    result['final_classification']='resolved_positive_at_refined_same_field_probes'
                    result['lower_bound']=float(safe)
            break
    result['refined_actual_probes']=trials
    return result
