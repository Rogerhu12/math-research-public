"""Receive the exact paid R778 stage-two column frontier, with all immutable original objects."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import time
import zipfile
from completed_artifact_prefetch_20261128 import receive, require, plain
from r773_original_bytes_prepare import unpack_index
from r778_restore_actual_i14_merge_20261129 import ARCH, materialize, stream, measured

FP='f93a3305b49901943882173fadd1cabcb155b0197c59000e1292a5831feaa060'
PREFIX='s02_t0_i0'
PENDING=PREFIX+'_col_132_134'
NOTE='r778-paid31-restoration.json'


def file_receipt(path):
    with path.open('rb') as f:
        return [path.stat().st_size,hashlib.file_digest(f,'sha256').hexdigest()]


def check_checkpoint(final,ledger,cfg):
    require(final['fingerprint']==ledger['fingerprint']==FP
            and final['kind']=='paid_partial' and final['next_unpaid']==PENDING
            and final['last']==ledger['latest_state']==cfg['latest']
            and final['pending']==ledger['pending']==cfg['pending']
            and final['counts']==ledger['counts']==cfg['counts']
            and final['seconds']==ledger['cumulative_seconds']==cfg['cumulative_scientific_seconds']
            and final['previous_seconds']==634.859746706,
            'Different paid31 original science, native successor or fees')
    sem=ledger['semantic']
    original=json.loads(Path(os.environ['R778_REQUEST']).read_bytes())
    require(sem['sources']==original['source_sha256']
            and sem['originals']==original['completed_sources']
            and hashlib.sha256(json.dumps(sem,sort_keys=True,separators=(',',':'),
                                          allow_nan=False).encode()).hexdigest()==FP,
            'The original scientific request or fingerprint changed')
    keys=ledger['kept']
    require(len(keys)==59744 and not ledger['retired']
            and PREFIX+'_header' in keys and PENDING not in keys
            and all(PREFIX+f'_col_{j}_{j+2}' in keys for j in range(0,132,2)),
            'Missing paid true column pairs or incorrect next unpaid pair')


def restore(root,cfg):
    start=time.monotonic()
    require(not (root/'ledger.json').exists(),'Ambiguous current scientific ledger')
    fresh=root/'completed-input-transport.json'
    require(fresh.is_file() and json.loads(fresh.read_bytes())['completed'],
            'Original read-only R773 and material sources were not restored')
    run=os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
    history=root/'original-receipts'/run
    history.mkdir(parents=True)
    fresh.rename(history/'new-read-only-source-transport.json')
    current=root.parent/'r778-paid31-complete.zip'
    receipt=receive(cfg['archive'],current)
    require(shutil.disk_usage(root).free>=cfg['uncompressed_bytes']+8*1024**3,
            'Insufficient measured space for all current raw objects and scientific reserve')
    with zipfile.ZipFile(current) as z:
        ix=unpack_index(z)
        require(len(ix)==cfg['archive_members']
                and sum(i.file_size for i in ix.values())==cfg['uncompressed_bytes'],
                'Different paid31 full member index')
        rawf=z.read(ix['final.json']);rawl=z.read(ix['ledger.json'])
        require(measured(rawf,cfg['final']) and measured(rawl,cfg['ledger']),
                'Different paid31 original final or ledger')
        final,ledger=map(json.loads,(rawf,rawl))
        check_checkpoint(final,ledger,cfg)
        keys=ledger['kept']
        rawkeys={n[:-4] for n in ix if n.endswith('.npz')}
        require(len(rawkeys)==25122 and rawkeys<=keys.keys()
                and set(ix)=={k+'.npz' for k in rawkeys}|set(cfg['root_metadata'])|{ARCH},
                'Current new objects or exact original metadata set changed')
        for name,info in ix.items():
            require(re.fullmatch(r'[A-Za-z0-9_.-]+',name) is not None,
                    'Invalid original flat checkpoint member')
            dest=root/name
            require(not dest.exists(),'Unexpected existing current object: '+name)
            n,h=stream(z,info,dest)
            if name.endswith('.npz'):
                require([n,h]==keys[name[:-4]],'Paid31 typed object differs: '+name)
            elif name in cfg['root_metadata']:
                require([n,h]==cfg['root_metadata'][name],'Paid31 raw metadata differs: '+name)
            else:
                original=cfg['first_allocation']['archive']
                require([n,h]==[original['artifact_bytes'],original['artifact_sha256']],
                        'Embedded immutable first ZIP differs')
    # Keep the exact old native documents before the unchanged scientific Book flushes.
    (history/'paid31-ledger.json').write_bytes(rawl)
    (history/'paid31-final.json').write_bytes(rawf)
    with zipfile.ZipFile(root/ARCH) as z:
        ix=unpack_index(z)
        first=cfg['first_allocation']
        oldraw=z.read(ix['ledger.json'])
        oldfinal=z.read(ix['final.json'])
        require(measured(oldraw,first['first_ledger']) and measured(oldfinal,first['first_final']),
                'Embedded first raw ledger or final differs')
        old=json.loads(oldraw)
        oldkeys=old['kept']
        require(old['fingerprint']==FP and len(oldkeys)==34622 and not old['retired']
                and len(ix)==34626 and sum(i.file_size for i in ix.values())==24064038097
                and set(oldkeys)|rawkeys==set(keys) and not set(oldkeys)&rawkeys
                and all(keys[k]==v for k,v in oldkeys.items()),
                'All original parent receipts were not inherited')
        require(set(ix)=={k+'.npz' for k in oldkeys}|
                {'ledger.json','final.json','original-final.json','completed-input-transport.json'},
                'Unexpected immutable first source member')
        select={k for k in oldkeys if materialize(k,keys)}
        required=sum(oldkeys[k][0] for k in select)
        require(shutil.disk_usage(root).free>=required+8*1024**3,
                'Insufficient space for exact active original objects')
        for k,value in oldkeys.items():
            require(re.fullmatch(r'[A-Za-z0-9_-]+',k) is not None,'Invalid original object key')
            n,h=stream(z,ix[k+'.npz'],root/(k+'.npz') if k in select else None)
            require([n,h]==value,'Immutable original typed object differs: '+k)
    require(all((root/(PREFIX+f'_col_{j}_{j+2}'+'.npz')).is_file()
                for j in range(0,132,2)) and (root/(PREFIX+'_header.npz')).is_file(),
            'Exact active 66 two-column blocks were not materialized')
    report=dict(source=cfg['archive'],download=receipt,
                original_current_ledger=cfg['ledger'],original_current_final=cfg['final'],
                immutable_first_archive=first['archive'],
                all_original_objects_verified=59744,raw_new_objects=25122,
                materialized_immutable_keys=sorted(select),
                materialized_immutable_bytes=required,
                first_scientific_seconds=2340.519048195,
                previous_cumulative_scientific_seconds=4686.0250021169995,
                original_R773_seconds=634.859746706,counts_open=ledger['counts'],
                exact_next_unpaid=ledger['pending'],original_input_fingerprint=FP,
                administrative_seconds=time.monotonic()-start,
                old_log_requests=0,scientific_evaluations=0,
                history_directory=str(history.relative_to(root)))
    (root/NOTE).write_text(plain(report)+'\n')
    # Every current raw member is now retained; only the just-verified duplicate outer ZIP is removed.
    current.unlink()
    print('R778_PAID31_ORIGINAL_RESTORED '+plain({k:v for k,v in report.items()
                                                if k!='materialized_immutable_keys'}),flush=True)


def bundle(root,cfg):
    report=json.loads((root/NOTE).read_bytes())
    require(file_receipt(root/ARCH)==[cfg['first_allocation']['archive']['artifact_bytes'],
                                     cfg['first_allocation']['archive']['artifact_sha256']],
            'Embedded immutable parent lost or changed before upload')
    with zipfile.ZipFile(root/ARCH) as z:
        old=json.loads(z.read('ledger.json'))['kept']
    now=json.loads((root/'ledger.json').read_bytes())
    require(now['fingerprint']==FP and len(now['kept'])>=59744 and not now['retired'],
            'Different closing identity or lost original typed objects')
    previous=json.loads((root/report['history_directory']/'paid31-ledger.json').read_bytes())
    require(all(now['kept'].get(k)==v for k,v in previous['kept'].items()),
            'One or more original paid31 receipts were lost or changed')
    removed=0
    for k in report['materialized_immutable_keys']:
        path=root/(k+'.npz')
        require(now['kept'].get(k)==old[k] and file_receipt(path)==old[k],
                'Changed immutable scientific object at close')
        path.unlink();removed+=1
    raw={p.stem:p for p in root.glob('*.npz')}
    require(set(raw)==set(now['kept'])-set(old)
            and all(p.stat().st_size==now['kept'][k][0] for k,p in raw.items()),
            'The output does not retain every later original typed object')
    report.update(duplicate_immutable_extractions_removed=removed,
                  closing_kept=len(now['kept']),
                  closing_scientific_seconds=now['cumulative_seconds'],
                  closing_pending=now['pending'],
                  output_contract='Exact immutable first ZIP, every later raw typed object, all old metadata and new native ledger')
    (root/NOTE).write_text(plain(report)+'\n')
    print('R778_PAID31_RESUME_BUNDLE '+plain({k:v for k,v in report.items()
                                           if k!='materialized_immutable_keys'}),flush=True)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true'
            and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Use the public original-byte receiver')
    request=json.loads(Path(os.environ['R778_RESUME_REQUEST']).read_bytes())
    cfg=request['paid31_allocation']
    require(cfg['scientific_fingerprint']==FP,'Wrong declared original identity')
    root=Path(os.environ['RUNNER_TEMP'])/'r778-paid'
    require(root.is_dir(),'Original source reception has not run')
    if len(sys.argv)!=2 or sys.argv[1] not in ('restore','bundle'):
        raise ValueError('Expected restore or bundle')
    (restore if sys.argv[1]=='restore' else bundle)(root,cfg)


if __name__=='__main__':
    main()
