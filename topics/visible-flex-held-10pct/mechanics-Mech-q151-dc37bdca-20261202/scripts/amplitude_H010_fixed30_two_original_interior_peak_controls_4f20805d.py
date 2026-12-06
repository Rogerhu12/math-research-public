"""Correct the measured H.1 30-degree interior membrane and midsurface peak controls."""
import ast
from copy import copy
import inspect
import json
from pathlib import Path
import time
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as peaks

curve,shared,radial,require=peaks.curve,peaks.shared,peaks.radial,peaks.require
TARGETS=(4,5)


def recover(a,p,tmp,request_sha):
    if a.resume:
        child=copy(a);child.plan_sha=request_sha
        identity=peaks.bind(curve.restore,__file__=__file__)(child,tmp)
        require(identity['contract']==p['curve_contract'],'Different resumed H.1 material history')
        return identity
    original=curve.inputs.document(a,p['source_manifest'])
    registration=p['source_archive']
    require(original['source_sha']==registration['source_commit'] and original['run_id']==str(registration['run_id'])
        and original['case']==p['source_case'] and original['script_sha256']==radial.sha(Path(curve.__file__))
        and original['source_recovery']==original['solver_step']=='success' and a.plan_sha in original['job']['args'],
        'Different H.1 full material source')
    path=tmp/'H010_complete_fixed30_source.zip'
    shared.received.source.archive_download(registration,path)
    try:
        with ZipFile(path) as z:
            names=z.namelist()
            require(len(names)==len(set(names)),'Repeated source archive member')
            for i in TARGETS:
                pref='fields/i%02d/'%i
                require(not any(n.startswith(pref) for n in original['outputs']) and not any(n.startswith(pref) for n in names),
                        'This control already has a numerical checkpoint')
            for n,digest in p['original_members'].items():
                require(original['outputs'][n]['sha256']==digest,'Different original store '+n)
                data,meta=peaks.archive.raw(z,n,digest)
                require(meta['bytes']==original['outputs'][n]['bytes'],'Different stored source length')
                peaks.archive.store(a.out/n,data)
    finally:
        path.unlink(missing_ok=True)
    ident=json.loads((a.out/'curve_identity.json').read_bytes())
    require(ident['contract']==p['curve_contract']==shared.half.screen.signature(ident['inputs']) and
        ident['inputs']['plan']==a.plan_sha and ident['inputs']['old_reference']==p['H0_reference'] and
        ident['inputs']['body']=='H010' and ident['inputs']['h_mm']==.1 and ident['inputs']['degree']==30,
        'Different 30 degree native H.1 curve or control contract')
    for tag,n in (('G3',328),('G5',556)):
        records=json.loads((a.out/('curve_sources/'+tag+'_complete.json')).read_bytes())
        with np.load(a.out/('curve_sources/'+tag+'.npz'),allow_pickle=False) as bank:
            require(int(bank['done'])==n and str(bank['contract'])==records['contract'] and
                    bank['added_work'].shape==(24,60) and bank['missing_old_g'].shape==(24,2985),
                    'Incomplete actual common G3/G5 bank')
        for i in TARGETS:
            marker=p['controls'][str(i)]
            src=records['sources'][str(i)]
            require(src['completed_blocks']==n and src['original_field']==marker['x']==ident['inputs']['original_fields'][str(i)]
                and src['gradient_3045_sha256']==marker[tag],'Different actual initial gradient')
    return ident


def search_operator():
    node=ast.parse(inspect.getsource(peaks.run)).body[0]
    funcs=[f for f in node.body if isinstance(f,ast.FunctionDef) and f.name=='krylov']
    require(len(funcs)==1,'Changed registered 24-action search')
    scope=dict(peaks.run.__globals__,original_search=shared.correct.krylov.krylov)
    exec(compile(ast.Module(body=funcs,type_ignores=[]),peaks.__file__+'::interior_30','exec'),scope)
    return scope['krylov']


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Different registered source or search')
    native=shared.document(a,p['source_plan'])
    require((native['body'],native['h_mm'],native['degree'])==('H010',.1,30) and tuple(native['priority'])==curve.PRIORITY
        and p['priority']==list(TARGETS),'Different H.1 peak controls')
    opts=copy(a);opts.plan=a.base/p['source_plan'][0];opts.plan_sha=p['source_plan'][1]
    search=search_operator()
    def restore(case,temp):
        return recover(case,p,temp,a.plan_sha)
    def correct(case,model,off,A,D,W,x,g,point,record,rules,contract,remainder):
        i=int(case.out.name[1:])
        marker=p['controls'][str(i)]
        require(i in TARGETS and shared.half.screen.signature([p['curve_contract'],i,marker['x']])==contract and
            D.shape==(3045,3037) and W.shape==(3045,3039) and point['controls']['target_mm']==marker['target_mm'] and
            all(radial.digest(g[tag])==marker[tag] for tag in ('G3','G5')),'Different initial curve point or gradient')
        corr=SimpleNamespace(**vars(shared.correct));corr.krylov=SimpleNamespace(krylov=search)
        def checkpoint(directory,rec,y,force,E,iteration):
            shared.correct.checkpoint(directory,rec,y,force,E,iteration)
            peaks.observation.observe_progress(directory,D,A,off,point['controls'],rec,y,force,E,iteration)
        corr.checkpoint=checkpoint
        pending=sum(not (a.out/('fields/i%02d/material_midpoint_responses.json'%j)).is_file()
                    for j in TARGETS[TARGETS.index(i):])
        now=time.monotonic();case.deadline=now+(a.deadline-now)/max(1,pending)
        return peaks.bind(shared.correct_field,correct=corr)(case,model,off,A,D,W,x,g,point,record,rules,contract,remainder)
    def summary(path,data):
        data['new_controls']=list(TARGETS)
        data['pending']=[i for i in TARGETS if not data['results'].get(str(i),{}).get('stationary')]
        data['measured_peak_controls']=p['controls']
        data['original_source_archive']=p['source_archive']
        data['maximum_krylov_actions']=24
        curve.save_summary(path,data)
    worker=SimpleNamespace(**vars(shared));worker.correct_field=correct
    before='order = complete+[i for i in rest if qualified(i)]+[i for i in rest if not qualified(i)]'
    runner=peaks.translate(curve.run,[(before,'order = list(selected_peaks)')],shared=worker,restore=restore,
                           selected_peaks=TARGETS,save_summary=summary)
    def execute(unused,original_request,temp):
        return runner(opts,native,temp)
    with patch.object(peaks.physical.original,'run',execute):
        return peaks.physical.run(a,curve.inputs.document(a,p['row_replay']),tmp)


if __name__=='__main__':
    peaks.bind(shared.held.joint.main,run=run)()
