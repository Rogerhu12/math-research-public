"""Use the last accepted measured H.6 field in every registered history, including unfinished source corrections."""
import json

import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def actual_fields(plan,folder):
    selection=BASE/plan['original_selection']
    check(digest(selection)==plan['selection_sha256'],'Changed actual H.6 selection')
    selected=json.loads(selection.read_bytes())
    reg=plan['source_result'];run,pack=branch_archive(reg,folder)
    parents={};fields={}
    for name in plan['fields']:
        fixture,_=name.rsplit('-',1)
        if fixture in parents:continue
        native=selected['fixtures'][fixture]['archive'];rr,source=archive(native,folder)
        with source as zn:cycle=json.loads(member(zn,rr,'cycle.json'))
        check(cycle['model_source_sha256'] and rr['source_fields_sha256']==run['source_fields_sha256']
              and cycle['parameters']['h']==.6 and cycle['parameters']['gtol']==2e-5,'Different source model or original tolerance')
        parents[fixture]=dict(parameters=cycle['parameters'],geometry=rr['source_fields_sha256'],model=cycle['model_source_sha256'],archive=native)
    with pack as z:
        def read_json(name):return json.loads(member(z,run,name))
        def array(prefix,ref):
            name=prefix+ref['path'];a=raw_arrays(z,run,name)['values']
            check(raw(a)==ref['raw_sha256'] and list(a.shape)==ref['shape'] and run['outputs'][name]['sha256']==ref['npz_sha256'],
                  'Different retained physical array '+name)
            return a
        summary=read_json('three_fixture_summary.json')
        check(run['outputs']['three_fixture_summary.json']['sha256']==reg['summary_sha256']
              and summary['plan_sha256']==plan['selection_sha256'] and summary['producer_sha256']==run['script_sha256']==plan['producer_sha256'],
              'Different source continuation')
        matrices={k:array('',v) for k,v in read_json('frames.json').items()}
        check(matrices['H0'].shape==(627,627) and all(matrices['A_'+e].shape==(m,627) and matrices['W_'+e].shape==(627,627-m)
              for e,m in [('free',6),('sync',7)]),'Different original source reference')
        for name,ref in plan['fields'].items():
            fixture,istr=name.rsplit('-',1);parent=parents[fixture];origin=selected['fixtures'][fixture]['fields'][istr]
            prefix='fields/'+name+'/';marker=prefix+'source_at_original.json';initial=read_json(marker)
            check(summary['fields'][name]['source_observations_sha256']==run['outputs'][marker]['sha256']==ref['original_source_sha256'] and
                  initial['origin']==origin and initial['source']['operator_identity']==initial['operator'] and initial['records_relative_to']=='original',
                  'Different first source evaluation '+name)
            pin=prefix+'progress.json';term=prefix+'terminal.json'
            has=pin in run['outputs'];terminal=read_json(term) if term in run['outputs'] else {}
            gp=ep=cp=pd=None;prior_face=None
            if has:
                ptr=read_json(pin);fn=prefix+ptr['file'];saved=raw_arrays(z,run,fn);meta=json.loads(saved['metadata'].item())
                x,d=saved['x'],saved['d'];ob=ptr['observed'];contract=ptr['model_contract'];shared=contract['shared']
                check(run['outputs'][pin]['sha256']==ref['progress_sha256'] and run['outputs'][fn]['sha256']==ptr['state_sha256']==ref['endpoint_sha256']
                      and ptr['origin']==meta['origin']==origin and ptr['rule']==meta['rule']=='g5t512' and meta['observed']==ob
                      and meta['model_contract']==contract and contract['fixture']==fixture and contract['theta_deg']==origin['theta_deg']
                      and shared['frame_sha256']=={k:raw(v) for k,v in matrices.items()} and shared['geometry']==parent['geometry']
                      and shared['model']==parent['model'] and shared['source_plan']==plan['selection_sha256']
                      and contract['h_mm']==.6 and contract['contact']==[48,1536,128.,1.]
                      and raw(x)==ob['x_sha256']==meta['x_sha256'] and raw(d)==ob['d_sha256']==meta['d_sha256'],
                      'Different accepted source checkpoint '+name)
                same_initial=raw(x)==origin['x_sha256'] and raw(d)==origin['d_sha256']
                where='last accepted source correction'
                if term in run['outputs']:
                    check(run['outputs'][term]['sha256']==ref['terminal_sha256'],'Different last available terminal claim')
                if terminal.get('state_sha256')==ptr['state_sha256'] and terminal.get('gradient_files'):
                    check(terminal['origin']==origin and terminal['final']==ob and terminal['stationary'],'Terminal derivatives are not for this state')
                    vals={k:array(prefix,v) for k,v in terminal['gradient_files'].items()}
                    gp,cp,pd=vals['shell_gradient'],vals['contact_gradient'],vals['contact_travel_gradient']
                    ep=vals['projected_total'];where=terminal['stage']
                    if 'face_sampling' in terminal:
                        prior_face=dict(grid=terminal['face_grid'],envelope=terminal['surface'],coordinates=terminal['peak_coordinates'],
                                        **terminal['face_sampling'])
                    if where=='complete measured source field':
                        sn=prefix+'spectrum.json';proof=read_json(sn)
                        check(run['outputs'][sn]['sha256']==terminal['spectrum_sha256']==ref['spectrum_sha256'] and
                              proof['owner']==[ob['operator_identity'],raw(x),raw(d)] and
                              len(proof['spectrum']['sorted_eigenvalues'])==terminal['total_allowed'],'Different actual F15 spectrum')
            else:
                check(not any(k in ref for k in ('progress_sha256','endpoint_sha256','terminal_sha256')) and not terminal,
                      'A more recent source checkpoint was lost')
                same_initial=True;where='registered original with complete G5 gradient';ob=initial['source']
            if gp is None and same_initial:
                vals={k:array(prefix+'original/',v) for k,v in initial['records'].items()}
                if has:check(np.array_equal(x,vals['x']) and np.array_equal(d,vals['d']),'Different original and accepted field')
                x,d=vals['x'],vals['d'];gp,cp,pd=vals['shell_gradient'],vals['contact_gradient'],vals['contact_travel_gradient'];ep=vals['projected_total']
            p=parent['parameters'];W=matrices['W_'+p['end']];soft=p['gap']=='compliant'
            check(x.shape==(627,) and d.shape==(2,) and raw(x)==ob['x_sha256']==ref['x_sha256']
                  and raw(d)==ob['d_sha256']==ref['d_sha256'] and (soft or np.array_equal(d,np.zeros(2))) and ob['operator_identity']==initial['operator']
                  and ob['proper_pose'] and ob['constraint_residual']<1.e-7 and ob['source_rule']=='g5t512'
                  and ob['total_potential_J']<=initial['source']['total_potential_J']+2.e-11,'Different candidate for phase continuation '+name)
            if gp is not None:
                check(gp.shape==cp.shape==(627,) and pd.shape==(2,),'Incomplete original projected work')
                projected=W.T@(gp+cp)
                if soft:projected=np.r_[projected,pd+p['finger_stiffness']*d]
                check(np.allclose(projected,ep,rtol=2.e-7,atol=2.e-8) and abs(max(abs(projected))-ob['projected_inf'])<2.e-8,
                      'Different complete original work '+name)
            fields[name]=dict(fixture=fixture,x=x,d=d,shell_gradient=gp,shell_J=ob['shell_J'],observed=ob,origin=origin,
                              prior_face=prior_face,original_status=where,source_anchor=ref)
    return parents,fields,matrices
