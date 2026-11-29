"""Authenticate every original byte, native fee transaction and two distinct R805 fields."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import struct
import zlib
from tempfile import TemporaryDirectory
from zipfile import BadZipFile,ZipFile

from completed_artifact_prefetch_20261128 import REPO,verified_metadata
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r827_complete_disk_failure_native_checkpoint import original_paid_header,dump
from r827_r829_complete_natural_records import binding,check,copy_member,digest,inventory,plain,prefix_equal

SPEC=dict(run_id=46258927886,job_id=141333882989,head_sha='2b102948025e76e0e9bba5f69cccd9cde7903a84',
          naturally_completed_at='2026-11-29T13:10:08Z',expected_conclusion='failure',
          artifact_id=15311972794,artifact_bytes=100152128269,
          artifact_sha256='39a6b76b6eedf24b7a14975b8d3cfdc5810370c21efab9e043a3add4ab4e049e')
ID='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf'
NOW='46258927886-1'
REQ='topics/visible-flex-new-mechanism/computations/request-r805-paid5-complete-original-leaf-resume-20261129.json'
PRIOR='topics/visible-flex-new-mechanism/computations/r805-paid5-original-material-leaf-provider-20261129.json'
TERM='topics/visible-flex-new-mechanism/computations/r805-actual101-complete-six-accepted-original-return-20261129.json'
PRE='previous-natural/46246018695/'
ROOTS=('terminal.json','continuation.json','cost.jsonl','input-identity.json')
Q=dict(dtype='<f8',shape=[3250],sha256='1552b7e1304029bf9f87d14b6bc0f9d01623124c1d83cf97462a18d2ec34bfc0')
TRIAL=dict(dtype='<f8',shape=[3250],sha256='b6397d6df44ed81e3fa851ffad58ada2f0a13c962d9f9f6e5c00bac377f0e6ac')
NEXT=dict(kind='r805_all_original_marked_Gram_and_true_forced_rows',key=[1.0,5,1,'validation',2,TRIAL],run=NOW)


def members(output):
    files={};headers={};spec=dict(SPEC)
    docs=output/'native';docs.mkdir()
    with TemporaryDirectory(dir=output.parent) as tmp,OrderedOriginal(spec) as reader,ZipFile(reader) as archive:
        entries=archive.infolist();index=inventory(entries)
        check(all(not e.flag_bits&1 for e in entries),'encrypted original member')
        spec['strong_etag']=reader.directory.etag;reader.ordered()
        transient=Path(tmp)/'single-original-member'
        for entry in sorted(entries,key=lambda e:e.header_offset):
            n=entry.filename
            if entry.is_dir():continue
            doc=n.endswith(('.json','.jsonl'))
            dst=docs/n if doc else transient
            files[n]=copy_member(archive,entry,dst)
            if n.startswith('paid/'):
                try:headers[n]=original_paid_header(dst,ID)
                except (ValueError,KeyError,EOFError,BadZipFile,OSError,zlib.error) as exc:
                    headers[n]=dict(invalid_or_incomplete_original_header=repr(exc))
            if not doc:transient.unlink()
        whole=reader.verify()
    return index,files,headers,whole


def census(docs,files,headers,end,old):
    groups={};runs=Counter();seen=set();local=Counter();pending=[];torn=None
    target=plain([NEXT['kind'],NEXT['key']]);native='paid/'+NEXT['kind']+'-'+digest(plain([ID,NEXT['kind'],NEXT['key']]).encode())+'.npz'
    with (docs/'cost.jsonl').open('rb') as f:
        for line,raw in enumerate(f,1):
            try:row=json.loads(raw)
            except (ValueError,UnicodeError):
                check(not raw.endswith(b'\n') and not f.read(1),'malformed interior fee record')
                torn=dict(line=line,bytes=binding(raw),raw_hex=raw.hex());break
            event,run,kind=(row[k] for k in ('event','run','kind'));runs[run,event]+=1
            box=groups.setdefault(run,{}).setdefault(kind,{}).setdefault(event,dict(rows=0,fields={}))
            box['rows']+=1
            for k,v in row.items():
                if type(v) in (int,float) and any(t in k for t in ('seconds','bytes','duration','wall')):
                    x=box['fields'].setdefault(k,dict(count=0,total=0,minimum=v,maximum=v))
                    x['count']+=1;x['total']+=v;x['minimum']=min(x['minimum'],v);x['maximum']=max(x['maximum'],v)
            if run==NOW:
                local[event,kind]+=1
                if plain([kind,row['key']])==target:pending.append(dict(line=line,original=row))
            if event!='saved':continue
            nm=kind+'-'+digest(plain([ID,kind,row['key']]).encode())+'.npz';path='paid/'+nm
            check(row['file']==nm and path not in seen and files[path]['bytes']==row['bytes'] and
                  headers[path].get('canonical')==nm,'invalid saved native payload '+path)
            seen.add(path)
    check(native not in seen,'the recorded next operation already has a saved transaction')
    previous=json.loads((docs/(PRE+'all-original-member-hashes.json')).read_bytes())
    oldpaid={k:v for k,v in previous.items() if k.startswith('paid/')}
    check(len(oldpaid)==old['costs']['events']['saved']==28401 and
          all(files[k]==dict(bytes=z[0],sha256=z[1]) and k in seen for k,z in oldpaid.items()),
          'missing preexisting original paid object')
    differences={}
    for event,prefix in (('start','started_'),('saved','finished_')):
        wanted={k[len(prefix):]:v for k,v in end['events'].items() if k.startswith(prefix)}
        actual={k:v for (ev,k),v in local.items() if ev==event}
        differences[event]={k:[wanted.get(k,0),actual.get(k,0)] for k in set(wanted)|set(actual)
                            if wanted.get(k,0)!=actual.get(k,0)}
    extra=sorted(set(headers)-seen)
    check(end['events']['finished_r805_entire_new_two_half_householder_leaf']==1447 and
          end['events']['finished_r805_full_untruncated_signed_material_jacobian_spectra']==2 and
          end['events']['finished_r805_actual_all_coordinate_positions_two_sides_independent_direction']==8,
          'different reported physical work')
    return groups,dict(saved=len(seen),old_paid_verified=len(oldpaid),local_saved=sum(v for (e,k),v in local.items() if e=='saved'),
        local_start=sum(v for (e,k),v in local.items() if e=='start'),exact_next=NEXT,unpaid_member=native,
        frontier_rows=pending,unrecorded=extra,unrecorded_complete_canonical=[n for n in extra if headers[n].get('canonical')==n.split('/')[-1]],
        earlier_failed_history_preserved=True,reported_vs_written=differences,trailing_incomplete_fee=torn,
        event_totals=[dict(run=a,event=b,rows=x) for (a,b),x in sorted(runs.items())])


def validate(docs,files,headers,printed,old):
    end=json.loads(printed)
    term=(docs/'terminal.json').read_bytes() if (docs/'terminal.json').is_file() else b''
    try:native=json.loads(term)
    except (ValueError,UnicodeError):native=None
    terminal_relation=dict(native_member_present='terminal.json' in files,native_member=files.get('terminal.json'),
             same_after_one_LF=term==printed+b'\n',same_json=native==end,valid_native_json=native is not None)
    try:st=json.loads((docs/'continuation.json').read_bytes())
    except (ValueError,UnicodeError,FileNotFoundError):st=None
    check(digest(plain(json.loads((docs/'input-identity.json').read_bytes())).encode())==ID==end['input_identity'] and
          end['run']==NOW and end['accepted']==end['current']['iteration']==6 and end['current']['degree']==5 and
          end['current']['q']==Q and not end['current']['finite_fit'] and end['checked_geometry_count']==0 and
          end['reason']=='scientific_or_interface_failure' and end['error']=="OSError(28, 'No space left on device')" and
          plain(end['active_operation'])==plain(NEXT),'different actual 101-source failure')
    current_matches=False
    if isinstance(st,dict) and isinstance(st.get('q'),list) and len(st['q'])==3250:
        current_matches=(digest(struct.pack('<3250d',*st['q']))==Q['sha256'] and st.get('accepted')==6 and
                         st.get('current')==end['current'] and st.get('iteration')==6)
    for k,p in old['native_documents'].items():
        if k in ROOTS:
            check(files[PRE+k]==p,'different immediate previous root '+k)
        elif k.startswith('previous-natural/'):
            check(files[k]==p,'different historical checkpoint '+k)
    costs=sorted(n for n in files if n.startswith('previous-natural/') and n.count('/')==2 and n.endswith('/cost.jsonl'))
    check(set(costs)==set(old['previous_complete_journal_prefixes'])|{PRE+'cost.jsonl'},'different original prefix set')
    for n in costs:prefix_equal(docs/n,docs/'cost.jsonl')
    groups,fees=census(docs,files,headers,end,old)
    return groups,fees,costs,terminal_relation,dict(native_continuation_present=st is not None,
        matches_exact_accepted_state=current_matches,accepted=(st or {}).get('accepted'),
        iteration=(st or {}).get('iteration'),printed_current_q=Q,pending_trial_q=TRIAL)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True)
    out=parser.parse_args().out
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'public Actions administrative input required')
    original_request=Path(REQ).read_bytes();req=json.loads(original_request)
    printed=Path(TERM).read_bytes()
    if printed.endswith(b'\n'):printed=printed[:-1]
    check(binding(original_request)==dict(bytes=21339,sha256='b2da3770f1ba1ad1c2926478ca4cdf332c7a873358f23c38e6121b073fc0bc10') and
          len(req['source_sha256'])==101 and digest(Path(PRIOR).read_bytes())==req['source_sha256'][PRIOR] and
          binding(printed)==dict(bytes=67300,sha256='52ae816b52d71b762275aa8e0780ba06065b0a63282bab03f9b1117571bf6e86'),
          'different actual input, previous five-accepted provider, or printed terminal')
    old=json.loads(Path(PRIOR).read_bytes())['original'];official=verified_metadata(SPEC)
    out.mkdir(parents=True,exist_ok=False)
    idx,files,headers,whole=members(out)
    groups,fees,prefixes,terminal_relation,checkpoint=validate(out/'native',files,headers,printed,old)
    appendices={}
    for n,x in [('original-member-index.json',idx),('all-file-sha256.json',files),
                ('all-native-paid-headers.json',headers),('fee-groups.json',groups)]:
        appendices[n]=dump(out/n,x)
    report=dict(source=SPEC,official_source=official,whole_source=whole,original_request=binding(original_request),
       printed_terminal=binding(printed),terminal_relation=terminal_relation,current_checkpoint=checkpoint,
       error=json.loads(printed)['error'],native_roots={n:files.get(n) for n in ROOTS},archive_members=len(idx),
       uncompressed_bytes=sum(z['bytes'] for z in idx),fees=fees,appendices=appendices,
       previous_journal_prefixes=prefixes,whole_zip_sha256_recomputed=True,new_science=0,old_log_reads=0)
    member=dump(out/'complete-r805-sixth-disk-failure-provider.json',report)
    print('R805_COMPLETE_SIXTH_DISK_FAILURE '+plain(dict(report,provider_member=member)),flush=True)


if __name__=='__main__':main()
