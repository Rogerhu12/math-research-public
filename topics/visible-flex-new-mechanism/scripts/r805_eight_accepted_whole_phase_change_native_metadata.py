"""Recover all eight-accepted logical native records using the already completed 150 GB whole read."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO,verified_metadata
from r754_ranged_zip import RangedArchive
from r805_read_entire_seven_accepted_independent_capsule import ID,ROOTS,fname,filepin
from r827_complete_disk_failure_native_checkpoint import original_paid_header,dump
from r827_r829_complete_natural_records import binding,check,inventory,plain,prefix_equal
from visible_independent_nested_checkpoint_capsule import ROOT,safe

SPEC=dict(run_id=46285375471,job_id=141416700984,head_sha='7a36768a81ef3517f109d4658058fe40608a927e',
          expected_conclusion='success',naturally_completed_at='2026-11-29T18:59:17Z',artifact_id=15323352754,
          artifact_bytes=150209468360,artifact_sha256='00939bf3aa35a20c9be3acaa0bf9019b0651b0c82837980d4fa77748e2ee5fe4')
BASE=Path('topics/visible-flex-new-mechanism/computations')
REQ=BASE/'request-r805-seven-accepted-whole-checkpoint-merge-20261129.json'
TERM=BASE/'r805-actual131-complete-two-half-native-and-exact-unpaid-return-20261129.json'
REOPEN=BASE/'r805-actual131-whole-150GB-sole-official-independent-reopen-20261129.json'
HIST='previous-natural/46275592216/'
PROVIDER='complete-r805-eight-accepted-original-phase-change-provider.json'
RUN='46285375471-1'


def exact(path,size,sha):
    raw=path.read_bytes()
    check(binding(raw)==dict(bytes=size,sha256=sha),'different original document '+str(path))
    return raw


def read_current(z,cur,folder):
    """Read every physically new file once, record hashes and check every array's full native payload."""
    headers={};seen=set()
    with TemporaryDirectory(dir=folder.parent) as tmp:
        for e in sorted(z.infolist(),key=lambda e:e.header_offset):
            if e.is_dir() or not e.filename.startswith('current/'):continue
            n=e.filename.removeprefix('current/')
            p=cur[n];check(p['bytes']==e.file_size,'different file size '+n)
            paid=n.startswith('paid/')
            dest=Path(tmp)/'one.npz' if paid else folder/n
            dest.parent.mkdir(exist_ok=True,parents=True)
            sha=hashlib.sha256()
            with z.open(e) as inp,dest.open('xb') as out:
                for buf in iter(lambda:inp.read(2**20),b''):
                    out.write(buf);sha.update(buf)
            check(dest.stat().st_size==p['bytes'] and sha.hexdigest()==p['sha256'],
                  'different complete current member '+n)
            if paid:
                headers[n]=original_paid_header(dest,ID)
                dest.unlink()
            seen.add(n)
    check(seen==set(cur),'missing current file')
    return headers


def populations(headers,logical,old_count,priorcost,cost,term,production):
    prefix_equal(priorcost,cost)
    boundary=priorcost.stat().st_size
    seen=set();local=Counter();totals=Counter();per_kind={};new=[];first=None
    with cost.open('rb') as f:
        while True:
            pos=f.tell();raw=f.readline()
            if not raw:break
            row=json.loads(raw)
            ev,kind,key,run=(row[k] for k in ('event','kind','key','run'))
            check(raw.endswith(b'\n') and (pos>=boundary)==(run==RUN),'different native cost boundary')
            totals[run,ev]+=1
            group=per_kind.setdefault(run,{}).setdefault(kind,{}).setdefault(ev,dict(count=0,numeric={}))
            group['count']+=1
            for k,v in row.items():
                if type(v) in (int,float) and any(t in k for t in ('seconds','bytes','wall','duration')):
                    group['numeric'][k]=group['numeric'].get(k,0)+v
            if run==RUN:
                local[ev,kind]+=1
                if ev=='start' and first is None:first=row
            if ev=='saved':
                n=fname(kind,key)
                check(n not in seen and 'paid/'+row['file']==n and headers[n]['canonical']==row['file']
                      and row['bytes']==logical[n]['bytes'],'invalid paid fee '+n)
                seen.add(n)
                if run==RUN:new.append(n)
    check(seen==set(headers) and len(new)==870 and len(seen)==old_count+870
          and production['events']=={'saved':870,'start':870}
          and first==production['first'] and sorted(new)==production['saved'],'different complete native fee population')
    for event,prefix in [('start','started_'),('saved','finished_')]:
        a={k:v for (e,k),v in local.items() if e==event}
        b={k[len(prefix):]:v for k,v in term['events'].items() if k.startswith(prefix)}
        check(a==b,'different fee counts by native operation')
    return per_kind,[dict(run=k[0],event=k[1],count=v) for k,v in sorted(totals.items())]


def main(folder):
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'public native archive receipt required')
    folder.mkdir(parents=True,exist_ok=False)
    rawterm=exact(TERM,78212,'fc0921fe4714783d99552062778f11c345ae1abbf29236e492f375fea0b0ea1b')
    rawreq=exact(REQ,26208,'0b16f0fed31ce7a9b5f7024dc017e9543fa419b11ffd5c3dd8d8318a885a62b2')
    rawfull=exact(REOPEN,1351,'0514126cfc19bd2ea5117b1b6d3db9e367f048092ad027bf7a67672a6171b2c1')
    full=json.loads(rawfull);term=json.loads(rawterm);study=json.loads(rawreq);spec=dict(SPEC)
    check(len(study['source_sha256'])==131 and all(full['official'][k]==spec[k] for k in full['official'] if k!='strong_etag')
          and full['whole']['sha256']==spec['artifact_sha256'] and full['whole']['bytes']==spec['artifact_bytes']
          and full['whole']['ordered_full_zip_passes']==1 and full['whole']['successful_ranges']==4477
          and full['whole']['strong_etag']==full['official']['strong_etag'] and full['new_science']==0
          and full['next_operation']==term['active_operation'] and full['accepted']==8,
          'different independently reopened complete capsule')
    spec['strong_etag']=full['official']['strong_etag']
    dump(folder/'official-job-and-source.json',dict(source=SPEC,job=verified_metadata(SPEC),whole_reopen=binding(rawfull),
                                                   request=binding(rawreq),terminal=binding(rawterm)))
    with RangedArchive(spec,authenticated=True) as rr,ZipFile(rr) as z:
        idx=inventory(z.infolist());mraw=z.read('checkpoint-map.json');m=json.loads(mraw)
        old,cur=m['inherited_files'],m['current_files'];safe([*old,*cur])
        check(not(set(old)&set(cur)) and {e.filename for e in z.infolist() if not e.is_dir()}==
              {ROOT,'checkpoint-map.json'}|{'current/'+n for n in cur}
              and rr.etag==spec['strong_etag'] and m['schema']=='complete-capsule-logical-overlay-2'
              and len(old)==full['inherited']==39257 and len(cur)==full['present']==902
              and m['retained_paid']==full['retained_paid']==39175 and m['ancestor_archive']==full['whole_ancestor']
              and z.getinfo(ROOT).file_size==m['ancestor_archive']['bytes'],'different original native layout')
        logical={**old,**cur};d=folder/'current'
        fresh=read_current(z,cur,d)
        directory=dict(range_requests=rr.ranges,bytes_received=rr.bytes_received,strong_etag=rr.etag)
    (folder/'checkpoint-map.json').write_bytes(mraw)
    hist=d/HIST
    load=lambda p:json.loads(p.read_bytes())
    pp=hist/'receipt'/'complete-r805-seven-accepted-independent-provider.json'
    prior=load(pp);check(filepin(pp)==m['source_independent_provider']==dict(bytes=17560,sha256='0290f5381468ef74d1fdd0c7f67aa1ce2a087419a8ad721c9b6181c29aa3de37'),
                        'different paid-seven independent original')
    for n,pin in prior['all_files'].items():check(filepin(hist/'receipt'/n)==pin,'different old native appendix '+n)
    oldfiles=load(hist/'receipt'/'logical-file-hashes.json');oldheads=load(hist/'receipt'/'all-paid-native-headers.json')
    check(prior['all_paid']==len(oldheads)==39175 and len(fresh)==870 and set(oldheads).isdisjoint(fresh)
          and all(oldfiles[n]==p for n,p in old.items()) and set(oldfiles)<=set(logical)
          and set(oldheads)<={n for n in old if n.startswith('paid/')}
          and m['original_next']==prior['exact_next'] and m['original_q']==prior['original_q']
          and plain([m['new_costs']['first'][k] for k in ('kind','key')])==plain([prior['exact_next'][k] for k in ('kind','key')]),
          'different historical state or original first merge')
    for n in ROOTS:check(filepin(hist/n)==oldfiles[n],'different history root '+n)
    heads={**oldheads,**fresh}
    check(set(heads)=={n for n in logical if n.startswith('paid/')},'unmapped native file')
    st=load(d/'continuation.json');op=term['active_operation'];key=op['key'];recs=term['records']
    cutoff=dict(sha256=hashlib.sha256(struct.pack('<3250d',*st['q'])).hexdigest(),shape=[3250],dtype='<f8')
    check((d/'terminal.json').read_bytes()==rawterm and term['run']==RUN and term['input_identity']==ID
          and term['reason']=='wall_clock_with_exact_next_unpaid_operation' and term['error'] is None
          and st['current'] is term['current'] is None and term['accepted']==st['accepted']==8
          and st['index']==term['phase_index']==1 and st['phase_order']==term['phase_order'] and st['degree']==5
          and st['records']==recs and len(recs)==1 and recs[0]['phase']==1.0 and recs[0]['q']==cutoff and
          hashlib.sha256(struct.pack('<3250d',*recs[0]['q_values'])).hexdigest()==cutoff['sha256']
          and not st['warm'] and op['kind']=='r805_all_supported_odd_quadratic_products' and op['run']==RUN
          and plain(key[:3])==plain([.85,5,1]) and [v['shape'] for v in key[3:6]]==[[3250],[953],[385]]
          and key[6:]==[1624,216,222,220,275] and key[3]!=cutoff and fname(op['kind'],key) not in logical,
          'different accepted phase-one state, unchosen phase-.85 trial, or unpaid key')
    fees,counts=populations(heads,logical,39175,hist/'cost.jsonl',d/'cost.jsonl',term,m['new_costs'])
    appendices={k:dump(folder/k,v) for k,v in [('logical-file-hashes.json',logical),('all-paid-native-headers.json',heads),
                         ('all-cost-groups.json',fees),('outer-directory.json',idx)]}
    p=dict(source=SPEC,source_request=binding(rawreq),endpoint=binding(rawterm),independent_whole_report=binding(rawfull),
           authenticated_previous_whole=full['whole'],new_whole_rehash=False,range_reads=directory,historical_provider=filepin(pp),
           inherited_logical_paths=len(old),current_physical_paths=len(cur),retained_paid=len(oldheads),new_paid=len(fresh),
           total_paid=len(heads),accepted=8,phase_index=1,current=term['current'],previous_phase_q=cutoff,exact_next=op,
           new_events=m['new_costs']['events'],all_events=counts,first_new_start=m['new_costs']['first'],native_roots={n:logical[n] for n in ROOTS},
           literal_cost_prefix=logical[HIST+'cost.jsonl'],manifest=binding(mraw),appendices=appendices,new_science=0,old_logs_read=0)
    final=dump(folder/PROVIDER,p)
    print('R805_EIGHT_ACCEPTED_COMPLETE_ORIGINAL_METADATA '+plain(dict(provider_member=final,source=SPEC,accepted=8,
          total_paid=len(heads),retained_paid=39175,new_paid=870,native_roots=p['native_roots'],previous_phase_q=cutoff,
          exact_next=op,appendices=appendices,new_whole_rehash=False,old_logs_read=0,new_science=0)),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--out',type=Path,required=True)
    main(cli.parse_args().out)
