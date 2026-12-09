"""Install the preserved geometry ZIP for the original twelve-step return-310 job."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path

CASE = "H080-return310-twelve-steps-781-tiles-preserved-M20-frame-and-phase"
JOB = ["parameters/H080_fixed_sync_return310_continue_twelve_steps_and_781_short_trial_tiles_with_preserved_M20_frame_and_phase_4f20805d_job.json","64a8769bbb78976572870132aa470347f2ae040e58c295060635ded1d36cac05"]
PHYSICAL = ["scripts/contact_H080_fixed_sync_return310_with_preserved_M20_frame_native_cycle_and_phase_4f20805d.py","ca8b2100029d1345f4fc9ffc1014f5e015082059e8d7a5aa92636cf17ddc6d20"]
REQUEST = ["parameters/H080_fixed_sync_return310_continue_twelve_steps_and_781_short_trial_tiles_with_preserved_M20_frame_and_phase_4f20805d.json","f0d29ac49d4a5c570d5f33c29dfd424a955eb7231b93ca1691d8da291de42355"]
GEOMETRY = dict(registration=["parameters/contact_H080_sync_return310_M24_pressure36_4f20805d.json","34b9f283e8c22923d654857f7966878e31477553e153fafd0453a748c746c988","material_capture"],
                materializer=["scripts/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.py","b8fb3cfb5d9b4f3e6bbb41583948756082c5c979061aba598ee4825533b5a337"],
                plan=["parameters/materialize_preserved_H080_sync_geometry_capture_15857421710_4f20805d.json","d1c3da873d711a2838d56f8f791932fa296268aa4cf0ec459a3bc76df84a6e51"],
                grid_relative="replay_grid/retained_inputs/parent_inputs/geometry/15857421710.zip")
PREPARED = 'H080_return310_geometry_source_prepared.json'
DELIVERED = 'H080_return310_original_geometry_capture_delivery.json'
SCHEMA = 'q151-H080-fixed-return310-geometry-source-v1'


def run(stage, cache_arg, base, selector_ref, local, geometry_capture, save, digest, check, storage):
    """Retain the original Step 5 download and Step 6 materialization boundary."""
    check(stage in ('prepare','install') and os.environ.get('CASE')==CASE and
          Path(os.environ['TASK']).resolve()==base,'Different return-310 geometry case or stage')
    request_name=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    check(Path(request_name).name==request_name and request_name.endswith('.json'),
          'Different workflow request filename')
    master=base/'parameters'/request_name
    data=master.read_bytes()
    jobs=[j for j in json.loads(data)['jobs'] if j['name']==CASE]
    job=json.loads(local(JOB)[1])
    check(jobs==[job] and job['script']==Path(PHYSICAL[0]).name and
          json.loads(local(REQUEST)[1])['entry']==PHYSICAL,
          'Different registered return-310 job, request, or numerical worker')
    local(PHYSICAL)
    # This worker uses --request, while the separate native selector handles --plan.
    args=job['args']
    for key,value in (('--request','{task}/'+REQUEST[0]),('--request-sha256',REQUEST[1]),
                      ('--grid-dir','{grid}'),('--out','{out}'),('--cache','{cache}')):
        check(args.count(key)==1 and args[args.index(key)+1]==value,'Different physical argument '+key)
    registration,original,helper,scope,backup=geometry_capture(dict(geometry_capture=GEOMETRY))
    check(original['archive_id']==15857421710 and backup['archive_id']==16265678089,
          'Different original geometry or its preserved archive')
    tmp=Path(os.environ['RUNNER_TEMP']).resolve()
    cache=tmp/'q151-cache'
    out=tmp/'q151-output'
    work=cache/storage/('geometry_capture_'+str(original['archive_id']))
    name='backup_'+str(backup['archive_id'])+'.zip'
    preparation=out/PREPARED
    evidence=dict(schema=SCHEMA,selector=selector_ref,case=CASE,job=JOB,physical_worker=PHYSICAL,
                  physical_request=REQUEST,workflow_request=[str(master.relative_to(base)),digest(data)],
                  registration=registration,original=original,backup_archive=backup,storage_file=name)
    if stage=='prepare':
        check(Path(cache_arg).expanduser().resolve()==cache,'Different workflow geometry cache location')
        packed,delivery,waited=scope['backup_file'](backup,work)
        check(packed==work/name and packed.stat().st_size==backup['archive_bytes'] and
              scope['digest'](packed)==backup['archive_sha256'],'Different prepared original-geometry backup')
        save(preparation,dict(evidence,storage_verified=True,backup_delivery=delivery,
             actual_rate_wait_seconds=waited,original_zip_materialized=False,finished_utc=datetime.now(timezone.utc).isoformat()))
        return
    body=preparation.read_bytes();record=json.loads(body)
    check(all(record[k]==v for k,v in evidence.items()) and record['storage_verified'] is True and
          record['original_zip_materialized'] is False,'Different original geometry preparation')
    packed=work/name
    check(packed.is_file() and packed.stat().st_size==backup['archive_bytes'] and
          scope['digest'](packed)==backup['archive_sha256'],'Prepared geometry backup is absent or different')
    target=tmp/'q151-grid'/registration['grid_relative']
    result=helper.materialize(registration['plan'],original,target,work)
    check(result['original_zip_bytes_verified'] and target.stat().st_size==original['archive_bytes'] and
          scope['digest'](target)==original['archive_sha256'],'Different ZIP at the original geometry reader path')
    save(out/DELIVERED,dict(evidence,preparation=[PREPARED,len(body),digest(body)],materialization=result,
                            physical_grid_relative=registration['grid_relative'],new_equilibria=0,
                            new_material_integrations=0))
