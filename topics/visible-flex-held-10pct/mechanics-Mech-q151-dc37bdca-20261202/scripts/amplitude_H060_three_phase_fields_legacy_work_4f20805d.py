"""Read missing legacy virtual work at the three signed interior states on the 0.6-mm phase path."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import tempfile
import time

import numpy as np

import amplitude_archived_native_harmonic_replay_4f20805d as original_frame
import amplitude_canonical_reverse_legacy_virtual_work_4f20805d as reverse

survey, history, radial, require = reverse.survey, reverse.history, reverse.radial, reverse.require
sources = survey.half


def legacy_reference(a, field_plan, tmp):
    """Use the same native F15 hierarchy and saved natural submatrix as the original two-dictionary survey."""
    legacy = sources.signed(a.base, field_plan['legacy_plan'], field_plan['legacy_plan_sha256'])
    metric = sources.signed(a.base, legacy['metric_request'], legacy['metric_request_sha256'])
    geo = {k:sources.signed(a.base,*metric['geometry'][k]) for k in ('L2','L3')}
    require(all(radial.sha(a.cache/name)==value for name,value in geo['L2']['material'].items()),
            'Wrong original material data')
    base = radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    base._geom = radial.Q151Geometry.from_cache(a.cache)
    local = sources.local
    first = local.previous.mer.build(base,geo['L2']['parent_knots'])
    old,_ = local.previous.deeper.build(first,np.asarray(geo['L2']['target_extra_positive_q']))
    larger,_ = local.broad.build(old,np.asarray(geo['L3']['target_source_q']))
    require((old.size,larger.size)==(2985,3447) and larger.parent is old,'Different meridional hierarchy')
    saved = metric['old_metric']
    directory,_ = sources.fetch(a,metric['sources']['L3'],[saved['member']],tmp)
    member = directory/saved['member']
    require(radial.sha(member)==saved['npz_sha256'],'Changed complete original L3 natural matrix')
    with np.load(member,allow_pickle=False) as data:
        H = data['H']
        require(H.shape==(3447,3447) and radial.digest(H)==saved['matrix_sha256'] and
                str(data['contract'])==saved['contract'] and json.loads(str(data['audit']))['source_blocks']==328,
                'Different registered natural quadratic form')
        old._reference = H[np.ix_(larger.parent_indices,larger.parent_indices)].copy()
    return old


def check_prefix(a, request, fields):
    spec = request['prefix']
    root = a.base/spec['directory']
    manifest = sources.signed(root,'run.json',spec['manifest_sha256'])
    require(manifest['solver_step']=='success' and manifest['source_sha']==spec['source_sha']
            and manifest['outputs']['path_summary.json']['sha256']==spec['summary_sha256'],
            'Different actual continuation archive')
    summary = sources.signed(root/'output','path_summary.json',spec['summary_sha256'])
    points = [z for group in fields['groups'] for z in group['points']]
    rows = summary['actual_rows'][1:4]
    require([z['degree'] for z in rows]==[5,10,15] and len(points)==3,'Different outgoing phase prefix')
    for row,point in zip(rows,points,strict=True):
        require(row['leg']=='out' and row['index']==row['degree']/5 and row['degree']==point['degree']
                and row['source_stationarity_both'] and row['C_mm']>0 and
                row['document_sha256']==point['document_sha256'] and row['field']['x_sha256']==point['x_sha256'],
                'The final outgoing history does not contain the registered original equilibrium')
    return rows


def run(a, request, tmp):
    for name,sign in request['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==sign,'Changed source reader '+name)
    pair = request['field_plan']
    fields = sources.signed(a.base,*pair)
    rows = check_prefix(a,request,fields)
    history_plan = sources.signed(a.base,*request['history_plan'])
    # Large restored natural components and maps are only inputs; keep those in the temporary workspace.
    setup = SimpleNamespace(**vars(a))
    setup.out = tmp/'restored_model'
    setup.out.mkdir()
    original_frame.native.install(setup,request['archived_frame'],tmp,history_plan['first_point'])
    plan,docs,_,_,_ = history.incoming(setup,history_plan,tmp)
    model,solver,lower,rules,chart,_,_ = original_frame.prepare(setup,plan,docs,tmp,.6)
    require(chart==docs['source.json']['fixed_dictionary_chart'] and
            [r.meta for r in rules]==docs['source.json']['physical_rules'],'Different canonical material dictionary')
    del lower
    old = legacy_reference(setup,fields,tmp)
    oldsolver = radial.PathSolver(old,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    radial.save(a.out/'registered_phase_prefix.json',dict(prefix=request['prefix'],rows=rows,
                old_reference_sha256=radial.digest(old._reference),canonical_reference_sha256=radial.digest(model._reference),
                archived_material_frame=sources.radial.sha(setup.out/'archived_frame_replay.json'),
                old_native_column_sha256=[radial.digest(column) for column in old.basis.extra],
                fixed_orientation=True,amplitude_free=True))
    result=reverse.read(a,pair,old,oldsolver,model,solver,rules,tmp,resume_producer=a.resume)
    radial.save(a.out/'reverse_phase_work_summary.json',result)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for name in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=266.)
    parser.add_argument('--resume')
    a=parser.parse_args()
    request=sources.signed(a.base,a.plan,a.plan_sha)
    require(0<a.minutes<float('inf'),'Invalid time budget')
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as directory:
            run(a,request,Path(directory))
    except TimeoutError as error:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(error),parameter_sha256=a.plan_sha))
    except Exception as error:
        radial.save(a.out/'incomplete.json',dict(status='failure',reason=str(error),exception=type(error).__name__))
        raise


if __name__=='__main__':
    main()
