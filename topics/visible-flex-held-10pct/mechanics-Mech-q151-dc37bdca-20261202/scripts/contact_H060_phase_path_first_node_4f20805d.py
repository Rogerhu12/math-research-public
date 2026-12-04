"""Restore the measured material-phase chart and the own terminal field of the H060 first 5-degree solve."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def first_node(q,folder,path_plan,old_plan,old_script):
    """Validate all members of the starting equilibrium against the registered run and ZIP."""
    run,pack=branch_archive(q,folder/'actual-phase-first')
    with pack as z:
        def read(name):return json.loads(member(z,run,name))
        def relative(s):
            p=Path(s)
            check(not p.is_absolute() and '..' not in p.parts,'Nonlocal member name in measured parent')
            return str(p)
        summary=read('phase_work_summary.json');terminal=read('field/terminal.json');last=read('field/progress.json')
        spec=read('field/spectrum.json');saved_frame=read('phase_frame.json')
        check(run['script_sha256']==old_script and summary['producer']==old_script and summary['plan']==old_plan and
              summary['parent']==path_plan['anchor'] and summary['selected']=='chronological_001' and
              terminal['stage']=='complete' and summary['terminal_sha256']==run['outputs']['field/terminal.json']['sha256'] and
              summary['final']==terminal['final']==last['observed'] and terminal['endpoint']==last['file'] and
              terminal['endpoint_sha256']==last['state_sha256']==q['endpoint_sha256'] and
              terminal['spectrum_sha256']==run['outputs']['field/spectrum.json']['sha256'] and
              run['outputs']['phase_frame.json']['sha256']==q['phase_frame_sha256'] and
              run['outputs']['phase_work_summary.json']['sha256']==q['summary_sha256'],
              'Different parent, physical chart, or completed first node')
        lastpath='field/'+relative(last['file'])
        check(run['outputs'][lastpath]['sha256']==last['state_sha256'] and last['origin']==terminal['origin'] and
              last['origin']['name']=='chronological_001' and last['origin']['index']==1 and abs(last['origin']['theta_deg']-5.)<1.e-11,
              'Different physical first-node fingerprint')
        data=raw_arrays(z,run,lastpath);x,d=data['x'],data['d'];metadata=json.loads(data['metadata'].item())
        observed=last['observed'];owner=last['model_contract']
        check(metadata['origin']==last['origin'] and metadata['model_contract']==owner and metadata['observed']==observed and
              (raw(x),raw(d))==(observed['x_sha256'],observed['d_sha256'])==(last['x_sha256'],last['d_sha256']) and
              x.shape==(4131,) and d.shape==(2,) and not np.any(d) and
              spec['owner']==[raw(x),raw(d),observed['operator_identity']] and
              terminal['full_allowed']==spec['spectrum']['dimension']==len(spec['spectrum']['sorted_eigenvalues'])==4125 and
              observed['projected_inf']<=2.e-5 and observed['constraint_residual']<1.e-7 and observed['proper_pose'] and
              abs(spec['spectrum']['projected_inf']-observed['projected_inf'])<2.e-8 and
              terminal['operator']==observed['operator_identity'] and owner['frame_sha256']==q['phase_frame_sha256'],
              'Wrong complete first-node field, allowed gradient or spectrum')
        terms={}
        for key,rec in terminal['gradient_arrays'].items():
            path='field/'+relative(rec['path']);a=raw_arrays(z,run,path)['values']
            check(run['outputs'][path]['sha256']==rec['npz_sha256'] and raw(a)==rec['raw_sha256'],'Different retained derivative '+key)
            terms[key]=a
        check(set(terms)=={'shell_gradient','contact_gradient','contact_travel_gradient','fixed_gap_travel','projected_total'} and
              terms['shell_gradient'].shape==terms['contact_gradient'].shape==(4131,) and terms['projected_total'].shape==(4125,) and
              terms['fixed_gap_travel'].shape==terms['contact_travel_gradient'].shape==(2,) and not terms['fixed_gap_travel'].any(),
              'Different retained fixed-hand derivatives')
        destination=folder/'signed-first-phase-frame';destination.mkdir(parents=True,exist_ok=True)
        for rec in saved_frame['arrays'].values():
            name=relative(rec['path']);check(run['outputs'][name]['sha256']==rec['npz_sha256'],'Different phase-border bytes')
            path=destination/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(member(z,run,name))
        (destination/'phase_frame.json').write_bytes(member(z,run,'phase_frame.json'))
        screens={}
        for name,rec in summary['samples'].items():
            path=relative(rec['path']);state=read(path)
            check(rec['sha256']==run['outputs'][path]['sha256'] and state['index']==rec['index'],'Different signed original candidate')
            screens[name]=state
        return dict(x=x,d=d,terms=terms,terminal=terminal,operator_contract=owner,spectrum=spec['spectrum'],frame=saved_frame,
               folder=destination,screens=screens,summary=summary,source=q)


def original_zero(q,folder):
    run,pack=branch_archive(q,folder)
    with pack as z:
        summary=json.loads(member(z,run,'source_path_summary.json'));zero=summary['natural_zero']['actual']
        check(run['outputs']['source_path_summary.json']['sha256']==q['summary_sha256'] and
              summary['physical_model_sha256']==q['physical_model'] and zero['total_potential_J']==zero['shell_J']==zero['projected_inf']==0.
              and zero['x_sha256']==raw(np.zeros(4119)) and zero['d_sha256']==raw(np.zeros(2)),
              'Different force-free reference material field')
        return zero
