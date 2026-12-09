"""Continue the unchanged H080 sync657 accepted field in an explicit positive32 paired-work epoch."""
import argparse
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import traceback
from zipfile import ZipFile
from unittest.mock import patch

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-sync657-positive32-paired-coupled-epoch-v1'
ORIGIN='H080_657_positive32_paired_epoch_origin.json'
RESTORED='H080_657_positive32_epoch_original_workspace.json'
STOP='H080_657_positive32_paired_epoch_stop.json'
CORE=['scripts/continue_H080_sync657_positive32_paired_coupled_core_4f20805d.py','9026651a25ffda6d47fd349d9b46cf2c525e953b157a24ebc34f68eeb746e7d8']
ORIGINAL=['scripts/measure_H080_sync657_same_48_step_field_on_positive_16_and_32_rectangles_4f20805d.py',
          '2e9bf0f4465596f40456efad17e5f44c346544a5864dcad2e002a718e614dfd2']
READER=['scripts/read_H080_sync657_saved_arrays_and_actual_full_W_after_completed_positive16_32_4f20805d.py',
        '79a3df064db9c3e33fad4189c43bc6c2f01e4e6fe3f0f0ce739961397916fe5d']
GEOMETRY=['scripts/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.py',
          'b8fb3cfb5d9b4f3e6bbb41583948756082c5c979061aba598ee4825533b5a337']
GEOMETRY_PLAN=['parameters/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.json',
               'd1c3da873d711a2838d56f8f791932fa296268aa4cf0ec459a3bc76df84a6e51']


def check(ok,message):
    if not ok:raise ValueError(message)


def signed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE),'Input outside the task')
    data=path.read_bytes()
    check(sha256(data).hexdigest()==ref[1],'Different signed epoch source '+ref[0])
    return data


def module(ref):
    signed(ref)
    value=importlib.import_module(Path(ref[0]).stem)
    check(Path(value.__file__).resolve()==(BASE/ref[0]).resolve(),'Different loaded module')
    return value


def actual():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def execution():
    return dict(run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                source_commit=os.environ['GITHUB_SHA'],case=os.environ['CASE'])


def request(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=json.loads(signed(ref));core=module(CORE)
    check(p['schema']==SCHEMA and p['entry']==actual() and p['core']==CORE and
          p['case']==os.environ['CASE'] and p['initial_radius']==1.e-8 and
          p['primary_order']==32 and p['orders']==[16,32] and
          p['paired_helper']==core.PAIR and p['direction']==core.DIRECTION and
          p['original_after']==core.AFTER and p['saved_search_implementation']==core.SEARCH and
          p['loaded_tangent']==core.TANGENT and p['radius_helper']==core.QUALITY and
          p['radius_policy']==core.POLICY and p['geometry_materializer']==GEOMETRY and
          p['geometry_materialization']==GEOMETRY_PLAN,
          'Different explicit new-source epoch')
    for source in (core.PAIR,core.DIRECTION,core.AFTER,core.SEARCH,core.TANGENT,core.QUALITY,core.POLICY):
        signed(source)
    old=json.loads(signed(p['original_observer_request']))
    check(p['original_observer']==ORIGINAL and p['readonly_source']==READER and
          all(p[k]==v for k,v in old.items() if k not in ('schema','entry','scope')) and
          p['original_observer_scope']==old['scope'],
          'Changed retained field, actual input source or original material schedule')
    return ref,p,core


def restored_epoch(a,p,request_ref,core):
    if a.resume is None:
        check(a.resume_sha256 is None,'Missing epoch resume signature');return None
    resume=[a.resume.resolve().relative_to(BASE).as_posix(),a.resume_sha256]
    prior=json.loads(signed(resume))
    check(prior['schema']==SCHEMA+'/restore' and prior['entry']==p['entry'] and
          prior['plan']==request_ref and prior['initial_point']==p['current_point'] and
          prior['retained_inventory_sha256']==p['retained_inventory_sha256'] and
          prior['original_members_unchanged'] is True,
          'Different actual new-epoch continuation receipt')
    table=[]
    for row in prior['inventory_pages']:
        path=(a.resume.parent/row[0]).resolve()
        check(path.parent==a.resume.parent.resolve(),'Escaping epoch inventory page')
        body=path.read_bytes()
        check(len(body)==row[1] and sha256(body).hexdigest()==row[2],'Different epoch inventory page')
        page=json.loads(body)
        check(page['schema']==SCHEMA+'/inventory-page','Different epoch inventory schema')
        table.extend(page['members'])
    check(table==sorted(table) and len({r[0] for r in table})==len(table)==prior['members'] and
          sha256(core.encoded(table)).hexdigest()==prior['inventory_sha256'],
          'Different complete epoch restoration inventory')
    reader=module(READER);transport=reader.module(reader.TRANSPORT)
    archive=prior['archive'];pack=a.grid_dir/'continued_positive32_epoch.zip'
    transport.original_download(prior['execution_binding'],pack)
    check(pack.stat().st_size==archive['archive_bytes'] and
          sha256(pack.read_bytes()).hexdigest()==archive['archive_sha256'],
          'Different original epoch archive')
    with ZipFile(pack) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Repeated epoch archive member')
        body=z.read(ORIGIN);mark=json.loads(body)
        check([ORIGIN,len(body),sha256(body).hexdigest()]==prior['origin'] and
              mark['entry']==p['entry'] and mark['request']==request_ref and
              mark['execution']=={k:prior['execution_binding']['original_execution'][k]
                                 for k in ('run_id','attempt','source_commit','case')},
              'Different actual preceding producer')
        for row in table:
            path=Path(row[0])
            check(path.parts[:1]==(core.FOLDER,) and not path.is_absolute() and '..' not in path.parts and
                  path.suffix in ('.npz','.json','.jsonl'),'Unsafe new epoch member')
            data=z.read(row[0])
            check(len(data)==row[1] and sha256(data).hexdigest()==row[2],'Changed committed epoch member')
            dest=a.out/path;check(not dest.exists(),'Epoch restoration would overwrite a file')
            dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
    return dict(receipt=resume,archive=archive,inventory_sha256=prior['inventory_sha256'],
                restored_members=len(table),original_bytes_verified=True)


def run(a):
    request_ref,p,core=request(a)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    target=(a.grid_dir/p['geometry_target_relative']).resolve()
    check(target.is_relative_to(a.grid_dir.resolve()) and
          p['geometry_target_relative']=='original_frames/synchronous_frame/material/15857421710.zip',
          'Different exact original geometry path')
    geometry=module(GEOMETRY).materialize(GEOMETRY_PLAN,p['geometry_original'],target,
                                        a.grid_dir/'preserved_geometry_materialization')
    check(geometry['original']==p['geometry_original'] and geometry['original_zip_bytes_verified'] is True,
          'Original geometry bytes were not materialized')
    core.save(a.out/'H080_657_positive32_original_geometry_delivery.json',geometry)
    reader=module(READER);original=module(ORIGINAL)
    completed=reader.completed_observation(a,p,original)
    restored=restored_epoch(a,p,request_ref,core)
    source=inspect.getsource(original.run)
    begin='    def observe(args,physical,ctrl,make,sites,guard):\n'
    end='    def forbidden(*args,**kwargs):\n'
    check(source.count(begin)==source.count(end)==1,'Different original frozen-frame handoff')
    old_observe=begin+source.split(begin,1)[1].split(end,1)[0]
    check(sha256(old_observe.encode()).hexdigest()==p['original_observe_body_sha256'],
          'Different signed original observation scope')
    replacement=('    def observe(args,physical,ctrl,make,sites,guard,req,origin,parent_doc,parent_actual):\n'
        '        check(state["restored"] and state["observations"]==0,"Unexpected new-source handoff")\n'
        '        state["observations"]+=1\n'
        '        with patch.object(inner.physical.panels,"integrate",original_integrate),'
        'patch.object(inner.physical,"radial",original_radial):\n'
        '            epoch=core.Epoch(a,p,inner,original,doc,r,completed,ctrl,make,sites,guard,request_ref)\n'
        '            result=epoch.run()\n'
        '            final=core.final_sources(epoch,req,origin,parent_doc,parent_actual,original_integrate,original_radial)\n'
        '            core.save(a.out/"H080_657_positive32_paired_epoch_current.json",'
        'dict(schema=SCHEMA+"/current",entry=p["entry"],request=request_ref,'
        'current=result[4]["current"],current_point=result[4]["current_point"],'
        'accepted_count=len(result[4]["accepted_updates"]),'
        'new_accepted_count=result[4]["new_accepted_count"],primary_order=32,'
        'final_sources=core.ref(epoch.root/"final_sources.json",a.out),'
        'old_members_unchanged=True,old_pending_retired=True))\n'
        '            return result[4]\n\n')
    source=core.once(source,old_observe,replacement)
    source=core.once(source,'    original_integrate=inner.physical.panels.integrate',
        '    original_integrate=inner.physical.panels.integrate\n    original_radial=inner.physical.radial')
    source=core.once(source,'observe_current(a,p,fresh,rule,sites,guard)',
        'observe_current(a,p,fresh,rule,sites,guard,req,origin,doc,actual)')
    source=core.once(source,'original_pending_retained=True,new_equilibria=0)',
        'original_pending_retained=True,original_pending_retired=True,retained_accepted_prefix=48)')
    source=core.once(source,'    save(a.out/ORIGIN,mark)',
        '    mark.update(core=CORE,paired_helper=p["paired_helper"],primary_order=32,'
        'initial_radius=p["initial_radius"],continued=restored,'
        'new_total_history_starts_empty=True,old_shell_history_role="Explicit approximate initial seed",'
        'paired_rounding_error_bound=None)\n    save(a.out/ORIGIN,mark)')
    source=core.once(source,'all_original_bytes_unchanged=True,accepted_count=48,new_accepted_steps=0)',
        'all_original_bytes_unchanged=True,accepted_count=48,preserved_prefix_only=True)')
    namespace=dict(original.run.__globals__,HERE=HERE,SCHEMA=SCHEMA,ORIGIN=ORIGIN,RESTORED=RESTORED,
        actual=actual,core=core,CORE=CORE,original=original,completed=completed,
        request_ref=request_ref,restored=restored,save=core.save)
    exec(compile(source,str(HERE)+'::signed_frozen_frame_new_source','exec'),namespace)
    return namespace['run'](a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        core=module(CORE)
        core.save(args.out/STOP,dict(schema=SCHEMA+'/stop',entry=actual(),execution=execution(),
            type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-8000:],
            initial_accepted_count=48,source_epoch=32,old_source_not_relabelled=True,
            actual_new_progress_requires_readback=True))
        raise
