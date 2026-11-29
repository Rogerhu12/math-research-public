"""Independently reopen the new official overlay, including its sole whole two-donor parent."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import time
from urllib.error import HTTPError
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import space
from r754_ranged_zip import RangedArchive,api
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r805_read_entire_seven_accepted_independent_capsule import SPEC,ID,NEXT,fname
from r805_restore_and_seal_six_accepted_checkpoint import copy,filepin
from r827_r829_complete_natural_records import binding,check,inventory,plain
from visible_independent_nested_checkpoint_capsule import NestedArchive,ROOT,safe
from visible_verified_read_only_paid_zip import atomic_json

HIST='previous-natural/46275592216/receipt/'
PROVIDER='complete-r805-seven-accepted-independent-provider.json'
PIN=dict(bytes=SPEC['artifact_bytes'],sha256=SPEC['artifact_sha256'])


def available(artifact):
    for delay in (0,1,2,4,8,15,*([30]*12)):
        time.sleep(delay)
        try:
            with api('/actions/artifacts/'+str(artifact)) as stream:return json.load(stream)
        except HTTPError as e:
            if e.code!=404:raise
    raise RuntimeError('The uploaded artifact is still invisible after the bounded independent metadata wait')


def local_extract(z,n,path,pin):
    with z.open(n) as stream:copy(stream,path,pin)


def materialize(mid_directory,overlay,previous,paid,target,remote):
    """Rehydrate every R805/R791/R796 path using this official ZIP alone, in a new directory."""
    check(not target.exists(),'destination already exists')
    target.parent.mkdir(exist_ok=True,parents=True)
    stage=target.with_name(target.name+'.restoring');stage.mkdir(exist_ok=False)
    # Scratch contains the verified previous capsule, the nested older ZIP and Cartesian donor during recovery.
    logical={**overlay['inherited_files'],**overlay['current_files']}
    oldpin=previous['ancestor_archive']
    extra='external-donors/'
    raw=extra+'r796/archive/original-checkpoint.zip'
    manifest=extra+'r796/received-documents/staged-member-sha256.json'
    physical796=json.loads(mid_directory.read(manifest))
    donor_bytes=paid[raw]['bytes']+sum(v[0] for n,v in physical796.items() if n.startswith('paid/'))
    donor_bytes+=sum(v['bytes'] for n,v in paid.items() if n.startswith(extra) and '/received-documents/' in n)
    space(stage,PIN['bytes']+oldpin['bytes']+donor_bytes+sum(p['bytes'] for p in logical.values())+2**31)
    midfile=stage/'previous-official.zip';oldfile=stage/'six-accepted-official.zip';donorfile=stage/'Cartesian-official.zip'
    # The outer whole was already SHA-verified; stream each required payload only in its physical order.
    with OrderedOriginal(remote) as ordered,ZipFile(ordered) as archive:
        entries=archive.infolist();ordered.ordered()
        for e in sorted(entries,key=lambda v:v.header_offset):
            if e.filename==ROOT:local_extract(archive,ROOT,midfile,PIN)
            elif e.filename.startswith('current/') and not e.is_dir():
                n=e.filename[len('current/'):]
                local_extract(archive,e.filename,stage/'r805-paid-state'/n,overlay['current_files'][n])
        check(ordered.verify()['sha256']==remote['artifact_sha256'],'alternate whole source on materialization')
    with ZipFile(midfile) as mid:
        inventory(mid.infolist())
        check(json.loads(mid.read('checkpoint-map.json'))==previous,'different original map in separate local reopen')
        local_extract(mid,ROOT,oldfile,oldpin)
        for n,p in overlay['inherited_files'].items():
            if n in previous['current_files']:local_extract(mid,'current/'+n,stage/'r805-paid-state'/n,p)
        for role in ('r791','r796'):
            base='external-donors/'+role+'/';prefix=base+'received-documents/'
            source=json.loads(mid.read(base+'official-source.json'))
            for e in mid.infolist():
                if e.filename.startswith(prefix) and not e.is_dir():
                    n=e.filename[len(prefix):];local_extract(mid,e.filename,stage/('r805-original-'+role)/n,paid[e.filename])
            if role=='r796':
                local_extract(mid,base+'archive/original-checkpoint.zip',donorfile,
                              dict(bytes=source['artifact_bytes'],sha256=source['artifact_sha256']))
    with ZipFile(oldfile) as old:
        inventory(old.infolist())
        for n,p in overlay['inherited_files'].items():
            if n in previous['inherited_files']:local_extract(old,n,stage/'r805-paid-state'/n,p)
    with ZipFile(donorfile) as donor:
        inventory(donor.infolist())
        m=json.loads((stage/'r805-original-r796'/'staged-member-sha256.json').read_bytes())
        for n,(size,sha) in m.items():
            if n.startswith('paid/'):local_extract(donor,n,stage/'r805-original-r796'/n,dict(bytes=size,sha256=sha))
    for raw in (midfile,oldfile,donorfile):raw.unlink()
    atomic_json(stage/'rehydrated-from-one-official-archive.json',dict(official=remote,files=len(logical),ancestor=PIN))
    stage.rename(target)


def verify(args):
    meta=available(args.artifact)
    sha=args.sha.removeprefix('sha256:')
    check(meta['id']==int(args.artifact) and meta['digest']=='sha256:'+sha and not meta['expired'],
          'the issued official archive identity differs')
    spec=dict(run_id=meta['workflow_run']['id'],head_sha=meta['workflow_run']['head_sha'],
              artifact_id=meta['id'],artifact_bytes=meta['size_in_bytes'],artifact_sha256=sha)
    with RangedArchive(spec,authenticated=True) as ranged,ZipFile(ranged) as newzip:
        spec['strong_etag']=ranged.etag
        idx=inventory(newzip.infolist());overlay=json.loads(newzip.read('checkpoint-map.json'))
        check(overlay['schema']=='complete-capsule-logical-overlay-2' and overlay['ancestor_archive']==PIN
              and overlay['ancestor_member']==ROOT and overlay['ancestor_source']['artifact_id']==SPEC['artifact_id']
              and plain(overlay['original_next'])==plain(NEXT),'different complete checkpoint overlay')
        old,cur=overlay['inherited_files'],overlay['current_files'];safe([*old,*cur])
        observed={};parent=None;names={e['name'] for e in idx if not e['name'].endswith('/')}
        check(not set(old)&set(cur) and names=={ROOT,'checkpoint-map.json'}|{'current/'+n for n in cur},
              'unmapped or ambiguous complete scientific file')
        with OrderedOriginal(spec) as ordered,ZipFile(ordered) as oz:
            entries=oz.infolist();ordered.ordered()
            for e in sorted(entries,key=lambda v:v.header_offset):
                if e.is_dir():continue
                if e.filename==ROOT:parent=NestedArchive(ranged,ordered,e,PIN)
                else:
                    with oz.open(e) as stream:observed[e.filename]=dict(bytes=e.file_size,sha256=hashlib.file_digest(stream,'sha256').hexdigest())
            whole=ordered.verify()
        check(parent and whole['bytes']==spec['artifact_bytes'] and whole['sha256']==sha and
              all(p==observed['current/'+n] for n,p in cur.items()),'whole parent or new bytes differ')
        with parent,ZipFile(parent) as mid:
            inventory(mid.infolist());previous=json.loads(mid.read('checkpoint-map.json'))
            original={**previous['inherited_files'],**previous['current_files']}
            def read_current(n):
                if n in cur:return newzip.read('current/'+n)
                check(n in previous['current_files'],'requested diagnostic lies in a deeper original')
                return mid.read('current/'+n)
            check(len(original)==len(previous['inherited_files'])+len(previous['current_files']) and
                  all(original.get(n)==pin for n,pin in old.items()) and set(original)<=set(old)|set(cur),
                  'lost historical logical native path')
            provider=read_current(HIST+PROVIDER)
            check(binding(provider)==overlay['source_independent_provider']==dict(bytes=17560,
                  sha256='0290f5381468ef74d1fdd0c7f67aa1ce2a087419a8ad721c9b6181c29aa3de37'),'different natural administrative report')
            receipt=json.loads(provider)
            files=read_current(HIST+'logical-file-hashes.json')
            outer=read_current(HIST+'outer-member-hashes.json')
            check(binding(files)==receipt['all_files']['logical-file-hashes.json'] and json.loads(files)==original
                  and binding(outer)==receipt['all_files']['outer-member-hashes.json'] and receipt['all_paid']==39175,
                  'authenticated previous native data index differs')
            hashes=json.loads(outer)
            for n,p in receipt['retained_pair'].items():
                check(old[n]==p,'one child of the original first unpaid merge disappeared')
                if n in previous['current_files']:
                    with mid.open('current/'+n) as f:check(hashlib.file_digest(f,'sha256').hexdigest()==p['sha256'],'different physically reread child')
            for role in ('r791','r796'):
                src=json.loads(mid.read('external-donors/'+role+'/official-source.json'))
                zname='external-donors/'+role+'/archive/original-checkpoint.zip'
                check(hashes[zname]==dict(bytes=src['artifact_bytes'],sha256=src['artifact_sha256'])
                      and mid.getinfo(zname).file_size==src['artifact_bytes'],'different embedded physical donor '+role)
            for n in ('cost.jsonl','continuation.json','terminal.json','input-identity.json'):
                pin=cur.get(n,old.get(n))
                if n=='input-identity.json' and n in previous['inherited_files'] and n not in cur:
                    check(pin==receipt['native_roots'][n],'immutable scientific input differs')
                else:check(binding(read_current(n))==pin,'different native root '+n)
            check(all(n in cur for n in overlay['new_costs']['saved']),'new native output missing')
            term=json.loads(read_current('terminal.json'))
            if args.materialize:materialize(mid,overlay,previous,hashes,args.materialize,spec)
            result=dict(official=spec,whole=whole,whole_ancestor=PIN,retained_paid=39175,
                        inherited=len(old),present=len(cur),new_costs=overlay['new_costs']['events'],
                        next_operation=term.get('active_operation'),accepted=term.get('accepted'),
                        physical_copy=str(args.materialize) if args.materialize else None,new_science=0)
    atomic_json(args.out,result)
    print('R805_SEVEN_ANCESTOR_NEXT_OFFICIAL_REOPEN',plain(result),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--artifact',required=True);p.add_argument('--sha',required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--materialize',type=Path)
    verify(p.parse_args())
