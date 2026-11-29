"""Authenticate the entire R852-229 scientific archive, including each original operand and nested charge."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
import math
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO, plain, require, verified_metadata
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r852_native_first221_failed_material_checkpoint import (
    DOCS, IDENT, NEXT as ORIGINAL_FAILED,
    RUN as OLD_RUN, check_name, digest, pin, write)


SOURCE=dict(run_id=46251923271,job_id=141311847094,head_sha='8b2c73bdf1c307e9e1fac8624af4cd08f2a1ba4b',
    naturally_completed_at='2026-11-29T13:19:22Z',expected_conclusion='success',artifact_id=15311917889,
    artifact_bytes=11127436783,artifact_sha256='1a47c502d88b5e91968f14b44e7f88ea7cfdfb926d724f9059e8c3137e9eb050')
RUN='46251923271-1'
REQUEST=dict(bytes=44625,sha256='81bf31c603f24791a2f1f29e4647354593e6a2356365390db923a4020b855b8b')
PRINTED=dict(bytes=42131,sha256='bfbff38cab81aecc992187d1823f59971b47062f99385ee4bc8cc6b1826b239d')
CURRENT=dict(dtype='<f8',shape=[3854],sha256='51755b7d9532c51e3d2b4386d2c18bf3fd7a455963a3ed2334fbcdb10bf3f2c6')
SUB=dict(dtype='<f8',shape=[3270],sha256='59522378f58102563e8f9942a1c2d8d19e6500b94a70daa72aed196ba69c8384')
NEXT=dict(run=RUN,kind='r829_changed_rows_of_one_true_control_interval',
          key=[1.0,5,1,'validation',2,SUB,180,186,220,275,3269,3270])
ROOT='topics/visible-flex-new-mechanism/scripts/'


def array_id(values):
    raw=np.asarray(values,dtype='<f8')
    return dict(dtype='<f8',shape=list(raw.shape),sha256=digest(raw.tobytes()))


def read_header(path):
    with np.load(path,allow_pickle=False) as native:
        meta=json.loads(native['meta'].tobytes())
    return plain(meta['semantic'])


def stream_archive(out,payload=None,expected_tag=None):
    # Only the original scientific ZIP is transferred. In metadata mode every
    # paid file lives for one iteration. Restoration writes it to its real path.
    official=verified_metadata(SOURCE)
    spec=dict(SOURCE)
    if expected_tag is not None:spec['strong_etag']=expected_tag
    native=out/'native-tree';native.mkdir()
    index={};headers={}
    with OrderedOriginal(spec) as archive,ZipFile(archive) as z:
        rows=z.infolist();names=[check_name(x) for x in rows]
        require(len(names)==len(set(names)),'duplicate original source name')
        roots=[]
        named=set(names)
        for m in rows:
            n=m.filename
            if Path(n).name!='terminal.json':continue
            prefix=n[:-len('terminal.json')]
            if not all(prefix+j in named for j in DOCS):continue
            raw=z.read(m)
            if raw[-1:]==b'\n' and pin(raw[:-1])==PRINTED:roots.append(prefix)
        require(len(roots)==1,'original terminal and native document set ambiguous')
        base=roots[0];tag=archive.directory.etag
        require(tag and (expected_tag is None or tag==expected_tag),'missing or changed original validator')
        spec['strong_etag']=tag
        archive.ordered()
        for m in sorted(rows,key=lambda row:row.header_offset):
            name=m.filename
            require(name.startswith(base),'unexpected source outside original checkpoint')
            if m.is_dir():continue
            rel=name[len(base):]
            paid=rel.startswith('paid/')
            if paid:
                require(rel.endswith('.npz') and len(Path(rel).parts)==2,'unexpected file under native paid root')
            dest=(payload/rel if payload is not None else out/'one-native-operand.tmp') if paid else native/rel
            dest.parent.mkdir(parents=True,exist_ok=True)
            h=sha256()
            with z.open(m) as src,dest.open('xb') as dst:
                for block in iter(lambda:src.read(1<<20),b''):
                    h.update(block);dst.write(block)
            count=dest.stat().st_size
            require(count==m.file_size,'short scientific member')
            index[rel]=[count,h.hexdigest(),m.CRC,m.compress_size,m.header_offset]
            if paid:
                semantic=read_header(dest)
                value=json.loads(semantic)
                require(value[0]==IDENT and rel=='paid/'+value[1]+'-'+digest(semantic.encode())+'.npz',
                        'mismatched scientific file and semantic header')
                headers[rel]=semantic
                if payload is None:dest.unlink()
        complete=archive.verify()
    return native,index,headers,dict(official=official,source=spec,whole=complete,
          members=len(rows),files=len(index),expanded_bytes=sum(m.file_size for m in rows),original_prefix=base)


def analyze(native,index,headers,req,printed):
    hist=native/'previous-natural'/OLD_RUN
    old=json.loads((hist/'complete-original-provider.json').read_bytes())
    oldix=json.loads((hist/'all-original-member-inventory.json').read_bytes())
    old_measure=json.loads((hist/'official-metadata-provider-member.json').read_bytes())
    oldbody=(hist/'complete-original-provider.json').read_bytes()
    require(all(old_measure[k]==v for k,v in pin(oldbody).items()) and
            pin((hist/'all-original-member-inventory.json').read_bytes())==old['inventory']
            and old['input_identity']==IDENT and old['original_run']==OLD_RUN
            and old['events']==dict(start=1671,saved=1670,failed=1) and len(old['saved_material_rings'])==73
            and plain(old['next_unpaid'])==plain(ORIGINAL_FAILED),'different first failed R852 checkpoint')
    for n,v in oldix.items():
        if v['directory']:continue
        rel=n[len(old['root']):]
        if rel in DOCS:rel='previous-natural/'+OLD_RUN+'/'+rel
        require(index[rel][:3]==[v['bytes'],v['sha256'],v['CRC32']],'old member lost or changed: '+rel)
    cost=(native/'cost.jsonl').read_bytes()
    oldcost=(hist/'cost.jsonl').read_bytes()
    require(pin(oldcost)==old['native_documents']['cost.jsonl'] and cost.startswith(oldcost)
            and len(oldcost.splitlines())==3342,'old failed checkpoint charge prefix changed')
    terminal=(native/'terminal.json').read_bytes()
    require(pin(printed)==PRINTED and terminal==printed+b'\n','different original native terminal bytes')
    term=json.loads(terminal);cp=json.loads((native/'continuation.json').read_bytes())
    inp=json.loads((native/'input-identity.json').read_bytes());parents=json.loads((native/DOCS[4]).read_bytes())
    require(sha256(plain(inp).encode()).hexdigest()==cp['identity']==term['input_identity']==IDENT
            and term['reason']=='exact_next_unpaid_at_clock' and term['error'] is None and term['run']==RUN
            and term['phase_index']==cp['index']==0 and term['accepted']==cp['accepted']==0
            and cp['records']==term['records'] and cp['retained']==term['retained'] and term['parents']==parents
            and array_id(cp['q'])==cp['current']['q']==term['current']['q']==CURRENT
            and cp['current']['phase']==term['current']['phase']==1.0 and cp['degree']==term['current']['degree']==5
            and plain(term['next'])==plain(NEXT) and not term['all_declared_finite']
            and not term['continuous_spatial_and_phase_certificate'],'different complete scientific endpoint')
    binding=req['source_sha256']
    require(len(binding)==229 and all(binding.get(ROOT+k)==v for k,v in inp['sha256'].items()),
            'different original R852 interpreter')
    fees=defaultdict(lambda:defaultdict(Counter));results=Counter();stacks={};saved={};fail=[];trailing=[]
    for line in cost.splitlines():
        r=json.loads(line);run,k,e=r['run'],r['kind'],r['event']
        require(run in (RUN,OLD_RUN) and e in ('start','saved','failed','deferred'),'foreign scientific charge')
        uid=plain([IDENT,k,r['key']]);group=fees[run][k];group[e]+=1
        stack=stacks.setdefault(run,[])
        if e=='start':
            stack.append(uid)
            if run==RUN:trailing=[]
            continue
        require(stack and stack.pop()==uid,'different transaction nesting')
        require(math.isfinite(r['scientific_seconds']) and r['scientific_seconds']>=0,'invalid exclusive charge')
        group['scientific_seconds']+=r['scientific_seconds']
        if e!='saved':
            fail.append(r)
            if run==RUN and e=='deferred':trailing.append(uid)
            continue
        if run==RUN:trailing=[]
        member='paid/'+k+'-'+digest(uid.encode())+'.npz'
        require(r['file']==member[5:] and member not in saved and headers[member]==uid
                and r['bytes']==index[member][0],'different saved operand, fee or scientific header')
        require(math.isfinite(r['archive_seconds']) and r['archive_seconds']>=0,'invalid archive cost')
        group['archive_seconds']+=r['archive_seconds']
        saved[member]=dict(run=run,kind=k,key=r['key'],bytes=index[member][0],sha256=index[member][1])
        results[run]+=1
    require(not any(stacks.values()) and set(saved)==set(headers) and results=={OLD_RUN:1670,RUN:76782}
            and all(term['unit_counts'].get('finished_'+k,0)==v['saved'] and
                    term['unit_counts'].get('started_'+k,0)==v['start'] for k,v in fees[RUN].items()),
            'mismatched total original native units or historical charges')
    require(fees[RUN]['r852_true_all_column_Householder_leaf']['saved']==274 and
            'paid/'+NEXT['kind']+'-'+digest(plain([IDENT,NEXT['kind'],NEXT['key']]).encode())+'.npz' not in saved,
            'different leaf progress or next operation already paid')
    first=[r for r in fail if r['run']==OLD_RUN]
    require(len(first)==1 and first[0]['event']=='failed' and first[0]['error']==old['original_terminal_error'],
            'first source failure altered')
    return saved,{k:{s:dict(v) for s,v in groups.items()} for k,groups in fees.items()},dict(
       failed_or_deferred=fail,open_at_eof=stacks,terminal_deferred_outer_to_inner=[json.loads(x) for x in reversed(trailing)]),dict(
       original=SOURCE,identity=IDENT,original_request=REQUEST,original_scientific_bindings=229,
       printed_terminal=PRINTED,native_root={n:index[n] for n in DOCS},
       parent_fee_and_frontier=parents,first_failure_provider=pin(oldbody),first_failure=first,
       original_cost_prefix=pin(oldcost),native_units_per_run=dict(results),entire_paid_objects=len(saved),
       current_vector=CURRENT,saved_current=pin(plain(cp['current']).encode()),memory_current=pin(plain(term['current']).encode()),
       saved_state_equals_printed_current=cp['current']==term['current'],
       accepted=0,phase_index=cp['index'],current_iteration=cp['iteration'],exact_next_unpaid=term['next'],
       new_completed_leaves=274,terminal_reason=term['reason'],finite_all=False,
       scientific_evaluations=0,old_log_reads=0)


def verify(out,request,printed,payload=None,expected_tag=None):
    reqraw=request.read_bytes();printraw=printed.read_bytes()
    require(pin(reqraw)==REQUEST and pin(printraw)==PRINTED,'different original checked-out files')
    native,index,headers,transport=stream_archive(out,payload,expected_tag)
    saved,fees,events,provider=analyze(native,index,headers,json.loads(reqraw),printraw)
    artifacts={'all-original-member-index.json':index,'all-native-semantic-operands.json':saved,
               'complete-cost-by-run-and-kind.json':fees,'full-failures-and-terminal-stack.json':events,
               'complete-original-transport.json':transport}
    meta={}
    for name,obj in artifacts.items():
        write(out/name,obj);meta[name]=pin((out/name).read_bytes())
    provider.update(transport=transport,metadata_members=meta,full_cost=pin((native/'cost.jsonl').read_bytes()))
    write(out/'r852-complete-229-native-provider.json',provider)
    (out/'original-229-request.json').write_bytes(reqraw)
    return dict(original=SOURCE,whole=transport['whole'],members=transport['members'],files=transport['files'],
        expanded_bytes=transport['expanded_bytes'],native_root=provider['native_root'],full_cost=provider['full_cost'],
        native_units_per_run=provider['native_units_per_run'],original_cost_prefix=provider['original_cost_prefix'],
        former_failed_count=len(provider['first_failure']),first_ring_objects=73,complete_leaves=274,
        identity=IDENT,accepted=0,current_vector=CURRENT,exact_next_unpaid=NEXT,metadata_members=meta,
        provider=pin((out/'r852-complete-229-native-provider.json').read_bytes()),old_log_reads=0,scientific_evaluations=0)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'use the naturally completed official original')
    p=argparse.ArgumentParser();p.add_argument('--request',type=Path,required=True)
    p.add_argument('--printed',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    report=verify(a.out,a.request,a.printed)
    print('R852_COMPLETE_229_NATIVE_PROVIDER',plain(report),flush=True)


if __name__=='__main__':main()
