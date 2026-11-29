"""Authenticate the complete R827-161, R852-252 or R850-251 native archive and transaction history."""
import argparse
from collections import Counter
import hashlib
import json
import math
import os
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import traceback
from zipfile import ZipFile

from r827_complete_disk_failure_native_checkpoint import (
    OrderedOriginal, REPO, ROOTS, binding, check, copy_member, digest, dump, inventory,
    original_paid_header, plain, prefix_equal, verified_metadata,
)
from r827_r829_complete_natural_records import ledger

BASE = Path('topics/visible-flex-new-mechanism/computations')
CASES = {
  "827": {
    "case": "r827",
    "count": 161,
    "source": {
      "run_id": 46290924758,
      "job_id": 141434115316,
      "head_sha": "fc39417ccc7f9a8419e5f9f23c4b2c7e563e4ce6",
      "naturally_completed_at": "2026-11-29T19:08:38Z",
      "expected_conclusion": "success",
      "artifact_id": 15324953064,
      "artifact_bytes": 63117068920,
      "artifact_sha256": "68dfe55e9dc490b8fac6955ad8d75dc07ef5f6de11549683da245ae41d598cb7"
    },
    "request": "request-r827-resume-accepted-material-and-unpaid-809-ring-20261129.json",
    "request_pin": {
      "bytes": 37872,
      "sha256": "818385888c82433d9b3a545eb346dec9686e8d891ae3688221b36e225a1a9bc3"
    },
    "endpoint": "r827-actual161-complete-source-speed-native-and-unpaid-frontier-20261129.json",
    "published": {
      "bytes": 5715,
      "sha256": "235523e6be7e5415677e90dbf6f5a943825a5356b22c8742c3f5cb333aaa3f79"
    },
    "provider": "r827-complete148-accepted-control-original-and-frontier-20261129.json",
    "oldrun": "46273120289",
    "previous": 60689,
    "new_saved": 30589,
    "new_leaves": 32,
    "donors": 3,
    "identity": "8b08b2c1789b944f2b970f2b947e23d9e9276f473a6f650cef004c2aa506b24e",
    "accepted": 1,
    "current": {
      "dtype": "<f8",
      "sha256": "b07e50bd73644063ba2da890d7047e59fef4e32116bdba5ce32ee071712e27d7",
      "shape": [
        3269
      ]
    },
    "next_pin": {
      "bytes": 451,
      "sha256": "edd6bc2086b7654a4b6e861f0583e416040b15625c1518d8be1e82f747acb47a"
    },
    "leaf": "r827_true_all_column_Householder_leaf"
  },
  "850": {
    "case": "r850",
    "count": 251,
    "source": {
      "run_id": 46292258687,
      "job_id": 141438267343,
      "head_sha": "09e1155452393dad184d4fca3343f6a0d82a44a6",
      "naturally_completed_at": "2026-11-29T19:10:42Z",
      "expected_conclusion": "success",
      "artifact_id": 15325137943,
      "artifact_bytes": 49528254413,
      "artifact_sha256": "d2c10e855a92472f61f552f66923374b8ffb5a04059531e0438b3a2b45ef3f85"
    },
    "request": "request-r850-authenticated-source-closure-and-original-545-leaf-state-20261129.json",
    "request_pin": {
      "bytes": 53767,
      "sha256": "048bbee0936737405944e6ecfaa4bba044044c60acdfccb40996a35c2ee32c9a"
    },
    "endpoint": "r850-actual251-complete-axial-material-native-and-unpaid-frontier-20261129.json",
    "published": {
      "bytes": 33542,
      "sha256": "87f3b8c26a6611c651c44f48c20d9c3dc92b0619e271c4e3ceb636df06056807"
    },
    "provider": "r850-233-fourth-complete-native-material-checkpoint-20261129.json",
    "oldrun": "46272391951",
    "previous": 373557,
    "new_saved": 112028,
    "new_leaves": 138,
    "donors": 4,
    "identity": "ad4eec76e0ea0b275b75dfdc7f540e118720e56178e514326d9d472717710273",
    "accepted": 0,
    "current": {
      "dtype": "<f8",
      "sha256": "cc109f74a59a93bfa4540add68325c1b5ce26fe1c151e2535dfed7bcb7d1edd0",
      "shape": [
        3851
      ]
    },
    "next_pin": {
      "bytes": 243,
      "sha256": "6b261adf5794176833e86c57e94ecf8f47ff1a031258a62e35e889a9b8e9859f"
    },
    "leaf": "r850_true_all_column_Householder_leaf"
  },
  "852": {
    "case": "r852",
    "count": 252,
    "source": {
      "run_id": 46290924747,
      "job_id": 141434115499,
      "head_sha": "fc39417ccc7f9a8419e5f9f23c4b2c7e563e4ce6",
      "naturally_completed_at": "2026-11-29T18:42:45Z",
      "expected_conclusion": "success",
      "artifact_id": 15324636245,
      "artifact_bytes": 34226178035,
      "artifact_sha256": "72afca1d08485329ecf53567bef3e5941499861de6e9102cf6fc8f6548fb5465"
    },
    "request": "request-r852-complete408-native-validation-columns-20261129.json",
    "request_pin": {
      "bytes": 53470,
      "sha256": "0e8b6b109b3e8c377fcd4de82fb687f368e2cfdd7d8caf9dbca350a74ab63c32"
    },
    "endpoint": "r852-actual252-complete-transverse-material-native-and-unpaid-frontier-20261129.json",
    "published": {
      "bytes": 36319,
      "sha256": "1714357085acec107ca1d94f1492334c6339f7a3443b2588b28619660e1d5084"
    },
    "provider": "r852-complete242-original-validation-and-ledger-20261129.json",
    "oldrun": "46277173121-1",
    "previous": 187384,
    "new_saved": 104851,
    "new_leaves": 129,
    "donors": 5,
    "identity": "4707185094f1da9e0db2575f132c6e9fddc6402fbe8cad49766e783b0a61a03d",
    "accepted": 0,
    "current": {
      "dtype": "<f8",
      "sha256": "51755b7d9532c51e3d2b4386d2c18bf3fd7a455963a3ed2334fbcdb10bf3f2c6",
      "shape": [
        3854
      ]
    },
    "next_pin": {
      "bytes": 243,
      "sha256": "5603581e9bfd33aaf7e3cd864123733e787ab4459d02fefaaa35cc44130a5356"
    },
    "leaf": "r852_true_all_column_Householder_leaf"
  }
}


def read(path):
    return json.loads(path.read_bytes())


def pin(path):
    with path.open('rb') as f:
        return dict(bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())


def archived_history(cfg, native, files, headers):
    case=cfg['case']
    prefix='previous-natural/'+cfg['oldrun']+'/'
    hist=native/prefix
    previous=read(BASE/cfg['provider'])
    fee_pin=files[prefix+'cost.jsonl']
    if case=='r827':
        meta=hist/'complete-accepted-original-metadata'/'metadata'
        path=meta/'complete-r827-148-original-provider.json'
        report=read(path)
        check(pin(path)==previous['metadata_member'] and
              pin(hist/'accepted-original-allocation.json')==pin(BASE/cfg['provider']) and
              all(pin(meta/name)==v for name,v in report['appendices'].items()),'original R827 metadata')
        old=read(meta/'all-file-sha256.json')
        old_headers=read(meta/'all-native-paid-headers.json')
        check(all(headers.get(n)==v for n,v in old_headers.items()) and len(old_headers)==cfg['previous'],
              'R827 accepted operands or headers')
        accepted=report['actual']['accepted_step']
        check(files[accepted['member']]==accepted['pin'] and accepted['accepted']==cfg['current'],
              'original paid physical step at the accepted control')
        rec=read(hist/'source-receipt.json')
        check(rec['source_cost']==fee_pin and rec['preserved_scientific_units']==cfg['previous'] and
              rec['accepted_q']==cfg['current'] and rec['new_scientific_units']==0,'R827 restore receipt')
        guard=read(hist/'new-cost-boundary.json')
        first=guard['first_starts']
        expected=guard['original_deferred_outer_to_inner']+[[rec['exact_next']['kind'],rec['exact_next']['key']]]
        check(guard['original']==fee_pin and guard['original_unpaid']==rec['exact_next'],'R827 source reentry')
    elif case=='r852':
        path,=(hist/'official-original-metadata').rglob('r852-complete-242-native-provider.json')
        report=read(path)
        check(pin(path)==previous['provider_member'] and
              all(pin(path.parent/k)==v for k,v in report['metadata_members'].items()),'R852 complete metadata')
        index=read(path.parent/'all-original-member-index.json')
        old={n:dict(bytes=v[0],sha256=v[1]) for n,v in index.items()}
        del index
        paid=read(path.parent/'all-native-semantic-operands.json')
        check(len(paid)==cfg['previous'] and all(
            n in headers and old[n]==dict(bytes=v['bytes'],sha256=v['sha256']) and
            headers[n]['semantic_sha256']==digest(plain([cfg['identity'],v['kind'],v['key']]).encode())
            for n,v in paid.items()),'R852 historical material operands')
        rec=read(hist/'verified-scientific-restart.json')
        check(rec['full_cost']==fee_pin and rec['confirmed_native_units']==cfg['previous'] and
              rec['current']==cfg['current'] and rec['new_science_units']==0 and
              len(rec['actual_five_parent_receipts'])==5,'R852 full previous ledger or physical donors')
        first=read(hist/'ordered-native-transaction-reentry.json')
        expected=[part[1:] for part in rec['pending_outer']]+[[rec['next']['kind'],rec['next']['key']]]
        guard=read(hist/'new-cost-boundary.json')
        check(guard['exact_first_start']==first[0] and guard['entered']==guard['expected']==len(first)
              and guard['old_cost']==fee_pin,'R852 guarded reentry')
    else:
        path=hist/'official-metadata-provider.json'
        report=read(path)
        check(pin(path)==previous['metadata_member'] and
              pin(hist/'completed-source-and-metadata.json')==pin(BASE/cfg['provider']) and
              pin(hist/'all-original-cost-groups.json')==report['cost_groups'] and
              pin(hist/'complete-original-member-index.json')==report['inventory'],'R850 complete metadata')
        old={n:dict(bytes=v[0],sha256=v[1]) for n,v in read(hist/'all-original-member-hashes.json').items()}
        rec=read(hist/'restored-checkpoint-receipt.json')
        closure=read(hist/'new-ancestor-administration'/'original-246-closure-path-failure'/'four-consumer-readback.json')
        check(rec['verified_original_headers']==cfg['previous'] and rec['current']==cfg['current'] and
              rec['total_paid_leaves']==545 and rec['archived_fees']==report['counts']['events'] and
              rec['source_frontier']==report['exact_next'] and report['documents']['cost.jsonl']==fee_pin and
              len(closure['copies'])==4 and closure['science_evaluations']==0,'R850 previous source or four consumers')
        first=[];expected=[]
    check(sum(n.startswith('paid/') for n in old)==cfg['previous'] and
          all(files.get(prefix+n if n in ROOTS else n)==v for n,v in old.items()),
          'one or more historical archive members missing or changed')
    check(plain([[e['kind'],e['key']] for e in first])==plain(expected),'different charged prefix')
    previous_fee_paths=[]
    for path in native.glob('previous-natural/*/cost.jsonl'):
        prefix_equal(path,native/'cost.jsonl')
        previous_fee_paths.append([str(path.relative_to(native)),pin(path)])
    check(prefix+'cost.jsonl' in {r[0] for r in previous_fee_paths},'missing original journal')
    return dict(provider_member=previous['provider_member' if case=='r852' else 'metadata_member'],
                original_cost=fee_pin,complete_prior_files=len(old),prior_journal_prefixes=sorted(previous_fee_paths),
                previous_saved=cfg['previous'],expected_original_reentry=expected,actual_original_first_starts=first)


def analysis(cfg,native,files,headers):
    ident=cfg['identity'];raw=(native/'terminal.json').read_bytes()
    check(raw==(BASE/cfg['endpoint']).read_bytes() and raw.endswith(b'\n') and not raw.endswith(b'\n\n') and
          binding(raw)==cfg['published'],'different literal native endpoint')
    term=json.loads(raw);cp=read(native/'continuation.json');inp=read(native/'input-identity.json')
    parents=read(native/ROOTS[-1]);front=term['next'];run=term['run'];vec=cfg['current']
    check(digest(plain(inp).encode())==cp['identity']==term['input_identity']==ident and
          inp['settings']['iterations']==8 and inp['settings']['level']==1 and
          len(inp['settings']['receipts'])==cfg['donors'] and term['parents']==parents and
          term['accepted']==cp['accepted']==cfg['accepted'] and term['phase_index']==cp['index']==0 and
          term['retained']==cp['retained'] and term['records']==cp['records'] and term['error'] is None and
          not term['all_declared_finite'] and not term['continuous_spatial_and_phase_certificate'] and
          run==str(cfg['source']['run_id'])+'-1' and term['reason']=='exact_next_unpaid_at_clock',
          'different original physical allocation or checkpoint')
    q=cp['q']
    check(vec==term['current']['q']==cp['current']['q'] and vec['shape']==[len(q)] and
          digest(struct.pack('<'+str(len(q))+'d',*q))==vec['sha256'] and front['run']==run and
          type(front['key'][0]) is float and front['key'][0]==1.0 and
          binding(plain(front).encode())==cfg['next_pin'],'different current or literal unpaid operation')
    history=archived_history(cfg,native,files,headers)
    counts=ledger(native/'cost.jsonl',ident,{n:r['bytes'] for n,r in files.items()},front,run)
    groups=counts.pop('groups')
    for event,tag in [('start','started_'),('saved','finished_')]:
        expected={k[len(tag):]:v for k,v in term['unit_counts'].items() if k.startswith(tag)}
        check(expected==counts['this_run'][event],'different original '+event+' counts')
    check(len(headers)==counts['events']['saved']==cfg['previous']+cfg['new_saved'] and
          sum(counts['this_run']['saved'].values())==cfg['new_saved'] and
          counts['this_run']['saved'][cfg['leaf']]==cfg['new_leaves'],'different paid arrays or full leaves')
    stack=[];trailing=[];nonsaved=[];starts=[]
    with (native/'cost.jsonl').open('rb') as f:
        f.seek(history['original_cost']['bytes'])
        for rawline in f:
            event=json.loads(rawline);op=[event['kind'],event['key']];e=event['event']
            check(event['run']==run and e in ('start','saved','deferred','failed'),'foreign transaction')
            if e=='start':
                stack.append(op);trailing=[]
                if len(starts)<len(history['actual_original_first_starts']):starts.append(event)
            else:
                check(stack and plain(stack.pop())==plain(op) and
                      math.isfinite(event['scientific_seconds']) and event['scientific_seconds']>=0,
                      'nonmatching transaction or invalid fee')
                if e=='deferred':trailing.append(op)
                else:trailing=[]
                if e!='saved':nonsaved.append(event)
    check(plain(starts)==plain(history['actual_original_first_starts']),'historical guard and actual starts differ')
    return dict(current=vec,accepted=cfg['accepted'],native_cp_current=binding(plain(cp['current']).encode()),
        printed_current=binding(plain(term['current']).encode()),exact_next=front,
        original_outer_to_inner=list(reversed(trailing)),open_at_eof=stack,events=counts,history=history,
        donor_receipts=inp['settings']['receipts']),groups,nonsaved


def receive(case,out,payload=None,expected_tag=None):
    cfg=CASES[case];source=cfg['source'];request=BASE/cfg['request'];parent=BASE/cfg['provider']
    raw=request.read_bytes();rq=json.loads(raw);published=(BASE/cfg['endpoint']).read_bytes()
    check(binding(raw)==cfg['request_pin'] and len(rq['source_sha256'])==cfg['count'] and
          rq['source_sha256'][str(parent)]==pin(parent)['sha256'] and binding(published)==cfg['published'],
          'different actual request, prior allocation or terminal')
    off=verified_metadata(source);dump(out/'official-allocation.json',off)
    native=out/'native' if payload is None else payload
    native.mkdir(parents=True,exist_ok=False)
    files={};headers={};spec=dict(source)
    with TemporaryDirectory(dir=out.parent) as scratch, OrderedOriginal(spec) as archive, ZipFile(archive) as z:
        infos=z.infolist();ix=inventory(infos);names={i.filename for i in infos}
        roots=[]
        for e in infos:
            if e.filename.rsplit('/',1)[-1]!='terminal.json':continue
            prefix=e.filename[:-len('terminal.json')]
            if all(prefix+n in names for n in ROOTS) and z.read(e)==published:roots.append(prefix)
        check(len(roots)==1 and not any(i.flag_bits&1 for i in infos),'ambiguous or encrypted scientific payload')
        base=roots[0];tag=archive.directory.etag
        check(isinstance(tag,str) and tag.startswith('"') and tag.endswith('"') and len(tag)>2 and
              (expected_tag is None or tag==expected_tag),'missing or changed strong ETag')
        spec['strong_etag']=tag
        dump(out/'central-directory-receipt.json',dict(source=source,strong_etag=tag,members=len(ix),prefix=base))
        archive.ordered()
        for e in sorted(infos,key=lambda i:i.header_offset):
            if e.is_dir():continue
            check(e.filename.startswith(base),'file outside the scientific root: '+e.filename)
            n=e.filename[len(base):];paid=n.startswith('paid/')
            retain=payload is not None or (not paid and n.endswith(('.json','.jsonl')))
            dest=native/n if retain else Path(scratch)/'operand'
            files[n]=copy_member(z,e,dest)
            if paid:
                header=original_paid_header(dest,cfg['identity'])
                check(n=='paid/'+header['canonical'],'different operand name '+n)
                headers[n]=header
            if not retain:dest.unlink()
        whole=archive.verify()
    act,groups,nonsaved=analysis(cfg,native,files,headers)
    appendices={}
    for n,v in [('complete-zip-central-directory.json',ix),('all-file-sha256.json',files),
                ('all-paid-native-headers.json',headers),('complete-cost-groups.json',groups),
                ('new-deferred-and-failed-transactions.json',nonsaved)]:
        appendices[n]=dump(out/n,v)
    report=dict(source=source,official=off,whole=whole,source_request=cfg['request_pin'],printed=cfg['published'],
                original_run_prefix=base,native_roots={n:files[n] for n in ROOTS},appendices=appendices,
                total_files=len(files),central_members=len(ix),expanded_bytes=sum(r['bytes'] for r in files.values()),
                native_paid=len(headers),totals_by_run={k:sum(v.get('saved',{}).get('rows',0) for v in d.values()) for k,d in groups.items()},
                original=act,science_evaluations=0,old_log_reads=0)
    p=dump(out/('complete-r'+case+'-native-and-frontier-provider.json'),report)
    return dict(provider_member=p,source=source,whole=whole,source_request=cfg['request_pin'],printed=cfg['published'],
                native_paid=len(headers),new_paid=cfg['new_saved'],new_leaves=cfg['new_leaves'],
                all_leaves=act['events']['saved_by_kind'][cfg['leaf']],current=act['current'],exact_next=act['exact_next'],
                terminal_deferred=act['original_outer_to_inner'],open_at_eof=act['open_at_eof'],
                accepted=act['accepted'],native_roots=report['native_roots'],appendices=appendices,
                expanded_bytes=report['expanded_bytes'],total_files=report['total_files'],scientific_evaluations=0)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--case',choices=CASES,required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    check(os.getenv('GITHUB_ACTIONS')=='true' and os.getenv('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'original public Actions allocation required')
    try:print('COMPLETE_MATERIAL_OPERANDS '+plain(receive(a.case,a.out)),flush=True)
    except BaseException as error:
        dump(a.out/'administrative-failure.json',dict(error=repr(error),traceback=traceback.format_exc(),science=0))
        raise


if __name__=='__main__':main()
