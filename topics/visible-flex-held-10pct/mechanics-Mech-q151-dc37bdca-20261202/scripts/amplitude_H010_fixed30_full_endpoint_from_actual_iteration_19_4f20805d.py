"""Continue the full-amplitude H.1 30-degree field from its signed nineteenth accepted iterate."""
from copy import copy
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_H010_H020_registered_nonzero_curves_from_preserved_fields_4f20805d as kernel
import amplitude_actual_fine_phase_torque_peak_material_comparison_4f20805d as translation

shared, require, radial = kernel.shared, kernel.require, kernel.radial
bind = shared.held.native.bind


def copy_inputs(a,p,tmp,new_request_sha):
    first=a.resume is None
    source=copy(a)
    if first:
        spec=p['source_archive']
        source.resume='/'.join([str(spec['run_id']),'1',p['source_case'],str(spec['archive_id']),spec['archive_sha256']])
        original=kernel.inputs.document(a,p['source_manifest'])
        require(original['job']['name']==p['source_case'] and original['source_sha']==spec['source_commit'] and
                original['run_id']==str(spec['run_id']) and original['script_sha256']==radial.sha(Path(kernel.__file__)) and
                original['solver_step']=='success' and original['source_recovery']=='success' and
                a.plan_sha in original['job']['args'],'Different original 24-control source')
        # The source is a completed material sweep with saved nonlinear iterates; use its original restoring code.
        identity=kernel.restore(source,tmp)
    else:
        source.plan_sha=new_request_sha
        identity=bind(kernel.restore,__file__=__file__)(source,tmp)
    require(identity['contract']==p['curve_contract'] and identity['inputs']['plan']==a.plan_sha and
            identity['inputs']['original_fields']['0']==p['original_2985_x'] and
            (identity['inputs']['degree'],identity['inputs']['h_mm'],identity['inputs']['fine_fixed_directions'])==(30,.1,3037),
            'Different restored material source or target')
    folder=a.out/'fields/i00'
    ptr=json.loads((folder/'correction/progress.json').read_bytes())
    require(ptr['contract']==p['endpoint_contract'] and ptr['source'] in ('G3','G5'),'Different full-amplitude corrected field')
    if first:
        for name,expected in p['first_members'].items():
            file=a.out/name
            require(original['outputs'][name]['sha256']==radial.sha(file)==expected,'Different original full-amplitude member '+name)
        require(ptr['field']==p['accepted_iterate'] and ptr['field']['iteration']==19 and ptr['source']=='G3',
                'Different initial nonlinear iterate or incomplete source')
        with np.load(a.out/p['G3_member'],allow_pickle=False) as g:
            require(int(g['done'])==328 and g['gradient'].shape==(3045,) and
                    radial.digest(g['gradient'])==ptr['field']['g_sha256'],
                    'Different completed gradient at the nineteenth iterate')
    for tag,count in [('G3',328),('G5',556)]:
        with np.load(a.out/('curve_sources/'+tag+'.npz'),allow_pickle=False) as bank:
            require(int(bank['done'])==count and bank['added_work'].shape==(24,60),
                    'Missing original fixed-control source rows')
    for i in (11,13):
        got=json.loads((a.out/('fields/i%02d/material_midpoint_responses.json'%i)).read_bytes())
        require(got['source_stationarity'] and got['actual_field']['x_sha256']==p['accepted_neighbor_x'][str(i)]
                and got['original_2985_parent']['x_sha256']==identity['inputs']['original_fields'][str(i)],
                'Different accepted neighboring amplitude field')
    return identity


def observe_progress(a,D,A,off,target,rec,x,g,E,iteration):
    path=a.out/'current_source_residuals.json'
    log=json.loads(path.read_bytes()) if path.is_file() else dict(contract=rec['contract'],records=[])
    require(log['contract']==rec['contract'],'Different force history')
    norm=D.T@g
    control=off+A@x
    info=dict(iteration=iteration,source=rec['source'],x_sha256=radial.digest(x),g_sha256=radial.digest(g),
        projected_inf=float(np.max(abs(norm))),projected_l2=float(np.linalg.norm(norm)),energy_J=float(E)/1000.,
        target_C_mm=target['target_mm'],C_mm=float(control[0]),S_mm=float(control[1]))
    if not log['records'] or any(info[k]!=log['records'][-1][k] for k in ('iteration','source','x_sha256','g_sha256')):
        log['records'].append(info)
        radial.save(path,log)


def continue_endpoint(a,model,off,A,D,W,x,g,point,record,rules,contract,remainder):
    require(a.out.name=='i00' and D.shape==(3045,3037) and a.out.joinpath('correction/progress.json').is_file(),
            'Different scheduled correction or missing accepted iterate')
    correction=SimpleNamespace(**vars(shared.correct))
    def resume(case,rec):
        state=shared.correct.resume_state(case,rec)
        observe_progress(case,D,A,off,point['controls'],rec,*state)
        return state
    def checkpoint(case,rec,y,force,E,iteration):
        shared.correct.checkpoint(case,rec,y,force,E,iteration)
        observe_progress(case,D,A,off,point['controls'],rec,y,force,E,iteration)
    correction.resume_state=resume
    correction.checkpoint=checkpoint
    return bind(shared.correct_field,correct=correction)(a,model,off,A,D,W,x,g,point,record,rules,contract,remainder)


def run(a,p,tmp):
    require(radial.sha(Path(kernel.__file__))==p['source_driver'][1] and
            all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Different physical correction interface')
    former=shared.document(a,p['source_plan'])
    require((former['body'],former['degree'],former['h_mm'])==('H010',30,.1) and tuple(former['priority'])==kernel.PRIORITY,
            'Different original amplitude curve')
    child=copy(a);child.plan=a.base/p['source_plan'][0];child.plan_sha=p['source_plan'][1]
    shared_worker=SimpleNamespace(**vars(shared));shared_worker.correct_field=continue_endpoint
    def restore_pending(case,temp):
        return copy_inputs(case,p,temp,a.plan_sha)
    before='order = complete+[i for i in rest if qualified(i)]+[i for i in rest if not qualified(i)]'
    after=("require(11 in complete and 13 in complete, 'Missing completed neighboring fields')\n"
           "        order = [11,13,0]\n"
           "        summary['continued_full_amplitude_control']=0\n"
           "        summary['preserved_accepted_control_indices']=[11,12,13]")
    work=translation.translated(kernel.run,[(before,after)],shared=shared_worker,restore=restore_pending)
    return work(child,former,tmp)


if __name__=='__main__':
    bind(shared.held.joint.main,run=run)()
