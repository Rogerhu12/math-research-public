"""Read the actual 0.8 mm, returning 310 degree, 3584-coordinate terminal field and its signed banks."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

def checked(ok, reason):
    if not ok:
        raise ValueError(reason)

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def receive(q, rr, archive, bank_dir=None):
    import numpy as np
    def raw(v):
        return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()
    checked((rr['run_id'],rr['case'],rr['source_sha'],rr['solver_step'],rr['script_sha256'])==
            (q['run'],q['case'],q['source_sha'],'success',q['producer_sha256'])
            and rr['job']['args']==q['args'],'Different source computation')
    def member(k):
        data=archive.read(k)
        checked(sha256(data).hexdigest()==rr['outputs'][k]['sha256'] and len(data)==rr['outputs'][k]['bytes'],
                'Wrong archived numerical member '+k)
        return data
    def text(k):return json.loads(member(k))
    p=text('field/progress.json'); t=text('field/terminal.json'); spec=text('field/spectrum.json')
    s=text('pressure_summary.json'); f=t['final']
    for k, h in q['members'].items():
        checked(rr['outputs'][k]['sha256']==h,'Different signed manifest '+k)
    checked(t['stage']==s['stage']=='complete' and t['final']==p['observed']==s['final'] and
            t['operator']==f['operator_identity'] and t['origin']==s['anchor']==p['origin'] and
            (t['origin']['index'],t['origin']['theta_deg'])==(82,310) and
            s['frame']==p['model_contract'] and t['spectrum_sha256']==rr['outputs']['field/spectrum.json']['sha256']
            and s['terminal_sha256']==rr['outputs']['field/terminal.json']['sha256'],'Different actual 512 endpoint')
    endpoint='field/'+t['endpoint']
    checked(endpoint=='field/'+p['file'] and rr['outputs'][endpoint]['sha256']==p['state_sha256']==t['endpoint_sha256']==s['endpoint_sha256'],
            'Inconsistent held state')
    with np.load(BytesIO(member(endpoint)),allow_pickle=False) as z:
        x=z['x'].copy();d=z['d'].copy();meta=json.loads(z['metadata'].item())
    checked(meta['model_contract']==s['frame'] and meta['observed']==f and meta['origin']==t['origin'] and
            raw(x)==f['x_sha256']==p['x_sha256']==q['x_sha256'] and raw(d)==f['d_sha256']==p['d_sha256']==q['d_sha256'] and
            (x.shape,d.shape)==((3591,),(2,)) and not np.any(d) and np.array_equal(d,f['finger_travel_mm']),'The accepted coordinates differ')
    def array(k, ref):
        blob=member(k)
        checked(sha256(blob).hexdigest()==ref['npz_sha256'],'Wrong derivative archive '+k)
        with np.load(BytesIO(blob),allow_pickle=False) as z:v=z['values'].copy()
        checked(list(v.shape)==ref['shape'] and raw(v)==ref['raw_sha256'],'Wrong physical array '+k)
        return v
    g={k:array('field/'+ref['path'],ref) for k,ref in t['gradient_arrays'].items()}
    checked({k:v.shape for k,v in g.items()}==dict(shell_gradient=(3591,),contact_gradient=(3591,),
            fixed_gap_travel=(2,),contact_travel_gradient=(2,),projected_total=(3584,))
            and raw(g['projected_total'])==q['projected_sha256']
            and abs(np.linalg.norm(g['projected_total'],ord=np.inf)-f['projected_inf'])<2e-12
            and spec['owner']==[raw(x),raw(d),t['operator']]
            and len(spec['spectrum']['sorted_eigenvalues'])==t['spectrum_head']['dimension']==3584
            and t['effective_classification']=='resolved_positive',
            'The measured fixed-gap derivatives or original spectrum differ')
    for name,axis in t['source_axes'].items():
        checked(axis['actual']['x_sha256']==raw(x) and axis['actual']['d_sha256']==raw(d),'Independent field differs')
        ref=axis['shell_gradient'];array('field/independent/'+name+'/'+ref['path'],ref)
    checked(t['source_axes']['g3t512']['stationary'] and not t['source_axes']['g5t256']['stationary']
            and f['source_rule']=='g5t512' and f['projected_inf']<=2e-5 and t['face']['grid']==[96,512],
            'Different coarse or fine source identity')
    for group in ('reference','screen'):
        doc=text(group+'/identity.json')
        checked(doc['owner']['origin']==s['frame']['origin'] and doc['owner']['patches']==s['frame']['patches'] and
                doc['owner']['plan']==s['plan'],'Different pressure/reference bank')
        for reg in doc['arrays'].values():
            array(group+'/'+reg['path'],reg)
        if bank_dir is not None:
            for k in [group+'/identity.json']+[group+'/'+a['path'] for a in doc['arrays'].values()]:
                dest=bank_dir/k;dest.parent.mkdir(exist_ok=True,parents=True);dest.write_bytes(member(k))
    vectors=t['finger_vectors']['actual']
    checked(t['finger_vectors']['checked'] and vectors['x_sha256']==raw(x) and vectors['d_sha256']==raw(d),
            'Finger forces belong to another shell field')
    out=dict(source=q, state_sha256=t['endpoint_sha256'],x_sha256=raw(x),d_sha256=raw(d),
             dimensions=dict(physical_shell=3591,allowed_shell=3584,independent_finger_travels=0),
             final=f,finger_vectors=vectors['fingers'],family_fit=t['hand']['fit'],spectrum=t['spectrum_head'],
             effective_classification=t['effective_classification'],
             source_at_same_field={k:dict(stationary=v['stationary'],residual_inf=v['actual']['projected_inf'],
                                          derivative=v['shell_gradient']['raw_sha256']) for k,v in t['source_axes'].items()},
             matched_face_grid=t['face']['grid'],face_locations=t['face']['coordinates'],
             adjacent_space_face=s['same_96_by_512'],adjacent_held_quantities=s['held_quantities'],
             face_sampling=s['face_axes'],common_native_metric=s['common_native_metric'],
             scope='The 36 newly permitted local pressure directions change the matched-field surface and membrane peaks. The 512-angle loaded spectrum is classified on this point. The independent 256-angle projected residual fails and the 1024-angle result is pending.')
    return out,x,d,g,t,p,s

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','run','archive','out'):parser.add_argument('--'+k,type=Path,required=True)
    a=parser.parse_args();q=json.loads(a.plan.read_bytes())['parent']
    checked(a.archive.stat().st_size==q['zip_bytes'] and digest(a.archive)==q['zip_sha256'] and digest(a.run)==q['receipt_sha256'],
            'Official source archive changed')
    with ZipFile(a.archive) as z:
        data=receive(q,json.loads(a.run.read_bytes()),z)[0]
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
