"""Audit independent shell fields or yaw/pose variations from an immutable Actions archive."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from urllib.request import urlopen
from zipfile import ZipFile

from contact_run_4f20805d import csv_readback, run, snapshot, write_json


HERE = Path(__file__).resolve().parent
BASE = HERE.parent
READER = HERE/'contact_readback_4f20805d.py'
HELPER = HERE/'stored_field_4f20805d.py'


def require(ok,message):
    if not ok:
        raise ValueError(message)


def sha(file):
    with file.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def digest(content):
    return hashlib.sha256(content).hexdigest()


def npy_hashes(content):
    hashes = {}
    with ZipFile(io.BytesIO(content)) as npz:
        for k in npz.namelist():
            with npz.open(k) as f:
                head=f.read(8)
                require(head[:6]==b'\x93NUMPY' and head[6] in (1,2,3),'Invalid official NPY header')
                length=2 if head[6]==1 else 4
                size=int.from_bytes(f.read(length),'little')
                require(len(f.read(size))==size,'Incomplete NPY header')
                hashes[k]=hashlib.file_digest(f,'sha256').hexdigest()
    return hashes


def recover(a,tmp,receipt):
    path=BASE/'results'/'runs'/a.source_run/('extension-'+a.source_attempt+'-'+a.source_case)/'run.json'
    require(sha(path)==a.source_receipt_sha,'Original run.json hash differs')
    official=json.loads(path.read_bytes())
    require((str(official['run_id']),str(official['attempt']),official['case'],official['source_sha'],official['solver_step'])
            ==(a.source_run,a.source_attempt,a.source_case,a.source_commit,'success'),'Original run identity differs')
    zdir=a.archive_dir or tmp
    zdir.mkdir(parents=True,exist_ok=True)
    zipfile=zdir/(str(a.artifact_id)+'.zip')
    if not zipfile.is_file():
        downloader=BASE.parent/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,str(downloader),'--out',str(zdir),str(a.artifact_id)],check=True)
    require(sha(zipfile)==a.zip_sha,'Original Actions ZIP hash differs')
    target=tmp/'original'
    target.mkdir()
    with ZipFile(zipfile) as archive:
        names=[i.filename for i in archive.infolist() if not i.is_dir()]
        require(len(names)==len(set(names)) and set(names)==set(official['outputs']),'Unexpected ZIP members')
        for name,item in official['outputs'].items():
            content=archive.read(name)
            require(len(content)==item['bytes'] and digest(content)==item['sha256'],'Original member differs: '+name)
            if 'npy_raw_payload_sha256' in item:
                require(name.endswith('.npz') and npy_hashes(content)==item['npy_raw_payload_sha256'],
                        'Original raw coefficient payload differs: '+name)
            if name in ('cycle.json','states.npz','readback.json.gz'):
                (target/name).write_bytes(content)
    doc,states,cycle,nrel=snapshot(target)
    prior=None
    previous=target/'readback.json.gz'
    if previous.is_file():
        prior=json.loads(gzip.decompress(previous.read_bytes()))
        require(prior['all_requested_fields_read'] and prior['cycle_sha256']==sha(cycle) and
                prior['state_archive_sha256']==sha(states),'Original independent readback source differs')
    elif a.mode=='readback':
        raise ValueError('A matched existing fixed-field readback is required for refinement')
    model=doc['model_source_sha256']
    shell='free_shell_4f20805d.py'
    frozen=HERE/shell
    if sha(frozen)!=model[shell]:
        repo_url='https://raw.githubusercontent.com/Rogerhu12/math-research-public/'
        rel=frozen.relative_to(BASE.parents[2]).as_posix()
        frozen=tmp/'frozen_free_shell.py'
        with urlopen(repo_url+a.source_commit+'/'+rel,timeout=45) as response:
            content=response.read()
        require(digest(content)==model[shell],'Downloaded original FreeShell differs')
        frozen.write_bytes(content)
    require(sha(frozen)==model[shell],'FreeShell hash differs from coefficient producer')
    receipt.update(original_receipt=str(path.relative_to(BASE)),original_source_commit=a.source_commit,
        original_receipt_sha256=a.source_receipt_sha,artifact_id=a.artifact_id,zip_sha256=a.zip_sha,
        verified_member_count=len(official['outputs']),states_npz_raw_payload_count=len(official['outputs']['states.npz']['npy_raw_payload_sha256']),
        original_cycle_sha256=sha(cycle),original_states_sha256=sha(states),original_readback_sha256=sha(previous) if previous.exists() else None,
        original_model_sha256=model,original_case_parameters=doc['parameters'])
    return doc,states,cycle,nrel,prior,frozen


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mode',choices=('readback','yaw'),required=True)
    p.add_argument('--source-run',required=True)
    p.add_argument('--source-case',required=True)
    p.add_argument('--source-attempt',default='1')
    p.add_argument('--source-commit',required=True)
    p.add_argument('--source-receipt-sha',required=True)
    p.add_argument('--artifact-id',required=True,type=int)
    p.add_argument('--zip-sha',required=True)
    p.add_argument('--archive-dir',type=Path,help='scratch with a previously downloaded original ZIP')
    p.add_argument('--cache',required=True,type=Path)
    p.add_argument('--grid-dir',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--nr',default=48,type=int)
    p.add_argument('--nt',default=256,type=int)
    p.add_argument('--order',default=4,type=int)
    p.add_argument('--hotspot-rounds',default=2,type=int)
    p.add_argument('--batch-size',default=12,type=int)
    p.add_argument('--budget-minutes',default=300.,type=float)
    p.add_argument('--curvature-indices',default='critical',help='yaw mode curvature source indices')
    p.add_argument('--contact-radial',type=int,help='optional yaw-audit contact grid override')
    p.add_argument('--contact-angular',type=int,help='optional yaw-audit contact grid override')
    p.add_argument('--indices',help='optional loaded source indices; default all')
    p.add_argument('--release-indices',help='optional release indices; default all')
    a=p.parse_args()
    require(min(a.nr,a.nt,a.order,a.batch_size,a.budget_minutes)>0 and a.hotspot_rounds>=0,'Invalid readback settings')
    from contact_readback_4f20805d import selected
    a.out.mkdir(parents=True,exist_ok=True)
    audit=dict(schema='q151-archived-contact-audit-v1',mode=a.mode,stage='recover',status='in_progress',
        source_run=a.source_run,source_case=a.source_case,
        control_scope='Upper grip fixes mean centroid and fitted orientation including tilt. The synchronous lower grip also constrains yaw. The saved cycle retains these original controls. A yaw audit removes the additional tested pose constraints only for the reported virtual variations.',
        readback_only=True,numerical_sources={p.name:sha(p) for p in (Path(__file__),READER,HELPER,HERE/'contact_run_4f20805d.py')})
    actual=a.out/'archive_audit.json'
    write_json(actual,audit)
    deadline=time.monotonic()+60*a.budget_minutes
    try:
        with tempfile.TemporaryDirectory(prefix='q151-refine-saved-contact-') as d:
            tmp=Path(d)
            doc,states,cycle,nrel,prior,frozen=recover(a,tmp,audit)
            if a.mode=='yaw':
                worker=HERE/'contact_yaw_pose_audit_4f20805d.py'
                result=a.out/'yaw.json'
                command=[sys.executable,worker,'--cycle',cycle,'--states',states,'--cache',a.cache,
                         '--grid-dir',a.grid_dir,'--frozen-free-shell',frozen,'--out',result,
                         '--indices',a.indices or 'all','--curvature-indices',a.curvature_indices]
                for flag,value in (('--contact-radial',a.contact_radial),('--contact-angular',a.contact_angular)):
                    if value is not None:
                        command.extend([flag,value])
                audit.update(stage='saved-state yaw/pose variations',yaw_worker_sha256=sha(worker),
                             indices=a.indices or 'all',curvature_indices=a.curvature_indices)
                write_json(actual,audit)
                run(command,deadline)
                require(result.is_file(),'No yaw result written')
                audit.update(status='completed',stage='done',yaw_result_sha256=sha(result))
                return
            lookup={(r['group'],r['index']):r for r in prior['records']}
            wanted=[(group,i) for group,count,spec in [('loaded',len(doc['states']),a.indices),('release',nrel,a.release_indices)]
                    for i in selected(spec,count)]
            require(wanted,'No saved state requested')
            identity=dict(cycle_sha256=sha(cycle),states_sha256=sha(states),prior_sha256=audit['original_readback_sha256'],
                script_sha256=audit['numerical_sources'],model_sha256=doc['model_source_sha256'],nr=a.nr,nt=a.nt,
                order=a.order,hotspot_rounds=a.hotspot_rounds,source_knots=False,requested=[list(k) for k in wanted])
            output=a.out/'readback.json.gz'
            aggregate=None
            completed=set()
            if output.exists():
                aggregate=json.loads(gzip.decompress(output.read_bytes()))
                require(aggregate['refinement_request']==identity,'Saved progress is from another run or mesh')
                completed={(r['group'],r['index']) for r in aggregate['records']}
                require(completed<=set(wanted) and len(completed)==len(aggregate['records']),'Invalid saved progress')
            audit.update(stage='frozen-field readback',requested=len(wanted),completed=len(completed))
            write_json(actual,audit)
            for group in ('loaded','release'):
                pending=[idx for g,idx in wanted if g==group and (g,idx) not in completed]
                for start in range(0,len(pending),a.batch_size):
                    batch=pending[start:start+a.batch_size]
                    indices=','.join(map(str,batch))
                    part=tmp/'part.json.gz'
                    run([sys.executable,READER,'--cycle',cycle,'--states',states,'--cache',a.cache,
                         '--grid-dir',a.grid_dir,'--out',part,'--frozen-free-shell',frozen,
                         '--compressed-fields','--nr',a.nr,'--nt',a.nt,'--order',a.order,
                         '--hotspot-rounds',a.hotspot_rounds,'--indices',indices if group=='loaded' else 'none',
                         '--release-indices',indices if group=='release' else 'none'],deadline)
                    payload=json.loads(gzip.decompress(part.read_bytes()))
                    rows=payload.pop('records')
                    require([(r['group'],r['index']) for r in rows]==[(group,i) for i in batch],
                            'Reader returned a different state list')
                    for row in rows:
                        original=lookup[group,row['index']]
                        gate=row['fixed_field_transfer']
                        require(row['coefficient_raw_sha256']==original['coefficient_raw_sha256']==gate['coefficients_sha256'],
                                'Fixed coefficient identity changed')
                        row['prior_fine_vs_current_coarse_abs_difference']={
                            k:abs(original['fine'][k]-row['coarse'][k]) for k in ('membrane_J','bending_J','shell_J')}
                    if aggregate is None:
                        aggregate=dict(**payload,refinement_request=identity,records=[])
                    aggregate['records'].extend(rows)
                    audit['completed']=len(aggregate['records'])
                    aggregate['all_requested_fields_read']=audit['completed']==len(wanted)
                    write_json(output,aggregate)
                    csv_readback(a.out/'readback.csv',aggregate['records'])
                    write_json(actual,audit)
            require(aggregate is not None and len(aggregate['records'])==len(wanted),'Incomplete readback')
            audit.update(status='completed',stage='done',full_archived_field_coverage=len(wanted)==len(lookup),
                independent_passes=sum(bool(r['passes_discrete_2pct']) for r in aggregate['records']),
                global_passes=sum(bool(r['passes_global_discrete_2pct']) for r in aggregate['records']),
                transfer_fallbacks=sum(not r['fixed_field_transfer']['passed'] for r in aggregate['records']))
    except Exception as exc:
        audit.update(status='incomplete',diagnostic=str(exc))
        raise
    finally:
        write_json(actual,audit)


if __name__=='__main__':
    main()
