"""Read the 4191-component H060 double-pressure field and its two named angular source rules."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np


def check(v,m):
    if not v:raise ValueError(m)


def raw(x):
    return sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def read(run,z,q):
    def file(name):
        rec=run['outputs'][name];v=z.read(name)
        check(rec['sha256']==sha256(v).hexdigest() and rec['bytes']==len(v),'Wrong original member '+name)
        return v
    def array(item,shape):
        with np.load(BytesIO(file(item['path'])),allow_pickle=False) as f:a=f['values'].copy()
        check(a.shape==shape and item['shape']==list(shape) and item['raw_sha256']==raw(a)
              and run['outputs'][item['path']]['sha256']==item['npz_sha256'],'Wrong retained array '+item['path'])
        return a
    check(run['script_sha256']==q['producer_sha256'] and run['solver_step']==q['producer_solver_step']=='failure'
          and run['source_sha']==q['source_sha'] and run['case']==q['case'] and str(run['run_id'])==q['run'] and
          run['job']['args'][run['job']['args'].index('--plan-sha256')+1]==q['producer_plan_sha256']
          and all(run['outputs'][k]['sha256']==h for k,h in q['members'].items()),'Wrong registered pressure case')
    docs={k:json.loads(file(k)) for k in ('pressure_radii_summary.json','progress.json','nested_reference.json',
                         'actual_contact_indentation.json','failure_small.json','continuation.json')}
    s=docs['pressure_radii_summary.json'];p=docs['progress.json'];stage=docs['nested_reference.json'];c=p['model_contract']
    f=s['final'];er=docs['failure_small.json']
    check(er.get('type',er.get('error'))=='TimeoutError' and 'spectrum' in er['trace'] and 'spectrum_head' not in s
          and s['stage']=='measured adjacent displacement fields' and s['source']==p['rule']==f['source_rule']=='g5t4096'
          and p['observed']==f and s['endpoint']==p['file']==q['endpoint'] and
          run['outputs'][p['file']]['sha256']==p['state_sha256']==q['endpoint_sha256']
          and c['source']=='g5t4096' and c['A_sha256']==q['A'] and c['W_sha256']==q['W']
          and p['origin']==s['owner']['parent'] and stage['owner']==s['owner'] and
          s['new_dimensions']==[4191,4185] and s['old_dimensions']==[4155,4149] and s['contact']==[96,3072,256.]
          and s['face_grid']==[96,512] and s['last_field']['state_sha256']==p['state_sha256'],'Changed completed stage')
    with np.load(BytesIO(file(p['file'])),allow_pickle=False) as zf:
        x=zf['x'].copy();d=zf['d'].copy();md=json.loads(zf['metadata'].item())
    check(all(p[k]==md[k] for k in ('x_sha256','d_sha256','observed','rule','model_contract','origin')) and
          raw(x)==p['x_sha256']==q['x_sha256'] and x.shape==(4191,) and np.array_equal(d,np.zeros(2)) and
          raw(d)==p['d_sha256']==q['d_sha256'] and f['proper_pose'] and f['constraint_residual']<1e-7 and f['projected_inf']<=2e-5,
          'Different physical source state')
    fields={k:array(s['terminal_arrays'][k],(n,)) for k,n in [('shell_gradient',4191),('contact_gradient',4191),
                               ('contact_travel_gradient',2),('projected_total',4185)]}
    independent={}
    for key,expected in [('radial','g3t4096'),('angular','g5t2048')]:
        v=s['independent'][key];ob=v['observed']
        check(v['rule']==ob['source_rule']==expected and ob['x_sha256']==raw(x) and ob['d_sha256']==raw(d)
              and ob['operator_identity']==f['operator_identity'] and v['stationary']==(ob['projected_inf']<=2e-5),
              'Wrong independent source label or operator')
        independent[expected]=dict(observed=ob,stationary=v['stationary'])
        if 'derivatives' in v:
            for role,n in [('shell_gradient',4191),('allowed_gradient',4185)]:
                independent[expected][role]=array(v['derivatives'][key+'_'+role],(n,))
    L=array(stage['arrays']['B'],(72,72));C=array(stage['arrays']['C'],(4113,72))
    check(raw(L)==c['local_B'] and raw(C)==c['local_C'] and len(stage['patches'])==4 and
          np.isclose(np.max(abs(fields['projected_total'])),f['projected_inf']) and
          np.allclose(-fields['contact_travel_gradient'],f['finger_N'],atol=2e-8,rtol=2e-7) and
          np.isclose(np.max(abs(independent['g5t2048']['allowed_gradient'])),independent['g5t2048']['observed']['projected_inf']),
          'Wrong nested coordinates or physical derivatives')
    indentation=docs['actual_contact_indentation.json']
    check(s['local_indentation_sha256']==run['outputs']['actual_contact_indentation.json']['sha256']
          and indentation['x_sha256']==raw(x) and indentation['finger_travel_sha256']==raw(d),'Wrong exterior geometry')
    note=dict(origin=q,stage=s['stage'],field=f,old_allowed=4149,retained=4185,local_modes=72,
              embedded_old_inf=s['first_4149_inf'],extra_36_inf=s['added_36_inf'],source_rule=s['source'],
              named_independent={k:dict(projected_inf=v['observed']['projected_inf'],stationary=v['stationary'],
                physical_difference=s['independent']['radial' if k=='g3t4096' else 'angular']['physics']) for k,v in independent.items()},
              old_to_new=s['original_adjacent'],joint_face_grid=s['face_grid'],face_adjacent=s['face_adjacent'],
              hand_adjacent=s['hand_adjacent'],shape=stage['joining'],pressure_peaks=s['hand'],indentation=indentation,
              source_gradient_hashes={k:raw(v) for k,v in fields.items()},angular_low_g=raw(independent['g5t2048']['shell_gradient']),
              spectrum_at_endpoint=None,earlier_spectrum=s['old_spectrum'],failure=er['message'],
              scope='The 2048-angle observation is the lower angular order. There is no 8192-angle observation here. The earlier spectrum belongs only to the 4149-direction parent.')
    return dict(x=x,d=d,fields=fields,axes=independent,stage=stage,source=s,contract=c,original=p,old_local_L=L,
                old_local_C=C,receipt=note)


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('reg','manifest','zip','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();q=json.loads(a.reg.read_bytes())
    check(sha256(a.manifest.read_bytes()).hexdigest()==q['receipt_sha256'] and sha256(a.zip.read_bytes()).hexdigest()==q['zip_sha256']
          and a.zip.stat().st_size==q['zip_bytes'],'Different published ZIP or manifest')
    with ZipFile(a.zip) as z:r=read(json.loads(a.manifest.read_bytes()),z,q)
    a.out.write_text(json.dumps(r['receipt'],indent=2,allow_nan=False)+'\n')
