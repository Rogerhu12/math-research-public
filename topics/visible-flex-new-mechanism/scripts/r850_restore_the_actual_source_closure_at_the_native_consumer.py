"""Deliver the complete checked material source closure at its native reader's actual path."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
from types import SimpleNamespace
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
from r811_r850_restore_the_fourth_complete_annulus_checkpoint import administrative_input
from r811_r850_restore_the_third_complete_annulus_checkpoint import space_plan
from r850_verify_four_frozen_local_loaders_and_original_scientific_sources import verify

BASE=Path('topics/visible-flex-new-mechanism/computations')
OLD=BASE/'request-r850-original242-finite-local-reader-closure-and-complete-state-20261129.json'
FAIL=BASE/'r850-actual246-original-natural-closure-path-failure-20261129.json'
PROVIDER=BASE/'r850-233-fourth-complete-native-material-checkpoint-20261129.json'
SOURCE=dict(run_id=46288795887,job_id=141427426024,head_sha='e333ee2b096e7762e93ae1cf11634a2358f3a1d1',
            naturally_completed_at='2026-11-29T17:23:47Z',expected_conclusion='failure',
            artifact_id=15320884732,artifact_bytes=185391051,
            artifact_sha256='942c889fdec30b497e78c82964d08c91acda80030610ca5ec8906cc62b483542')
REQUIRED={'python_sources','local_imports','named_local_files','pinned_dynamic_sites','scientific_modules_executed'}
check=transport.require


def plain(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()


def digest(path):
    with path.open('rb') as inp:
        return hashlib.file_digest(inp,'sha256').hexdigest()


def write_once(path,raw):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('xb') as out:out.write(raw)


def report(req):
    value=verify(req)
    modules={Path(k).stem:v for k,v in req['source_sha256'].items() if Path(k).suffix=='.py'}
    check(set(value)==REQUIRED and value['python_sources']==modules and
          len(value['local_imports'])>0 and len(value['named_local_files'])>0 and
          len(value['pinned_dynamic_sites'])==4 and value['scientific_modules_executed']==0,
          'Incomplete source or local-loader closure')
    return value


def prepare(request):
    tmp=Path(os.environ['RUNNER_TEMP'])
    out=tmp/'r850-246-source-recovery'
    out.mkdir(parents=True,exist_ok=False)
    original=json.loads(OLD.read_bytes());current=json.loads(request.read_bytes())
    check(digest(OLD)=='d7b119c269f39733cfd88b04705d6fc87920b1b7332f9743e2288f00993ce7be' and
          len(original['source_sha256'])==246 and len(current['source_sha256'])==251 and
          all(current['source_sha256'].get(k)==v for k,v in original['source_sha256'].items()) and
          all(current[k]==original[k] for k in ('entry_point','runtime','common_parameters','scope','lanes','source_gate_recovery')),
          'Different scientific allocation or original 246 bindings')
    for path,sha in current['source_sha256'].items():
        check(digest(Path(path))==sha,'Changed input '+path)
    fail=json.loads(FAIL.read_bytes())
    first=Path(fail['first_complete_log']['path'])
    check(digest(FAIL)=='5582d122d98e88af235979d238ecd7b1abd9a315e27b59f665e05954ec72ec00' and
          fail['run']==SOURCE['run_id'] and fail['job']==SOURCE['job_id'] and fail['head']==SOURCE['head_sha'] and
          fail['completed_at']==SOURCE['naturally_completed_at'] and fail['conclusion']=='failure' and
          fail['source_gate_completed'] and fail['full_original_checkpoint_restore_skipped'] and
          fail['scientific_evaluations']==0 and len(fail['official_artifacts'])==1 and
          fail['official_artifacts'][0]['id']==SOURCE['artifact_id'] and
          fail['actual_request']['sha256']==digest(OLD) and first.stat().st_size==360302 and
          digest(first)==fail['first_complete_log']['sha256'],
          'Different actual source-closure administrative failure')
    for path in (OLD,FAIL,first):shutil.copyfile(path,out/path.name)
    archive=out/'complete-original-246-administration.zip'
    receipt=transport.receive(SOURCE,archive)
    write_once(out/'complete-246-official-receipt.json',plain(receipt))
    work=tmp/'fourth-r850-authenticated-metadata';work.mkdir(exist_ok=False)
    md=json.loads(PROVIDER.read_bytes())['metadata_allocation']
    with ZipFile(archive) as z:
        names=z.namelist()
        check(len(names)==len(set(names)) and z.testzip() is None,'Damaged or ambiguous 246 administration')
        def one(folder,name):
            hits=[s for s in names if PurePosixPath(s).parts[-2:]==(folder,name)]
            check(len(hits)==1,'Missing or duplicate '+folder+'/'+name)
            return hits[0]
        old_raw=z.read(one('r850-source-gate-recovery','complete-source-closure.json'))
        check(plain(json.loads(old_raw))==plain(report(original)),'Authentic 246 source report does not match every checked file')
        write_once(out/'complete-source-closure-at-246.json',old_raw)
        for name in ('official-metadata.zip','provider.json','received.json'):
            with z.open(one('fourth-r850-authenticated-metadata',name)) as inp,(work/name).open('xb') as dest:
                shutil.copyfileobj(inp,dest,2**20)
    mp=work/'official-metadata.zip'
    check(mp.stat().st_size==md['artifact_bytes'] and digest(mp)==md['artifact_sha256'],
          'Nested original complete 233 metadata differs')
    old_receipt=json.loads((work/'received.json').read_bytes())
    check(old_receipt['full_zip_sha256']==md['artifact_sha256'] and old_receipt['bytes']==md['artifact_bytes'] and
          old_receipt['scientific_evaluations']==old_receipt['old_log_requests']==0,
          'Different 246 administrative transfer for the nested metadata')
    with ZipFile(mp) as z:
        names=z.namelist()
        members=[k for k in names if PurePosixPath(k).name=='complete-r850-233-original-provider.json']
        check(len(set(names))==len(names) and len(members)==1 and z.testzip() is None and
              z.read(members[0])==(work/'provider.json').read_bytes(),'Damaged nested complete 233 provider')
    check(digest(work/'provider.json')=='dcdf3f88c339ec3ec203d87e7b4f349589c21557d549b8f4de924e72ef5e4ab3',
          'Original 31,897-byte provider changed')
    # Use exactly the original source receipt's serialization at the path prepare() consumes.
    current_raw=plain(report(current))
    delivered=tmp/'material-python-closure.json'
    write_once(delivered,current_raw)
    write_once(out/'complete-current-source-closure.json',current_raw)
    check(delivered.read_bytes()==current_raw,'Native closure file failed immediate readback')
    proof={'actual_246':SOURCE,'state':'verified_246_report_and_delivered_full_current_report',
           'actual_246_report_bytes':len(old_raw),'actual_246_report_sha256':hashlib.sha256(old_raw).hexdigest(),
           'delivered_report_bytes':len(current_raw),'delivered_report_sha256':digest(delivered),
           'consumer_file':str(delivered),'verified_nested_metadata':md,
           'old_log_requests':0,'old_science_evaluations':0,'new_science_evaluations':0}
    write_once(out/'complete-native-closure-delivery.json',plain(proof))


def capacity():
    a=SimpleNamespace(action='restore',case='r850',provider=PROVIDER,
                      receipt=Path(os.environ['RUNNER_TEMP'])/'fourth-annulus-space.json')
    cfg,body,prev,endpoint,work,raw,rep=administrative_input(a)
    space_plan(a,SimpleNamespace(SOURCE=cfg['source']),
               dict(original_uncompressed_bytes=rep['original_uncompressed_bytes'],
                    original_archive_members=rep['archive_members']))


def confirm():
    tmp=Path(os.environ['RUNNER_TEMP']);out=tmp/'r850-246-source-recovery'
    delivered=tmp/'material-python-closure.json'
    tree=Path('r850-new-ancestor-administration')
    moved=tree/'administrative-input'/('r829-genuine-r827-byte-receipt-'+os.environ['GITHUB_RUN_ID'])
    relative=Path('administrative-input')/'material-python-closure.json'
    files=[delivered,out/'complete-current-source-closure.json',Path('r827-received-donor-administration')/relative,
           moved/'new-ancestor-administration'/relative]
    raw=delivered.read_bytes()
    check(all(p.read_bytes()==raw for p in files) and set(json.loads(raw))==REQUIRED,
          'The complete source closure was lost between the actual consumers')
    history=tree/'original-246-closure-path-failure'
    history.mkdir(exist_ok=False)
    for name in (FAIL.name,OLD.name,'complete-246-official-receipt.json','complete-source-closure-at-246.json',
                 'complete-native-closure-delivery.json'):
        shutil.copyfile(out/name,history/name)
    evidence=dict(source=SOURCE,complete_report_sha256=digest(delivered),copies=[str(p) for p in files],
                  complete_old_administration_receipt='complete-246-official-receipt.json',science_evaluations=0)
    write_once(history/'four-consumer-readback.json',plain(evidence))
    write_once(out/'four-consumer-readback.json',plain(evidence))


def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=('prepare','capacity','confirm'))
    p.add_argument('--request',required=True,type=Path);a=p.parse_args()
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
          'Official original-byte allocation required')
    if a.action=='prepare':prepare(a.request)
    elif a.action=='capacity':capacity()
    else:confirm()


if __name__=='__main__':main()
