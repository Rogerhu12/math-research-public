"""Load the measured H150 h0.4 M16 soft/free 270-degree field and its two independent spring coordinates."""
import json
from pathlib import Path
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE, check, digest, raw
from contact_source_path_inputs_4f20805d import archive, member, raw_arrays


def measured(q, folder):
    run, pack = archive(q, folder)
    with pack as z:
        source_plan = BASE / q['producer_plan']
        check(digest(source_plan) == q['producer_plan_sha256'] == run['job']['args'][run['job']['args'].index('--plan-sha256')+1]
              and run['script_sha256'] == q['producer_sha256'], 'Different 270-degree production inputs')
        p = json.loads(source_plan.read_bytes())
        terminal = json.loads(member(z,run,'field/terminal.json'))
        progress = json.loads(member(z,run,'field/progress.json'))
        source = json.loads(member(z,run,'same_field.json'))
        ph = json.loads(member(z,run,'phase_frame.json'))
        sp = json.loads(member(z,run,'field/spectrum.json'))
        final = terminal['final']
        c = source['model']
        check(terminal['stage']=='complete' and run['outputs']['field/terminal.json']['sha256']==q['terminal_sha256']
              and terminal['origin']==p['partial']==source['origin']==progress['origin']
              and progress['model_contract']==c and progress['observed']==final and progress['rule']=='g5t512'
              and run['outputs']['phase_frame.json']['sha256']==q['frame_sha256']==c['frame_sha256']
              and run['outputs']['field/spectrum.json']['sha256']==terminal['spectrum_sha256']==q['spectrum_sha256'],
              'Different terminal displacement, reference chart, or spectrum')
        keys=('contact_radial','contact_angular','penalty','end','gap','finger_stiffness','theta_deg','source_rule')
        check(tuple(c[k] for k in keys)==(96,3072,128.,'free','compliant',1.,270.,'g5t512') and
              (p['partial']['index'],p['partial']['h_mm'],p['partial']['direction'])==(54,.4,'increasing')
              and terminal['face']['grid']==[48,512] and terminal['full_allowed']==2399
              and sp['owner']==[final['x_sha256'],final['d_sha256'],terminal['operator']]
              and sp['spectrum']['classification']=='resolved_positive' and len(sp['spectrum']['sorted_eigenvalues'])==2399,
              'Different hand fixture, deformation space or eigenproblem')
        endpoint='field/'+terminal['endpoint']
        check(run['outputs'][endpoint]['sha256']==q['endpoint_sha256']==progress['state_sha256'] and
              'field/'+progress['file']==endpoint and progress['x_sha256']==q['x_sha256'] and progress['d_sha256']==q['d_sha256'],
              'Incorrect final state pointer')
        cstate=raw_arrays(z,run,endpoint)
        x,d=cstate['x'],cstate['d']
        meta=json.loads(cstate['metadata'].item())
        check(meta['origin']==p['partial'] and meta['model_contract']==c and meta['observed']==final and meta['rule']=='g5t512'
              and (x.shape,d.shape)==((2403,),(2,)) and raw(x)==final['x_sha256']==q['x_sha256'] and
              raw(d)==final['d_sha256']==q['d_sha256'] and np.array_equal(d,final['finger_travel_mm']),
              'Different measured physical displacement or two spring travels')
        fields={}
        for key,shape in [('shell_gradient',(2403,)),('contact_gradient',(2403,)),('contact_travel_gradient',(2,)),
                          ('spring_gradient',(2,)),('projected_total',(2399,))]:
            row=terminal['gradient_arrays'][key];dest='field/'+row['path']
            v=raw_arrays(z,run,dest)['values']
            check(v.shape==shape and run['outputs'][dest]['sha256']==row['npz_sha256'] and
                  raw(v)==row['raw_sha256'],'Incorrect original derivative '+key)
            fields[key]=v
        check(np.max(abs(fields['projected_total']))<2.e-5 and np.array_equal(fields['spring_gradient'],d)
              and abs(np.max(abs(fields['projected_total']))-final['projected_inf'])<2.e-8
              and np.allclose(fields['projected_total'][-2:],fields['contact_travel_gradient']+d,rtol=2.e-7,atol=2.e-8),
              'Differing spring balance at the measured source endpoint')
        framefolder=folder/'measured-phase-frame';framefolder.mkdir(parents=True,exist_ok=True)
        for name in ['phase_frame.json',*(v['path'] for v in ph['arrays'].values())]:
            dest=framefolder/name;dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(member(z,run,name))
    return dict(x=x,d=d,final=final,terminal=terminal,fields=fields,source_model=c,
                phase_frame=ph,measured_frame_folder=framefolder,partial=p['partial'])


def original_frame(data,old,bulk,frame,folder,guard):
    from contact_H040_free_K24_material_peak_chart_4f20805d import extended_frame
    owner=data['phase_frame']['owner']
    check(owner['grid']=={k:raw(getattr(old.grid,k)) for k in owner['grid']} and
          owner['coefficients']=={k:raw(bulk.enrichment_coeff[k]) for k in owner['coefficients']}
          and all(raw(frame[k])==owner[k] for k in ('A','W','H0')),'Unmatched frozen M16 chart or source geometry')
    A,W,identity=extended_frame(old,bulk,frame['H0'],frame['A'],frame['W'],data['measured_frame_folder'],owner,guard)
    v=data['fields'];res=np.r_[W.T@(v['shell_gradient']+v['contact_gradient']),v['contact_travel_gradient']+v['spring_gradient']]
    c=data['source_model']
    check((A.shape,W.shape,bulk._reference.shape)==((6,2403),(2403,2397),(2403,2403))
          and (raw(A),raw(W),raw(bulk._reference),identity)==(c['A'],c['W'],c['H0'],c['frame_sha256'])
          and np.allclose(res,v['projected_total'],atol=2.e-8,rtol=2.e-7),'Different physical or allowed parent coordinates')
    return A,W,bulk._reference
