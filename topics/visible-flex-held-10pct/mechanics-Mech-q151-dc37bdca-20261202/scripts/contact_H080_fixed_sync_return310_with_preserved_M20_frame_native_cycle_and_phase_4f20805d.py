"""Continue the unchanged return310 search using its actual preserved M20 frame.

The 49 unchanged A/W/H0 members are read from their byte-identical ancestor.
Five unavailable old numerical members remain historical signed registrations.
The current field, material work, inner marker and search are unchanged.
"""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import traceback

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H080-return310-original-search-with-preserved-M20-frame-v1'
ORIGIN = 'H080_return310_preserved_M20_frame_outer_origin.json'
STOP = 'H080_return310_preserved_M20_frame_outer_stop.json'
LEGACY = ['scripts/contact_H080_fixed_sync_return310_registered_three_column_gram_after_the_measured_4096_search_4f20805d.py',
          '11c966f9b37e7aab13749e50cca52866da9d2963a8beccd2466b410c208e190b']
ORIGINAL_REQUEST = ['parameters/contact_H080_fixed_sync_return310_continue_seven_accepted_steps_and_2041_trial_tiles_with_registered_three_column_gram_4f20805d.json',
                    'e9ff2b187eb3b791119ca818345ead2275e93656546c330e9b56f7fb7c26ce6a']
NATIVE = ['scripts/access_H080_fixed_sync310_original_native_cycle_from_fixed_git_4f20805d.py',
          'a8cc1407bdbd3da6498968b34d0c015e0a5d70c2cf0fd609b6b90b4cff0b9b1a']

FRAME_ACCESS = ["scripts/access_H080_fixed_sync310_M20_frame_from_preserved_signed_members_4f20805d.py","f7f0b7623c4b78a094145adae2010c78982d799e1d2628647bb7f2efe07c1a1e"]
FRAME_REQUEST = ["parameters/access_H080_fixed_sync310_M20_frame_from_preserved_signed_members_4f20805d.json","8509d5da8bc96b73ad99aef21c26eda7a67ca74483e830af351294274cc8d8e4"]
PHASE_ACCESS = ["scripts/materialize_preserved_H080_sync_twelve_phase_border_15850530439_4f20805d.py","29b63d5221987f31adb2e9483aa76a39eee7cceda738f751727b8264484de3a5"]
PHASE_REQUEST = ["parameters/materialize_preserved_H080_sync_twelve_phase_border_15850530439_4f20805d.json","d21e6b4abb5656fb5506aff5f1661509bd70c22fe22c834868b0a34bcf71a555"]
PHASE_RELATIVE = 'replay_grid/retained_inputs/parent_inputs/registered-ritz/15850530439.zip'
PHASE_DELIVERY = 'H080_return310_original_phase_15850530439_delivery.json'



def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value,separators=(',',':'),allow_nan=False)+'\n').encode()


def save(path, value):
    data=encoded(value)
    check(len(data)<100000,'Large native-access producer receipt')
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+'.writing')
    temporary.write_bytes(data)
    temporary.replace(path)


def fixed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path)==ref[1], 'Different signed input '+ref[0])
    return path


def signed(ref):
    return json.loads(fixed(ref).read_bytes())


def imported(ref):
    path=fixed(ref)
    module=importlib.import_module(path.stem)
    check(Path(module.__file__).resolve()==path,'Different original search or input-access module')
    return module


def entry():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE)]


def inner_marker(q):
    return dict(worker=LEGACY[1],baseline=q['current_receipt'],original_execution=q['expected_execution'],
                archive=q['archive'],physical_plan=q['physical_plan'],
                original_frame=q['frame_receipt'],gram_source=q['frame_report'])


def settings(ref):
    p=signed(ref)
    check(p['schema']==SCHEMA and p['entry']==entry() and p['inner_worker']==LEGACY and
          p['original_request']==ORIGINAL_REQUEST and p['native_access']==NATIVE and
          p['frame_access']==FRAME_ACCESS and p['frame_request']==FRAME_REQUEST and
          p['phase_access']==PHASE_ACCESS and p['phase_request']==PHASE_REQUEST,
          'Different real return310 native-access producer')
    check(p['inner_request'] and p['received'] and p['expected_parent_execution'],
          'A true current receipt and its signed unchanged numerical request are required')
    q=signed(p['inner_request'])
    original=signed(ORIGINAL_REQUEST)
    check({k:v for k,v in q.items() if k!='continued_archive'}==
          {k:v for k,v in original.items() if k!='continued_archive'},
          'The original numerical request or 381 registration changed')
    previous=signed(p['received'])
    arc=q.get('continued_archive')
    check(arc and [arc[k] for k in ('run_id','job_id','source_commit')]==p['expected_parent_execution'] and
          previous['archive']==arc and previous['case']=='H080_sync310' and
          previous['archive_read_complete'] is True and previous['restored'] is True and
          previous['origin']==inner_marker(q) and previous['starting_381_receipt']==q['current_receipt'],
          'Different actual received parent or original inner marker')
    state=previous['accepted_field']
    history=state['history']
    check(state['state'] and history and
          [state[k] for k in ('x','d')]==previous['current_x_d']==[history[-1]['x'],history[-1]['d']] and
          [row['i'] for row in history]==list(range(len(history))) and
          state['state']['source'][0]=='accepted_material_field.npz',
          'Different actual accepted return310 field or history')
    legacy,native=imported(LEGACY),imported(NATIVE)
    native.fixed(native.REQUEST)
    frame=imported(FRAME_ACCESS)
    frame.settings(FRAME_REQUEST)
    imported(PHASE_ACCESS)
    signed(PHASE_REQUEST)
    return p,q,previous,legacy,native,frame


def actual_job(ref):
    path=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json')
    data=(BASE/path).read_bytes()
    job=json.loads(data)
    args=['--request','{task}/'+ref[0],'--request-sha256',ref[1],
          '--cache','{cache}','--grid-dir','{grid}','--out','{out}',
          '--tile-rings','4','--minutes','270','--kernel-cache-mib','0']
    check(job['script']==HERE.name and job['args']==args and 1<=len(job['name'])<=80,
          'Different actual outer return310 job')
    return [path.as_posix(),sha256(data).hexdigest()],job


def origin(ref,p,q,previous,run_id,source,attempt,case):
    jobref,job=actual_job(ref)
    check(case==job['name'] and type(attempt) is int and attempt>=1,'Different actual workflow case or attempt')
    return dict(schema=SCHEMA,entry=entry(),request=ref,job=jobref,
        inner_worker=LEGACY,inner_request=p['inner_request'],original_request=ORIGINAL_REQUEST,
        original_inner_marker=inner_marker(q),native_access=NATIVE,frame_access=FRAME_ACCESS,
        frame_request=FRAME_REQUEST,phase_access=PHASE_ACCESS,phase_request=PHASE_REQUEST,
        phase_target=PHASE_RELATIVE,received=p['received'],
        parent_archive=q['continued_archive'],expected_parent_execution=p['expected_parent_execution'],
        input_field=dict(x_d=previous['current_x_d'],accepted_count=len(previous['accepted_field']['history']),
                         accepted_state=previous['accepted_field']['state']),
        execution=dict(run_id=int(run_id),source_commit=source,attempt=attempt,case=case),
        change='Read the actual unchanged M20 frame and native cycle, and materialize the original phase ZIP at its exact consumer path; the original numerical worker and request are unchanged. Five old M20 numerical members remain signed source registrations only.',
        numerical_worker_modified=False,old_zip_recovered=False,
        old_zip_recovered_field_scope='15831115267 old M20 ZIP',
        original_phase_zip_delivery=PHASE_DELIVERY)


def validate_phase_delivery(value,owner):
    phase=imported(PHASE_ACCESS)
    registered=signed(PHASE_REQUEST)
    binding,=registered['bindings']
    original=phase.ORIGINALS[15850530439]
    record=value['materialization']
    check(registered['schema']==phase.SCHEMA and registered['entry']==PHASE_ACCESS and
          binding['original']==original and
          binding['preservation_request']==phase.REQUESTS[15850530439] and
          value['schema']=='q151-H080-return310-original-phase-zip-delivery-v1' and
          value['owner']==owner and value['phase_access']==PHASE_ACCESS and
          value['phase_request']==PHASE_REQUEST and
          value['materializer_implementation']==phase.SOURCE and
          value['registration_sensitive_functions']==list(phase.FUNCTIONS) and
          value['original_module_globals_unchanged'] is True and
          value['relative_target']==PHASE_RELATIVE and value['complete'] is True and
          value['new_integrations']==value['new_equilibria']==0,
          'Different original phase delivery owner or signed implementation')
    target=record['target']
    check(record['schema']==phase.SCHEMA and record['original']==original and
          record['original_zip_bytes_verified'] is True and
          record['original_archive_downloaded'] is False and
          target['bytes']==original['archive_bytes'] and
          target['sha256']==original['archive_sha256'] and
          Path(target['file']).parts[-len(Path(PHASE_RELATIVE).parts):]==Path(PHASE_RELATIVE).parts,
          'Different complete original phase ZIP or exact target')
    if record['delivery']=='reconstructed_from_signed_backup_chunks':
        expected=registered['evidence']['original_chunk']
        chunks=record['chunks']
        check(record['actual_container_verified'] is True and
              record['backup']==binding['backup'] and record['backup_receipt']==binding['receipt'] and
              record['selected_original_record']==registered['evidence']['original_record_index'] and
              record['backup_delivery'] in ('verified_cached_backup','downloaded_registered_backup') and
              len(chunks)==1,'Different actual phase byte-container delivery')
        chunk,=chunks
        check(chunk['file']==expected['file'] and chunk['bytes']==expected['bytes'] and
              chunk['sha256']==expected['sha256'] and chunk['offset']==expected['offset']==0 and
              chunk['payload_bytes']==expected['shape'][0]==original['archive_bytes'] and
              chunk['payload_sha256']==expected['payload_sha256']==original['archive_sha256'] and
              Path(chunk['archive_member']).name==expected['file'] and
              not Path(chunk['archive_member']).is_absolute() and
              '..' not in Path(chunk['archive_member']).parts,
              'Different actual original phase container or payload bytes')
    else:
        check(record['delivery']=='verified_existing_original_zip' and
              record['actual_container_verified'] is False and record['backup'] is None and
              record['backup_receipt'] is None and record['backup_delivery'] is None and
              record['selected_original_record'] is None and record['chunks']==[],
              'Existing original phase ZIP was misreported as a new container read')
    return registered


def restore_original_phase(a,owner):
    phase=imported(PHASE_ACCESS)
    original=phase.ORIGINALS[15850530439]
    target=a.grid_dir/PHASE_RELATIVE
    record=phase.materialize(PHASE_REQUEST,original,target,
                             a.grid_dir/'preserved_original_phase_15850530439')
    check(target.is_file() and target.stat().st_size==original['archive_bytes'] and
          digest(target)==original['archive_sha256'],'Different materialized original phase ZIP')
    value=dict(schema='q151-H080-return310-original-phase-zip-delivery-v1',
        owner=owner,phase_access=PHASE_ACCESS,phase_request=PHASE_REQUEST,
        materializer_implementation=phase.SOURCE,
        registration_sensitive_functions=list(phase.FUNCTIONS),
        original_module_globals_unchanged=True,relative_target=PHASE_RELATIVE,
        materialization=record,complete=True,new_integrations=0,new_equilibria=0)
    validate_phase_delivery(value,owner)
    save(a.out/PHASE_DELIVERY,value)
    return value


def run(a):
    ref=[a.request.resolve().relative_to(BASE).as_posix(),a.request_sha256]
    p,q,previous,legacy,native,frame=settings(ref)
    check((a.tile_rings,a.minutes,a.kernel_cache_mib)==(4,270.,0.),
          'Different unchanged numerical execution options')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    mark=origin(ref,p,q,previous,int(os.environ['GITHUB_RUN_ID']),os.environ['GITHUB_SHA'],
                int(os.environ.get('GITHUB_RUN_ATTEMPT','1')),os.environ['CASE'])
    save(a.out/ORIGIN,mark)
    child=copy(a)
    child.request=fixed(p['inner_request'])
    child.request_sha256=p['inner_request'][1]
    owner=dict(entry=entry(),request=ref,execution=mark['execution'])
    restore_original_phase(a,owner)
    with native.original_cycle_access(a.out), frame.original_frame_access(a.out,FRAME_REQUEST,owner):
        return legacy.run(child)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('request','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha256',required=True)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        save(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
