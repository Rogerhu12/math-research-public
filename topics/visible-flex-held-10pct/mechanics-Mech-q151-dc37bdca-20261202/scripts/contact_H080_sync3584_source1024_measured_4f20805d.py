"""Read the measured H080 synchronous 1024 endpoint and its independent 2048 gradient."""
from io import BytesIO
import json
import numpy as np
from contact_H080_sync3584_pressure_measured_4f20805d import checked

def measured(parent, run, archive):
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_source_path_inputs_4f20805d import member
    checked((run['case'],run['source_sha'],run['run_id'],run['solver_step'],run['script_sha256'])==
            (parent['case'],parent['source_sha'],parent['run'],'success',parent['producer_sha256']) and
            run['job']['args']==parent['args'], 'Different original angular solve')
    def read(name):
        checked(run['outputs'][name]['sha256']==parent['members'][name],'Different measured member '+name)
        return member(archive,run,name)
    def array(name,ref):
        checked(run['outputs'][name]['sha256']==ref['npz_sha256'],'Different array bytes')
        with np.load(BytesIO(read(name)),allow_pickle=False) as z:
            value=z['values'].copy()
        checked(list(value.shape)==ref['shape'] and raw(value)==ref['raw_sha256'],'Different measured values '+name)
        return value
    t=json.loads(read('field/terminal.json'))
    p=json.loads(read('field/progress.json'))
    s=json.loads(read('angular_summary.json'))
    spec=json.loads(read('field/spectrum.json'))
    f=t['final']
    checked(t['stage']==s['stage']=='complete' and s['final']==p['observed']==f and
            s['terminal_sha256']==run['outputs']['field/terminal.json']['sha256'] and
            s['actual_origin']['index']==t['origin']['index']==82 and t['origin']['theta_deg']==310 and
            p['rule']==f['source_rule']=='g5t1024' and t['full_allowed']==3584 and
            f['proper_pose'] and f['projected_inf']<=2e-5 and t['face']['grid']==[96,512],
            'Different held 1024 equilibrium')
    ep='field/'+t['endpoint']
    checked(t['endpoint']==p['file'] and t['endpoint_sha256']==p['state_sha256']==run['outputs'][ep]['sha256'] and
            t['spectrum_sha256']==run['outputs']['field/spectrum.json']['sha256'], 'Different terminal or spectrum')
    with np.load(BytesIO(read(ep)),allow_pickle=False) as z:
        x,d=z['x'].copy(),z['d'].copy()
        meta=json.loads(z['metadata'].item())
    checked(meta['model_contract']==p['model_contract'] and meta['observed']==f and meta['origin']==t['origin']==p['origin']
            and raw(x)==p['x_sha256']==f['x_sha256']==parent['x_sha256'] and
            raw(d)==p['d_sha256']==f['d_sha256']==parent['d_sha256'] and
            x.shape==(3591,) and d.shape==(2,) and not np.any(d) and
            spec['owner']==[raw(x),raw(d),t['operator']] and len(spec['spectrum']['sorted_eigenvalues'])==3584
            and t['finger_vectors']['checked'] and t['finger_vectors']['actual']['x_sha256']==raw(x),
            'Changed fixed-finger field or seven-row owner')
    fields={k:array('field/'+v['path'],v) for k,v in t['gradient_arrays'].items()}
    checked(fields['shell_gradient'].shape==fields['contact_gradient'].shape==x.shape and
            fields['fixed_gap_travel'].shape==fields['contact_travel_gradient'].shape==d.shape and
            fields['projected_total'].shape==(3584,) and np.linalg.norm(fields['projected_total'],ord=np.inf)==f['projected_inf'],
            'Different 1024 projected residual')
    axis=t['source_axes']['g5t2048'];obs=axis['actual'];ref=axis['shell_gradient']
    g2048=array('field/independent/g5t2048/'+ref['path'],ref)
    checked(g2048.shape==x.shape and obs['x_sha256']==raw(x) and obs['d_sha256']==raw(d) and
            obs['source_rule']=='g5t2048' and obs['operator_identity']==t['operator'] and not axis['stationary'] and
            obs['projected_inf']>2e-5 and t['source_axes']['g3t1024']['stationary'],'Different 2048 starting virtual work')
    return x,d,fields,t,p,g2048,obs
