"""Authenticate the seven-accept R805 capsule after its in-job independent reopen failed."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import struct
from tempfile import TemporaryDirectory

from completed_artifact_prefetch_20261128 import REPO,verified_metadata
from r754_ranged_zip import api
from r827_complete_disk_failure_native_checkpoint import original_paid_header,dump
from r827_r829_complete_natural_records import binding,check,digest,inventory,plain,prefix_equal
import visible_independent_nested_checkpoint_capsule as nested
import r805_verify_self_contained_scientific_checkpoint as original


SPEC=dict(run_id=46275592216,job_id=141386010420,head_sha='4cf8104c3bdf472dcc194db3374eb0a1baacc65a',
          expected_conclusion='failure',naturally_completed_at='2026-11-29T15:43:15Z',artifact_id=15317886380,
          artifact_bytes=144913990465,artifact_sha256='96efb6d1b9e77fd8a05cb3c60df9af6421068c2bfa94b2f9bb64afdf0cbd3ef3')
SCI='46275592216-1'
ID='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf'
REQ='topics/visible-flex-new-mechanism/computations/request-r805-six-accepted-self-contained-full-trial-resume-20261129.json'
TERM='topics/visible-flex-new-mechanism/computations/r805-actual121-complete-science-and-natural-transfer-failure-20261129.json'
HIST='previous-natural/46258927886/'
ROOTS=('cost.jsonl','continuation.json','terminal.json','input-identity.json')
Q=dict(shape=[3250],dtype='<f8',sha256='11e61b64d172455d4b6abf5f7a2dba86a7f68fe8e8a5a61dbd028d53850227e8')
MERGE='r805_new_two_half_augmented_householder_merge'
NEXT=dict(kind=MERGE,key=[1.0,5,1,'train',1,Q,2303136,3250,6,55,988,990,992],run=SCI)
PREVIOUS_FIRST=dict(bytes=1354302,sha256='54d1d502ac00958a10cf29a3f0083f609ddff7245c093d1742e7cb33071b391b')


def filepin(path):
    with path.open('rb') as f:return dict(bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())


def fname(kind,key):
    return 'paid/'+kind+'-'+digest(plain([ID,kind,key]).encode())+'.npz'


def audit(c,out,headers,endpoint,prior):
    manifest=json.loads(c.directory.read('checkpoint-map.json'))
    check(manifest.get('audit_passed',True) and not manifest.get('original_quarantine') and
          manifest['original_source']['artifact_id']==15311972794,'older native archive or seal audit differs')
    physical={**c.inherited,**c.current}
    def doc(n):
        if n in c.current:
            f=out/'outer-documents'/'current'/n
        else:
            f=out/'inherited-documents'/n
            if not f.exists():
                f.parent.mkdir(parents=True,exist_ok=True)
                with f.open('xb') as sink:c.copy(n,sink)
        check(filepin(f)==physical[n],'different complete logical document '+n)
        return f
    for n in physical:
        if n.endswith(('.json','.jsonl')):doc(n)
    oldfiles=json.loads(doc(HIST+'receipt/all-file-sha256.json').read_bytes())
    oldheaders=json.loads(doc(HIST+'receipt/all-native-paid-headers.json').read_bytes())
    oldsource=json.loads(doc(HIST+'receipt/original-metadata.json').read_bytes())
    check(binding(doc(HIST+'receipt/original-metadata.json').read_bytes())==prior['metadata_member'] and
          plain(oldsource)==plain(prior['original']) and
          all(oldfiles.get(n)==v for n,v in c.inherited.items()) and
          all(n in physical for n in oldfiles),'inherited logical file or natural source differs')
    for n,p in oldsource['appendices'].items():
        check(physical[HIST+'receipt/'+n]==p,'different complete old appendix '+n)
    check(len(oldheaders)==oldsource['fees']['saved']==35006 and
          set(oldheaders)=={n for n in oldfiles if n.startswith('paid/')} and
          all(c.inherited.get(n)==oldfiles[n] for n in oldheaders),'different 35006 original paid operands')
    check(set(headers)=={n for n in c.current if n.startswith('paid/')} and not (set(headers)&set(oldheaders)),
          'different new native header census')
    for n in ROOTS:check(physical[HIST+n]==oldfiles[n],'different literal previous root '+n)
    current=json.loads(doc('continuation.json').read_bytes());term=json.loads(doc('terminal.json').read_bytes())
    check(plain(term)==plain(json.loads(endpoint)) and term['error'] is None and term['reason']=='wall_clock_with_exact_next_unpaid_operation'
          and term['input_identity']==ID and term['run']==SCI and term['accepted']==current['accepted']==current['iteration']==7
          and current['degree']==5 and current['current']==term['current'] and term['current']['q']==Q
          and plain(term['active_operation'])==plain(NEXT) and not term['current']['finite_fit']
          and digest(struct.pack('<3250d',*current['q']))==Q['sha256']
          and digest(plain(json.loads(doc('input-identity.json').read_bytes())).encode())==ID,
          'different seven accepted coordinates, scientific source or current operation')
    for n in ('records','mode','line','phase_order'):
        check(current[n]==term[n],'different checkpoint and terminal '+n)
    costs=doc('cost.jsonl')
    previous=doc(HIST+'cost.jsonl')
    check(oldsource['fees']['trailing_incomplete_fee'] is None,'unexpected incomplete historical fee')
    for n in [*oldsource['previous_journal_prefixes'],HIST+'cost.jsonl']:prefix_equal(doc(n),costs)
    seen=set();counts=Counter();local=Counter();fees={};front=[];new_first=None;old_bytes=previous.stat().st_size
    with costs.open('rb') as f:
        while True:
            at=f.tell();raw=f.readline()
            if not raw:break
            row=json.loads(raw);run,event,kind=(row[k] for k in ('run','event','kind'))
            check(raw.endswith(b'\n') and ((at>=old_bytes)==(run==SCI)),'different journal boundary')
            counts[run,event]+=1
            if run==SCI:
                local[event,kind]+=1
                if event=='start' and new_first is None:new_first=row
                if plain([kind,row['key']])==plain([MERGE,NEXT['key']]):front.append(row)
            group=fees.setdefault(run,{}).setdefault(kind,{}).setdefault(event,dict(count=0,numeric={}))
            group['count']+=1
            for key,val in row.items():
                if type(val) in (int,float) and any(t in key for t in ('seconds','bytes','wall','duration')):
                    group['numeric'][key]=group['numeric'].get(key,0)+val
            if event=='saved':
                n=fname(kind,row['key']);head=(headers if run==SCI else oldheaders)[n]
                check(n=='paid/'+row['file'] and head['canonical']==row['file'] and physical[n]['bytes']==row['bytes']
                      and n not in seen,'wrong saved fee or paid semantic '+n)
                seen.add(n)
    check(seen==set(oldheaders)|set(headers) and fname(MERGE,NEXT['key']) not in physical
          and new_first==manifest['first_new_start']
          and plain([new_first['kind'],new_first['key']])==plain([manifest['original_next']['kind'],manifest['original_next']['key']]),
          'changed previous exact frontier, missing native or next was already paid')
    checks={}
    for ev,pr in [('start','started_'),('saved','finished_')]:
        expected={k[len(pr):]:v for k,v in term['events'].items() if k.startswith(pr)}
        checks[ev]={k:v for (e,k),v in local.items() if e==ev}
        check(checks[ev]==expected,'different true local fee groups '+ev)
    here={ev:v for (r,ev),v in counts.items() if r==SCI}
    check(here==manifest['new_journal_counts'] and len(headers)==here['saved'],'different original capsule seal costs')
    child=[fname(MERGE,NEXT['key'][:-3]+part) for part in ([988,989,990],[990,991,992])]
    check(all(n in seen for n in child),'a true child of the unpaid two-half merge is absent')
    data=[('outer-directory.json',inventory(c.directory.infolist())),('inner-directory.json',inventory(c.old.infolist())),
          ('outer-member-hashes.json',c.current_hashes),('logical-file-hashes.json',physical),
          ('all-paid-native-headers.json',{**oldheaders,**headers}),('all-fee-groups.json',fees)]
    add={n:dump(out/n,value) for n,value in data}
    return dict(whole=c.whole,logical_paths=len(physical),old_paid=len(oldheaders),new_paid=len(headers),all_paid=len(seen),
                new_events=here,all_events=[dict(run=k[0],event=k[1],n=v) for k,v in sorted(counts.items())],
                native_roots={n:physical[n] for n in ROOTS},native_terminal_equals_print_bytes=doc('terminal.json').read_bytes()==endpoint,
                actual_first_new_start=new_first,exact_next=NEXT,actual_next_fee_rows=front,
                retained_pair={n:physical[n] for n in child},previous_paid_prefix=physical[HIST+'cost.jsonl'],
                original_q=Q,accepted=7,checked_worlds=term['checked_geometry_count'],all_files=add,
                earlier_incomplete_scientific_run=oldsource['source'],whole_ancestor_preserved=c.inner.digest)


def main(out):
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'public administrative run required')
    out.mkdir(exist_ok=False,parents=True);req=Path(REQ).read_bytes();study=json.loads(req)
    endpoint=Path(TERM).read_bytes()
    check(binding(req)==dict(bytes=24234,sha256='ab2293af885aa4fdcdb3b0dac82c6e6ea80385203c5c0a5db631518cba6f367a')
          and len(study['source_sha256'])==121 and binding(endpoint)==dict(bytes=3832,sha256='fc4a89f439c5bdedcc7d07f117626264f13debdf11cbe797e7f3271257d8b249'),
          'different original allocation or printed endpoint')
    priorfile=Path(study['completed_checkpoint']);prior=json.loads(priorfile.read_bytes())
    check(filepin(priorfile)['sha256']==study['source_sha256'][str(priorfile)],'different paid-six provider')
    meta=verified_metadata(SPEC)
    with api('/actions/jobs/'+str(SPEC['job_id'])) as reader:job=json.load(reader)
    steps={z['name']:z['conclusion'] for z in job['steps']}
    names=('Resume the original 1800-second full-column R805 scientific allocation',
           'Upload all previous archive bytes, both original donors and every new native file',
           'Close the three exact original byte streams and verify complete uploader coverage',
           'Authenticate the new official capsule and recover old and new native paths from it alone')
    check([steps.get(k) for k in names]==['success','success','success','failure'],'different original steps')
    dump(out/'previous-natural-job.json',dict(source=SPEC,metadata=meta,all_steps=steps,first_log_pin=PREVIOUS_FIRST,
         original_post_upload_verification='failed on artifact_metadata HTTP 404',science_terminal=binding(endpoint)))
    report={};headers={};oldhash=nested.hash_reader;oldclass=original.Capsule
    with TemporaryDirectory(dir=out.parent) as scratch:
        def capture(src):
            n=src.name
            paid=n.startswith('current/paid/')
            doc=n.endswith(('.json','.jsonl'))
            if not paid and not doc:return oldhash(src)
            dest=Path(scratch)/'one-native.npz' if paid else out/'outer-documents'/n
            dest.parent.mkdir(parents=True,exist_ok=True)
            sha=hashlib.sha256()
            with dest.open('xb') as f:
                for piece in iter(lambda:src.read(2**20),b''):f.write(piece);sha.update(piece)
            if paid:
                try:headers[n.removeprefix('current/')]=original_paid_header(dest,ID)
                finally:dest.unlink()
            return sha.hexdigest()
        class Complete(nested.Capsule):
            def __init__(self,spec,source):
                super().__init__(spec,source)
                report.update(audit(self,out,headers,endpoint,prior))
        nested.hash_reader=capture;original.Capsule=Complete
        try:
            original.verify_result(argparse.Namespace(artifact=str(SPEC['artifact_id']),sha=SPEC['artifact_sha256'],
                source=None,original_metadata=None,materialize=None,out=out/'independent-original-reader.json'))
        finally:nested.hash_reader=oldhash;original.Capsule=oldclass
    independent=json.loads((out/'independent-original-reader.json').read_bytes())
    check(independent['whole_official_new']==report['whole'] and independent['current_official_archive_contains_complete_original']
          and independent['science']==0,'independent original native reconstruction incomplete')
    report.update(source=SPEC,previous_job=meta,old_post_upload_check='HTTP 404, prior independent check did not complete',
                  source_request=binding(req),printed=binding(endpoint),complete_independent_reader=independent,
                  new_science=0,old_logs_read=0,whole_zip_sha256_recomputed=True)
    member=dump(out/'complete-r805-seven-accepted-independent-provider.json',report)
    print('R805_PAID7_INDEPENDENT_CAPSULE '+plain(dict(provider_member=member,whole=report['whole'],
          old_paid=report['old_paid'],new_paid=report['new_paid'],all_paid=report['all_paid'],accepted=7,
          new_events=report['new_events'],native_roots=report['native_roots'],source=SPEC,exact_next=NEXT,appendices=report['all_files'],
          old_verification='failed HTTP 404',old_logs_read=0,new_science=0)),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);main(parser.parse_args().out)
