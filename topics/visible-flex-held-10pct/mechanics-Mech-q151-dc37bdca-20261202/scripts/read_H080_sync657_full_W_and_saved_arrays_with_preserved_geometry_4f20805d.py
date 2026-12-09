"""Read the same saved 657 arrays after restoring one exact preserved geometry ZIP."""
import argparse
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import traceback
from types import FunctionType

BASE=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve()
READONLY=['scripts/read_H080_sync657_saved_arrays_and_actual_full_W_after_completed_positive16_32_4f20805d.py',
          '79a3df064db9c3e33fad4189c43bc6c2f01e4e6fe3f0f0ce739961397916fe5d']
READONLY_REQUEST=['parameters/read_H080_sync657_saved_arrays_and_actual_full_W_after_completed_positive16_32_4f20805d.json',
                  'ab63fb5b1ecc57e1beba9d6780bab0f2f21c21cad8bdbf4b4941564f2d9eef41']
MATERIALIZER=['scripts/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.py','b8fb3cfb5d9b4f3e6bbb41583948756082c5c979061aba598ee4825533b5a337']
MATERIALIZATION=['parameters/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.json','d1c3da873d711a2838d56f8f791932fa296268aa4cf0ec459a3bc76df84a6e51']
CONSUMER=['scripts/contact_H080_soft_sync45_measured_phase_continue_4f20805d.py',
          'dfcb07e8e1dc67bd8e5f6d04c42cca330d0f00ac5e1896d3cc3b8d1e06d6139a']
LOADER=['scripts/contact_source_path_inputs_4f20805d.py',
        '04032c60877504d2e6661f46707563b93b7eaae929a7fc927cbc115ddfcfe3e7']
TARGET='original_frames/synchronous_frame/material/15857421710.zip'
CASE='read-H080-sync657-full-W-and-saved-arrays-with-preserved-geometry'
ORIGIN='H080_657_preserved_geometry_readonly_origin.json'
DELIVERY='H080_657_original_geometry_capture_zip_delivery.json'
STOP='H080_657_preserved_geometry_readonly_stop.json'


def check(ok,message):
    if not ok:raise ValueError(message)


def save(path,value):
    body=(json.dumps(value,separators=(',',':'),allow_nan=False)+'\n').encode()
    check(len(body)<100000,'Oversized whole geometry-restoration receipt')
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix('.tmp');temp.write_bytes(body);temp.replace(path)
    return [path.name,len(body),sha256(body).hexdigest()]


def signed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE),'Input outside the task')
    body=path.read_bytes()
    check(sha256(body).hexdigest()==ref[1],'Different signed input '+ref[0])
    return body


def module(ref):
    signed(ref);result=importlib.import_module(Path(ref[0]).stem)
    check(Path(result.__file__).resolve()==(BASE/ref[0]).resolve() and
          sha256(Path(result.__file__).read_bytes()).hexdigest()==ref[1],
          'Different imported signed implementation')
    return result


def actual():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def run(a):
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=json.loads(signed(request));old=json.loads(signed(READONLY_REQUEST))
    check(p['entry']==actual() and p['case']==CASE==os.environ['CASE'] and
          p['original_readonly']==READONLY and p['original_readonly_request']==READONLY_REQUEST and
          p['geometry_materializer']==MATERIALIZER and p['geometry_materialization']==MATERIALIZATION and
          p['geometry_consumer']==CONSUMER and p['geometry_archive_loader']==LOADER and
          p['geometry_target_relative']==TARGET and
          all(p[k]==v for k,v in old.items() if k not in ('entry','case')),
          'Different exact-geometry saved-array request or original observation')
    signed(CONSUMER);signed(LOADER)
    reader=module(READONLY);helper=module(MATERIALIZER)
    original=helper.ORIGINALS[15857421710]
    check(p['geometry_original']==original,'Different registered original geometry ZIP')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    origin=dict(schema='q151-H080-657-readonly-with-preserved-geometry-v1',
        entry=actual(),request=request,readonly_implementation=READONLY,
        original_readonly_request=READONLY_REQUEST,materializer=MATERIALIZER,
        materialization_plan=MATERIALIZATION,consumer=CONSUMER,archive_loader=LOADER,
        original=original,target_relative=TARGET,previous_failure=p['previous_failed_execution'],
        execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                       source_commit=os.environ['GITHUB_SHA'],case=os.environ['CASE']),
        geometry_delivery=None,new_material_integrations=0,new_equilibria=0,
        accepted_or_pending_work_changed=False)
    save(a.out/ORIGIN,origin)
    record=helper.materialize(MATERIALIZATION,original,a.grid_dir/TARGET,
                              a.grid_dir/'preserved_original_geometry_capture')
    check(record['original']==original and record['original_zip_bytes_verified'] is True,
          'Original geometry ZIP was not verified')
    delivery=save(a.out/DELIVERY,record)
    origin['geometry_delivery']=delivery
    save(a.out/ORIGIN,origin)
    # Clone only the entry identity of the signed read-only implementation.
    # Its four existing observation substitutions and all source checks remain exact.
    function=reader.run
    scope=dict(function.__globals__,HERE=HERE,actual=actual)
    invoke=FunctionType(function.__code__,scope,function.__name__,
                        function.__defaults__,function.__closure__)
    invoke.__kwdefaults__=function.__kwdefaults__
    result=invoke(a)
    path=a.out/reader.OUT
    if path.exists():
        doc=json.loads(path.read_bytes())
        check(doc['entry']==actual() and doc['request']==request and
              doc['new_material_integrations']==doc['new_equilibria']==0 and
              doc['original_740_republished'] is False,
              'Different saved-array diagnostic producer or numerical work')
        doc.update(original_readonly_implementation=READONLY,
                   geometry_capture_delivery=delivery,
                   geometry_capture_origin=[ORIGIN,(a.out/ORIGIN).stat().st_size,
                                            sha256((a.out/ORIGIN).read_bytes()).hexdigest()])
        save(path,doc)
    return result


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/STOP,dict(schema='q151-H080-657-readonly-with-preserved-geometry-v1/stop',
             entry=actual(),type=type(exc).__name__,message=str(exc),
             trace=traceback.format_exc()[-8000:],new_material_integrations=0,
             new_equilibria=0,original_arrays_changed=False))
        raise
