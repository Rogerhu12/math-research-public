"""Receive the fifth R811 complete natural checkpoint, including all historical journals."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import struct
import time
from zipfile import ZipFile

from r754_ranged_zip import REPO,RangedArchive,api
from r850_read_second_complete_native_archive_and_costs import binding,check,copy_member,digest,inventory,ledger,plain,prefix_equal


CASES={
    'r811':dict(count=136,source=dict(run_id=46286772477,job_id=141421079862,head_sha='3b53068d5cd85bb7c834c0b3886a265e0ee95ead',
                 naturally_completed_at='2026-11-29T18:17:38Z',expected_conclusion='success',artifact_id=15323372314,
                 artifact_bytes=64171832312,artifact_sha256='928ec9bba4bf04261715e9f082f2eb9814056296000deb3781e09a0766196df6'),
              request='request-r811-fourth-complete-material-stencil-resume-20261129.json',request_pin=dict(bytes=32047,sha256='3145f3ee688eb5502daa8fae5c17d84c8361f800df794504150af5470eeb3cc4'),
              provider='r811-127-fourth-complete-material-checkpoint-20261129.json',endpoint='r811-actual136-entire-material-frontier-and-complete-cost-return-20261129.json',
              printed=dict(bytes=4393,sha256='821ba17f21a35e9b0b931586a201f46bb4cc58815385d2011229565d8a3a84ce'),
              previous_run=46272391794,previous_paid=142357,new_leaves=114,
              leaf='r811_current_complete_material_Householder_leaf',
              identity='177f8a31e2781f19b065d9a892366019263b73ee1032d74a340fda630e3d201b')}
BASE=Path('topics/visible-flex-new-mechanism/computations')
ROOTS=('terminal.json','continuation.json','input-identity.json','cost.jsonl')


def filepin(path):
    with path.open('rb') as f:return dict(bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())


def previous(case,native,entries,documents,d):
    spec=CASES[case];pre='previous-natural/'+str(spec['previous_run'])+'/';h=native/pre
    raw=(h/'official-metadata-provider.json').read_bytes();report=json.loads(raw)
    check(binding(raw)==d['metadata_member'] and report['source']==d['source']
          and report['old_logs_read']==report['science_evaluations']==0 and not report['full_source_zip_hash_recomputed'],
          'different previous administrative provider')
    short_raw=(h/'original-metadata-summary.json').read_bytes()
    short=json.loads(short_raw)
    check(binding(short_raw)==d['printed_metadata_pin'] and short_raw==Path(d['printed_metadata']).read_bytes()
          and short['provider_member']==binding(raw) and short['source']==report['source']
          and all(plain(short[k])==plain(report[k]) for k in ('current','exact_next','counts','inventory','cost_groups','strong_etag','archive_members'))
          and short['documents']==len(report['documents']) and report['total_leaves']==d['whole_leaves']==420
          and d['old_saved']==142357,'different fourth metadata original or full source inventory')
    check((h/'completed-source-and-metadata.json').read_bytes()==(BASE/spec['provider']).read_bytes() and
          (h/'actual-original-request.json').read_bytes()==Path(d['actual_prior_request']).read_bytes() and
          filepin(h/'actual-original-request.json')==report['source_request']
          and filepin(h/'all-original-cost-groups.json')==report['cost_groups']
          and filepin(h/'complete-original-member-index.json')==report['inventory'],
          'different literal prior request, fees or directory')
    ix=json.loads((h/'complete-original-member-index.json').read_bytes())
    hashes=json.loads((h/'all-original-member-hashes.json').read_bytes())
    check(len(ix)==report['archive_members'] and set(hashes)=={e['name'] for e in ix if not e['name'].endswith('/')},
          'different previous SHA inventory')
    roots=ROOTS
    for n,pin in report['documents'].items():
        check(documents.get(pre+n if n in roots else n)==pin,'different previous document '+n)
    for e in ix:
        n=e['name']
        if n.endswith('/'):continue
        size,sha=hashes[n]
        check(size==e['bytes'] and len(bytes.fromhex(sha))==32,'changed prior hash index '+n)
        if n in report['documents']:check(report['documents'][n]==dict(bytes=size,sha256=sha),'changed old document hash '+n)
        if n.startswith('paid/'):
            check(n.endswith('.npz') and entries[n]['bytes']==size and entries[n]['CRC32']==e['CRC32'],
                  'prior directory entry changed '+n)
    old=report['counts']['events']['saved']
    check(old==spec['previous_paid']==sum(n.startswith('paid/') for n in hashes),'different original paid-object count')
    prefix_equal(h/'cost.jsonl',native/'cost.jsonl')
    restored=json.loads((h/'restored-checkpoint-receipt.json').read_bytes())
    check(restored['verified_original_headers']==old and restored['archived_fees']==report['counts']['events']
          and restored['verified_whole_zip']['sha256']==d['source']['artifact_sha256']
          and restored['source_request']==report['source_request'] and plain(restored['source_frontier'])==plain(report['exact_next'])
          and restored['total_paid_leaves']==report['total_leaves'] and restored['current']==report['current'],
          'different prior full state restoration')
    return report,pre


def analyze(case,native,index,documents,provider,printed):
    cfg=CASES[case];E={v['name']:v for v in index};prior,pre=previous(case,native,E,documents,provider)
    raw=(native/'terminal.json').read_bytes()
    check(raw==printed and printed.endswith(b'\n') and not printed.endswith(b'\n\n'),
          'native terminal differs from the bound exact endpoint including its single final LF')
    end=json.loads(raw);cp=json.loads((native/'continuation.json').read_bytes())
    source=json.loads((native/'input-identity.json').read_bytes());ident=cfg['identity']
    n=3251;q=end['current']['q']
    check(digest(plain(source).encode())==ident==end['input_identity'] and
          end['run']==str(cfg['source']['run_id'])+'-1' and end['error'] is None and
          end['accepted']==cp['accepted']==end['phase_index']==cp['index']==0 and
          plain(end['current'])==plain(cp['current']) and q==prior['current'] and
          len(cp['q'])==n and binding(struct.pack('<'+str(n)+'d',*cp['q']))['sha256']==q['sha256'],
          'different true active controls or input')
    nxt=end['active_operation'];events=end['events']
    parent=end['native_parent']
    check(end['reason']=='wall_clock_exact_next_unpaid' and cp['model']=='R811 complete marked rings'
          and cp['degree']==5 and cp['iteration']==0 and source['settings']['iterations']==8 and source['settings']['level']==1
          and parent['input_identity']=='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf'
          and parent['pending_q']==dict(dtype='<f8',shape=[3250],sha256='2ebe881bbc85558eec42d6d63b0a1948b97081fc8520bd14898041b0785c3135')
          and nxt['kind']=='r811_full_material_column_range'
          and plain(nxt['key'])==plain([1.0,5,1,'train',1,q,456,462,110,165,2096,2112]),
          'different active material-column frontier or independently pending angular parent')
    check(type(nxt['key'][0]) is float and nxt['key'][0]==1 and nxt['run']==end['run'],'different literal phase or allocator')
    counts=ledger(native/'cost.jsonl',ident,{n:r['bytes'] for n,r in E.items()},nxt,end['run'])
    combined=Counter(prior['counts']['events'])
    for ev,bykind in counts['this_run'].items():combined[ev]+=sum(bykind.values())
    for ev,prefix in [('start','started_'),('saved','finished_')]:
        wanted={k[len(prefix):]:v for k,v in events.items() if k.startswith(prefix)}
        check(counts['this_run'][ev]==wanted,'different reported and written '+ev+' accounts')
    leaf=cfg['leaf'];extra=cfg['new_leaves']
    check(dict(combined)==counts['events'] and counts['this_run']['saved'][leaf]==extra
          and sum(counts['this_run']['saved'].values())==30481 and counts['events']['saved']==172838
          and counts['saved_by_kind'][leaf]==prior['total_leaves']+extra==534,'different cumulative checkpoint or full leaves')
    tail=[]
    with (native/'cost.jsonl').open('rb') as f:
        f.seek(documents[pre+'cost.jsonl']['bytes'])
        for line in f:
            row=json.loads(line);check(row['run']==end['run'],'unexpected continuation journal run')
            item=(row['kind'],plain(row['key']))
            if row['event']=='start':tail.append(item)
            elif row['event'] in ('saved','failed','deferred'):
                check(tail and tail.pop()==item,'different transaction nesting')
    return end,nxt,counts,prior,pre,tail


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--case',choices=CASES,required=True)
    parser.add_argument('--out',type=Path,required=True);a=parser.parse_args();cfg=CASES[a.case];source=cfg['source']
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'official public source required')
    request=BASE/cfg['request'];qraw=request.read_bytes();body=json.loads(qraw)
    provider=BASE/cfg['provider'];fixed=provider.read_bytes();printed=(BASE/cfg['endpoint']).read_bytes()
    check(binding(qraw)==cfg['request_pin'] and len(body['source_sha256'])==cfg['count'] and
          digest(fixed)==body['source_sha256'][str(provider)] and binding(printed)==cfg['printed'],
          'different source-bound request, continuation provider or endpoint')
    out=a.out;out.mkdir(parents=True,exist_ok=False);native=out/'native'
    (out/'actual-source-request.json').write_bytes(qraw)
    (out/'bound-scientific-archive.json').write_bytes((plain(dict(source=source,request=binding(qraw),endpoint=binding(printed)))+'\n').encode())
    for route,id_key in [('runs','run_id'),('jobs','job_id')]:
        with api('/actions/'+route+'/'+str(source[id_key])) as f: obj=json.load(f)
        check(obj['id']==source[id_key] and obj['head_sha']==source['head_sha'] and obj['status']=='completed' and
              obj['conclusion']==source['expected_conclusion'],'different source '+route)
        if route=='jobs':check(obj['run_id']==source['run_id'] and obj['completed_at']==source['naturally_completed_at'],
                               'different source job timestamp')
    start=time.monotonic()
    with RangedArchive(source,authenticated=True) as rd,ZipFile(rd) as z:
        infos=z.infolist();check(not any(i.flag_bits&1 for i in infos),'encrypted entry')
        ix=inventory(infos);raw=plain(ix).encode();(out/'complete-original-member-index.json').write_bytes(raw)
        docs={}
        for entry in sorted(infos,key=lambda i:i.header_offset):
            if not entry.is_dir() and entry.filename.endswith(('.json','.jsonl')):
                docs[entry.filename]=copy_member(z,entry,native/entry.filename)
        end,nxt,counts,prior,pre,stack=analyze(a.case,native,ix,docs,json.loads(fixed),printed)
        groups=plain(counts.pop('groups')).encode();(out/'all-original-cost-groups.json').write_bytes(groups)
        report=dict(source=source,official=rd.provider,strong_etag=rd.etag,source_request=binding(qraw),
                    inventory=binding(raw),ordered_names_sha256=digest(plain([v['name'] for v in ix]).encode()),
                    archive_members=len(ix),original_uncompressed_bytes=sum(v['bytes'] for v in ix),
                    documents=docs,cost_groups=binding(groups),counts=counts,current=end['current']['q'],
                    exact_next=nxt,accepted=end['accepted'],previous_metadata=prior['source'],previous_root=pre,
                    previous_native_provider=docs[pre+'official-metadata-provider.json'],previous_paid=cfg['previous_paid'],
                    total_leaves=counts['saved_by_kind'][cfg['leaf']],new_leaves=cfg['new_leaves'],
                    source_terminal=binding(printed),retained_open_starts=stack,preserved_original_cost_prefix=True,
                    full_source_zip_hash_recomputed=False,native_headers_and_complete_payload_hashes_deferred_to_restore=True,
                    old_logs_read=0,science_evaluations=0,range_requests=rd.ranges,range_bytes=rd.bytes_received,
                    elapsed=time.monotonic()-start)
    raw=(plain(report)+'\n').encode();(out/('complete-'+a.case+'-'+str(cfg['count'])+'-original-provider.json')).write_bytes(raw)
    print('COMPLETE_FIFTH_NATIVE_METADATA '+plain(dict(provider_member=binding(raw),source=source,
          documents=len(docs),current=report['current'],exact_next=nxt,archive_members=len(ix),cost_groups=report['cost_groups'],
          counts=counts,inventory=report['inventory'],strong_etag=report['strong_etag'],old_logs_read=0,science_evaluations=0)),flush=True)


if __name__=='__main__':
    main()
