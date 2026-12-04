"""Read the actual 36-mode H.8 pressure-footprint state and its measured common native reference."""
import argparse
import json
from pathlib import Path

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_measured_finer_pad_field_4f20805d import load_field


def measured(reg,folder):
    origin=BASE/reg['producer_plan'];check(digest(origin)==reg['producer_plan_sha256'],'Changed pressure-support registration')
    plan=json.loads(origin.read_bytes());run,pack=archive(reg,folder)
    with pack as z:
        def doc(k):return json.loads(member(z,run,k))
        s=doc('footprint_summary.json');ref=doc('local_reference.json');ptr=doc('progress.json')
        sp=doc('local_loaded_spectrum.json')['spectrum'];ind=doc('local_exterior_indentation.json')
        a=raw_arrays(z,run,reg['endpoint']);x,d=a['x'],a['d'];meta=json.loads(a['metadata'].item())
        c=meta['model_contract'];f=s['final'];owner=ref['owner']
        for k,w in reg['members'].items():check(run['outputs'][k]['sha256']==w,'Different physical member '+k)
        check(s['stage']=='complete' and s['plan_sha256']==reg['producer_plan_sha256']==owner['plan'] and
              s['producer_sha256']==run['script_sha256']==ref['producer_sha256']==owner['worker']==reg['producer_sha256']
              and meta['origin']==ptr['origin']==s['source']==owner['source']==ref['source']==plan['anchor']
              and ptr['model_contract']==c and ptr['observed']==meta['observed']==f and c['source']==meta['rule']==ptr['rule']=='g5t512'
              and (c['K'],c['M'],c['h'],c['theta'],c['contact'],c['spring_stiffness'])==(24,20,.8,270.,[96,3072,128.],1.)
              and c['implementation']==plan['implementation'] and c['local_basis']==s['compact_shapes'] and len(s['compact_shapes'])==2,
              'Different local coordinate model, moving fingers or natural frame')
        check(s['endpoint']==reg['endpoint']==ptr['file'] and s['last_field']['state_sha256']==ptr['state_sha256']==reg['endpoint_sha256']
              and run['outputs'][s['endpoint']]['sha256']==reg['endpoint_sha256'] and x.shape==(3003,) and d.shape==(2,) and np.all(d>0)
              and raw(x)==meta['x_sha256']==f['x_sha256']==reg['x_sha256'] and raw(d)==meta['d_sha256']==f['d_sha256']==reg['d_sha256']
              and np.array_equal(d,f['finger_travel_mm']) and f['proper_pose'] and f['constraint_residual']<1e-7 and f['projected_inf']<=2.e-5
              and ind['x_sha256']==raw(x) and ind['finger_travel_sha256']==raw(d),'Different actual spring, displacement or skin reading')
        check(s['matched_face_grid']==[48,512] and ref['metric']==s['common_koiter_reference'] and ref['common_native_metric']
              and sp['dimension']==len(sp['sorted_eigenvalues'])==2999 and s['spectrum_head']=={k:sp[k] for k in s['spectrum_head']}
              and s['spectrum_head']['classification']==reg['measured_classification'] and s['spectrum_sha256']==run['outputs']['local_loaded_spectrum.json']['sha256']
              and not s['source_axes']['g5t1024']['stationary'] and s['source_axes']['g5t1024']['projected_inf']==reg['g5t1024_source_inf']
              and reg['g5t1024_source_inf']>2.e-5,'Different actual source-axis failure or measured finite spectrum')
        def read_arr(info,shape):
            y=raw_arrays(z,run,info['path'])['values']
            check(y.shape==shape and list(shape)==info['shape'] and raw(y)==info['raw_sha256']
                  and run['outputs'][info['path']]['sha256']==info['npz_sha256'],'Different physical vector '+info['path'])
            return y
        fields={k:read_arr(s['state_arrays'][k],shape) for k,shape in [('shell_gradient',(3003,)),('contact_gradient',(3003,)),
                ('contact_travel_gradient',(2,)),('spring_gradient',(2,)),('projected_total',(2999,))]}
        added=read_arr(ref['arrays']['local_W'],(36,36));coupling=read_arr(ref['arrays']['coupling'],(2961,36))
        check(raw(added)==c['local_W_sha256'] and raw(coupling)==c['local_coupling_sha256'] and np.array_equal(fields['spring_gradient'],d),
              'Wrong local directions or independent springs')
    src,actual,root,prior,phys,old_x,old_d,fr,_,_=load_field(plan,folder)
    check(actual==s['source'] and src['final']==s['original'] and raw(old_x)==c['parent_x']==owner['x'] and raw(old_d)==owner['d']==c['original_travel']
          and raw(fr['W'])==owner['original_W']==c['old_W_sha256'] and raw(fr['A'])==owner['original_A'] and
          raw(fr['H0'])==owner['original_H0'] and root['geometry']==run['source_fields_sha256'],'Different original M20 bulk reference')
    shellg=fields['shell_gradient']+fields['contact_gradient'];oldwork=fr['W'].T@shellg[:2967]
    allwork=np.r_[oldwork,added.T@shellg[2967:]-coupling.T@oldwork,fields['contact_travel_gradient']+d]
    err=float(max(abs(allwork-fields['projected_total'])))
    check(np.allclose(allwork,fields['projected_total'],atol=2e-8,rtol=2e-7) and abs(max(abs(allwork))-f['projected_inf'])<2e-8
          and np.allclose(-fields['contact_travel_gradient'],f['finger_N'],rtol=2e-7,atol=2e-8),'The 2999 measured derivatives or finger forces differ')
    return dict(summary=s,original_plan=plan,origin=actual,old_x=old_x,old_d=old_d,bulk_frame=fr,root=root,phys=phys,
                x=x,d=d,fields=fields,added=added,coupling=coupling,contract=c,indentation=ind,full_gradient_replay_inf=err)


def receive(q,folder):
    m=measured(q,folder);s=m['summary'];ind=m['indentation']
    return dict(source=q,final=s['final'],initial=s['initial'],initial_block_virtual_work=s['bulk_inclusion'],
                true_36_added=36,allowed_dimension=2999,actual_classification=s['spectrum_head'],joint_native_metric_resolved=s['common_koiter_reference']['joint_native_metric_resolved'],
                classification_in_that_metric=s['common_native_reference_classification'],
                independent_source={k:{'stationary':v['stationary'],'ginf':v['projected_inf']} for k,v in s['source_axes'].items()},
                matched_face_grid=s['matched_face_grid'],adjacent_global_peaks=s['face_adjacent'],peak_sampling=s['face_sampling'],
                reactions=s['fingers'],equator=s['finer_equator'],local_skin=[dict(available=f['available'],measurements=f.get('measurements')) for f in ind['fingers']],
                raw_gradient_replay_inf=m['full_gradient_replay_inf'],new_equilibria=0)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--plan',type=Path,required=True);p.add_argument('--plan-sha256',required=True)
    p.add_argument('--archives',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    check(digest(a.plan)==a.plan_sha256,'Different H.8 angular correction registration')
    save(a.out,receive(json.loads(a.plan.read_bytes())['anchor'],a.archives))
