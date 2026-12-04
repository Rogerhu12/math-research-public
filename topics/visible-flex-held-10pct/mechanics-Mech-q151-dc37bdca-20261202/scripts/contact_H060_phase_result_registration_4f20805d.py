"""Register the exact H.6 loaded source endpoint actually available for each history in a received workflow archive."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,save
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_H060_source_progress_phase_parents_4f20805d import actual_fields


def register(reg,selection,targets,folder):
    run,pack=branch_archive(reg,folder)
    with pack as z:
        source='contact_H060_three_fixture_shared_source_4f20805d.py';expected=digest(BASE/'scripts'/source)
        check(run['script_sha256']==expected and run['job']['script']==source,'Different historical source producer')
        name='three_fixture_summary.json';ss=json.loads(member(z,run,name));sel_sha=digest(BASE/selection)
        check(ss['plan_sha256']==sel_sha and ss['producer_sha256']==expected,'Different registered source extrema')
        original=json.loads((BASE/selection).read_bytes());registry={}
        for fixture,items in original['fixtures'].items():
            for idx,origin in items['fields'].items():
                fullname=fixture+'-'+idx;prefix='fields/'+fullname+'/';marker=prefix+'source_at_original.json'
                if marker not in run['outputs']:continue
                rec=json.loads(member(z,run,marker));check(rec['origin']==origin,'Different measured history '+fullname)
                item=dict(original_source_sha256=run['outputs'][marker]['sha256'],x_sha256=origin['x_sha256'],d_sha256=origin['d_sha256'])
                ptrname=prefix+'progress.json';term=prefix+'terminal.json'
                if ptrname in run['outputs']:
                    ptr=json.loads(member(z,run,ptrname));a=raw_arrays(z,run,prefix+ptr['file'])
                    check(ptr['origin']==origin and ptr['state_sha256']==run['outputs'][prefix+ptr['file']]['sha256'] and
                          ptr['observed']==json.loads(a['metadata'].item())['observed'],'Different accepted original-source correction '+fullname)
                    item.update(progress_sha256=run['outputs'][ptrname]['sha256'],endpoint_sha256=ptr['state_sha256'],
                                x_sha256=ptr['x_sha256'],d_sha256=ptr['d_sha256'])
                if term in run['outputs']:
                    t=json.loads(member(z,run,term));item['terminal_sha256']=run['outputs'][term]['sha256']
                    if t.get('stage')=='complete measured source field' and t['state_sha256']==item.get('endpoint_sha256'):
                        item['spectrum_sha256']=t['spectrum_sha256']
                registry[fullname]=item
        check(registry and set(targets)<=set(registry),'Force-peak correction requested without a measured G5 parent')
        reg=dict(reg,summary_sha256=run['outputs'][name]['sha256'])
    methods=['contact_H060_actual_source_phase_fields','contact_H060_source_progress_phase_parents','contact_H060_mixed_phase_virtual_work',
             'contact_actual_family_virtual_work','contact_material_family_source_field','contact_F15_append_direct_midphases',
             'contact_loaded_tangent','contact_phase_shoulder_moments','contact_source_predict_correct','contact_phase_fine_trust',
             'contact_F15_held_face_peaks','contact_parent_stream_rule','contact_common_phase_carrier_fields','contact_F15_native_frame_replay']
    plan=dict(original_selection=selection,selection_sha256=sel_sha,producer_sha256=expected,source_result=reg,
              implementations={m+'_4f20805d.py':digest(BASE/'scripts'/(m+'_4f20805d.py')) for m in methods},
              fields=registry,targets=targets)
    actual_fields(plan,folder)
    return plan


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--received',type=Path,required=True);p.add_argument('--received-sha256',required=True)
    p.add_argument('--archives',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--targets',nargs='+',required=True);p.add_argument('--selection',default='parameters/contact_H060_three_fixture_actual_source_states_4f20805d.json')
    a=p.parse_args();check(digest(a.received)==a.received_sha256,'Different workflow artifact description')
    save(a.out,register(json.loads(a.received.read_bytes()),a.selection,a.targets,a.archives))
