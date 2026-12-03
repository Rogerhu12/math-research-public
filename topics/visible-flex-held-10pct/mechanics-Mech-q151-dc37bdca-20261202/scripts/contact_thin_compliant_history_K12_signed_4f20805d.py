"""Read one physically signed branch of a thin compliant history, including its two independent finger coordinates."""
import json
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def branch_archive(q,folder):
    if q['producer_solver_step']=='success':return archive(q,folder)
    official=BASE/q['receipt_path'];check(digest(official)==q['receipt_sha256'],'Wrong original multi-branch manifest')
    r=json.loads(official.read_bytes())
    check(q['producer_solver_step']==r['solver_step']=='failure' and r['run_id']==str(q['run'])
          and r['source_sha']==q['source_sha'] and r['case']==q['case'],'Wrong incomplete multi-branch producer')
    folder.mkdir(parents=True,exist_ok=True);pack=folder/(str(q['artifact_id'])+'.zip')
    if not pack.is_file():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(q['artifact_id'])],check=True)
    check(pack.stat().st_size==q['zip_bytes'] and digest(pack)==q['zip_sha256'],'Different stored partial archive')
    return r,ZipFile(pack)


def measured_parent(q,folder):
    run,pack=branch_archive(q,folder)
    with pack as z:
        name=q['branch_name'];prefix='branches/'+name+'/'
        accepted={(.2,'out295'):(59,295),(.2,'return295'):(85,295),(.4,'minimum_amplitude'):(54,270)}
        check(q['kind']=='thin-compliant-history-source-K12' and accepted.get((q['h_mm'],name))==(q['index'],q['theta_deg'])
              and q['summary_member']==prefix+'branch_summary.json' and q['detailed_member']==prefix+'branch_details.json'
              and q['spectrum_member']==prefix+'spectrum.json','Wrong signed historical branch')
        doc=json.loads(member(z,run,'soft_history_summary.json'))
        sm=json.loads(member(z,run,q['summary_member']));dt=json.loads(member(z,run,q['detailed_member']))
        spdoc=json.loads(member(z,run,q['spectrum_member']));spectrum=spdoc['spectrum']
        seq=doc['branches'][name];state=raw_arrays(z,run,q['endpoint'])
        x,d=state['x'],state['d'];md=json.loads(state['metadata'].item());contract=md['model_contract']
        final=sm['final'];origin=sm['origin'];shead=sm['spectrum_head']
        check(sm['name']==dt['name']==name and sm['stage']==seq['stage']==dt['stage']=='complete'
              and seq['summary_file']==q['summary_member'] and run['outputs']['soft_history_summary.json']['sha256']==q['root_summary_sha256']
              and run['outputs'][q['summary_member']]['sha256']==seq['summary_sha256']==q['summary_sha256']
              and run['outputs'][q['detailed_member']]['sha256']==q['detailed_sha256']==sm['detailed_sha256']==seq['detailed_sha256']
              and run['outputs'][q['spectrum_member']]['sha256']==q['spectrum_sha256']==sm['spectrum_sha256']
              and q['endpoint']==prefix+sm['last_field']['file'] and run['outputs'][q['endpoint']]['sha256']==q['endpoint_sha256']==sm['last_field']['state_sha256']
              and md['origin']==dt['origin']==origin==doc['histories'][name]['origin']==q['original_history']
              and (origin['index'],origin['theta_deg'],origin['direction'])==(q['index'],q['theta_deg'],q['direction'])
              and md['observed']==dt['final']==final and md['rule']=='g5t512','Different terminal branch evidence')
        check(doc['producer_sha256']==sm['producer_sha256']==run['script_sha256']==contract['producer_sha256']==q['worker_sha256']
              and sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()==sm['contract_id']==spdoc['owner']['contract_id']
              and contract['source']==doc['original']==q['original_source']
              and (contract['K'],contract['M'],contract['h_mm'],contract['gap'],contract['end'],contract['contact'])==
                  (12,8,q['h_mm'],'compliant','free',[48,1536,128.,1.]),'Different original mechanical system')
        check(x.shape==(627,) and d.shape==(2,) and raw(x)==q['x_sha256']==md['x_sha256']==final['x_sha256']==spdoc['owner']['x_sha256']
              and raw(d)==q['d_sha256']==md['d_sha256']==final['d_sha256']==spdoc['owner']['d_sha256']
              and np.array_equal(d,final['finger_travel_mm']) and final['projected_inf']<=2.e-5
              and final['proper_pose'] and final['constraint_residual']<1.e-7,'Wrong measured equilibrium')
        eigen=np.asarray(spectrum['sorted_eigenvalues'])
        check(shead==q['declared_source_spectrum'] and all(spectrum[k]==v for k,v in shead.items())
              and len(eigen)==shead['dimension']==623 and (np.diff(eigen)>=0).all() and eigen[0]==shead['active_side_lowest']
              and spdoc['owner']['operator']==final['operator_identity'] and spdoc['owner']['rule']=='g5t512',
              'Different declared branch spectrum')
        frame_info=doc['frame'];terminal=sm['terminal_arrays']
        check(frame_info==q['physical_frame'] and (frame_info['shell_allowed'],frame_info['free_fingers'],frame_info['complete_allowed'])==(621,2,623)
              and terminal['x_sha256']==raw(x) and terminal['d_sha256']==raw(d),'Wrong output gradient or frame')
        def read(spec,shape,where):
            path=where+spec['path'];val=raw_arrays(z,run,path)['values']
            check(run['outputs'][path]['sha256']==spec['npz_sha256'] and raw(val)==spec['raw_sha256']
                  and val.shape==shape and spec['shape']==list(shape),'Wrong signed array '+path)
            return val
        frame={k:read(doc['reference_arrays'][k],shape,'') for k,shape in [('A',(6,627)),('W',(627,621)),('H0',(627,627))]}
        frame.update({k:read(terminal['files'][k],shape,prefix) for k,shape in [('shell_gradient',(627,)),('contact_gradient',(627,)),
                      ('contact_travel_gradient',(2,)),('spring_gradient',(2,)),('projected_total',(623,))]})
        check(all(raw(frame[k])==frame_info[k+'_sha256']==contract[k+'_sha256'] for k in ('A','W','H0'))
              and np.array_equal(frame['spring_gradient'],d) and
              np.allclose(np.r_[frame['W'].T@(frame['shell_gradient']+frame['contact_gradient']),frame['contact_travel_gradient']+d],
                          frame['projected_total'],atol=2.e-9,rtol=2.e-8),'Different shell or spring equilibrium')
    native,pack=archive(contract['source'],folder)
    with pack as z:cycle=json.loads(member(z,native,'cycle.json'))
    nr=cycle['states'][q['index']]
    check(cycle['model_source_sha256']==contract['model'] and native['source_fields_sha256']==contract['geometry']
          and (nr['theta_deg'],nr['direction'])==(origin['theta_deg'],origin['direction'])
          and nr['total_potential_J']==origin['total_potential_J'],'Different original chronological seed')
    return dict(x=x,d=d,final=final,frame=frame,contract=contract,parameters=cycle['parameters'],spectrum=shead,
                surface=sm['surface'],surface_axes=sm['face_sampling'],peak_coordinates=sm['peak_coordinates'],
                hand=sm['hand'],original_source=contract['source'])
