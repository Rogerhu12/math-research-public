"""Prepare and seal the actual phase-.85 R805 state, retaining both original immutable donors."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import receive,space
from r754_ranged_zip import RangedArchive
from r805_eight_accepted_whole_phase_change_native_metadata import SPEC,TERM,REQ,REOPEN,PROVIDER,ID,HIST as OLD_HIST,ROOTS,fname
from r805_restore_and_seal_six_accepted_checkpoint import copy,filepin,RESERVE,RESERVE_BYTES,GIB
from r827_complete_disk_failure_native_checkpoint import original_paid_header
from r827_r829_complete_natural_records import binding,check,inventory,plain,prefix_equal
from visible_independent_nested_checkpoint_capsule import ROOT,safe
from visible_verified_read_only_paid_zip import atomic_json

HIST='previous-natural/46285375471'
SUMMARY='topics/visible-flex-new-mechanism/computations/r805-actual131-eight-accepted-complete-original-metadata-20261129.json'


def load(path):
    return json.loads(path.read_bytes())


def archive_copy(z,n,dst,pin):
    with z.open(n) as stream:copy(stream,dst,pin)


def source_files(z,src,origin,stage,files,heads):
    """Read the requested physical members in ZIP order and verify their complete native identities."""
    if not files:return
    desired={origin+n:n for n in files}
    for e in sorted(z.infolist(),key=lambda e:e.header_offset):
        n=desired.pop(e.filename,None)
        if n is None:continue
        archive_copy(z,e.filename,stage/n,files[n])
        if n in heads:check(original_paid_header(stage/n,ID)==heads[n],'different physical NPZ '+n)
    check(not desired,'missing actual members in '+str(src['artifact_id']))


def prepare(provider,stage,admin):
    cfg=load(provider)
    check(cfg['original']==SPEC and cfg['metadata_summary']['path']==SUMMARY and not stage.exists(),
          'different science source or existing writable scientific root')
    stage.mkdir();(stage/'paid').mkdir()
    base=admin/'administrative-input';base.mkdir(parents=True,exist_ok=True)
    meta=base/'actual-eight-accepted-metadata.zip'
    report=receive(cfg['metadata_source'],meta)
    atomic_json(base/'receive-eight-accepted-metadata.json',report)
    summary=load(Path(SUMMARY))
    check(filepin(Path(SUMMARY))=={k:cfg['metadata_summary'][k] for k in ('bytes','sha256')} and
          summary['provider_member']==cfg['metadata_member'] and summary['source']==SPEC,'different original metadata endpoint')
    with ZipFile(meta) as z:
        inventory(z.infolist());e,=[e for e in z.infolist() if Path(e.filename).name==PROVIDER]
        prefix=e.filename[:-len(PROVIDER)]
        archive_copy(z,e.filename,base/PROVIDER,cfg['metadata_member']);p=load(base/PROVIDER)
        check(p['source']==SPEC and p['source_request']==filepin(REQ) and p['endpoint']==filepin(TERM)
              and p['independent_whole_report']==filepin(REOPEN) and p['authenticated_previous_whole']==load(REOPEN)['whole']
              and p['new_science']==p['old_logs_read']==0 and p['accepted']==8 and p['current'] is None and p['phase_index']==1
              and [p[k] for k in ('retained_paid','new_paid','total_paid','inherited_logical_paths','current_physical_paths')]==[39175,870,40045,39257,902]
              and p['exact_next']==load(TERM)['active_operation']==summary['exact_next'],'different whole-eight source')
        for n,pin in p['appendices'].items():archive_copy(z,prefix+n,base/n,pin)
        archive_copy(z,prefix+'checkpoint-map.json',base/'previous-map.json',p['manifest'])
        m=load(base/'previous-map.json');old,cur=m['inherited_files'],m['current_files']
        files=load(base/'logical-file-hashes.json');heads=load(base/'all-paid-native-headers.json');safe(files)
        check(not(set(old)&set(cur)) and files=={**old,**cur} and set(heads)=={n for n in files if n.startswith('paid/')},
              'different complete logical map or native set')
        cache=OLD_HIST+'receipt/'
        doc=cache+'previous-map.json'
        # The immediately prior state stored its own complete previous map and compact, including exact documents.
        for n,pin in cur.items():
            if not n.startswith('paid/'):archive_copy(z,prefix+'current/'+n,stage/n,pin)
    prev=load(stage/doc);low=prev['inherited_files'];mid=prev['current_files']
    lower_source=prev['original_source'];middle_source=m['ancestor_source']
    whole=load(REOPEN)['official']
    check(whole['artifact_sha256']==SPEC['artifact_sha256'] and whole['strong_etag']==p['range_reads']['strong_etag']
          and m['ancestor_archive']==load(REOPEN)['whole_ancestor']
          and all(n in low or n in mid for n in old)
          and all((low[n] if n in low else mid[n])==pin for n,pin in old.items()),'different nested source maps')
    atomic_json(base/'whole-previous.json',whole);atomic_json(base/'source-archive.json',lower_source)
    lower_paid={n:v for n,v in old.items() if n in low and n.startswith('paid/')}
    middle_paid={n:v for n,v in old.items() if n in mid and n.startswith('paid/')}
    fresh={n:v for n,v in cur.items() if n.startswith('paid/')}
    check([len(a) for a in (lower_paid,middle_paid,fresh)]==[35006,4169,870],'different native physical generations')
    space(stage,sum(v['bytes'] for n,v in files.items() if n not in lower_paid and not (stage/n).exists())+26*GIB)
    oldmeta=stage/(cache+'original-metadata.zip')
    with ZipFile(oldmeta) as z:
        inventory(z.infolist())
        marker='complete-r805-seven-accepted-independent-provider.json'
        e,=[e for e in z.infolist() if Path(e.filename).name==marker]
        pre=e.filename[:-len(marker)]
        check(binding(z.read(e))==p['historical_provider'],'different inherited paid-seven administration')
        docs={n for n in old if n.endswith(('.json','.jsonl'))}
        for n in docs:
            src='outer-documents/current/' if n in mid else 'inherited-documents/'
            archive_copy(z,pre+src+n,stage/n,old[n])
    extra_low={n:v for n,v in old.items() if n in low and n not in lower_paid and n not in docs}
    extra_mid={n:v for n,v in old.items() if n in mid and n not in docs}
    sources=[(lower_source,'',extra_low),(middle_source,'current/',extra_mid),(whole,'current/',fresh)];rf=[]
    for src,origin,selection in sources:
        with RangedArchive(src,authenticated=True) as r,ZipFile(r) as z:
            directory=inventory(z.infolist())
            check(r.etag==src['strong_etag'],'different original archive version')
            if src==whole:
                check(directory==load(base/'outer-directory.json') and binding(z.read('checkpoint-map.json'))==p['manifest'],
                      'different latest physical inventory')
            elif src==middle_source:
                check(binding(z.read('checkpoint-map.json'))==filepin(stage/doc),'different prior generation map')
            source_files(z,src,origin,stage,selection,heads)
            rf.append(dict(source=src,requested_members=len(selection),directory_members=len(directory),
                           range_requests=r.ranges,physical_bytes=r.bytes_received))
    lower=admin/'prior-native';(lower/'paid').mkdir(parents=True,exist_ok=False)
    atomic_json(lower/'staged-member-sha256.json',{n:[v['bytes'],v['sha256']] for n,v in lower_paid.items()})
    for n in lower_paid:(stage/n).symlink_to((lower/n).absolute())
    st=load(stage/'continuation.json');term=load(stage/'terminal.json');inp=load(stage/'input-identity.json')
    check((stage/'terminal.json').read_bytes()==TERM.read_bytes() and
          all(filepin(stage/n)==v for n,v in p['native_roots'].items()) and st['accepted']==term['accepted']==8
          and st['current'] is None and st['index']==term['phase_index']==1 and st['records']==term['records']
          and st['records'][0]['q']==p['previous_phase_q'] and p['previous_phase_q']['sha256']==
          hashlib.sha256(struct.pack('<3250d',*st['q'])).hexdigest() and not st['warm']
          and hashlib.sha256(plain(inp).encode()).hexdigest()==ID,'different actual native science')
    for role,folder in [('R791','r805-original-r791'),('R796','r805-original-r796')]:
        check(filepin(Path(folder)/'completed-provider-receipt.json')['sha256']==inp['settings']['receipts'][role],
              'different actual physical donor '+role)
    for n,h in inp['sha256'].items():
        check(Path(n).name==n and filepin(Path(__file__).parent/n)['sha256']==h,'different original scientific source '+n)
    for f in stage.glob('previous-natural/*/cost.jsonl'):prefix_equal(f,stage/'cost.jsonl')
    key=p['exact_next']
    check(fname(key['kind'],key['key']) not in files and key['key'][3]!=p['previous_phase_q'],
          'different unchosen phase-.85 trial or paid frontier')
    hist=stage/HIST;hist.mkdir(parents=True,exist_ok=False)
    for n in ROOTS:shutil.copyfile(stage/n,hist/n)
    shutil.copyfile(provider,base/'actual-source-provider.json')
    shutil.copyfile(Path(SUMMARY),base/'published-eight-accepted-summary.json')
    atomic_json(base/'physical-read-report.json',dict(sources=rf,previous_independent_whole=p['authenticated_previous_whole'],
               headers_checked_after_previous_generation=4169+870,immutable_native_names=len(lower_paid),
               exact_next=key,parent_accepted=8,current=None,scientific_units=0))
    shutil.copytree(base,hist/'receipt',copy_function=os.link)
    with (admin/RESERVE).open('xb') as f:os.posix_fallocate(f.fileno(),0,RESERVE_BYTES);os.fsync(f.fileno())


def seal(state,admin,bundle):
    base=admin/'administrative-input';p=load(base/PROVIDER)
    files=load(base/'logical-file-hashes.json');oldheads=load(base/'all-paid-native-headers.json')
    old={};new={};folder=bundle/'current';folder.mkdir(parents=True,exist_ok=False)
    for here,dirs,names in os.walk(state,followlinks=False):
        root=Path(here)
        check(all(not (root/n).is_symlink() for n in dirs),'aliased native directory')
        for name in names:
            path=root/name;n=path.relative_to(state).as_posix()
            if path.is_symlink():
                check(n in oldheads and os.readlink(path)==str((admin/'prior-native'/n).absolute()),'unknown archive alias '+n)
                old[n]=files[n];continue
            check(path.is_file(),'nonregular native payload '+n)
            sig=filepin(path)
            if sig==files.get(n):old[n]=sig;continue
            dst=folder/n;dst.parent.mkdir(parents=True,exist_ok=True);os.link(path,dst);new[n]=sig
    check(set(oldheads)<=set(old) and set(files)<=set(old)|set(new),'lost inherited logical member')
    prior=state/HIST/'cost.jsonl';cost=state/'cost.jsonl';prefix_equal(prior,cost)
    first=None;counts=Counter();finished=set();target=p['exact_next']
    with cost.open('rb') as f:
        f.seek(prior.stat().st_size)
        for raw in f:
            row=json.loads(raw);ev=row['event'];counts[ev]+=1
            n=fname(row['kind'],row['key'])
            if ev=='start':
                check(n not in oldheads,'duplicate old scientific charge')
                if first is None:
                    check(plain([row['kind'],row['key']])==plain([target['kind'],target['key']]),'wrong first unpaid unit')
                    first=row
            if ev=='saved':
                check(n not in oldheads and n not in finished and n=='paid/'+row['file'] and
                      n in new and new[n]['bytes']==row['bytes'],'duplicate, missing or renamed fresh native unit')
                finished.add(n)
    src=load(base/'whole-previous.json')
    atomic_json(bundle/'checkpoint-map.json',dict(schema='complete-capsule-logical-overlay-3',ancestor_source=src,
        ancestor_archive=dict(bytes=src['artifact_bytes'],sha256=src['artifact_sha256']),ancestor_member=ROOT,
        input_identity=ID,original_q=p['previous_phase_q'],original_next=target,retained_paid=len(oldheads),
        inherited_files=old,current_files=new,new_costs=dict(events=dict(counts),first=first,saved=sorted(finished)),
        source_independent_provider=filepin(base/PROVIDER),prior_complete_deep_reopen=filepin(REOPEN),
        two_independent_external_archives_in_ancestor=True))


if __name__=='__main__':
    cli=argparse.ArgumentParser();cli.add_argument('mode',choices=['prepare','seal'])
    for k in ('state','admin','bundle','provider'):cli.add_argument('--'+k,type=Path)
    a=cli.parse_args()
    if a.mode=='prepare':prepare(a.provider,a.state,a.admin)
    else:seal(a.state,a.admin,a.bundle)
