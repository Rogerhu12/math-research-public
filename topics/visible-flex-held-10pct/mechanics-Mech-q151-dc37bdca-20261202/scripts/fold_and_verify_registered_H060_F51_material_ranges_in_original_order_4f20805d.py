"""Fold consecutive measured paired tile ranges without constructing a shell or evaluating material."""
import argparse
import json
import os
from pathlib import Path
import tempfile
from zipfile import ZipFile
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
READ=['scripts/read_H060_F51_independent_paired_tiles_and_original_ordered_pending_work_4f20805d.py','562ad49c9dc576e860c53f943372b1466330df1e7918996453dfe2168480f990']
COMPACT_READ=['scripts/read_registered_H060_F51_paired_tile_ranges_from_the_complete_saved_request_4f20805d.py','eb02402409d4d57a9db4eaa9f9c89a9e507023d38f274e40f021a0912c6dbc41']
DIRECT_READ=['scripts/read_H060_F51_material_ranges_at_the_two_original_physical_points_4f20805d.py','d22cf9671493738cc426efdc5bdb232acf6b920022b3ae4505444ce3f3a1281c']
primary=io.module(READ)
tiles=primary.tiles
SCHEMA=tiles.SCHEMA+'/aggregate'
REPORT='H060_measured_range_aggregation.json'
ACTUAL='actual_H060_aggregation_of_saved_paired_material_ranges.json'
RESTORE='restore_H060_aggregation_of_saved_paired_material_ranges.json'
MEMBER='ordered_work/work.npz'


def proof(input_ref):
    r=io.doc(input_ref['restore'])
    d=io.doc(input_ref['readback'])
    p=io.doc(r['reader'])
    ref=input_ref['readback']
    source=io.signed(ref)
    base_audit=p['entry']==[str(HERE.relative_to(io.BASE)),io.digest(HERE)] and p.get('mode')=='read'
    names=('parent','physical_inputs','inherited','measured_range')
    if base_audit:
        io.require(d['schema']==SCHEMA+'/verified' and d['aggregate_plan']==p['aggregate_plan'] and
                   d['aggregate_job']==p['aggregate_job'],'Different preceding verified aggregation')
    else:
        io.require(p['entry'] in (READ,COMPACT_READ,DIRECT_READ),'Different independent physical range reader')
        names+=('producer_manifest','physical_plan','physical_job')
        if p['entry']==DIRECT_READ:
            names+=('direct_stream_inputs','compact_request')
            io.require(d['direct_stream_inputs']['complete_original_schedule_verified'] and
                       d['direct_stream_inputs']['complete_trial_points_verified'],
                       'Missing original stream and two physical points verification')
    io.require(r['schema']==tiles.SCHEMA+'/continued' and
               r['readback']==[Path(ref[0]).name,source.stat().st_size,ref[1]] and d['reader']==r['reader'] and
               d['archive_read_complete'] and r['archive']==d['archive']==p['archive'] and
               r['original_execution']==d['original_execution']==p['original_execution'] and
               r['original_step_conclusions']==d['original_step_conclusions']==p['original_step_conclusions'] and
               d['pending']==r['pending'] and d['accepted_steps_added']==r['accepted_steps_added']==0 and
               d['mathematical_trial_decision'] is None and d['reader_material_integrations']==0 and
               all(r[k]==d[k] for k in names),
               'Different authenticated material source readback')
    return r


def acquire(r,grid):
    arc=r['archive']; e=r['original_execution']
    target=grid/('verified_tile_archive_%d.zip'%arc['archive_id'])
    t=io.module(primary.TRANSPORT)
    record=t.original_download(dict(original_execution=e,archive=arc,
                   original_step_conclusions=r['original_step_conclusions']),target)
    io.require(record['name']==e['case'] and target.stat().st_size==arc['archive_bytes']
               and io.digest(target)==arc['archive_sha256'],'Different complete registered source archive')
    if 'producer_manifest' not in r:
        return dict(path=target,archive=arc)
    who=dict(run_id=e['run_id'],source_commit=e['source_commit'],attempt=e['attempt'],
             case=e['case'],request=r['physical_plan'])
    return dict(path=target,archive=arc,manifest=r['producer_manifest'],execution=who)


def ref_at(out,path):
    return [path.relative_to(out).as_posix(),path.stat().st_size,io.digest(path)]


def job(ref,p):
    path=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json').as_posix()
    j=json.loads((io.BASE/path).read_bytes())
    io.require(j==dict(name=p['case'],script=HERE.name,args=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
               '--grid-dir','{grid}','--out','{out}']),'Different actual fold job')
    return [path,io.digest(io.BASE/path)]


def build(ref,p,grid,output):
    io.require(p['mode']=='fold' and p['entry']==[str(HERE.relative_to(io.BASE)),io.digest(HERE)] and
               isinstance(p['ranges'],list),'Different fold registration')
    base=proof(p['verified_start'])
    io.require(base['measured_range'][0]==base['parent']['done'] and (base['pending'] is not None or
               'producer_manifest' in base),'Different verified starting prefix')
    source=acquire(base,grid)
    with ZipFile(source['path']) as z:
        io.require(len(z.namelist())==len(set(z.namelist())),'Duplicate starting archive member')
        for r in [base['parent']['work'],*base['physical_inputs'].values()]:
            io.write(output/io.safe(r[0]),primary.verified(z,r))
        if base['pending'] is not None:
            io.require(base['measured_range'][1]==base['pending']['state']['done'],'Different validated original fold')
            start=base['measured_range'][1]
            old=base['pending']['member']
            restored=grid/'starting_folded_input.npz'
            io.write(restored,primary.verified(z,old))
            inputs=[]
        else:
            start=base['parent']['done']
            old=base['parent']['work']
            restored=output/io.safe(old[0])
            inputs=[source]
    previous=base['measured_range'][1]
    for item in p['ranges']:
        r=proof(item)
        io.require('producer_manifest' in r and all(r[k]==base[k] for k in ('parent','physical_inputs','inherited')) and
                   r['measured_range'][0]==previous and r['measured_range'][1]>previous,
                   'Gap, overlap or different physical search in requested ranges')
        inputs.append(acquire(r,grid))
        previous=r['measured_range'][1]
    accumulator,paired=primary.reduction_sources(primary.worker.delegate.original.base)
    name=output/MEMBER
    with tiles.TileReader(base['parent'],inputs) as bank:
        io.require(bank.first==start and bank.stop==previous,'Different actual measured coverage')
        fold=tiles.fold_original_partial(bank,accumulator,paired,io.signed(base['inherited']['readback']),restored,
             old,start,name,output/'H060_compensated_fold_progress.json',
             base['physical_inputs'],output)
    with np.load(name,allow_pickle=False) as bank:
        meta=json.loads(bank['metadata'].item())
    result=dict(schema=SCHEMA,request=ref,job=job(ref,p),verified_start=p['verified_start'],ranges=p['ranges'],
                inherited=base['inherited'],parent=base['parent'],physical_inputs=base['physical_inputs'],
                original_prefix=[base['parent']['done'],start],added_range=[start,previous],
                measured_range=[base['parent']['done'],previous],fold=fold,
                pending=dict(member=ref_at(output,name),original_progress=ref_at(output,output/'H060_compensated_fold_progress.json'),
                             state=dict(done=meta['done'],identity_sha256=tiles.sha(tiles.encoded(meta['identity'])),
                                        payload=meta['payload'])),accepted_steps_added=0,
                new_material_integrations=0,mathematical_trial_decision=None)
    io.save(output/REPORT,result)
    return result


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    io.require(p['schema']==SCHEMA and p['entry']==[str(HERE.relative_to(io.BASE)),io.digest(HERE)]
               and p['case']==os.environ['CASE'],'Different aggregate execution')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    io.require(not a.grid_dir.resolve().is_relative_to(a.out.resolve()) and
               not a.out.resolve().is_relative_to(a.grid_dir.resolve()),'Input and output scopes overlap')
    if p['mode']=='fold':
        build(ref,p,a.grid_dir,a.out)
        return
    io.require(p['mode']=='read' and p['aggregate_entry']==p['entry'],'Different aggregate verification mode')
    prior=io.doc(p['aggregate_plan']);arc=p['archive'];e=p['original_execution']
    io.require(e['case']==prior['case'] and p['aggregate_job']==job(p['aggregate_plan'],prior) and
               e['case']!=p['case'] and all(e[k]==arc[k] for k in ('run_id','job_id','source_commit')) and
               set(p['original_step_conclusions'])=={'7','10','11','12'} and
               all(p['original_step_conclusions'][k]=='success' for k in ('7','10','11')),
               'Different completed ordered aggregate job')
    target=a.grid_dir/'actual_folded_ranges.zip'
    executed=io.module(primary.TRANSPORT).original_download(dict(original_execution=e,archive=arc,
                     original_step_conclusions=p['original_step_conclusions']),target)
    io.require(executed['name']==e['case'] and target.stat().st_size==arc['archive_bytes'] and
               io.digest(target)==arc['archive_sha256'],'Different complete aggregation archive')
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp,ZipFile(target) as z:
        home=Path(temp)
        actual,aref=primary.actual(z,REPORT)
        expected=build(p['aggregate_plan'],prior,a.grid_dir,home)
        # The ZIP container signature of a newly written NPZ can depend on the helper runtime.
        # All saved source references and the original numerical payload are independently checked.
        common=('schema','request','job','verified_start','ranges','inherited','parent','physical_inputs',
                'original_prefix','added_range','measured_range','accepted_steps_added','new_material_integrations',
                'mathematical_trial_decision')
        io.require(all(actual[k]==expected[k] for k in common) and
                   actual['pending']['state']==expected['pending']['state'] and actual['pending']['member'][0]==MEMBER,
                   'Different complete ordered aggregation or signed sources')
        for inherited in [actual['parent']['work'],*actual['physical_inputs'].values()]:
            primary.verified(z,inherited)
        stored=home/'from_original_job.npz'
        io.write(stored,primary.verified(z,actual['pending']['member']))
        accumulator,_=primary.reduction_sources(primary.worker.delegate.original.base)
        primary.same_arrays(accumulator,home/MEMBER,stored,actual['measured_range'][1])
        progress=json.loads(primary.verified(z,actual['pending']['original_progress']))
        io.require(progress==actual['fold'] and progress['output_work'][1:]==actual['pending']['member'][1:]
                  and {k:v for k,v in progress.items() if k!='output_work'}==
                      {k:v for k,v in expected['fold'].items() if k!='output_work'},
                  'Different original fold checkpoint or recovery chain')
    verified=dict(schema=SCHEMA+'/verified',reader=ref,archive_read_complete=True,original_execution=e,
                original_step_conclusions=p['original_step_conclusions'],archive=arc,
                aggregate_plan=p['aggregate_plan'],aggregate_job=p['aggregate_job'],official=executed,
                aggregate_report=aref,reader_material_integrations=0,accepted_steps_added=0,
                mathematical_trial_decision=None,**{k:actual[k] for k in
                    ('parent','inherited','physical_inputs','measured_range','pending','original_prefix','added_range')})
    io.save(a.out/ACTUAL,verified)
    io.save(a.out/RESTORE,dict(schema=tiles.SCHEMA+'/continued',reader=ref,readback=ref_at(a.out,a.out/ACTUAL),
             **{k:verified[k] for k in ('original_execution','original_step_conclusions','archive','parent',
                    'inherited','physical_inputs','measured_range','pending','accepted_steps_added')}))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        io.save(args.out/'H060_independent_range_aggregation_stop.json',dict(type=type(error).__name__,error=str(error),
              new_material_integrations=0))
        raise
