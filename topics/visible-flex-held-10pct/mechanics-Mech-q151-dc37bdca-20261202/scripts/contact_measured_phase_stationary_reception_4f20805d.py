"""Reproduce a measured material-phase comparison from two registered physical fields."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_held_grid_from_terminal_4f20805d import difference


def receive(q,receipt,archive,old_file):
    check(digest(receipt)==q['receipt_sha256'] and archive.stat().st_size==q['zip_bytes'] and
          digest(archive)==q['zip_sha256'] and digest(old_file)==q['old_summary_sha256'],'Different signed source files')
    old=json.loads(old_file.read_bytes());r=json.loads(receipt.read_bytes())
    check(r['source_sha']==q['source_sha'] and r['run_id']==q['run'] and r['case']==q['case'] and
          r['solver_step']=='success' and r['script_sha256']==q['producer_sha256'] and
          r['job']['args'][r['job']['args'].index('--plan-sha256')+1]==q['producer_plan_sha256'] and
          r['job']['script']==q['producer'],'Different source job')
    with ZipFile(archive) as z:
        def read(name):return json.loads(member(z,r,name))
        sm,t,same,ptr,sp,fr=[read(k) for k in ('phase_work_summary.json','field/terminal.json','same_field.json',
                                             'field/progress.json','field/spectrum.json','phase_frame.json')]
        prev,aug,end=same['original'],same['augmented'],t['final'];origin=sm['parent']
        check(sm['stage']==t['stage']=='complete' and sm['producer']==q['producer_sha256'] and sm['plan']==q['producer_plan_sha256']
              and origin==same['origin']==t['origin']==ptr['origin'] and origin['run']==q['old_run'] and
              (origin['index'],origin['theta_deg'],origin['direction'])==(q['index'],q['theta_deg'],q['direction']) and
              origin['summary_sha256']==q['old_summary_sha256'] and old['final']==prev and
              prev['x_sha256']==origin['x_sha256'] and prev['d_sha256']==origin['d_sha256'] and
              same['original_spectrum']['dimension']==q['old_allowed'] and len(same['new_allowed_work'])==12 and
              len(same['new_material_labels'])==12 and sm['added_work_inf']==max(abs(v) for v in same['new_allowed_work']) and
              aug==t['initial'] and sm['final']==end==ptr['observed'] and
              sm['terminal_sha256']==r['outputs']['field/terminal.json']['sha256'] and
              sm['frame_sha256']==r['outputs']['phase_frame.json']['sha256'] and
              sm['initial_sha256']==r['outputs']['same_field.json']['sha256'],'Incorrect physical parent or material comparison')
        a=raw_arrays(z,r,'field/'+ptr['file']);md=json.loads(a['metadata'].item());c=md['model_contract']
        check(r['outputs']['field/'+ptr['file']]['sha256']==t['endpoint_sha256']==ptr['state_sha256'] and
              t['endpoint']==ptr['file'] and raw(a['x'])==ptr['x_sha256']==end['x_sha256'] and
              raw(a['d'])==ptr['d_sha256']==end['d_sha256'] and a['x'].shape==(q['new_shell'],) and
              a['d'].shape==(2,) and np.array_equal(a['d'],end['finger_travel_mm']) and
              md['observed']==end and md['origin']==origin and c==ptr['model_contract']==same['model'] and
              c['parent_endpoint']==origin['endpoint_sha256'] and c['theta_deg']==q['theta_deg'] and
              [c['contact_radial'],c['contact_angular']]==q['actual_pressure_nodes'] and c['penalty']==q['penalty'] and
              ptr['rule']==md['rule']==end['source_rule']==q['source_rule'],'Changed stored terminal/physical operator')
        check(end['proper_pose'] and end['constraint_residual']<1e-7 and end['projected_inf']<=2e-5 and
              t['face']['grid']==old['face_comparison_grid']==q['face_grid'] and
              t['full_allowed']==q['new_allowed']==q['new_shell']-q['controls']+q['springs'] and
              sp['owner']==[end['x_sha256'],end['d_sha256'],t['operator']] and sp['spectrum']['dimension']==q['new_allowed']
              and len(sp['spectrum']['sorted_eigenvalues'])==q['new_allowed'] and t['spectrum_sha256']==r['outputs']['field/spectrum.json']['sha256']
              and all(sp['spectrum'][k]==v for k,v in t['spectrum_head'].items()) and
              np.isclose(sp['spectrum']['sorted_eigenvalues'][0],t['spectrum_head']['active_side_lowest']),'Wrong true physical spectrum or measurement grid')
        grads={}
        for name,ref in t['gradient_arrays'].items():
            key='field/'+ref['path'];g=raw_arrays(z,r,key)['values']
            check(list(g.shape)==ref['shape'] and raw(g)==ref['raw_sha256'] and r['outputs'][key]['sha256']==ref['npz_sha256'],
                  'Different signed derivative '+name);grads[name]=g
        check(grads['shell_gradient'].shape==(q['new_shell'],) and grads['contact_gradient'].shape==(q['new_shell'],)
              and grads['projected_total'].shape==(q['new_allowed'],) and
              abs(float(np.max(abs(grads['projected_total'])))-end['projected_inf'])<2e-9,'Different complete force')
        if q['springs']:
            check(np.allclose(grads['spring_gradient'],a['d']) and np.allclose(grads['projected_total'][-2:],
                  grads['spring_gradient']+grads['contact_travel_gradient'],atol=2e-9),'Different real spring loads')
        forces=t['per_finger_world_force'];check(forces['checked'] and forces['actual']['x_sha256']==end['x_sha256'] and
                          forces['actual']['d_sha256']==end['d_sha256'],'Different world force vectors')
        prior={name:rec['fine'] for name,rec in old['face_adjacent'].items()}
        keyhash={name:r['outputs'][name]['sha256'] for name in ('phase_work_summary.json','phase_frame.json','same_field.json',
                     'field/terminal.json','field/progress.json','field/spectrum.json','field/'+ptr['file'])}
    return dict(official=q,received_members=keyhash,retained_source_parent=origin,old_state=prev,old_spectrum=same['original_spectrum'],
            original_spectrum_classification=same['original_classification'],same_field_extra_material_phase_labels=same['new_material_labels'],
            extra_material_phase_virtual_work=same['new_allowed_work'],new_work_inf=sm['added_work_inf'],same_field_registered_work_inf=sm['parent_source_inf'],
            actual=end,world_forces=forces['actual'],closest_source_comparison=t['initial_to_final'],
            independent_source=t['source_axes'],actual_spectrum=t['spectrum_head'],new_spectrum_sha256=t['spectrum_sha256'],
            common_face_grid=q['face_grid'],common_face_adjacent=difference(prior,t['face']['envelope']),
            new_peak_locations=t['face']['coordinates'],new_face_sampling={k:t['face'][k] for k in ('radial','angular')},
            scope='At this one chronological control, compare the finite-F15 stationary shape and the separately relaxed twelve-phase enlargement using the same K,M, pad and source rules. An adjacent M comparison requires two separately equilibrated shapes in the same material-phase chart.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','official-run','zip','old-summary','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);a=p.parse_args()
    check(digest(a.plan)==a.plan_sha256,'Different readback plan')
    a.out.parent.mkdir(exist_ok=True,parents=True);save(a.out,receive(json.loads(a.plan.read_bytes()),a.official_run,a.zip,a.old_summary))
