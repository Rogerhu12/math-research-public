"""Restore the exact R805 paid namespace while retaining its whole source in the next official capsule."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import tempfile
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import receive,require,space
from r754_ranged_zip import RangedArchive
from r805_complete_six_accepted_disk_limited_checkpoint import SPEC,ID,NEXT,Q,TRIAL,ROOTS
from r827_r829_complete_natural_records import binding,digest,inventory,plain,prefix_equal
from visible_verified_read_only_paid_zip import atomic_json
from r827_restore_verified_disk_limited_trial import smoke


GIB=2**30
HIST='previous-natural/46258927886'
RESERVE='private-empty-seal-reserve.bin'
RESERVE_BYTES=512*2**20
ARCHIVE='source-archive.json'


def filepin(path):
    with path.open('rb') as src:h=hashlib.file_digest(src,'sha256').hexdigest()
    return dict(bytes=path.stat().st_size,sha256=h)


def copy(src,dst,pin):
    dst.parent.mkdir(parents=True,exist_ok=True)
    with dst.open('xb') as f:
        h=hashlib.sha256();n=0
        for b in iter(lambda:src.read(2**20),b''):
            f.write(b);h.update(b);n+=len(b)
    require(dict(bytes=n,sha256=h.hexdigest())==pin,'different complete original '+str(dst))


def small_receipt(spec,pin,name,target):
    archive=target.with_suffix('.zip')
    receipt=receive(spec,archive)
    with ZipFile(archive) as z:
        inventory(z.infolist())
        member,=[e for e in z.infolist() if Path(e.filename).name==name]
        with z.open(member) as src:copy(src,target,pin)
    atomic_json(target.with_suffix('.transport.json'),receipt)
    return json.loads(target.read_bytes())


def prepare(provider,admin,state):
    spec=json.loads(provider.read_bytes());orig=spec['original']
    base=admin/'administrative-input';base.mkdir(parents=True,exist_ok=True)
    require(not state.exists(),'occupied writable science state')
    require(orig['source']==SPEC and orig['whole_source']['bytes']==SPEC['artifact_bytes'] and
            orig['whole_source']['sha256']==SPEC['artifact_sha256'] and orig['whole_zip_sha256_recomputed']
            and plain(orig['fees']['exact_next'])==plain(NEXT) and orig['current_checkpoint']['printed_current_q']==Q
            and orig['current_checkpoint']['pending_trial_q']==TRIAL and orig['current_checkpoint']['matches_exact_accepted_state'],
            'no exact six-accepted on-disk continuation')
    smoke(argparse.Namespace(provider=provider,receipt=base/'verified-original-kernel.json'))
    capsule=small_receipt(spec['capsule_smoke_source'],spec['capsule_smoke_member'],
                          'whole-independent-reread.json',base/'verified-packaging-pilot.json')
    require(capsule['new_from_independent_artifact'] and capsule['original_members']==1848 and
            capsule['original']=={'bytes':49175076,'sha256':'4a87e31bccc4ddad47e1cfe337ead2c9118083617084cc71eaf094c9096216f3'} and
            capsule['member']=='ancestor-source/original-checkpoint.zip' and capsule['new_science']==0,
            'independent official storage and recovery pilot differs')
    src=dict(SPEC,strong_etag=orig['whole_source']['strong_etag'])
    atomic_json(base/ARCHIVE,src)
    meta=base/'all-native-metadata.zip';receipt=receive(spec['metadata_source'],meta)
    atomic_json(base/'metadata-transport.json',receipt)
    state.mkdir();(state/'paid').mkdir()
    hist=state/HIST;hist.mkdir(parents=True)
    with ZipFile(meta) as z:
        inventory(z.infolist())
        entry,=[e for e in z.infolist() if Path(e.filename).name=='complete-r805-sixth-disk-failure-provider.json']
        prefix=entry.filename[:-len('complete-r805-sixth-disk-failure-provider.json')]
        content=z.read(entry)
        require(binding(content)==spec['metadata_member'] and plain(json.loads(content))==plain(orig),
                'different full natural metadata receipt')
        (base/'original-metadata.json').write_bytes(content)
        for name,pin in orig['appendices'].items():
            with z.open(prefix+name) as inp:copy(inp,base/name,pin)
        files=json.loads((base/'all-file-sha256.json').read_bytes())
        headers=json.loads((base/'all-native-paid-headers.json').read_bytes())
        docs={k:p for k,p in files.items() if k.endswith(('.json','.jsonl'))}
        for n,p in docs.items():
            with z.open(prefix+'native/'+n) as inp:copy(inp,state/n,p)
    idx=json.loads((base/'original-member-index.json').read_bytes())
    rawpaid={k:v for k,v in files.items() if k.startswith('paid/')}
    require(set(rawpaid)==set(headers),'different dictionary of original paid names')
    others={k:v for k,v in files.items() if k not in docs and k not in rawpaid}
    room=space(state,sum(v['bytes'] for v in others.values())+30*GIB)
    with RangedArchive(src,authenticated=True) as r,ZipFile(r) as z:
        require(inventory(z.infolist())==idx and r.etag==src['strong_etag'],'different physical original directory')
        for n,pin in others.items():
            with z.open(n) as inp:copy(inp,state/n,pin)
    saved=set();open_here=Counter()
    with (state/'cost.jsonl').open('rb') as f:
        for line in f:
            try:row=json.loads(line)
            except (ValueError,UnicodeError):
                tail=orig['fees']['trailing_incomplete_fee']
                require(tail and binding(line)==tail['bytes'] and not f.read(1),'undocumented journal fragment')
                break
            if row['run']==NEXT['run']:
                label=plain([row['kind'],row['key']])
                if row['event']=='start':open_here[label]+=1
                elif row['event'] in ('saved','failed','deferred'):open_here[label]-=1
            if row['event']!='saved':continue
            n='paid/'+row['file'];canonical=row['kind']+'-'+digest(plain([ID,row['kind'],row['key']]).encode())+'.npz'
            require(n not in saved and row['file']==canonical==headers[n].get('canonical') and
                    rawpaid[n]['bytes']==row['bytes'],'different retained canonical source '+n)
            saved.add(n)
    # The printed physical source had precisely one excess start, in validation.
    # A full filesystem can also have stopped the matching last ledger write.
    outstanding={key:n for key,n in open_here.items() if n}
    target=plain([NEXT['kind'],NEXT['key']])
    require(outstanding=={target:1} and orig['fees']['saved']==35006 and
            orig['fees']['local_start']==6606 and orig['fees']['local_saved']==6605 and
            orig['fees']['reported_vs_written']=={'start':{},'saved':{}} and
            not orig['fees']['trailing_incomplete_fee'] and not orig['fees']['unrecorded'],
            'The native fee history has a different open scientific operation')
    require(len(saved)==orig['fees']['saved'] and set(rawpaid)-saved==set(orig['fees']['unrecorded']),
            'different original ledger prefix or unrecorded names')
    unsafe=set(rawpaid)-saved
    # A complete canonical orphan can be reused under its real name. A partial .part or unmatched payload
    # is retained inside the inherited ZIP and this full hash inventory; never expose it as a saved unit.
    good={n for n in unsafe if headers[n].get('canonical')==Path(n).name}
    require(good==set(orig['fees']['unrecorded_complete_canonical']),'different native orphan disposition')
    active=sorted(saved|good)
    promoted={}
    for n in sorted(unsafe-good):
        canonical=headers[n].get('canonical')
        if canonical is None:continue
        require(Path(canonical).name==canonical and canonical.endswith('.npz'),'unsafe staged semantic name')
        dst='paid/'+canonical
        if dst in saved or dst in good:continue
        if dst in promoted:
            require(rawpaid[promoted[dst]]==rawpaid[n],'two distinct complete staged values have the same semantic key')
        else:promoted[dst]=n
    if promoted:
        space(state,sum(rawpaid[n]['bytes'] for n in promoted.values())+24*GIB)
        with RangedArchive(src,authenticated=True) as reader,ZipFile(reader) as zipped:
            for dst,n in promoted.items():
                with zipped.open(n) as inp:copy(inp,state/dst,rawpaid[n])
    require(orig['fees']['unpaid_member'] not in saved,'the next trial was previously recorded as complete')
    lower=admin/'prior-native';(lower/'paid').mkdir(parents=True)
    atomic_json(lower/'staged-member-sha256.json',{n:[rawpaid[n]['bytes'],rawpaid[n]['sha256']] for n in active})
    for n in active:(state/n).symlink_to((lower/n).absolute())
    st=json.loads((state/'continuation.json').read_bytes());inp=json.loads((state/'input-identity.json').read_bytes())
    require(digest(plain(inp).encode())==ID and st['accepted']==st['iteration']==6 and
            digest(struct.pack('<3250d',*st['q']))==Q['sha256'] and st['current']['q']==Q,'original q or scientific input differs')
    for name,root in [('R791','r805-original-r791'),('R796','r805-original-r796')]:
        require(filepin(Path(root)/'completed-provider-receipt.json')['sha256']==inp['settings']['receipts'][name],
                'different original donor '+name)
    for name,h in inp['sha256'].items():
        require(Path(name).name==name and filepin(Path(__file__).parent/name)['sha256']==h,'different scientific source '+name)
    for n in orig['previous_journal_prefixes']:prefix_equal(state/n,state/'cost.jsonl')
    for n in ROOTS:
        if (state/n).exists():shutil.copyfile(state/n,hist/n)
    torn=orig['fees']['trailing_incomplete_fee']
    if torn:
        with (state/'cost.jsonl').open('rb+') as fp:
            fp.seek(-torn['bytes']['bytes'],os.SEEK_END);offset=fp.tell();rest=fp.read()
            require(binding(rest)==torn['bytes'] and not rest.endswith(b'\n'),'different frozen incomplete journal suffix')
            fp.truncate(offset)
    atomic_json(hist/'all-original-member-hashes.json',{k:[v['bytes'],v['sha256']] for k,v in files.items()})
    atomic_json(base/'active-and-quarantined.json',dict(active=active,quarantined=sorted(unsafe-good),
               recorded_saved=len(saved),original_completed_orphans=sorted(good),promoted_complete_stages=promoted,first_unpaid=NEXT))
    atomic_json(base/'actual-space.json',dict(**room,measured_after=shutil.disk_usage(state).free,
                two_native_cache_targets=2*GIB,scientific_growth_target=24*GIB,old_full_zip_on_disk=0))
    # Copy the remaining original receipts under fresh paths while the writable root remains separate.
    shutil.copytree(base,hist/'receipt',copy_function=os.link)
    # This synthetic reserve belongs only to packaging. No scientific data are removed.
    with (admin/RESERVE).open('xb') as reserve:
        os.posix_fallocate(reserve.fileno(),0,RESERVE_BYTES)
        os.fsync(reserve.fileno())


def seal(admin,state,bundle):
    base=admin/'administrative-input'
    files=json.loads((base/'all-file-sha256.json').read_bytes())
    listed=json.loads((base/'active-and-quarantined.json').read_bytes())
    old=set(listed['active']);quarantine=set(listed['quarantined']);inherited={};current={}
    archive=base/ARCHIVE;current_root=bundle/'current';current_root.mkdir(parents=True,exist_ok=False)
    for d,dirs,names in os.walk(state,followlinks=False):
        folder=Path(d)
        require(all(not (folder/n).is_symlink() for n in dirs),'unexpected state-directory alias')
        for name in names:
            path=folder/name;rel=path.relative_to(state).as_posix()
            if path.is_symlink():
                require(rel in old and os.readlink(path)==str((admin/'prior-native'/rel).absolute()),
                        'unknown inherited native link '+rel)
                inherited[rel]=files[rel];continue
            require(path.is_file(),'invalid new native file '+rel)
            pin=filepin(path)
            if rel in old:require(pin==files[rel],'an immutable previous paid file was replaced '+rel)
            if files.get(rel)==pin:inherited[rel]=pin;continue
            dst=current_root/rel;dst.parent.mkdir(parents=True,exist_ok=True);os.link(path,dst);current[rel]=pin
    oldcost=state/HIST/'cost.jsonl'
    checkpoint=json.loads((base/'original-metadata.json').read_bytes())
    torn=checkpoint['fees']['trailing_incomplete_fee']
    limit=oldcost.stat().st_size-(torn['bytes']['bytes'] if torn else 0)
    runs=Counter();first_new=None
    with oldcost.open('rb') as prev,(state/'cost.jsonl').open('rb') as curr:
        while limit:
            part=prev.read(min(2**20,limit));require(part and curr.read(len(part))==part,'historical paid fee prefix changed')
            limit-=len(part)
        for line in curr:
            try:row=json.loads(line)
            except (UnicodeError,ValueError):
                require(not line.endswith(b'\n') and not curr.read(1),'invalid interior new cost record')
                break
            runs[row['event']]+=1
            if row['event']=='start':
                name='paid/'+row['kind']+'-'+digest(plain([ID,row['kind'],row['key']]).encode())+'.npz'
                require(name not in old and name not in listed['promoted_complete_stages'],'duplicate charge for an inherited object '+name)
                if first_new is None:first_new=row
    has_frontier=checkpoint['fees']['unpaid_member'] in old or checkpoint['fees']['unpaid_member'] in listed['promoted_complete_stages']
    if first_new is not None and not has_frontier:
        require(plain([first_new['kind'],first_new['key']])==plain([NEXT['kind'],NEXT['key']]),
                'a different scientific charge appeared first')
    require(old<=set(inherited) and set(files)<=set(inherited)|set(current)|quarantine,
            'an original native member disappeared from the capsule')
    source=json.loads(archive.read_bytes())
    manifest=dict(schema='whole-ancestor-and-native-current-1',ancestor_archive=dict(bytes=source['artifact_bytes'],
                   sha256=source['artifact_sha256']),inherited_files=inherited,current_files=current,
                   original_quarantine={n:files[n] for n in sorted(quarantine)},original_source=source,
                   original_current_q=Q,original_next=NEXT,first_new_start=first_new,new_journal_counts=dict(runs))
    atomic_json(bundle/'checkpoint-map.json',manifest)


def retain_after_audit_error(admin,state,bundle,reason):
    """Preserve every surviving byte and mark any broken administrative assumption."""
    base=admin/'administrative-input'
    source=json.loads((base/ARCHIVE).read_bytes())
    files=json.loads((base/'all-file-sha256.json').read_bytes())
    original=set(json.loads((base/'active-and-quarantined.json').read_bytes())['active'])
    cur={};inherited={};aliases={};missing=[]
    root=bundle/'current';root.mkdir(exist_ok=True,parents=True)
    for d,dirs,names in os.walk(state,followlinks=False):
        folder=Path(d)
        for name in dirs+names:
            path=folder/name;n=path.relative_to(state).as_posix()
            if path.is_symlink():
                aliases[n]=os.readlink(path)
                if n in original and aliases[n]==str((admin/'prior-native'/n).absolute()):inherited[n]=files[n]
            elif path.is_file():
                pin=filepin(path)
                if files.get(n)==pin:inherited[n]=pin;continue
                dst=root/n;dst.parent.mkdir(parents=True,exist_ok=True)
                if dst.exists():require(os.path.samefile(dst,path),'conflicting temporary capsule member '+n)
                else:os.link(path,dst)
                cur[n]=pin
    missing=sorted(set(files)-set(inherited)-set(cur))
    atomic_json(bundle/'checkpoint-map.json',dict(schema='whole-ancestor-and-native-current-1',
        audit_passed=False,original_audit_error=reason,ancestor_archive=dict(bytes=source['artifact_bytes'],
        sha256=source['artifact_sha256']),original_source=source,original_next=NEXT,original_current_q=Q,
        inherited_files=inherited,current_files=cur,original_paths_accessible_only_in_whole_ancestor=missing,
        literal_native_links=aliases))


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','seal'])
    p.add_argument('--provider',type=Path);p.add_argument('--admin',type=Path,required=True)
    p.add_argument('--state',type=Path,required=True);p.add_argument('--bundle',type=Path)
    args=p.parse_args()
    if args.mode=='prepare':prepare(args.provider,args.admin,args.state)
    else:
        try:seal(args.admin,args.state,args.bundle)
        except Exception as exc:
            retain_after_audit_error(args.admin,args.state,args.bundle,repr(exc))
            print('R805_NATIVE_AUDIT_FAILED_PRESERVING_ORIGINAL_AND_NEW',repr(exc),flush=True)


if __name__=='__main__':main()
