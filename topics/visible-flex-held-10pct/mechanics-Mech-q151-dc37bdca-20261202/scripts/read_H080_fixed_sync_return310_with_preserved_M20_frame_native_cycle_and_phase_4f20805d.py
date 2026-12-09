"""Read the actual return310 producer with preserved M20 frame access and unchanged material checks."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import traceback
from zipfile import ZipFile

import contact_H080_fixed_sync_return310_with_preserved_M20_frame_native_cycle_and_phase_4f20805d as outer
import read_H080_fixed_sync_return310_measured_field_and_three_column_search_proposals_4f20805d as old

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H080-return310-real-preserved-M20-frame-readback-v1'
WORKER = ["scripts/contact_H080_fixed_sync_return310_with_preserved_M20_frame_native_cycle_and_phase_4f20805d.py","ca8b2100029d1345f4fc9ffc1014f5e015082059e8d7a5aa92636cf17ddc6d20"]
INNER_READER = ['scripts/read_H080_fixed_sync_return310_measured_field_and_three_column_search_proposals_4f20805d.py',
                'c7e9204cb5017f2cbe7659d45734ec93d52448e5e91b5d05e05703ac72b6b363']
PHYSICAL = ['scripts/read_five_held_material_fields_after_their_measured_search_directions_and_saved_trials_4f20805d.py',
            '236db16cbb2d3efe8cb7a1592c461c415a5d2d9a3509c7c2dd6910bc51d77c95']
COMPACT = ['scripts/receive_four_held_field_measurements_and_active_material_searches_from_the_completed_reader_4f20805d.py',
           'b13f941edde6730163d7cedfd0ec86f9406c732cc631e53899d9e22d0058a926']
check = old.check
OUT = old.OUT


def entry():
    return [HERE.relative_to(BASE).as_posix(),outer.digest(HERE)]


def transformed(fn,replacements,extra):
    before=inspect.getsource(fn)
    after=before
    for source,target in replacements:
        check(after.count(source)==1,'Different original readback source anchor')
        after=after.replace(source,target)
    reverse=after
    for source,target in reversed(replacements):
        check(reverse.count(target)==1,'Ambiguous readback source replacement')
        reverse=reverse.replace(target,source)
    check(reverse==before,'Unexpected original numerical-reader change')
    scope=dict(fn.__globals__,**extra)
    exec(compile(after,str(HERE)+'::'+fn.__name__,'exec'),scope)
    return scope[fn.__name__],dict(function=fn.__module__+'.'+fn.__name__,
        original_source_sha256=sha256(before.encode()).hexdigest(),
        adapted_source_sha256=sha256(after.encode()).hexdigest(),
        replacements=[dict(before=s,after=t) for s,t in replacements])


def native_delivery(b,native):
    if native.DELIVERY not in b.names:
        return None
    record,ref=b.doc(native.DELIVERY)
    registered=json.loads(native.fixed(native.REQUEST).read_bytes())
    expected_keys=('source_registration','source_reader','actual_consumer','actual_root_contract',
                   'original_cache_relative','native_source','original_manifest','immutable_member')
    check(record['schema']==native.SCHEMA and record['entry']==outer.NATIVE and
          record['request']==native.REQUEST and
          all(record[k]==registered[k] for k in expected_keys) and
          record['original_output_spec']==dict(bytes=registered['immutable_member']['bytes'],
              sha256=registered['immutable_member']['sha256']) and
          type(record['archive_access_count']) is int and record['archive_access_count']>0 and
          type(record['member_read_count']) is int and record['member_read_count']>=0 and
          record['delivered_members']==(['cycle.json'] if record['member_read_count'] else []) and
          record['old_zip_recovered'] is False and record['old_zip_hash_verified'] is False and
          record['independent_captured_frame_anchor_bypassed'] is False and
          record['new_integrations_in_transport']==record['new_equilibria_in_transport']==0 and
          record['read_from'] in ('working_tree_matching_the_fixed_git_blob','git_show_fixed_commit') and
          record['manifest_read_from'] in ('working_tree_matching_the_fixed_git_blob','git_show_fixed_commit'),
          'Different actual signed native-cycle delivery')
    return dict(source=ref,record=record,member_supplied=record['member_read_count']>0,
                old_zip_recovered=False,original_cycle_bytes_reread=False)



def frame_delivery(a,b,access,owner):
    if access.DELIVERY not in b.names:
        return None
    data,source=b.read(access.DELIVERY)
    record=json.loads(data)
    registered=access.validate_delivery(record,outer.FRAME_REQUEST,owner)
    proofref=None
    if record.get('donor_materialization') is not None:
        declared=record['donor_materialization']
        check(declared['member']==access.PROOF,'Different actual donor proof member')
        body,proofref=b.read(access.PROOF)
        check(proofref==[declared['member'],declared['bytes'],declared['sha256']],
              'Different actual donor proof bytes')
        proof=json.loads(body)
        check(proof['original']==access.ORIGINAL and proof['original_zip_bytes_verified'] is True and
              proof['actual_container_verified'] is True and
              proof['frame_access_entry']==outer.FRAME_ACCESS and
              proof['frame_access_request']==outer.FRAME_REQUEST and
              proof['materializer_implementation']==access.MATERIALIZER and
              proof['registration_sensitive_functions']==list(access.CLONED) and
              proof['registration_globals_replaced']==list(access.GLOBAL_REPLACEMENTS) and
              proof['original_module_globals_unchanged'] is True and
              proof['backup']==registered['bindings'][0]['backup'] and
              proof['backup_receipt']==registered['bindings'][0]['receipt'],
              'Different byte-identical preserved donor source')
        (a.out/access.PROOF).write_bytes(body)
    if record['complete']:
        check(proofref is not None,'Completed frame delivery has no actual donor proof')
    (a.out/access.DELIVERY).write_bytes(data)
    return dict(source=source,complete=record['complete'],
        actual_frame_members_verified=len(record['frame_members']),
        frame_arrays_verified=record['frame_arrays_verified'],frame_identity=record['frame_identity'],
        endpoint_registration=record['endpoint_registration'],not_reacquired=record['not_reacquired'],
        donor_archive=record['donor_registration'],donor_proof=proofref,
        entry=record['entry'],request=record['request'],
        original_158311_zip_recovered=False,original_158311_zip_hash_verified=False,
        original_load_field_executed=False,old_endpoint_bytes_reread=False,
        old_force_arrays_reread=False,current_phase_reader_numerical_body_unchanged=True,
        new_integrations=0,new_equilibria=0,error=record['error'])


def phase_delivery(a,b,owner):
    if outer.PHASE_DELIVERY not in b.names:
        return None
    data,source=b.read(outer.PHASE_DELIVERY)
    record=json.loads(data)
    outer.validate_phase_delivery(record,owner)
    (a.out/outer.PHASE_DELIVERY).write_bytes(data)
    return dict(source=source,record=record,
                original_consumer_run_zip_member_raw_checks_unchanged=True,
                new_integrations=0,new_equilibria=0)

def run(a):
    r=old.prior.signed([str(a.plan),a.plan_sha256])
    own=entry()
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    result=dict(case='H080_sync310',archive=r.get('archive'),archive_read_complete=False,
                restored=False,new_integrations=0,new_equilibria=0)
    provenance=dict(schema=SCHEMA,entry=own,request=request,producer=WORKER,
        inner_reader=INNER_READER,original_inner_worker=outer.LEGACY,
        original_request=outer.ORIGINAL_REQUEST,outer_origin=None,native_cycle_delivery=None,
        frame_access=outer.FRAME_ACCESS,frame_request=outer.FRAME_REQUEST,frame_delivery=None,
        phase_access=outer.PHASE_ACCESS,phase_request=outer.PHASE_REQUEST,phase_delivery=None,
        actual_outer_stop=None,source_adaptations=[],complete=False,error=None)
    try:
        check(r['schema']==SCHEMA and r['entry']==own and r['producer']==WORKER and
              r['inner_reader']==INNER_READER and r['physical_reader']==PHYSICAL and
              r['compact_reader']==COMPACT,'Different actual native-access readback request')
        for ref,module in ((WORKER,outer),(INNER_READER,old),(PHYSICAL,old.physical),
                           (COMPACT,old.compact),(outer.LEGACY,old.producer)):
            check(outer.fixed(ref)==Path(module.__file__).resolve(),'Different imported actual source')
        check(r['archive'] and r['physical_request'] and r['physical_job'] and
              r['previous_receipt'] and r['expected_execution'],
              'A completed true outer producer archive is required')
        p,q,previous,legacy,native,access=outer.settings(r['physical_request'])
        check(legacy is old.producer and r['previous_receipt']==p['received'],
              'Different immediate original numerical predecessor')
        jobref,job=outer.actual_job(r['physical_request'])
        check(r['physical_job']==jobref,'Different true outer job source')
        arc=r['archive']
        match=re.fullmatch('q151-extension-'+str(arc['run_id'])+r'-([1-9][0-9]*)-'+re.escape(job['name']),
                           arc['archive_name'])
        check(match is not None,'Different true outer artifact name')
        attempt=int(match.group(1))
        checked_job,job_patch=transformed(old.checked_job,[
            ("job['script']==Path(producer.__file__).name","job['script']==Path(outer.__file__).name"),
            ("((producer,r['producer']),","((outer,r['producer']),(producer,inner_ref),"),
            ("'q151-extension-%d-1-%s'%(arc['run_id'],job['name'])",
             "'q151-extension-%d-%d-%s'%(arc['run_id'],outer_attempt,job['name'])")],
            dict(outer=outer,inner_ref=outer.LEGACY,outer_attempt=attempt))
        receive,receive_patch=transformed(old.receive,
            [("worker=r['producer'][1]","worker=inner_ref[1]")],dict(inner_ref=outer.LEGACY))
        checked_job(r,q,arc)
        provenance['source_adaptations']=[job_patch,receive_patch]
        provenance.update(physical_request=r['physical_request'],physical_job=r['physical_job'],
                          actual_inner_request=p['inner_request'],received=p['received'],
                          parent_archive=q['continued_archive'],native_access=outer.NATIVE)
        with TemporaryDirectory(dir=a.grid_dir) as td:
            path=Path(td)/'actual_outer.zip'
            old.prior.archive_download(arc,path)
            check(path.stat().st_size==arc['archive_bytes'] and outer.digest(path)==arc['archive_sha256'],
                  'Different actual physical ZIP')
            with ZipFile(path) as z:
                check(len(z.namelist())==len(set(z.namelist())),'Duplicate actual outer archive member')
                b=old.prior.Members(z)
                if outer.STOP in b.names:
                    stop,stopref=b.doc(outer.STOP)
                    provenance['actual_outer_stop']=dict(source=stopref,record=stop)
                provenance['native_cycle_delivery']=native_delivery(b,native)
                marker,markerref=b.doc(outer.ORIGIN)
                expected=outer.origin(r['physical_request'],p,q,previous,arc['run_id'],arc['source_commit'],
                                      attempt,job['name'])
                check(marker==expected,'Different actual native-access outer origin')
                provenance['outer_origin']=dict(source=markerref,record=marker)
                owner=dict(entry=outer.entry(),request=r['physical_request'],execution=marker['execution'])
                provenance['frame_delivery']=frame_delivery(a,b,access,owner)
                provenance['phase_delivery']=phase_delivery(a,b,owner)
                result=receive(b,r,q,arc)
                check(result['physical_request']==r['physical_request'] and result['physical_job']==r['physical_job'] and
                      result['starting_381_receipt']==q['current_receipt'] and
                      result['new_integrations']==result['new_equilibria']==0,
                      'Different source of the true current-field readback')
                if result['restored']:
                    check(provenance['phase_delivery'] is not None,
                          'Restored original search lacks its actual phase ZIP delivery')
                    check(result['origin']==outer.inner_marker(q) and
                          result['accepted_field']['history'][:len(previous['accepted_field']['history'])]==
                          previous['accepted_field']['history'],
                          'Different actual retained accepted prefix')
        provenance['complete']=True
    except Exception as exc:
        result['archive_read_complete']=False
        provenance['error']=dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:])
        raise
    finally:
        result['actual_native_cycle_wrapper']=provenance
        data=old.compact.encoded(result)
        check(len(data)<100000,'Oversize current-field source receipt')
        (a.out/OUT).write_bytes(data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
