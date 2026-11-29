"""Recover the complete paid-seven state, its two immutable donor namespaces and every old fee."""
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
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r805_read_entire_seven_accepted_independent_capsule import SPEC,REQ,TERM,ID,NEXT,Q,ROOTS,fname
from r805_restore_and_seal_six_accepted_checkpoint import copy,filepin,RESERVE,RESERVE_BYTES,GIB
from r827_complete_disk_failure_native_checkpoint import original_paid_header
from r827_r829_complete_natural_records import binding,check,inventory,plain,prefix_equal
from visible_independent_nested_checkpoint_capsule import ROOT,safe
from visible_verified_read_only_paid_zip import atomic_json


HIST='previous-natural/46275592216'
META=dict(run_id=46281426927,job_id=141404284747,head_sha='56173670808b85b51af8d7ae4c9747ae5acc5ee8',
          naturally_completed_at='2026-11-29T16:07:11Z',expected_conclusion='success',
          artifact_id=15318507397,artifact_bytes=52224551,
          artifact_sha256='b30e5f5355adcf2c4aaa8672ea9bc8aedbd8eed1a2e180c1a7a1d09cb53f2c34')
SUMMARY='topics/visible-flex-new-mechanism/computations/r805-actual121-independent-whole-capsule-paid7-metadata-20261129.json'
PROVIDER='complete-r805-seven-accepted-independent-provider.json'


def load(path):
    return json.loads(path.read_bytes())


def prepare(state,admin):
    check(not state.exists(),'writable native root already exists')
    base=admin/'administrative-input';base.mkdir(exist_ok=True,parents=True)
    complete=Path(SUMMARY).read_bytes()
    check(binding(complete)==dict(bytes=2433,sha256='d6a7c05d3134f6b3824d6ca6879ee8c5fd815ef2521c37c7ce1ee871c63105cc'),
          'published independent endpoint differs')
    summary=json.loads(complete)
    metadata=base/'original-metadata.zip'
    atomic_json(base/'receive-actual-metadata.json',receive(META,metadata))
    state.mkdir();(state/'paid').mkdir()
    with ZipFile(metadata) as z:
        inventory(z.infolist())
        member,=[e for e in z.infolist() if Path(e.filename).name==PROVIDER]
        prefix=member.filename[:-len(PROVIDER)]
        with z.open(member) as inp:copy(inp,base/PROVIDER,summary['provider_member'])
        p=load(base/PROVIDER)
        check(p['source']==SPEC and p['source_request']==binding(Path(REQ).read_bytes()) and p['printed']==binding(Path(TERM).read_bytes())
              and p['accepted']==7 and p['all_paid']==39175 and p['old_paid']==35006 and p['new_paid']==4169
              and p['whole']==summary['whole'] and p['whole_zip_sha256_recomputed'] and p['original_q']==Q
              and plain(p['exact_next'])==plain(NEXT) and p['all_files']==summary['appendices']
              and p['whole']['sha256']==SPEC['artifact_sha256'] and p['new_science']==p['old_logs_read']==0,
              'independent full archive receipt differs from the actual source')
        for n,pin in p['all_files'].items():
            with z.open(prefix+n) as inp:copy(inp,base/n,pin)
        files=load(base/'logical-file-hashes.json');heads=load(base/'all-paid-native-headers.json')
        safe(files)
        spec=dict(SPEC,strong_etag=p['whole']['strong_etag'])
        atomic_json(base/'whole-previous.json',spec)
        with RangedArchive(spec,authenticated=True) as ranged,ZipFile(ranged) as parent:
            check(inventory(parent.infolist())==load(base/'outer-directory.json') and ranged.etag==spec['strong_etag'],
                  'parent physical directory or ETag changed')
            manifest=parent.read('checkpoint-map.json')
        check(binding(manifest)==load(base/'outer-member-hashes.json')['checkpoint-map.json'],'different original logical map')
        (base/'previous-map.json').write_bytes(manifest)
        rows=json.loads(manifest);old,cur=rows['inherited_files'],rows['current_files']
        check(not set(old)&set(cur) and {**old,**cur}==files and not rows['original_quarantine']
              and rows.get('audit_passed',True),'incomplete or nonunique previous logical map')
        oldsource=rows['original_source'];atomic_json(base/'source-archive.json',oldsource)
        docs={k for k in files if k.endswith(('.json','.jsonl'))}
        for n in docs:
            key=('outer-documents/current/' if n in cur else 'inherited-documents/')+n
            with z.open(prefix+key) as inp:copy(inp,state/n,files[n])
    oldpaid={n:v for n,v in old.items() if n.startswith('paid/')}
    newpaid={n:v for n,v in cur.items() if n.startswith('paid/')}
    check(len(oldpaid)==35006 and len(newpaid)==4169 and set(heads)==set(oldpaid)|set(newpaid),
          'different physical paid file families')
    rest={n:pin for n,pin in old.items() if n not in oldpaid and n not in docs}
    fresh={n:pin for n,pin in cur.items() if n not in docs}
    space(state,sum(v['bytes'] for v in (*rest.values(),*fresh.values()))+26*GIB)
    with RangedArchive(oldsource,authenticated=True) as r,ZipFile(r) as oldzip:
        check(inventory(oldzip.infolist())==load(base/'inner-directory.json') and r.etag==oldsource['strong_etag'],
              'different lower native source directory')
        for n,pin in rest.items():
            with oldzip.open(n) as inp:copy(inp,state/n,pin)
    with OrderedOriginal(spec) as stream,ZipFile(stream) as parent:
        entries=parent.infolist();stream.ordered()
        for e in sorted(entries,key=lambda e:e.header_offset):
            n=e.filename.removeprefix('current/')
            if not e.filename.startswith('current/') or n not in fresh:continue
            with parent.open(e) as inp:copy(inp,state/n,fresh.pop(n))
            if n in newpaid:
                check(original_paid_header(state/n,ID)==heads[n],'different physical NPZ contents '+n)
        whole=stream.verify()
        check(not fresh and whole['sha256']==spec['artifact_sha256'] and whole['bytes']==spec['artifact_bytes'],
              'incomplete full seven-accepted source pass')
    atomic_json(base/'original-archive-receive.json',whole)
    lower=admin/'prior-native';(lower/'paid').mkdir(parents=True)
    atomic_json(lower/'staged-member-sha256.json',{n:[v['bytes'],v['sha256']] for n,v in oldpaid.items()})
    for n in oldpaid:(state/n).symlink_to((lower/n).absolute())
    st=load(state/'continuation.json');entry=load(state/'input-identity.json');term=load(state/'terminal.json')
    check((state/'terminal.json').read_bytes()==Path(TERM).read_bytes() and
          plain(term['active_operation'])==plain(NEXT) and term['current']==st['current'] and st['current']['q']==Q
          and st['accepted']==st['iteration']==7 and hashlib.sha256(struct.pack('<3250d',*st['q'])).hexdigest()==Q['sha256']
          and hashlib.sha256(plain(entry).encode()).hexdigest()==ID,'changed native q, input or first unpaid operation')
    for root,folder in [('R791','r805-original-r791'),('R796','r805-original-r796')]:
        check(filepin(Path(folder)/'completed-provider-receipt.json')['sha256']==entry['settings']['receipts'][root],
              'different active physical donor '+root)
    for n,h in entry['sha256'].items():
        check(Path(n).name==n and filepin(Path(__file__).parent/n)['sha256']==h,'different original scientific source '+n)
    previous='previous-natural/46258927886/'
    history=load(state/previous/'receipt/original-metadata.json')
    for n in [*history['previous_journal_prefixes'],previous+'cost.jsonl']:prefix_equal(state/n,state/'cost.jsonl')
    saved=set()
    for raw in (state/'cost.jsonl').open('rb'):
        row=json.loads(raw)
        if row['event']!='saved':continue
        n=fname(row['kind'],row['key'])
        check(n not in saved and n=='paid/'+row['file'] and heads[n]['canonical']==row['file'] and
              row['bytes']==files[n]['bytes'],'saved fee or physical identity changed')
        saved.add(n)
    check(saved==set(heads) and fname(NEXT['kind'],NEXT['key']) not in saved and
          len(p['retained_pair'])==2 and all(files[n]==pin for n,pin in p['retained_pair'].items()),'missing operands or paid frontier')
    hist=state/HIST;hist.mkdir(parents=True,exist_ok=False)
    for n in ROOTS:shutil.copyfile(state/n,hist/n)
    (base/'independent-original-summary.json').write_bytes(complete)
    (base/'seven-accepted-workflow-failure.json').write_bytes(Path(TERM).read_bytes())
    shutil.copytree(base,hist/'receipt',copy_function=os.link)
    with (admin/RESERVE).open('xb') as reserve:
        os.posix_fallocate(reserve.fileno(),0,RESERVE_BYTES);os.fsync(reserve.fileno())


def audit_cost(state,oldpaid):
    prior=state/HIST/'cost.jsonl';cost=state/'cost.jsonl';prefix_equal(prior,cost)
    counts=Counter();seen=set();first=None
    with cost.open('rb') as f:
        f.seek(prior.stat().st_size)
        for raw in f:
            row=json.loads(raw);ev=row['event'];counts[ev]+=1
            n=fname(row['kind'],row['key'])
            if ev=='start':
                check(n not in oldpaid,'an original operation was started again')
                if first is None:
                    first=row
                    check(plain([row['kind'],row['key']])==plain([NEXT['kind'],NEXT['key']]),'different first unpaid merge')
            if ev=='saved':
                check(n=='paid/'+row['file'] and n not in seen and n not in oldpaid,
                      'duplicate or renamed new operand')
                seen.add(n)
    return dict(events=dict(counts),first=first,saved=sorted(seen))


def seal(state,admin,bundle):
    base=admin/'administrative-input';files=load(base/'logical-file-hashes.json')
    oldpaid=load(base/'all-paid-native-headers.json')
    inherited={};current={};aliases={}
    folder=bundle/'current';folder.mkdir(parents=True,exist_ok=False)
    for d,dirs,names in os.walk(state,followlinks=False):
        root=Path(d)
        check(all(not (root/n).is_symlink() for n in dirs),'aliased scientific directory')
        for name in names:
            path=root/name;n=path.relative_to(state).as_posix()
            if path.is_symlink():
                check(n in oldpaid and os.readlink(path)==str((admin/'prior-native'/n).absolute()),'unknown alias '+n)
                inherited[n]=files[n];continue
            check(path.is_file(),'nonregular scientific file '+n)
            val=filepin(path)
            if val==files.get(n):inherited[n]=val;continue
            dst=folder/n;dst.parent.mkdir(parents=True,exist_ok=True);os.link(path,dst);current[n]=val
    check(set(oldpaid)<=set(inherited) and set(files)<=set(inherited)|set(current),'previous bytes missing')
    fees=audit_cost(state,oldpaid)
    check(all(n in current for n in fees['saved']),'new ledger references absent files')
    src=load(base/'whole-previous.json')
    atomic_json(bundle/'checkpoint-map.json',dict(schema='complete-capsule-logical-overlay-2',
          ancestor_archive=dict(bytes=src['artifact_bytes'],sha256=src['artifact_sha256']),ancestor_member=ROOT,
          ancestor_source=src,original_q=Q,original_next=NEXT,retained_paid=len(oldpaid),inherited_files=inherited,
          current_files=current,new_costs=fees,source_independent_provider=filepin(base/PROVIDER),
          two_independent_external_archives_in_ancestor=True))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','seal'])
    for key in ('state','admin','bundle'):p.add_argument('--'+key,type=Path)
    a=p.parse_args()
    if a.mode=='prepare':prepare(a.state,a.admin)
    else:seal(a.state,a.admin,a.bundle)
