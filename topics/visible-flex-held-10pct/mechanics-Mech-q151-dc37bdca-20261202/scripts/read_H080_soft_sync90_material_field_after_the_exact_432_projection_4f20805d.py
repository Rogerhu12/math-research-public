"""Read the signed outer projection replay and the original H080 physical field from one archive."""
import argparse
import importlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_held_surface_curvature_field_and_saved_fine_gram_search_4f20805d as prior

h8 = prior.h8
files = prior.files
fine = prior.producer
check = prior.check
OUT = 'actual_H080_soft_sync90_material_field_after_the_exact_432_projection.json'
ORDER = ('original_projected_H0','retained_shell_block','fine_new_block','shell_direction_model')
TARGET = (
    'fb836242be4b42ead552a530d112bfdef5096177588a65ff249dfb937e680b63',
    'b2a6e7219dad26008666289c1ee41e6510b5803511ee6184182352be648b5416',
    '70a7c3a7e1cd73e652b7df400c3ad8128f12750255676f4b0e9ce6d3878711d1',
    '68dd97448f0064b296f146c7641347c43175578123da3bb198e2681a1a5317f0',
)
ORIGINAL_READER = '7ce77b5be3b3f9f6f3b43a211ac1c1cf7620edb4b238df098eb2c25bd92ba832'
POSITIVE_READER = '580ae0e06a51f3d70eec99cac77ef2c401e16334f473dfa5c918de4313849390'
INNER_WORKER = '184a1ac6161fd9bc39219b08fdd496f4e2269482cf46dccfe111ab4040f40f75'


def save(path, summary):
    body = files.encoded(summary)
    check(len(body) < 100000, 'Physical readback exceeds the per-file limit')
    path.write_bytes(body)


def physical_field(a, b, inner, job, archive, reader_case, before, status):
    original = fine.signed(inner['original_plan'])
    registration = fine.signed(inner['registered_frame_and_work'])
    physical = dict(original_entry=inner['original_entry'], original_plan=inner['original_plan'],
                    archive=archive, reader_case=reader_case)
    work = Path('new_material_work') / inner['uniform_rule']
    required = {n:v for n,v in registration['members'].items()
                if work in Path(n).parents or Path('new_natural_frame') in Path(n).parents}
    check(len(required) == 9, 'Different registered source or frame')
    present = {name:b.read(name)[1] for name in required if name in b.names}
    for name, ref in present.items():
        check(ref[1:] == [required[name]['bytes'],required[name]['sha256']], 'Different registered ' + name)
    if len(present) != len(required) or h8.REPORT not in b.names:
        status['available_frame_members'] = present
        return status
    report, report_ref = b.doc(h8.REPORT)
    if not report.get('initial') and h8.ACCEPTED not in b.names:
        status.update(reported_stage=report.get('stage'), original_report=report_ref)
        return status
    # The native reader checks the 654 coordinates, two travels, full projected forces,
    # source arrays, trial owners, cursor schedules and terminal or face records.
    h8.read(a,b,physical,original,registration,job)
    path = a.out / h8.OUT
    summary = json.loads(path.read_bytes())
    path.unlink()
    check(summary['archive'] == archive, 'Different native physical archive')
    restore = summary.get('restore_registration')
    status['restorable'] = bool(restore and summary.get('current_point') and
                                inner['primary'] in summary['current_sources'])
    if status['restorable']:
        status['compared_to_previous'] = prior.compare(before,summary,True,b)
    return dict(summary,**status)



def checked_inputs(q):
    for module, signature in (
        (fine,INNER_WORKER), (prior,ORIGINAL_READER), (h8,POSITIVE_READER),
        (h8.state,'972769f39ec4028802e2cf3a766ceb3eb32a2fd28804a0d994c53bc5e3413059'),
        (files,'2b19621eba8e850bc44769ebf22fe771cb15458382df051931f80d948b1acef2'),
    ):
        check(fine.digest(Path(module.__file__)) == signature, 'Different registered ' + module.__name__)
    entry = q['producer']
    plan_ref = q['physical_request']
    path = files.BASE / entry[0]
    check(path.name == 'contact_H080_soft_sync90_resume_the_signed_i12_with_the_exact_recovered_projection_4f20805d.py'
          and fine.digest(path) == entry[1], 'Different outer projection implementation')
    wrapper = importlib.import_module(path.stem)
    check(Path(wrapper.__file__).resolve() == path.resolve(), 'Different loaded projection wrapper')
    # read_plan checks the 453 job, exact Zen_1 hit and the original NPZ and array registrations.
    outer = wrapper.read_plan(plan_ref)
    check(outer['wrapper_entry'] == entry, 'Different physical projection wrapper registration')
    inner = fine.signed(outer['inner_request'])
    check(outer['inner_worker'] == ['scripts/'+Path(fine.__file__).name,INNER_WORKER] and
          inner['primary'] == 'g5t512_rect8' and inner['uniform_rule'] == 'g5t512' and
          fine.digest(files.BASE / inner['original_entry'][0]) == inner['original_entry'][1],
          'Different inner H080 source or positive rule')
    diagnostic = fine.signed(outer['projection_diagnostic'])
    check(diagnostic['exact_old_projection_recovered'] is True and diagnostic['hash_keys'] == list(ORDER) and
          diagnostic['expected_432'] == list(TARGET), 'Different projection recovery comparison')
    job = fine.signed(q['physical_job'])
    arc = q['archive']
    args = ['--plan','{task}/'+plan_ref[0],'--plan-sha256',plan_ref[1],
            '--cache','{cache}','--grid-dir','{grid}','--out','{out}',
            '--tile-rings','4','--minutes','270','--kernel-cache-mib','0']
    check(arc and [arc[k] for k in ('run_id','job_id','source_commit')] == q['expected_execution']
          and arc['archive_name'] == 'q151-extension-'+str(arc['run_id'])+'-1-'+job['name']
          and job['script'] == path.name and job['args'] == args,
          'Different outer physical execution')
    before = fine.signed(inner['continued_receipt'])
    check(before['archive'] == inner['continued_archive'], 'Different original physical predecessor')
    return outer,inner,diagnostic,job,arc,before


def expected_marker(entry, request, outer, inner):
    return dict(schema='q151-h080-exact-projection-wrapper-origin-v1',entry=entry,plan=request,
                inner_worker=outer['inner_worker'],inner_request=outer['inner_request'],inner_marker=fine.origin(inner),
                projection_diagnostic=outer['projection_diagnostic'],projection_archive=outer['projection_archive'],
                projection_member=outer['projection_member'],face_replay_plan=outer['face_replay_plan'])






def verify_model(proof, diagnostic, before):
    check(proof['model_verified'] is True and proof['original_verify_current_passed'] is True and
          proof['hash_keys'] == list(ORDER) and proof['expected'] == proof['actual'] == list(TARGET) and
          proof['input_raw'] == diagnostic['frame_runs']['432']['input_raw'] ==
          diagnostic['frame_runs']['446']['input_raw'], 'Different exact projection or frozen inputs')
    point = proof['checkpoint']
    expected_force = before['current_sources']['g5t512_rect8']['force_members'][1][-1]
    check(point['point'] == before['current_point'] and point['force_sha'] == expected_force and
          point['accepted_count'] == len(before['accepted_updates']) and point['initial_model'] == TARGET[-1],
          'Different original checkpoint verified at physical entry')


OUTER_MARK = 'exact_projection_wrapper_source_origin.json'
VERIFY = 'exact_projection_wrapper_verified_model_and_original_checkpoint.json'
STOP_FILES = (('wrapper_stop','exact_projection_wrapper_stop.json'),
              ('fine_gram_stop','fine_gram_material_search_stop.json'),('physical_stop',h8.STOP))


def read(a):
    q = fine.signed([str(a.plan),a.plan_sha256])
    check(q['schema'] == 'q151-read-h080-exact-projection-wrapper-v1', 'Different reception contract')
    outer,inner,diagnostic,job,arc,before = checked_inputs(q)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    marker = expected_marker(q['producer'],q['physical_request'],outer,inner)
    with TemporaryDirectory(dir=a.grid_dir) as td:
        archive = Path(td) / 'physical.zip'
        files.archive_download(arc,archive)
        check(archive.stat().st_size == arc['archive_bytes'] and fine.digest(archive) == arc['archive_sha256'],
              'Different downloaded outer physical archive')
        with ZipFile(archive) as z:
            b = files.Members(z)
            evidence = dict(marker=None, marker_source=None, verification=None, verification_source=None)
            producer = dict(physical_request=q['physical_request'], physical_job=q['physical_job'],
                            execution=q['expected_execution'], original_source_members_verified=False)
            status = dict(archive=arc,restorable=False,fine_gram_origin=None,
                          exact_projection_wrapper=evidence,fine_gram_producer=producer)
            for key, name in STOP_FILES:
                if name in b.names:
                    status[key],status[key+'_source'] = b.doc(name)
            if OUTER_MARK not in b.names:
                save(a.out / OUT,status)
                return
            actual, ref = b.doc(OUTER_MARK)
            check(actual == marker, 'Different signed outer archive origin')
            evidence.update(marker=actual,marker_source=dict(file=ref[0],bytes=ref[1],sha256=ref[2]))
            verified = None
            if VERIFY in b.names:
                verified,vref = b.doc(VERIFY)
                evidence.update(verification=verified,verification_source=dict(file=vref[0],bytes=vref[1],sha256=vref[2]))
                check(verified['schema'] == 'q151-h080-exact-projection-verification-v1'
                      and verified['marker_sha256'] == ref[2], 'Different projection verification owner')
            if fine.MARKER not in b.names:
                check(not verified or not verified.get('original_verify_current_passed'), 'Missing original run marker')
                save(a.out / OUT,status)
                return
            inner_mark,_ = b.doc(fine.MARKER)
            check(inner_mark == marker['inner_marker'],'Different inner fine-Gram run marker')
            status['fine_gram_origin'] = inner_mark
            if not verified or not verified.get('original_verify_current_passed'):
                save(a.out / OUT,status)
                return
            verify_model(verified,diagnostic,before)
            model,model_ref = b.doc('fine_natural_gram_direction_model.json')
            check(verified['projection_member'] == outer['projection_member']
                  and verified['model_record'] == dict(file=model_ref[0],bytes=model_ref[1],sha256=model_ref[2])
                  and model['physical_frame'] == inner['frame'] and model['operator'] == inner['operator']
                  and model['original_plan'] == inner['original_plan'][1]
                  and model['source_archive'] == before['archive']['archive_id']
                  and [model[k] for k in ORDER] == list(TARGET), 'Different original model returned to the solver')
            status['actual_direction_model'] = dict(document=model_ref,initial_shell=model['shell_direction_model'],
                                                    original_projected_H0=model['original_projected_H0'])
            result = physical_field(a,b,inner,job,arc,q['reader_case'],before,status)
            if result['restorable']:
                result['fine_gram_producer']['original_source_members_verified'] = True
            save(a.out / OUT,result)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    read(parser.parse_args())
