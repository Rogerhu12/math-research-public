"""Read one signed source Ritz endpoint with the complete saved coordinate frame and gradients."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays

def terminal(q,work):
    run,pack=archive(q,work)
    with pack as z:
        sm=json.loads(member(z,run,q['summary_member']))
        detail=json.loads(member(z,run,q['detailed_member']))
        state=raw_arrays(z,run,q['endpoint'])
        x,d=state['x'],state['d'];meta=json.loads(state['metadata'].item())
        final=sm['final'];contract=meta['model_contract']
        check(run['script_sha256']==q['producer_sha256']==sm['producer_sha256']==contract['producer_sha256']
              and sm['stage']=='complete' and sm['endpoint']==q['endpoint'] and
              sm['detailed_sha256']==run['outputs'][q['detailed_member']]['sha256']==q['detailed_sha256'] and
              run['outputs'][q['summary_member']]['sha256']==q['summary_sha256'] and
              run['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256'],'Signed producer or terminal member differs')
        check(raw(x)==q['x_sha256']==meta['x_sha256']==final['x_sha256'] and raw(d)==meta['d_sha256'] and
              np.array_equal(d,np.zeros(2)) and final==meta['observed']==detail['final'] and
              final['proper_pose'] and final['constraint_residual']<1.e-7 and final['projected_inf']<=2.e-5,
              'Nonmatching actual equilibrium or control')
        if q['kind']=='K20-terminal-30':
            oldK=20; older=contract['K16']['parent_model_contract']
            model={k.split('/')[-1]:v for k,v in older['frozen_model'].items() if k.startswith('scripts/') and k.endswith('.py')}
            geometry=older['geometry'];params=older['parameters']
            check(contract['nested_K']==20 and contract['M']==8 and contract['source']=='g5t512' and
                  meta['rule']=='K20-g5t512' and sm['parent']['direction']==q['direction'] and
                  meta['origin']==dict(K16=sm['parent']['K16'],direction=q['direction']) and
                  q['index']=={'increasing':6,'decreasing':138}[q['direction']],'Wrong K20 control or chronology')
            target=dict(K=20,M=8,theta_deg=older['theta_deg'],radial=params['contact_radial'],
                        angular=params['contact_angular'],penalty=params['penalty'])
            head=sm['spectrum_head'];refine=sm.get('K20_contact_probe_refinement')
            fingers=sm['local_indentation']['fingers']
            old_hand={'drive_torque_Nm':final['drive_torque_Nm'],'contact_J':final['contact_J']}
            for label,f in zip(('plus','minus'),fingers):
                for name in ('active_area_mm2','outward_center_force_N','pressure_normal_force_N',
                             'peak_overlap_mm','inward_from_fitted_family_mm'):
                    old_hand[label+'_'+name]=f[name]
        elif q['kind']=='K16-terminal-80':
            oldK=16; older=contract['parent_contract']['parent_contract']['parent_contract']['original_source']
            params=older['parameters'];geometry=older['physical_geometry'];model=older['model']
            check(contract['K']==16 and contract['M']==8 and contract['source_rule']=='g5t512' and
                  meta['rule']=='g5t512' and q['index']==16 and q['direction']=='increasing','Wrong K16 control or chronology')
            target=dict(K=16,M=8,theta_deg=contract['theta_deg'],radial=contract['contact_radial'],
                        angular=contract['contact_angular'],penalty=contract['penalty'])
            head=sm['spectrum_head'];refine=sm.get('spectrum_refinement')
            old_hand={k:v['fine'] for k,v in sm['hand_adjacent'].items()}
        elif q['kind'] in ('K24-terminal-30','K20-terminal-80','K24-terminal-80'):
            oldK=20 if q['kind']=='K20-terminal-80' else 24
            parent=contract['parent_contract']
            check(contract['K']==oldK and contract['M']==8 and sm['target_K']==oldK and sm['coarse_K']==oldK-4
                  and contract['source_rule']=='g5t512' and meta['rule']=='g5t512' and meta['origin']==sm['parent']
                  and q['direction']==sm['parent']['direction'] and q['index']==sm['parent']['index']
                  and sm['parent']['x_sha256']==q['registered_parent_x_sha256'],'Wrong measured radial terminal or held direction')
            if q['kind']=='K24-terminal-30':
                older=parent['K16']['parent_model_contract'];params=older['parameters'];geometry=older['geometry']
                model={k.split('/')[-1]:v for k,v in older['frozen_model'].items() if k.startswith('scripts/') and k.endswith('.py')}
            else:
                if q['kind']=='K24-terminal-80':
                    check(sm['parent']['kind']=='K20-terminal-80' and parent['K']==20 and parent['M']==8
                          and sm['face_comparison_sampling']['fine_final']==[96,512]
                          and sm['face_comparison_sampling']['parent_field_sha256']==sm['parent']['x_sha256'],
                          'Different matched radial read or measured fine-pad K20 predecessor')
                    parent=parent['parent_contract']
                older=parent['parent_contract']['parent_contract']['parent_contract']['original_source']
                params=older['parameters'];geometry=older['physical_geometry'];model=older['model']
            target=dict(K=oldK,M=8,theta_deg=contract['theta_deg'],radial=contract['contact_radial'],
                        angular=contract['contact_angular'],penalty=contract['penalty'])
            head=sm['spectrum_head'];refine=sm.get('spectrum_refinement')
            old_hand={k:v['fine'] for k,v in sm['hand_adjacent'].items()}
        elif q['kind']=='K24-M12-terminal-30':
            oldK=24; m_order=12
            check(sm['schema']=='q151-held-fixed-radial-order-azimuthal-comparison-v1'
                  and (sm['fixed_K'],sm['coarse_M'],sm['target_M'])==(24,8,12)
                  and (contract['K'],contract['M'])==(24,12) and contract['source_rule']=='g5t512'
                  and meta['rule']=='g5t512' and meta['origin']==sm['parent']
                  and sm['parent']['kind']=='K24-terminal-30' and sm['parent']['x_sha256']==q['registered_parent_x_sha256']
                  and q['index']==sm['parent']['index'] and q['direction']==sm['parent']['direction'],
                  'Different signed azimuthal order, hand history or physical parent')
            radial_contract=contract['parent_contract']
            older=radial_contract['parent_contract']['K16']['parent_model_contract']
            params=older['parameters'];geometry=older['geometry']
            model={k.split('/')[-1]:v for k,v in older['frozen_model'].items() if k.startswith('scripts/') and k.endswith('.py')}
            target=dict(K=oldK,M=m_order,theta_deg=contract['theta_deg'],radial=contract['contact_radial'],
                        angular=contract['contact_angular'],penalty=contract['penalty'])
            head=sm['spectrum_head'];refine=sm.get('spectrum_refinement')
            old_hand={k:v['fine'] for k,v in sm['hand_adjacent'].items()}
        else:raise ValueError('Unregistered held Ritz terminal family')
        target.update(A_sha256=contract['A_sha256'],W_sha256=contract['W_sha256'])
        n=3*(2*target['M']+1)*oldK+15; allowed=n-6
        check(target==q['registered_control'] and x.shape==(n,) and head==detail['spectrum_head'] and
              head['dimension']==allowed and head['classification']==q['spectrum_classification'] and
              head['active_side_lowest']==q['lowest_active_side'] and head['tolerance']==q['spectrum_tolerance'] and
              head['classification'] in ('resolved_positive','inconclusive_active_set_switch_at_probe'),
              'Different control, complete dimension or original spectrum classification')
        ref=sm['terminal_arrays'];refs=ref['files']
        def array(k):
            v=refs[k]; check(v['npz_sha256']==run['outputs'][v['path']]['sha256'],'Unsigned derivative/frame block '+k)
            a=raw_arrays(z,run,v['path'])['values']
            check(raw(a)==v['raw_sha256'] and list(a.shape)==v['shape'],'Different registered array '+k)
            return a
        frame={k:array(k) for k in ('A','shell_gradient','contact_gradient','projected_total')}
        for k,width in [('W',allowed),('H0',n)]:
            names=[k+'_rows_'+str(i) for i in range(0,n,256)]
            check(set(names)=={key for key in refs if key.startswith(k+'_rows_')},'Incomplete matrix spans '+k)
            rows=[]
            for i,name in zip(range(0,n,256),names):
                a=array(name);check(a.shape==(min(256,n-i),width),'Wrong coordinate matrix dimensions '+name)
                rows.append(a)
            frame[k]=np.concatenate(rows,axis=0)
        check(ref['x_sha256']==raw(x) and ref.get('d_sha256',raw(d))==raw(d) and
              raw(frame['W'])==ref['W_sha256']==target['W_sha256'] and raw(frame['A'])==target['A_sha256'] and
              ('H0_sha256' not in ref or raw(frame['H0'])==ref['H0_sha256']) and
              frame['A'].shape==(6,n) and frame['shell_gradient'].shape==frame['contact_gradient'].shape==(n,) and
              frame['projected_total'].shape==(allowed,) and
              np.allclose(frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']),frame['projected_total'],
                          rtol=2.e-8,atol=2.e-9),'Wrong saved frame or signed derivative at terminal equilibrium')
    return dict(x=x,d=d,final=final,original_spectrum=head,refinement=refine,control=target,frame=frame,
                physics=dict(model=model,geometry=geometry,parameters=params),contract=contract,
                face={k:v['fine'] for k,v in sm['face_adjacent'].items()},face_sampling=sm['face_sampling'],hand=old_hand,
                saved_principal_extrema=detail.get('current_peak_coordinates'),saved_fingers=detail.get('current_hand',{}).get('fingers'))

def stability(head, refinement=None):
    label=head['classification']
    if label=='resolved_positive':
        check(head['active_side_lowest']>head['tolerance'],'Nonpositive stored finite contact spectrum')
    elif label=='inconclusive_active_set_switch_at_probe' and refinement:
        check(refinement['original_classification']==label and refinement['original_full_dimension']==head['dimension']
              and refinement['original_complete_matrix_lambda']==head['active_side_lowest']
              and refinement['original_tolerance']==head['tolerance'],'Refinement bound belongs to a different matrix')
        if refinement['final_classification'] in ('resolved_positive_by_same_field_common_lower_bound',
                                                 'resolved_positive_at_refined_same_field_probes'):
            check(refinement['lower_bound']>head['tolerance'],'Insufficient measured lower bound')
            label=refinement['final_classification']
    return label
