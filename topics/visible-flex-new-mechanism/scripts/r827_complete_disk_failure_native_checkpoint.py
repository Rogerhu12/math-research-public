"""Read the complete disk-limited R827 ZIP in original order with one-member scratch."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import struct
import zlib
from tempfile import TemporaryDirectory
from zipfile import ZipFile, BadZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import REPO, verified_metadata
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r827_r829_complete_natural_records import binding, check, copy_member, digest, inventory, plain, prefix_equal

SPEC={"run_id": 46257200675,"job_id": 141328424134,"head_sha": "65cb7a39775d6046f06fe4fbeb49240efc129809","naturally_completed_at": "2026-11-29T12:44:31Z","expected_conclusion": "failure","artifact_id": 15311331902,"artifact_bytes": 45878078209,"artifact_sha256": "1f6e023e74cf201ab1c7b6ecdf38f0adf01477561dd3cf70f46a4e3588aa12ca"}
REQUEST='topics/visible-flex-new-mechanism/computations/request-r827-completed-129-native-unpaid-material-resume-20261129.json'
PRIOR='topics/visible-flex-new-mechanism/computations/r827-completed-129-native-material-pins-20261129.json'
IDENTITY='8b08b2c1789b944f2b970f2b947e23d9e9276f473a6f650cef004c2aa506b24e'
PRINTED_SHA='d95a38930d6ac33bab17270df263be7aeb7ef3eb178f7d5f5a5e2208f63adb86'
KIND='r821_same_finite_position_primitive_and_literal_means'
PRE='previous-natural/46230665764/'
ROOTS=('terminal.json','continuation.json','cost.jsonl','input-identity.json',
       'original-parent-costs-and-independent-frontiers.json')


def dump(path,value):
    raw=plain(value).encode()+b'\n';path.write_bytes(raw);return binding(raw)


def original_paid_header(path,identity):
    with ZipFile(path) as inner:
        entries=inner.infolist();names=[e.filename for e in entries]
        check(len(names)==len(set(names)) and 'meta.npy' in names and all(n.endswith('.npy') for n in names),
              'malformed native NPZ names')
        # The outside source is already CRC/SHA checked. Read all original inner
        # members to EOF so a damaged nested compressed array is also identified.
        bad=inner.testzip()
        if bad is not None:raise BadZipFile('damaged original nested array '+bad)
        with inner.open('meta.npy') as meta:typed=np.lib.format.read_array(meta,allow_pickle=False)
        check(typed.dtype==np.dtype('uint8') and typed.ndim==1,'unexpected original NPZ header type')
        head=json.loads(typed.tobytes());sig=head['semantic']
        check(len(sig)==3 and sig[0]==identity and 'tree' in head,'unexpected native semantic')
        tag=digest(plain(sig).encode())
        canonical=sig[1]+'-'+tag+'.npz'
        return dict(canonical=canonical,kind=sig[1],semantic_sha256=tag,
                    header_sha256=digest(typed.tobytes()),inner_members=len(entries))


def ledger(root,files,headers,end,old):
    saved={};groups={};local=Counter();pending=[];runs=Counter();ident=end['input_identity']
    active=end['run'];front=end['next'];target=plain([front['kind'],front['key']])
    journal=(root/'cost.jsonl').open('rb');torn=None
    for lineno,line in enumerate(journal,1):
        try:row=json.loads(line)
        except (ValueError,UnicodeError):
            if line.endswith(b'\n') or journal.read(1):
                raise ValueError('malformed interior original fee row '+str(lineno))
            torn=dict(line=lineno,original_bytes=binding(line),raw_hex=line.hex());break
        ev=row['event'];kind=row['kind'];run=row['run'];runs[(run,ev)]+=1
        bucket=groups.setdefault(run,{}).setdefault(kind,{}).setdefault(ev,dict(rows=0,fields={}))
        bucket['rows']+=1
        for k,v in row.items():
            if type(v) in (int,float) and any(t in k for t in ('seconds','bytes','duration','wall')):
                z=bucket['fields'].setdefault(k,dict(count=0,total=0,minimum=v,maximum=v))
                z['count']+=1;z['total']+=v;z['minimum']=min(z['minimum'],v);z['maximum']=max(z['maximum'],v)
        if run==active:
            local[ev,kind]+=1
            if plain([kind,row['key']])==target:pending.append(dict(line=lineno,original=row))
        if ev!='saved':continue
        k=digest(plain([ident,kind,row['key']]).encode());nm=kind+'-'+k+'.npz';name='paid/'+nm
        check(row['file']==nm and name not in saved and files[name]['bytes']==row['bytes'] and
              headers[name].get('canonical')==nm,'missing, damaged or mislabeled paid data '+name)
        saved[name]=k
    journal.close()
    discrepancies={}
    for evt,prefix in [('saved','finished_'),('start','started_')]:
        wanted={k[len(prefix):]:v for k,v in end['unit_counts'].items() if k.startswith(prefix)}
        measured={k:v for (e,k),v in local.items() if e==evt}
        discrepancies[evt]={k:[wanted.get(k,0),measured.get(k,0)] for k in set(wanted)|set(measured)
                            if wanted.get(k,0)!=measured.get(k,0)}
    full_names=set(headers)
    extra=sorted(full_names-set(saved));canonical_extra=[]
    for n in extra:
        if headers[n].get('canonical')==n.split('/')[-1]:canonical_extra.append(n)
    unpaid='paid/'+KIND+'-'+digest(plain([ident,KIND,front['key']]).encode())+'.npz'
    check(unpaid not in saved,'the printed frontier already has a saved transaction')
    check(local['saved','r827_true_all_column_Householder_leaf']==178 and
          local['saved','r827_all_original_and_fixed_speed_column_full_real_spectrum']==1 and
          local['saved','r827_two_actual_signed_full_material_direction_checks']==2,
          'different complete original local work')
    check(old['original']['events']['saved']==24858,'different immediate previous allocation')
    return groups,dict(saved=len(saved),unrecorded_members=extra,unrecorded_with_complete_canonical_header=canonical_extra,
        previous_saved=24858,local_saved=sum(v for (e,k),v in local.items() if e=='saved'),
        local_starts=sum(v for (e,k),v in local.items() if e=='start'),terminal_reported_finished=13491,
        terminal_reported_started=13494,terminal_vs_written_counts=discrepancies,trailing_incomplete_fee_line=torn,
        local_completed_QR_leaves=178,
        local_full_spectra=1,local_signed_checks=2,exact_next=front,expected_unpaid_name=unpaid,
        next_is_present_without_saved_line=unpaid in extra,exact_frontier_journal_rows=pending,
        event_totals=[dict(run=r,event=e,count=v) for (r,e),v in sorted(runs.items())])


def validate(docs,files,headers,prior):
    raw=(docs/'terminal.json').read_bytes()
    check(len(raw)==7820 and raw[-1:]==b'\n' and digest(raw[:-1])==PRINTED_SHA,'different original failure')
    end=json.loads(raw);state=json.loads((docs/'continuation.json').read_bytes())
    original=json.loads((docs/'input-identity.json').read_bytes())
    check(digest(plain(original).encode())==end['input_identity']==state['identity']==IDENTITY and
          end['accepted']==state['accepted']==0 and end['current']==state['current'] and
          end['reason']=='source_or_scientific_failure' and end['error']=="OSError(28, 'No space left on device')" and
          end['parents']==json.loads((docs/ROOTS[-1]).read_bytes()),'changed failure or physical seed')
    q=state['q']
    check(len(q)==3269 and digest(struct.pack('<3269d',*q))==end['current']['q']['sha256'] and
          end['current']['q']['sha256']=='94c0efb57ed6d1221d7381535c108996a4c6684f5dc8ee6afea07090bc4aee7e' and
          end['next']['kind']==KIND and end['next']['run']==end['run']=='46257200675-1',
          'different current or pending allocation')
    meta=prior['native_metadata']
    for n in ROOTS:
        check(files[PRE+n]==meta['native_documents'][n],'different immediately preceding native root '+n)
    for n,p in meta['native_documents'].items():
        if n.startswith('previous-natural/'):check(files[n]==p,'changed earlier ancestor '+n)
    costs=[n for n in files if n.startswith('previous-natural/') and n.count('/')==2 and n.endswith('/cost.jsonl')]
    for n in costs:prefix_equal(docs/n,docs/'cost.jsonl')
    oldhash=json.loads((docs/PRE/'all-original-member-hashes.json').read_bytes())
    count=0
    for n,(size,hashval) in oldhash.items():
        if n.startswith('paid/'):
            check(files[n]==dict(bytes=size,sha256=hashval),'changed previously paid whole object '+n);count+=1
    check(count==24858,'incomplete previous R827 native array inventory')
    groups,fees=ledger(docs,files,headers,end,meta)
    return end,groups,fees,costs


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True)
    out=p.parse_args().out
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'public administrative source required')
    old=Path(REQUEST).read_bytes();req=json.loads(old);prior=json.loads(Path(PRIOR).read_bytes())
    check(binding(old)==dict(bytes=28492,sha256='788a8ddced8e80bf646cb7af4d0662391200a44e6e40e671f57c18d5095938e6')
          and len(req['source_sha256'])==138 and digest(Path(PRIOR).read_bytes())==req['source_sha256'][PRIOR],
          'different original 138-source request')
    official=verified_metadata(SPEC);out.mkdir(parents=True,exist_ok=False);docs=out/'native';docs.mkdir()
    files={};headers={};spec=dict(SPEC)
    with TemporaryDirectory(dir=out.parent) as scratch,OrderedOriginal(spec) as reader,ZipFile(reader) as arc:
        entries=arc.infolist();idx=inventory(entries)
        require_order=all(not(e.flag_bits&1) for e in entries)
        check(require_order,'encrypted member in original source')
        spec['strong_etag']=reader.directory.etag;reader.ordered()
        temp=Path(scratch)/'one-original-member'
        for e in sorted(entries,key=lambda item:item.header_offset):
            n=e.filename
            if e.is_dir():continue
            native=n.endswith(('.json','.jsonl'))
            dst=docs/n if native else temp
            files[n]=copy_member(arc,e,dst)
            if n.startswith('paid/'):
                try:headers[n]=original_paid_header(dst,IDENTITY)
                except (ValueError,KeyError,EOFError,BadZipFile,OSError,zlib.error) as exc:
                    headers[n]=dict(invalid_or_incomplete_original_header=repr(exc))
            if not native:temp.unlink()
        receipt=reader.verify()
    end,groups,fees,prefixes=validate(docs,files,headers,prior)
    appendices={}
    for name,obj in [('original-member-index.json',idx),('all-file-sha256.json',files),
                     ('all-native-paid-headers.json',headers),('fee-groups.json',groups)]:
        appendices[name]=dump(out/name,obj)
    report=dict(source=SPEC,official_source=official,original_request=binding(old),whole_source=receipt,
        file_count=len(files),zip_central_count=len(idx),expanded_bytes=sum(e['bytes'] for e in idx),
        native_roots={name:files[name] for name in ROOTS},appendices=appendices,fees=fees,
        original_current=end['current'],original_error=end['error'],unchanged_prior_journal_prefixes=prefixes,
        transient_full_zip_bytes=0,old_log_reads=0,new_science=0)
    raw=dump(out/'complete-r827-disk-failure-provider.json',report)
    print('R827_COMPLETE_DISK_FAILURE '+plain(dict(report,provider_member=raw)),flush=True)


if __name__=='__main__':main()
