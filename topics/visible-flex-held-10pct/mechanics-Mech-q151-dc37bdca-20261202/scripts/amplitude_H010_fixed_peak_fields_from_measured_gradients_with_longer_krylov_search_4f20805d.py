"""Continue each measured H.1 peak field in its own fixed-amplitude material space."""
from copy import copy
import json
from pathlib import Path
from types import SimpleNamespace
import time
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import amplitude_H010_H020_selected_original_controls_in_own_material_space_4f20805d as selected
import amplitude_H010_fixed30_full_endpoint_from_actual_iteration_19_4f20805d as observation
import read_H010_fixed45_iteration80_with_original_natural_blocks_and_physical_rows_4f20805d as physical

curve, shared, require, radial = physical.curve, physical.shared, physical.require, physical.radial
archive = physical.original.archive
bind = selected.bind
translate = physical.physical.translate


def recover(a,tmp,idx,diagnosis,chosen,new_plan):
    if a.resume:
        later=copy(a)
        later.plan_sha=new_plan
        identity=bind(curve.restore,__file__=__file__)(later,tmp)
        require(identity['contract']==idx['contract'],'Different resumed material curve')
        return identity
    source=tmp/'original_selected_curve.zip'
    shared.received.source.archive_download(idx['archive'],source)
    try:
        with ZipFile(source) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Repeated numerical member')
            def take(ref):
                name=ref['member']
                data,actual=archive.raw(z,name,ref['sha256'])
                require(ref['bytes']==actual['bytes'],'Different member size')
                archive.store(a.out/name,data)
                return data
            identity=json.loads(take(idx['original_identity']))
            require(idx['contract']==identity['contract']==archive.signature(identity['inputs']) and
                    identity['inputs']['plan']==a.plan_sha and identity['inputs']['degree']==diagnosis['degree'],
                    'Different actual source contract')
            for tag,total in (('G3',328),('G5',556)):
                ref=idx['sources'][tag]
                take(ref)
                with np.load(a.out/ref['member'],allow_pickle=False) as bank:
                    require(int(bank['done'])==ref['completed']==total and str(bank['contract'])==ref['contract'] and
                            bank['added_work'].shape==(len(idx['selected_controls']),60),
                            'Incomplete former common source bank')
            for i in chosen:
                item=diagnosis['controls'][str(i)]
                prefix='fields/i%02d/'%i
                current=item['physical_field']
                expected=archive.signature([idx['contract'],i,item['original_field']])
                require(item['source']=='G3' and item['contract']==expected and
                        item['source_archive_sha256']==idx['archive']['archive_sha256'] and
                        current['member']==prefix+'correction/'+item['x_sha256']+'.npz' and
                        item['original_progress']['member']==prefix+'correction/progress.json',
                        'Different control or saved equilibrium candidate')
                rec=json.loads(take(item['original_progress']))
                take(current)
                with np.load(a.out/current['member'],allow_pickle=False) as b:
                    k=int(b['iteration'])
                    require(k==rec['field']['iteration']==len(rec['history']) and str(b['contract'])==rec['contract']==expected and
                            b['x'].shape==b['g'].shape==(3045,) and rec['source']=='G3' and
                            radial.digest(b['x'])==rec['field']['x_sha256']==item['x_sha256'] and
                            radial.digest(b['g'])==rec['field']['g_sha256']==item['g_sha256'] and
                            float(b['energy_N_mm'])/1000.==item['energy_J'] and rec['field']['sha256']==current['sha256'],
                            'Different accepted physical state')
                counts=[len(step['real_actions']) for step in rec['history']]
                last=rec['history'][-1]['real_actions']
                ratio=last[-1].get('remaining_linear_residual_l2_ratio') if last else None
                require(k in (19,80) and all(n<=3 for n in counts) and
                        (item.get('measured_HVPs') is None or
                         (item['measured_HVPs']==sum(counts)==3*k and len(last)==3 and ratio>.25)),
                        'Different original source search or saved step')
                radial.save(a.out/prefix/'previous_source_search.json',dict(
                    iteration=k,source=rec['source'],actual_actions=sum(counts),
                    actions_last_step=len(last),last_linear_residual_ratio=ratio,
                    original_cap=3,cap_reached_before_target=bool(len(last)==3 and ratio is not None and ratio>.25),
                    source_x=item['x_sha256'],source_g=item['g_sha256']))
                for name in names:
                    if (name.startswith(prefix+'sources/') and Path(name).parent.as_posix()==prefix+'sources' and
                            item['x_sha256'] in Path(name).name and name.endswith(('.npz','.json'))):
                        archive.store(a.out/name,z.read(name))
            return identity
    finally:
        source.unlink(missing_ok=True)


def measured_searches(a,p,idx):
    doc=curve.inputs.document(a,p['measured_searches'])
    if p['degree']!=90:
        return doc
    require(doc['angle_deg']==90 and doc['h_mm']==.1 and doc['original_physical_archive']==idx['archive'] and
            doc['selected_controls']==idx['selected_controls'] and idx['recovered_stationary_controls']==[24],
            'Different original ninety-degree material fields')
    states={}
    for item in doc['controls']:
        i=item['index']
        if i not in p['priority']:
            continue
        current=item['saved_corrector']
        require(current and current['iteration']==80 and current['source']=='G3' and
                not item['stationary_on_both_sources'] and
                item['original_coefficient_sha256']==idx['control_files'][str(i)]['original_x'],
                'Different original ninety-degree candidate or completed field')
        states[str(i)]=dict(contract=item['contract'],source=current['source'],
            original_field=item['original_coefficient_sha256'],energy_J=current['energy_J'],
            original_progress=current['progress'],physical_field=current['member'],
            x_sha256=current['x'],g_sha256=current['g'],source_archive_sha256=idx['archive']['archive_sha256'])
    return dict(original_contract=idx['contract'],archive=idx['archive'],degree=90,controls=states)


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Different physical solver, frame or checkpoint reader')
    idx=curve.inputs.document(a,p['control_index'])
    diagnosis=measured_searches(a,p,idx)
    request=shared.document(a,idx['producer_plan'])
    native=curve.inputs.document(a,idx['curve_plan'])
    chosen=tuple(p['priority'])
    bank_ids=tuple(idx['selected_controls'])
    require(request['original_curve_plan']==idx['curve_plan'] and request['selected_controls']==list(bank_ids) and
            (native['body'],native['h_mm'],native['degree'])==('H010',.1,p['degree']) and
            p['degree']==diagnosis['degree'] and diagnosis['original_contract']==idx['contract'] and
            idx['archive']==diagnosis['archive'] and len(chosen)==len(set(chosen)) and
            all(i in bank_ids and str(i) in diagnosis['controls'] for i in chosen) and
            p['original_actions']==3 and p['maximum_actions']==24,
            'Different physical curve, candidate or source-search parameters')
    child=copy(a)
    child.plan=a.base/idx['producer_plan'][0]
    child.plan_sha=idx['producer_plan'][1]
    original_inputs=SimpleNamespace(**vars(curve.inputs))
    original_inputs.TARGETS=bank_ids
    original_inputs.original_fields=bind(curve.inputs.original_fields,TARGETS=bank_ids)
    source_sweep=SimpleNamespace(evaluate=bind(selected.source_sweep.evaluate,inputs=original_inputs))
    corr=SimpleNamespace(**vars(shared.correct))
    original_search=shared.correct.krylov.krylov
    def krylov(q,x,D,projected,inverse,deadline):
        path=q.args.out/'current_physical_hessian_actions.json'
        report=dict(rule=q.rule.meta,control=q.args.out.name,state_sha256=radial.digest(x),
                    projected_inf=float(np.max(np.abs(projected))),projected_l2=float(np.linalg.norm(projected)),
                    previous_limit=3,maximum_actions=24,relative_residual_target=.25,completed_actions=[])
        def save(log):
            report['completed_actions']=log
            radial.save(path,report)
        solve=translate(original_search,[
            ('for j in range(3):','for j in range(24):'),
            ('log.append(record)','log.append(record)\n        save(log)'),
            ('if j==2 or relative<=.25:','save(log)\n        if j==23 or relative<=.25:')],save=save)
        save([])
        return solve(q,x,D,projected,inverse,deadline)
    corr.krylov=SimpleNamespace(krylov=krylov)
    inherited=SimpleNamespace(**vars(shared))
    def continue_field(case,model,off,A,D,W,x,g,point,record,rules,contract,remainder):
        i=int(case.out.name[1:])
        require(i in chosen and diagnosis['controls'][str(i)]['contract']==contract and
                D.shape==(3045,3037) and W.shape==(3045,3039) and
                np.max(abs(A@D))<1.e-8 and (case.out/'correction/progress.json').is_file(),
                'Different actual peak, physical frame or missing checkpoint')
        correction=SimpleNamespace(**vars(corr))
        def log(rec,y,force,E,iteration):
            observation.observe_progress(case,D,A,off,point['controls'],rec,y,force,E,iteration)
        def resume(folder,rec):
            state=shared.correct.resume_state(folder,rec)
            log(rec,*state)
            return state
        def checkpoint(folder,rec,y,force,E,iteration):
            shared.correct.checkpoint(folder,rec,y,force,E,iteration)
            log(rec,y,force,E,iteration)
        correction.resume_state=resume
        correction.checkpoint=checkpoint
        pending=sum(not (a.out/'fields'/('i%02d'%j)/'material_midpoint_responses.json').is_file()
                    for j in chosen[chosen.index(i):])
        now=time.monotonic()
        case.deadline=now+(a.deadline-now)/max(1,pending)
        return bind(shared.correct_field,correct=correction)(case,model,off,A,D,W,x,g,point,record,rules,contract,remainder)
    inherited.correct_field=continue_field
    def restore(case,temp):
        return recover(case,temp,idx,diagnosis,chosen,a.plan_sha)
    def summary(path,doc):
        doc['new_controls']=list(chosen)
        doc['pending']=[j for j in chosen if not doc['results'].get(str(j),{}).get('stationary')]
        doc['original_search_and_state']=p['measured_searches']
        doc['previous_action_limit']=3
        doc['action_limit']=24
        doc['linear_relative_residual_target']=.25
        doc['original_full_curve_contract']=idx['contract']
        curve.save_summary(path,doc)
    original_order='order = complete+[i for i in rest if qualified(i)]+[i for i in rest if not qualified(i)]'
    execute=translate(curve.run,[(original_order,'order = [i for i in chosen if i in complete]+[i for i in chosen if i not in complete]')],
            chosen=chosen,inputs=original_inputs,material=source_sweep,PRIORITY=tuple(request['priority']),
            shared=inherited,restore=restore,save_summary=summary)
    plan=dict(native,priority=request['priority'])
    def with_original_rows(unused,old_request,temp):
        return execute(child,plan,temp)
    # The validated H.1 border loader checks all physical rows and both raw natural actions.
    with patch.object(physical.original,'run',with_original_rows):
        return physical.run(a,curve.inputs.document(a,p['row_replay']),tmp)


if __name__=='__main__':
    bind(shared.held.joint.main,run=run)()
