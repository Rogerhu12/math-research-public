"""Continue the measured H020/60 intermediate full endpoint from its own saved 3009-coordinate field."""
from copy import copy
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as longer
import amplitude_H020_fixed60_full_endpoint_at_the_intermediate_3009_material_level_4f20805d as physical


old, shared, radial, check = physical.previous, physical.shared, physical.radial, physical.require
archive = old.archive


def restored(a, ident, temp, result, request_sha):
    check(ident == result['identity'], 'Different intermediate fixed control or natural matrix')
    if a.resume:
        registered=copy(a)
        registered.plan_sha=request_sha
        shared.held.native.bind(old.restore,__file__=__file__)(registered,ident,temp)
        return
    path=temp/'intermediate_80.zip'
    archive.original.archived.archive_download(result['archive'],path)
    try:
        with ZipFile(path) as z:
            names=z.namelist()
            check(len(names)==len(set(names)),'Duplicate original member')
            def document(ref):
                data,actual=archive.raw(z,ref['member'],ref['sha256'])
                check(actual==ref,'Different original JSON member')
                return json.loads(data)
            ptr=document(result['progress_member'])
            original=document(result['original_embedded_member'])
            cf=result['current']
            contract=archive.signature([ident,0])
            check(document(result['identity_member'])==ident and original['contract']==contract and
                  original['source']==result['original_sources'] and ptr['contract']==contract and
                  ptr['field']==cf and ptr['source']==result['current_source']=='G3' and
                  cf['iteration']==len(ptr['history'])==80 and
                  document(result['summary_member'])['0']==result['actual_summary'] and
                  'fields/i00/material_midpoint_responses.json' not in names,'Different original correction state')
            field,ref=archive.arrays(z,'fields/i00/'+cf['member'],cf['sha256'])
            with field:
                check(ref==result['current_member'] and str(field['contract'])==contract and
                      int(field['iteration'])==80 and field['x'].shape==field['g'].shape==(3009,) and
                      radial.digest(field['x'])==cf['x_sha256'] and radial.digest(field['g'])==cf['g_sha256'],
                      'Different original displacement or material force')
            # Preserve the complete accepted histories and the source sums for all of their actual trial states.
            for name in names:
                if name.startswith('fields/i00/') and name.endswith(('.npz','.json','.jsonl')):
                    relative=Path(name)
                    check(not relative.is_absolute() and '..' not in relative.parts,'Different current member path')
                    archive.store(a.out/relative,z.read(name))
            radial.save(a.out/'continued_intermediate_state.json',dict(original_archive=result['archive'],
                original_field=cf,contract=contract,previous_iterations=len(ptr['history']),
                source=result['current_source'],previous_HVP_cap=3,maximum_HVPs=24))
    finally:
        path.unlink(missing_ok=True)


def corrector():
    original=old.corrector()
    # The original builder creates this per-call namespace, including the 3009-coordinate checkpoint reader.
    correction=original.__globals__['correct']
    short=correction.krylov.krylov
    def krylov(q,x,D,projected,inverse,deadline):
        report=dict(rule=q.rule.meta,state_sha256=radial.digest(x),projected_inf=float(np.max(abs(projected))),
                    projected_l2=float(np.linalg.norm(projected)),previous_limit=3,maximum_actions=24,
                    relative_residual_target=.25,completed_actions=[])
        def save(log):
            report['completed_actions']=log
            radial.save(q.args.out/'current_physical_hessian_actions.json',report)
        solve=longer.translate(short,[
            ('for j in range(3):','for j in range(24):'),
            ('log.append(record)','log.append(record)\n        save(log)'),
            ('if j==2 or relative<=.25:','save(log)\n        if j==23 or relative<=.25:')],save=save)
        save([])
        return solve(q,x,D,projected,inverse,deadline)
    correction.krylov=SimpleNamespace(krylov=krylov)
    return original


def run(a,p,tmp):
    check(radial.sha(Path(physical.__file__))==p['physical_worker'][1] and
          radial.sha(Path(longer.__file__))==p['longer_search'][1],'Different original material or search code')
    original=shared.document(a,p['physical_plan'])
    result=physical.curve.inputs.document(a,p['actual_intermediate'])
    check(result['worker']==p['physical_worker'] and result['physical_plan']==p['physical_plan'] and
          result['archive']==p['archive'] and original['controls']==[0] and result['current']==p['current']
          and result['current_source']=='G3' and not result['stationary'] and
          result['previously_accepted_3045_field']['x_sha256']==original['fine_x']
          and result['previously_accepted_3045_field']['iteration']==81, 'Different original 3009 or fine endpoint')
    child=copy(a)
    child.plan=a.base/p['physical_plan'][0]
    child.plan_sha=p['physical_plan'][1]
    def recover(case,ident,temp):
        return restored(case,ident,temp,result,a.plan_sha)
    execute=old.translation.translated(physical.run,[
        ('restore=shared.held.native.bind(previous.restore,__file__=__file__)',
         'restore=restore_saved,corrector=build_corrector')],restore_saved=recover,build_corrector=corrector)
    return execute(child,original,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
