"""Reopen the newly issued R805 capsule by itself and optionally rehydrate its three physical roots."""
import argparse
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import space
from r754_ranged_zip import RangedArchive
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r805_eight_accepted_whole_phase_change_native_metadata import SPEC,ID,PROVIDER,ROOTS,HIST as OLD_HIST
from r805_independently_reopen_complete_seven_parent_overlay import available
from r805_restore_and_seal_eight_accepted_material_phases import HIST
from r805_restore_and_seal_six_accepted_checkpoint import copy
from r827_complete_disk_failure_native_checkpoint import original_paid_header
from r827_r829_complete_natural_records import binding,check,inventory,plain
from visible_independent_nested_checkpoint_capsule import ROOT,NestedArchive,safe
from visible_verified_read_only_paid_zip import atomic_json


def extract(z,n,dest,pin):
    with z.open(n) as f:copy(f,dest,pin)


def merged(m):
    old,cur=m['inherited_files'],m['current_files'];safe([*old,*cur])
    check(not set(old)&set(cur),'overlapping logical native paths')
    return {**old,**cur}


def peel(z,m,remaining,state):
    """Restore this ZIP's still-needed physical paths before descending to the indicated immutable parent."""
    cur=m['current_files'];old=m['inherited_files']
    for e in sorted(z.infolist(),key=lambda e:e.header_offset):
        if e.is_dir() or not e.filename.startswith('current/'):continue
        n=e.filename.removeprefix('current/')
        if n not in remaining:continue
        pin=remaining.pop(n)
        check(cur.get(n)==pin,'different physical overlay pin '+n)
        extract(z,e.filename,state/n,pin)
    check(all(old.get(n)==v for n,v in remaining.items()),'unresolved path absent from logical parent')


def deep_restore(stage,parent,outermap,prev,hashes):
    state=stage/'r805-paid-state'
    remaining=dict(outermap['inherited_files'])
    second=stage/'seven-original.zip';first=stage/'six-original.zip';cart=stage/'cartesian-original.zip'
    with ZipFile(parent) as z:
        inventory(z.infolist())
        check(json.loads(z.read('checkpoint-map.json'))==prev,'different paid-eight native map')
        peel(z,prev,remaining,state)
        extract(z,ROOT,second,prev['ancestor_archive'])
    parent.unlink()
    with ZipFile(second) as z:
        inventory(z.infolist());m=json.loads(z.read('checkpoint-map.json'))
        check(m['schema']=='whole-ancestor-and-native-current-1','different seven-accepted source overlay')
        peel(z,m,remaining,state)
        extract(z,ROOT,first,m['ancestor_archive'])
        for role in ('r791','r796'):
            base='external-donors/'+role+'/'
            folder=stage/('r805-original-'+role)
            name=base+'official-source.json'
            data=z.read(name);check(binding(data)==hashes[name],'different authoritative embedded donor '+role)
            src=json.loads(data)
            capsule=base+'archive/original-checkpoint.zip'
            pin=dict(bytes=src['artifact_bytes'],sha256=src['artifact_sha256'])
            check(hashes[capsule]==pin and z.getinfo(capsule).file_size==pin['bytes'],'different physical donor pin')
            if role=='r796':extract(z,capsule,cart,pin)
            else:
                with z.open(capsule) as f:check(hashlib.file_digest(f,'sha256').hexdigest()==pin['sha256'],'different physical R791 donor')
            prefix=base+'received-documents/'
            for e in z.infolist():
                if not e.is_dir() and e.filename.startswith(prefix):
                    extract(z,e.filename,folder/e.filename[len(prefix):],hashes[e.filename])
    second.unlink()
    with ZipFile(first) as z:
        inventory(z.infolist())
        for e in sorted(z.infolist(),key=lambda e:e.header_offset):
            if e.filename in remaining:extract(z,e.filename,state/e.filename,remaining.pop(e.filename))
    check(not remaining,'unreconstructed original native path')
    first.unlink()
    with ZipFile(cart) as z:
        inventory(z.infolist());folder=stage/'r805-original-r796'
        required={n:dict(bytes=a,sha256=b) for n,(a,b) in json.loads((folder/'staged-member-sha256.json').read_bytes()).items() if n.startswith('paid/')}
        for e in sorted(z.infolist(),key=lambda e:e.header_offset):
            if e.filename in required:extract(z,e.filename,folder/e.filename,required.pop(e.filename))
        check(not required,'unreconstructed Cartesian donor')
    cart.unlink()
    entry=json.loads((state/'input-identity.json').read_bytes())
    check(hashlib.sha256(plain(entry).encode()).hexdigest()==ID,'incorrect rehydrated input')
    for role,sub in [('R791','r805-original-r791'),('R796','r805-original-r796')]:
        with (stage/sub/'completed-provider-receipt.json').open('rb') as f:
            check(hashlib.file_digest(f,'sha256').hexdigest()==entry['settings']['receipts'][role],
                  'different rehydrated physical donor '+role)


def verify(args):
    meta=available(args.artifact);sha=args.sha.removeprefix('sha256:')
    check(meta['id']==int(args.artifact) and meta['digest']=='sha256:'+sha and not meta['expired'],'different new official artifact')
    spec=dict(artifact_id=meta['id'],artifact_bytes=meta['size_in_bytes'],artifact_sha256=sha,
              run_id=meta['workflow_run']['id'],head_sha=meta['workflow_run']['head_sha'])
    bound=dict(bytes=SPEC['artifact_bytes'],sha256=SPEC['artifact_sha256'])
    with ExitStack() as stack:
        rr=stack.enter_context(RangedArchive(spec,authenticated=True));zz=stack.enter_context(ZipFile(rr))
        idx=inventory(zz.infolist());spec['strong_etag']=rr.etag
        new=json.loads(zz.read('checkpoint-map.json'));allfiles=merged(new)
        old,cur=new['inherited_files'],new['current_files']
        check(new['schema']=='complete-capsule-logical-overlay-3' and new['ancestor_source']['artifact_id']==SPEC['artifact_id']
              and new['ancestor_archive']==bound and new['ancestor_member']==ROOT and new['input_identity']==ID
              and new['retained_paid']==40045 and {e.filename for e in zz.infolist() if not e.is_dir()}==
              {ROOT,'checkpoint-map.json'}|{'current/'+n for n in cur},'unexpected layout or missing source')
        stage=None;parent=None;seekable=None
        if args.materialize:
            check(not args.materialize.exists(),'materialization destination exists')
            stage=args.materialize.with_name(args.materialize.name+'.restoring');stage.mkdir(parents=True,exist_ok=False)
            parent=stage/'eight-original.zip'
            # Upper bound while descending: one complete ancestor plus one extracted child, both no larger
            # than the eight-state archive. Allow two additional ancestor sizes for the two external donor roots.
            space(stage,4*bound['bytes']+sum(v['bytes'] for v in allfiles.values())+2**31)
        scratch=Path(stack.enter_context(TemporaryDirectory(dir=args.out.parent)))
        observed={};newheads={}
        with OrderedOriginal(spec) as ordered,ZipFile(ordered) as z:
            entries=z.infolist();ordered.ordered()
            for e in sorted(entries,key=lambda e:e.header_offset):
                if e.is_dir():continue
                if e.filename==ROOT:
                    if stage:extract(z,ROOT,parent,bound)
                    else:seekable=stack.enter_context(NestedArchive(rr,ordered,e,bound))
                    continue
                if e.filename=='checkpoint-map.json':
                    check(json.loads(z.read(e))==new,'different ordered map');continue
                n=e.filename.removeprefix('current/');sig=cur[n]
                check(e.file_size==sig['bytes'],'different new payload size')
                if stage or n.startswith('paid/'):
                    dst=stage/'r805-paid-state'/n if stage else scratch/'one.npz'
                    extract(z,e.filename,dst,sig)
                    if n.startswith('paid/'):
                        head=original_paid_header(dst,ID);check(n=='paid/'+head['canonical'],'different new native semantics')
                        newheads[n]=head
                    if not stage:dst.unlink()
                else:
                    with z.open(e) as f:check(hashlib.file_digest(f,'sha256').hexdigest()==sig['sha256'],'different new payload')
                observed[n]=sig
            whole=ordered.verify()
        check(observed==cur and whole['sha256']==sha and whole['bytes']==spec['artifact_bytes'],'incomplete sole official pass')
        # Both new and old metadata below come only from this newly issued official archive.
        oldzip=stack.enter_context(ZipFile(parent if stage else seekable))
        inventory(oldzip.infolist());prev=json.loads(oldzip.read('checkpoint-map.json'));oldfiles=merged(prev)
        check(prev['schema']=='complete-capsule-logical-overlay-2' and set(oldfiles)<=set(allfiles)
              and all(oldfiles.get(n)==pin for n,pin in old.items()),'different eight-accepted physical history')
        h=HIST+'/receipt/'
        def newdoc(n):
            check(n in cur,'missing new receipt '+n)
            return zz.read('current/'+n)
        rep=newdoc(h+PROVIDER);check(binding(rep)==new['source_independent_provider'],'different eight-accepted provider')
        p=json.loads(rep);oldheads=json.loads(newdoc(h+'all-paid-native-headers.json'))
        check(p['source']==SPEC and p['accepted']==8 and p['total_paid']==len(oldheads)==40045 and
              new['original_next']==p['exact_next'] and new['original_q']==p['previous_phase_q']
              and set(oldheads)<={n for n in old if n.startswith('paid/')}
              and set(newheads)==set(new['new_costs']['saved']) and set(oldheads).isdisjoint(newheads),
              'different source or current paid inventory')
        check(binding(newdoc(h+'all-paid-native-headers.json'))==p['appendices']['all-paid-native-headers.json']
              and binding(newdoc(h+'logical-file-hashes.json'))==p['appendices']['logical-file-hashes.json']
              and json.loads(newdoc(h+'logical-file-hashes.json'))==oldfiles,'incorrect old logical tree')
        for n,pin in p['native_roots'].items():check(binding(newdoc(HIST+'/'+n))==pin,'different preserved source root '+n)
        def rootdoc(n):
            if n in cur:return newdoc(n)
            check(n in prev['current_files'],'latest endpoint not present at expected physical level')
            return oldzip.read('current/'+n)
        term=json.loads(rootdoc('terminal.json'))
        check(term['input_identity']==ID and term['accepted']>=8,'different newest terminal')
        outer=OLD_HIST+'receipt/outer-member-hashes.json'
        pins=oldzip.read('current/'+outer)
        check(binding(pins)==oldfiles[outer],'different authenticated deeper member list')
        if stage:
            oldzip.close()
            deep_restore(stage,parent,new,prev,json.loads(pins))
            atomic_json(stage/'one-official-materialization.json',dict(source=spec,whole=whole,logical_paths=len(allfiles)))
            stage.rename(args.materialize)
        result=dict(official=spec,whole=whole,complete_parent=bound,retained_paid=len(oldheads),new_paid=len(newheads),
            inherited_paths=len(old),current_paths=len(cur),logical_paths=len(allfiles),native_run=term['run'],
            accepted=term['accepted'],current=term['current'],exact_next=term['active_operation'],
            new_cost_events=new['new_costs']['events'],physical_copy=str(args.materialize) if stage else None,
            current_root_pins={k:allfiles[k] for k in ROOTS},new_science=0)
    atomic_json(args.out,result)
    print('R805_EIGHT_ANCESTOR_NEXT_OFFICIAL_REOPEN '+plain(result),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--artifact',required=True);cli.add_argument('--sha',required=True)
    cli.add_argument('--out',type=Path,required=True);cli.add_argument('--materialize',type=Path)
    a=cli.parse_args();a.out.parent.mkdir(exist_ok=True,parents=True);verify(a)
