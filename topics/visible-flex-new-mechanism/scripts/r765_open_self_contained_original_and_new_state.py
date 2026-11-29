"""Independently open the new official R765 archive, with optional complete recovery onto an empty volume."""
import argparse
import json
import os
from pathlib import Path
import shutil
import time
from urllib.error import HTTPError
from zipfile import ZipFile
from r754_ranged_zip import api
from r765_receive_complete_natural_paid76 import NESTED, NEXT, ROOTS, SPEC
from r765_restore_seventy_six_accepted_checkpoint import EXTERNAL, HIST, filepin
from r805_verify_self_contained_scientific_checkpoint import recover_original, restore_files
from r827_r829_complete_natural_records import plain
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from visible_independent_nested_checkpoint_capsule import Capsule, ROOT, require


def materialize(capsule,donors,destination):
    require(not destination.exists(),'occupied restoration destination')
    destination.parent.mkdir(parents=True,exist_ok=True)
    need=sum(p['bytes'] for p in {**capsule.inherited,**capsule.current}.values())
    need+=sum(k['whole']['bytes'] for k in donors.values())
    require(shutil.disk_usage(destination.parent).free>need+2**31,'insufficient space for all restored native roots')
    partial=destination.with_name(destination.name+'.restoring');partial.mkdir()
    state=partial/'r765-paid-state'
    available={'current/'+n:(state,n,p) for n,p in capsule.current.items()}
    for role,r in donors.items():
        available['external-donors/'+EXTERNAL[role]+'/original-checkpoint.zip']=(partial,r['original_path'],r['whole'])
    with OrderedOriginal(capsule.spec) as rd,ZipFile(rd) as z:
        entries=z.infolist();rd.ordered()
        for e in sorted(entries,key=lambda item:item.header_offset):
            if e.filename==ROOT:
                with z.open(e) as raw:recover_original(raw,capsule.old,capsule.inherited,state,e.file_size)
            elif e.filename in available:
                folder,n,pin=available.pop(e.filename);restore_files(folder,{n:pin},lambda _:z.open(e))
        require(rd.verify()['sha256']==capsule.whole['sha256'] and not available,'different complete recovery source')
    source=state/'transport/immutable-R760-donor.json'
    shutil.copyfile(source,partial/'r765-original-R760-receipt.json')
    require(filepin(state/'r765-first-original.zip')==NESTED,'different original 465-object input')
    partial.rename(destination)


def visible_official(artifact,receipt):
    delays=(0,1,2,4,8,15)+(30,)*12
    started=time.monotonic()
    receipt.parent.mkdir(parents=True,exist_ok=True)
    with receipt.open('a',encoding='utf-8') as log:
        for attempt,delay in enumerate(delays,1):
            if delay:time.sleep(delay)
            row=dict(artifact_id=int(artifact),attempt=attempt,delay_seconds=delay)
            try:
                with api('/actions/artifacts/'+artifact) as response:
                    row['http_status']=response.status
                    official=json.load(response)
            except HTTPError as exc:
                row['http_status']=exc.code
                exc.close()
                if row['http_status']!=404 or attempt==len(delays):raise
            else:return official
            finally:
                row['elapsed_seconds']=time.monotonic()-started
                log.write(plain(row)+'\n')
                log.flush()
    raise RuntimeError('artifact metadata visibility deadline expired')


def main(args):
    official=visible_official(args.artifact,args.out.with_name('metadata-visibility.jsonl'))
    sha=args.sha.removeprefix('sha256:')
    require(official['id']==int(args.artifact) and official['digest']=='sha256:'+sha and not official['expired'],
            'different official successor archive')
    source=dict(artifact_id=official['id'],artifact_bytes=official['size_in_bytes'],artifact_sha256=sha,
                head_sha=official['workflow_run']['head_sha'],run_id=official['workflow_run']['id'])
    prior=dict(bytes=SPEC['artifact_bytes'],sha256=SPEC['artifact_sha256'])
    c=Capsule(source,prior)
    try:
        manifest=json.loads(c.directory.read('checkpoint-map.json'))
        require(manifest['audit_passed'] and plain(manifest['original_next'])==plain(NEXT),'incomplete native or expense audit')
        pinpath=HIST+'/receipt/original-metadata.json'
        with c.open(pinpath) as stream:metadata=json.load(stream)
        require(metadata['source']==SPEC and metadata['original_events']==dict(start=39456,saved=39455,failed=1)
                and metadata['archive_members']==len(c.old.infolist()),'different 76-acceptance checkpoint')
        with c.open(HIST+'/receipt/all-file-sha256.json') as stream:files=json.load(stream)
        require(set(files)<=c.inherited.keys()|c.current.keys() and all(files.get(n)==p for n,p in c.inherited.items()),
                'incomplete dictionary of original native paths')
        donors=manifest['original_eight_donor_ranges'];require(set(donors)==set(EXTERNAL),'different donor identities')
        hard={'R760_original_paid9':(15278898865,'320747e22403835169f091197d208edcf827da0dc63c680d6f80fcc37a61d2d5','r765-original-R760.zip'),
              'R750_parent':(15276188258,'49762b330eaf3dc254caf9002b50ab1b730b85ba0aea7c324f37911b8001c38e','r765-original-R750.zip')}
        for role,r in donors.items():
            prefix='external-donors/'+EXTERNAL[role]+'/'
            declared=json.loads(c.directory.read(prefix+'official-source.json'))
            require(declared==r['source'] and (declared['artifact_id'],declared['artifact_sha256'],r['original_path'])==hard[role]
                    and c.current_hashes[prefix+'original-checkpoint.zip']==r['whole']==dict(
                    bytes=declared['artifact_bytes'],sha256=declared['artifact_sha256']) and len(r['ranges'])==4,
                    'different external complete archive '+role)
        paid=sorted(n for n in c.inherited if n.startswith('paid/'))
        require(len(paid)==38990,'incomplete 38990 distinct native paid objects')
        created=sorted(n for n in c.current if n.startswith('paid/') and n.endswith('.npz'))
        read=list(ROOTS)+['r765-first-original.zip',paid[0],paid[len(paid)//2],paid[-1]]
        if created:read+=created[:1]+created[-1:]
        with open(os.devnull,'wb') as sink:
            for n in read:c.copy(n,sink)
        result=dict(official=source,full_new=c.whole,full_original=prior,original_native_paths=len(files),
                    old_native_own=len(paid),old_native_nested=465,inherited_paths=len(c.inherited),
                    current_paths=len(c.current),external_donors=donors,checked_logical_names=read,
                    first_new_start=manifest['first_new_start'],new_events=manifest['new_journal_counts'],
                    standalone_original_and_new=True,science=0)
        if args.materialize:
            materialize(c,donors,args.materialize)
            result['physically_restored_at']=str(args.materialize)
        args.out.write_text(plain(result)+'\n')
        print('R765_FULL_ORIGINAL_AND_NEW_STORAGE',plain(result),flush=True)
    finally:c.close()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('artifact','sha'):p.add_argument('--'+n,required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--materialize',type=Path)
    main(p.parse_args())
