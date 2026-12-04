"""Restore the actual 2048-source H080 soft-finger state and its same-field 4096 virtual work."""
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_H080_pressure36_measured_1024_4f20805d import measured as measured_1024
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def measured(q,folder):
    file=BASE/q['producer_plan']
    check(digest(file)==q['producer_plan_sha256'],'Different actual 2048-source registration')
    pp=json.loads(file.read_bytes())
    parent=measured_1024(pp['anchor'],folder)
    run,pack=archive(q,folder)
    with pack as z:
        for name,v in q['members'].items():
            check(run['outputs'][name]['sha256']==v,'Different registered physical member '+name)
        def read(name):return json.loads(member(z,run,name))
        s=read('angular_summary.json');ptr=read('progress.json');sp=read('spectrum2048.json')
        ind=read('indentation2048.json');ep=raw_arrays(z,run,q['endpoint'])
        x,d=ep['x'],ep['d'];md=json.loads(ep['metadata'].item());f=s['final'];c=ptr['model_contract'];actual=sp['spectrum']
        check(run['script_sha256']==s['producer_sha256']==q['producer_sha256'] and s['plan_sha256']==q['producer_plan_sha256']
              and run['job']['args'][run['job']['args'].index('--plan-sha256')+1]==s['plan_sha256'] and s['stage']=='complete'
              and run['source_fields_sha256']==parent['root']['geometry'] and s['parent']==pp['anchor']==ptr['origin']==md['origin']
              and q['control_reg']==s['parent']['control_reg'] and s['old']==parent['summary']['final'] and
              s['previous_spectrum']==parent['summary']['spectrum_head'] and c==md['model_contract'] and c['parent']==parent['source_contract']
              and c['source']==ptr['rule']==md['rule']==f['source_rule']=='g5t2048' and c['spring_indices']==[2997,2998]
              and c['endpoint']==s['parent']['endpoint_sha256'] and c['source_plan']==s['plan_sha256'] and c['producer']==s['producer_sha256'],
              'Different historical source, pad operator or inherited physical reference')
        check(s['endpoint']==q['endpoint']==ptr['file'] and s['endpoint_sha256']==ptr['state_sha256']==q['endpoint_sha256']==
              run['outputs'][q['endpoint']]['sha256'] and f==ptr['observed']==md['observed'] and f['proper_pose']
              and f['constraint_residual']<1e-7 and f['projected_inf']==q['source_inf']<=2e-5 and
              x.shape==(3003,) and d.shape==(2,) and np.all(d>0) and np.array_equal(d,f['finger_travel_mm'])
              and raw(x)==q['x_sha256']==f['x_sha256']==md['x_sha256']==ptr['x_sha256']==ind['x_sha256'] and
              raw(d)==q['d_sha256']==f['d_sha256']==md['d_sha256']==ptr['d_sha256']==ind['finger_travel_sha256'],
              'Different measured M20/36 shell displacement or either spring')
        check(sp['owner']==[raw(x),raw(d),f['operator_identity']] and s['matched_face_grid']==[48,512] and
              actual['dimension']==len(actual['sorted_eigenvalues'])==2999 and
              s['spectrum_head']=={k:actual[k] for k in s['spectrum_head']} and
              np.all(np.diff(actual['sorted_eigenvalues'])>=0) and actual['sorted_eigenvalues'][0]==actual['active_side_lowest']
              and s['spectrum_sha256']==q['members']['spectrum2048.json'] and (sp['same_field_soft_probe_refinement']['final_classification'] if sp['same_field_soft_probe_refinement'] else actual['classification'])==
              s['effective_classification']==q['effective_classification'],'Different measured 2048-source spectrum')
        def array(ref,shape,prefix=''):
            key=prefix+ref['path'];v=raw_arrays(z,run,key)['values']
            check(v.shape==shape and list(shape)==ref['shape'] and raw(v)==ref['raw_sha256'] and
                  run['outputs'][key]['sha256']==ref['npz_sha256'],'Different archived force '+key)
            return v
        replay=read('retained_frame_replay.json');cross=array(replay['combined_cross'],(2967,36),'retained_frame/')
        check(s['retained_frame_replay']['receipt_sha256']==run['outputs']['retained_frame_replay.json']['sha256'] and
              replay['current_combined_sha256']==c['physical_W']==s['retained_frame_replay']['current_sha256'] and
              replay['combined_cross']['npz_sha256']==q['members']['retained_frame/reference_arrays/bulk_local_cross.npz'],
              'Changed archived 36-column dense product from the genuine 2048 field')
        fields={k:array(s['state_arrays'][k],dim) for k,dim in (
            ('shell_gradient',(3003,)),('contact_gradient',(3003,)),('contact_travel_gradient',(2,)),('spring_gradient',(2,)),('projected_total',(2999,)))}
        alt=s['independent']['g5t4096'];ob=alt['observed']
        target=array(alt['shell_gradient'],(3003,),'independent_work/g5t4096/')
        check(not alt['stationary'] and ob['source_rule']=='g5t4096' and ob['projected_inf']==q['readback_inf']>2e-5
              and raw(target)==q['readback_raw_sha256'] and ob['x_sha256']==raw(x) and ob['d_sha256']==raw(d)
              and ob['operator_identity']==f['operator_identity'] and s['independent']['g3t2048']['stationary']
              and np.array_equal(fields['spring_gradient'],d),'Different signed G5x4096 failure or independent spring coordinate')
    W0=parent['bulk_frame']['W'];L=parent['added'];C=parent['coupling']
    def joint(gs):
        work=gs+fields['contact_gradient'];ow=W0.T@work[:2967]
        return np.r_[ow,L.T@work[2967:]-C.T@ow,fields['contact_travel_gradient']+d]
    g=joint(fields['shell_gradient']);gt=joint(target)
    err=float(np.max(abs(g-fields['projected_total'])))
    check(np.allclose(g,fields['projected_total'],rtol=2e-7,atol=2e-8)
          and abs(max(abs(gt))-ob['projected_inf'])<2e-8 and np.allclose(-fields['contact_travel_gradient'],f['finger_N'],rtol=2e-7,atol=2e-8),
          'Different joint shell and two-spring material works')
    prev_x=parent['x'];prev_d=parent['d'];prev_target=parent['independent_shell_gradient'];prev_terms=parent['fields']
    dx=x-prev_x;dd=d-prev_d
    prior_slope=float((prev_target+prev_terms['contact_gradient'])@dx+(prev_terms['contact_travel_gradient']+prev_d)@dd)
    parent.update(coordinate_cross=cross,previous_x=prev_x,previous_d=prev_d,previous_2048_directional_work_Nmm=prior_slope,
                  actual_spectrum=actual,actual_spectrum_owner=sp['owner'],x=x,d=d,fields=fields,summary=s,source_contract=c,full_gradient_replay_inf=err,
                  independent_shell_gradient=target,independent_observed=ob,indentation=ind)
    return parent
