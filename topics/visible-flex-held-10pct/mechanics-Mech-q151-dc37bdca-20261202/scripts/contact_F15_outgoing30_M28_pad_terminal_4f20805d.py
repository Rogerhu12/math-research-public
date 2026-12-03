"""Authenticate the original six coefficient modules and two launcher/readback modules of the actual M28 branch."""
import json
from pathlib import Path

import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_higher_angular_terminal_4f20805d import old_model
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_source_path_signed_terminal_4f20805d import stability

COEFFICIENTS = {
    'contact_cycle_4f20805d.py','contact_waist_4f20805d.py','free_shell_4f20805d.py',
    'q151_ritz.py','q151_geometry.py','ritz_tangent.py',
}
AUXILIARIES = {'contact_run_4f20805d.py','contact_readback_4f20805d.py'}
ANGLE_ROOT = Path('results/runs/47016983500/extension-1-local-angles-h060-fixed-free-L2-25to35/output')
ANGLE_SUMMARY_SHA = 'e779b2fed203b92462ed4e14879cf9cb8ab92920a76f786ece70060396ea7cc3'
ANGLE_CYCLE_SHA = 'd13ee86a94e6f7ec0441e9e4dbbbc61af62a3b3046971d252dde7e83f37e29f5'


def source_roles(producer,native,identity,base=BASE):
    summary=base/ANGLE_ROOT/'angle_path_run.json'
    cycle=base/ANGLE_ROOT/'increasing-1.25/cycle.json'
    check(digest(summary)==ANGLE_SUMMARY_SHA and digest(cycle)==ANGLE_CYCLE_SHA,
          'Different original 1.25-degree source publication')
    published=json.loads(summary.read_bytes())
    actual=json.loads(cycle.read_bytes())
    original=identity['source']
    check(published['archive_id']==original['artifact_id'] and published['archive_sha256']==original['zip_sha256']
          and published['source_commit']==original['source_sha'] and str(published['source_run'])==str(original['run']),
          'Different native parent of the actual 1.25-degree source')
    source=published['producer_files']
    check(set(source)=={'scripts/'+k for k in COEFFICIENTS|AUXILIARIES}|{'parameters/extension_jobs_4f20805d.json'},
          'Different role inventory in the frozen producer')
    bundle={k:source['scripts/'+k] for k in COEFFICIENTS|AUXILIARIES}
    check(producer==bundle,'A frozen source or auxiliary file differs along the M28 ancestry')
    expected={k:bundle[k] for k in COEFFICIENTS}
    check(native==actual['model_source_sha256']==expected,'A native coefficient file differs')
    return dict(native_coordinate_sources=dict(sorted(native.items())),
                auxiliary_python_files={k:bundle[k] for k in sorted(AUXILIARIES)},
                workflow_parameter_sha256=source['parameters/extension_jobs_4f20805d.json'],
                source_commit=published['producer_commit'],signed_angle_summary=ANGLE_SUMMARY_SHA,
                signed_angle_cycle=ANGLE_CYCLE_SHA,
                comparison='The M28 ancestry retains all eight signed Python files. Both actual cycle records retain the six coordinate-producing modules.')


def endpoint(q,native,identity,folder):
    check(q['kind']=='registered-angular-peak' and q['registered_control']['K']==24
          and q['registered_control']['M']==28 and q['h_mm']==.6 and q['index']==6
          and q['direction']=='increasing','This frozen replay is for the actual outgoing M28 field')
    run,pack=archive(q,folder)
    with pack as z:
        sm=json.loads(member(z,run,q['summary_member']))
        detail=json.loads(member(z,run,q['detailed_member']))
        arr=raw_arrays(z,run,q['endpoint'])
        x,d=arr['x'],arr['d'];meta=json.loads(arr['metadata'].item());model=meta['model_contract']
        obs=sm['final'];k,m,theta=model['K'],model['M'],model['theta_deg']
        check(q['kind'] in ('registered-angular-peak','registered-radial-peak') and
              sm['stage']=='complete' and sm['parent']==meta['origin'] and sm['parent']['x_sha256']==q['registered_parent_x_sha256']
              and meta['rule']=='g5t512' and model['source_rule']=='g5t512' and detail['final']==meta['observed']==obs
              and raw(x)==obs['x_sha256']==meta['x_sha256']==q['x_sha256'] and raw(d)==obs['d_sha256']==meta['d_sha256']
              and sm['endpoint']==q['endpoint'] and run['script_sha256']==q['producer_sha256']==sm['producer_sha256']==model['producer_sha256']
              and run['outputs'][q['summary_member']]['sha256']==q['summary_sha256']
              and run['outputs'][q['detailed_member']]['sha256']==q['detailed_sha256']==sm['detailed_sha256']
              and run['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256'] and obs['proper_pose']
              and obs['constraint_residual']<1.e-7 and obs['projected_inf']<=2.e-5,'Different registered physical anchor')
        row=native['states'][q['index']]
        check(row['direction']==q['direction'] and abs(theta-row['theta_deg'])<=4*np.spacing(max(1.,abs(theta)))
              and sm['parent']['index']==q['index'],'Different native history index or angle')
        p=native['parameters'];soft=p['gap']=='compliant'
        n=3*(2*m+1)*k+15;allowed=n-6+(2 if soft else 0)
        check(p['end']=='free' and p['K']==12 and p['M']==8 and x.shape==(n,) and d.shape==(2,)
              and np.array_equal(d,obs['finger_travel_mm']) and (soft or np.array_equal(d,np.zeros(2))),
              'Different measured dimensions or pad displacement')
        check(k==sm['fixed_K']==24 and m==sm['target_M']==28 and sm['coarse_M']==24
              and sm['schema']=='q151-held-fixed-radial-order-azimuthal-comparison-v1' and
              p['h']==.6 and not soft and theta==q['theta_deg'],'Different outgoing M28 shell family')
        step=(model['contact_radial'],model['contact_angular'],model['penalty'])
        controls=dict(K=k,M=m,theta_deg=theta,radial=step[0],angular=step[1],penalty=step[2],
                      W_sha256=model['W_sha256'],A_sha256=model['A_sha256'])
        check(controls==q['registered_control'],'Different measured operator or chart')
        physics=old_model(model,q['kind'],theta,step)
        role_read=source_roles(physics['model'],native['model_source_sha256'],identity)
        physics['model']=role_read['native_coordinate_sources']
        physics['producer_auxiliaries']=role_read['auxiliary_python_files']
        for key in ('h','K','M','nr','nt','radius','finger_stiffness','gtol','gap','end','hessian_step'):
            check(p[key]==physics['parameters'][key],'Original fixture differs at '+key)
        head=sm['spectrum_head'];ref=sm.get('spectrum_refinement',sm.get('spectrum_switch_refinement'))
        check(head==detail['spectrum_head']==q['declared_spectrum'] and head['dimension']==allowed and
              stability(head,ref)==q['effective_classification'],'Different registered loaded spectrum')
        if 'spectrum' in detail:
            complete_spectrum=detail['spectrum']
            spectrum_member=q['detailed_member']
        else:
            spectrum_member='current_soft_spectrum.json' if soft else 'current_fixed_spectrum.json'
            check(run['outputs'][spectrum_member]['sha256']==sm['spectrum_sha256'],'Different signed whole-matrix spectrum')
            complete_spectrum=json.loads(member(z,run,spectrum_member))['spectrum']
        eigen=np.asarray(complete_spectrum['sorted_eigenvalues'])
        check(all(complete_spectrum[key]==value for key,value in head.items()) and eigen.shape==(allowed,)
              and np.isfinite(eigen).all() and (np.diff(eigen)>=0).all() and eigen[0]==head['active_side_lowest']
              and complete_spectrum.get('same_discrete_field_refinement')==ref,'Incomplete or different original admissible spectrum')
        spectrum_evidence=dict(member=spectrum_member,sha256=run['outputs'][spectrum_member]['sha256'],
                               actual_eigenvalue_count=allowed,first=float(eigen[0]),last=float(eigen[-1]))
        assembly='original'
        grouped_sha=None
        if 'grouped_material_tangent_sha256' in sm:
            trace_name='grouped_material_tangent_actual.json'
            check(run['outputs'][trace_name]['sha256']==sm['grouped_material_tangent_sha256'],'Different signed tangent assembly trace')
            trace=json.loads(member(z,run,trace_name));events=trace['events'];status=events[-1]['status']
            check(trace['x_sha256']==raw(x) and trace['W_sha256']==model['W_sha256'] and trace['source_rule']=='g5t512'
                  and status in ('complete','grouped tangent rejected; original implementation used'),
                  'Tangent method was not registered at the actual measured anchor')
            if status=='complete':
                check(events[-1]['physical_dimension']==len(x) and events[-1]['allowed_dimension']==allowed-2*soft
                      and any(t.get('status')=='initial complete multi-block matrix checked' for t in events),
                      'Missing measured complete-block calibration')
                assembly='grouped';grouped_sha=trace['operator_sha256']
        moment_sha=None
        if 'shoulder_moment_actual_sha256' in sm:
            name='shoulder_moment_actual.json'
            check(assembly=='original' and run['outputs'][name]['sha256']==sm['shoulder_moment_actual_sha256'],
                  'Unregistered mixture of material assembly modes')
            trace=json.loads(member(z,run,name));events=trace['events'];last=events[-1]
            check(trace['x_sha256']==raw(x) and trace['W_sha256']==model['W_sha256'] and trace['source_rule']=='g5t512'
                  and last['status'] in ('complete','shoulder moment tangent rejected; original stream used'),
                  'Wrong signed shoulder-moment terminal method')
            if last['status']=='complete':
                check(last['physical_dimension']==n and last['allowed_dimension']==allowed-2*soft and
                      any(e['status']=='initial complete shoulder matrices checked' for e in events),
                      'No complete source/allowed-matrix equivalence on the measured parent')
                assembly='shoulder-moment';moment_sha=trace['implementation_sha256']
        if 'material_operator_log_sha256' in sm:
            name='material_operator_log.json'
            check('shoulder_moment_actual_sha256' not in sm and 'grouped_material_tangent_sha256' not in sm and
                  run['outputs'][name]['sha256']==sm['material_operator_log_sha256'],
                  'Conflicting or unsigned multi-field material operator log')
            trace=json.loads(member(z,run,name))
            byrule=[row for row in trace['events'] if row['rule']=='g5t512']
            check(byrule and all(row['W_sha256']==model['W_sha256'] for row in byrule),
                  'Missing material log for the fine operator and actual allowed coordinates')
            last=byrule[-1];ev=last['event']
            if ev['status']=='complete':
                check(last['x_sha256']==raw(x) and ev['physical_dimension']==n and ev['allowed_dimension']==allowed-2*soft and
                      any(row['event']['status']=='initial complete shoulder matrices checked' for row in byrule),
                      'The final material Hessian was not assembled at the signed terminal')
                assembly='shoulder-moment';moment_sha=trace['implementation_sha256']
            else:
                check(ev['status']=='shoulder moment tangent rejected; original stream used',
                      'No fine-operator success or recorded fallback')
                # The signed wrapper permanently disables this rule instance after its first failed comparison.
                assembly='original'
        data=sm['terminal_arrays'];refs=data['files']
        def read(name,shape):
            item=refs[name]
            check(item['path']=='reference_arrays/'+name+'.npz' and run['outputs'][item['path']]['sha256']==item['npz_sha256'],
                  'Unsigned chart member '+name)
            value=raw_arrays(z,run,item['path'])['values']
            check(value.shape==shape and item['shape']==list(shape) and raw(value)==item['raw_sha256'],'Wrong chart array '+name)
            return value
        frame={name:read(name,shape) for name,shape in [('A',(6,n)),('shell_gradient',(n,)),('contact_gradient',(n,)),
                                                        ('projected_total',(allowed,))]}
        block=q['matrix_block_rows'];check(block in (128,256),'Unknown matrix chunk layout')
        for name,width in [('W',n-6),('H0',n)]:
            starts=list(range(0,n,block));keys=[name+'_rows_'+str(j) for j in starts]
            check({v for v in refs if v.startswith(name+'_rows_')}==set(keys),'Incomplete physical chart '+name)
            # Allocate the assembled matrix once; never retain all compressed/uncompressed row blocks.
            matrix=np.empty((n,width))
            for key,j in zip(keys,starts):
                matrix[j:j+block]=read(key,(min(n-j,block),width))
            frame[name]=matrix
        pred=frame['W'].T@(frame['shell_gradient']+frame['contact_gradient'])
        check(data['x_sha256']==raw(x) and data['d_sha256']==raw(d) and raw(frame['A'])==model['A_sha256']
              and raw(frame['W'])==data['W_sha256']==model['W_sha256'] and raw(frame['H0'])==data['H0_sha256']
              and np.allclose(pred,frame['projected_total'],rtol=2.e-8,atol=2.e-9),'Physical loaded derivative or chart differs')
        face_grid=sm.get('face_comparison_grid',sm.get('face_comparison_sampling',{}).get('fine',[48,512]))
        coordinates=detail.get('current_peak_coordinates')
        if coordinates is None:
            parent=sm['parent']
            check(q['kind']=='registered-angular-peak' and sm.get('same_physical_peak_read_reused')==parent['summary_sha256']
                  and sm['current_peak_locations']['reused_from_parent_x_sha256']==parent['x_sha256'],
                  'Missing measured surface coordinates or their verified source')
            coarse_count=3*(2*sm['coarse_M']+1)*k;fine_count=n-15
            check(np.count_nonzero(x[coarse_count:fine_count])==0 and
                  raw(np.r_[x[:coarse_count],x[fine_count:]])==parent['x_sha256'],'Unchanged angular field has different material coefficients')
            old_run,old_archive=archive(parent,folder)
            with old_archive as old_pack:
                old_detail=json.loads(member(old_pack,old_run,parent['detailed_member']))
                check(old_run['outputs'][parent['detailed_member']]['sha256']==parent['detailed_sha256']
                      and old_detail['final']['x_sha256']==parent['x_sha256'],'Different earlier physical peak read')
                coordinates=old_detail['current_peak_coordinates']
        faces=dict(fine_envelope={key:v['fine'] for key,v in sm['face_adjacent'].items()},face_sampling=sm['face_sampling'],
                   peak_coordinates=coordinates,physical_fingers=detail['current_hand'],grid=face_grid,
                   separate_source_axes=sm['source_axes'],x_sha256=raw(x),d_sha256=raw(d),source_equilibrium=obs,
                   source_check='Actual signed material, two independent source gradients and registered face grids reused at identical controls and coefficients.',
                   signed_physical_read=dict(run=q['run'],summary=q['summary_sha256'],detail=q['detailed_sha256']))
    return dict(x=x,d=d,final=obs,control=controls,contract=model,frame=frame,physics=physics,original_spectrum=head,refinement=ref,
                face_grid=face_grid,signed_read=faces,spectrum_archive=spectrum_evidence,source_role_replay=role_read,
                material_assembly=assembly,grouped_code_sha256=grouped_sha,shoulder_moment_sha256=moment_sha)


