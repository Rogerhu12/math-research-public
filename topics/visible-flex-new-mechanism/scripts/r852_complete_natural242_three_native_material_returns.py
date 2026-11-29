"""Read every original R852-242 operand and restore its three-generation native accounting."""
import argparse
from collections import Counter, defaultdict
import json
import math
import os
from pathlib import Path

import r852_complete_natural229_all_operands_and_costs as old
from r852_complete_natural229_all_operands_and_costs import CURRENT, SUB, DOCS, IDENT, read_header, array_id
from r852_native_first221_failed_material_checkpoint import pin, plain, digest, require, write


SOURCE=dict(run_id=46277173121,job_id=141390920885,head_sha='e09d0e3dba5f4a5942c10fc10d7bd74a26e96f7b',
    naturally_completed_at='2026-11-29T16:01:39Z',expected_conclusion='success',artifact_id=15318690852,
    artifact_bytes=22736520144,artifact_sha256='1457400c35dedef82af1c1eef7ff003b2506dd91bec74cd69af267b0e2079f7d')
RUN='46277173121-1'
REQUEST=dict(bytes=49317,sha256='2805f8828986d7c0db352ca9af9a33f31fa6b8b24b8327d814d40f37eb7eeaf4')
PUBLISHED=dict(bytes=36315,sha256='e825090790498820b9101c3d96cd37149ec5d8c1b39e9faf48e89078902e5388')
PREVIOUS_PROVIDER=dict(bytes=26282,sha256='5333235f0138a944d7debcc6f2394b594c3d7965306069644b70bd758c13844b')
NEXT=dict(run=RUN,kind='r829_changed_rows_of_one_true_control_interval',key=[1.0,5,1,'validation',2,SUB,270,276,165,220,3269,3270])
RUNS={old.OLD_RUN:1670,old.RUN:76782,RUN:108932}
LEAF='r852_true_all_column_Householder_leaf'


def read_original(out,published,payload=None,etag=None):
    # This original reader selects its unique root with the SHA of terminal.json
    # excluding exactly its one final LF. The mainline publication includes it.
    require(pin(published)==PUBLISHED and published.endswith(b'\n') and not published.endswith(b'\n\n'),
            'different published native endpoint')
    source,tag=old.SOURCE,old.PRINTED
    try:
        old.SOURCE,old.PRINTED=SOURCE,pin(published[:-1])
        return old.stream_archive(out,payload=payload,expected_tag=etag)
    finally:
        old.SOURCE,old.PRINTED=source,tag


def prior_source(native,ix,headers):
    hist=native/'previous-natural'/old.RUN
    receipt=json.loads((hist/'verified-scientific-restart.json').read_bytes())
    bundle=hist/'official-original-metadata'
    path,=bundle.rglob('r852-complete-229-native-provider.json')
    body=path.read_bytes();prev=json.loads(body)
    require(pin(body)==PREVIOUS_PROVIDER==receipt['provider_member'] and prev['original']==old.SOURCE
            and prev['identity']==IDENT and prev['native_units_per_run']=={old.OLD_RUN:1670,old.RUN:76782}
            and prev['entire_paid_objects']==78452 and prev['new_completed_leaves']==274 and
            plain(prev['exact_next_unpaid'])==plain(receipt['next'])==plain(old.NEXT),
            'different previous natural operand source')
    for name,expected in prev['metadata_members'].items():
        require(pin((path.parent/name).read_bytes())==expected,'different archived metadata '+name)
    old_inventory=json.loads((path.parent/'all-original-member-index.json').read_bytes())
    saved=json.loads((path.parent/'all-native-semantic-operands.json').read_bytes())
    accounted=json.loads((path.parent/'complete-cost-by-run-and-kind.json').read_bytes())
    old_issues=json.loads((path.parent/'full-failures-and-terminal-stack.json').read_bytes())
    rootprefix='previous-natural/'+old.RUN+'/'
    for n,row in old_inventory.items():
        where=rootprefix+n if n in DOCS else n
        require(ix[where][:3]==row[:3],'altered historical material object '+where)
    for n,rec in saved.items():
        require(rec['run'] in (old.OLD_RUN,old.RUN) and rec['sha256']==ix[n][1] and
                rec['bytes']==ix[n][0] and plain([IDENT,rec['kind'],rec['key']])==headers[n],
                'different prior native semantics '+n)
    oldcost=(hist/'cost.jsonl').read_bytes()
    require(len(saved)==78452 and pin(oldcost)==receipt['full_cost']==prev['full_cost']
            and len(receipt['actual_five_parent_receipts'])==5 and prev['accepted']==0
            and len(prev['first_failure'])==1 and not old_issues['terminal_deferred_outer_to_inner'],
            'different prior ledger, failed operation or physical parents')
    first=json.loads((hist/'first-new-native-transaction.json').read_bytes())
    bound=json.loads((hist/'new-cost-boundary.json').read_bytes())
    require(first==bound['exact_first_start'] and first['run']==RUN and first['event']=='start' and
            plain([first['kind'],first['key']])==plain([old.NEXT['kind'],old.NEXT['key']])
            and bound['old_cost']==prev['full_cost'],'different actual first resumed operation')
    return prev,saved,accounted,old_issues,oldcost,first


def verify(out,request,endpoint,payload=None,expected_tag=None):
    reqbody=request.read_bytes();pub=endpoint.read_bytes()
    require(pin(reqbody)==REQUEST,'different actual 242 bindings')
    req=json.loads(reqbody)
    native,ix,headers,transport=read_original(out,pub,payload,expected_tag)
    prev,saved,fees,issues,oldcost,first=prior_source(native,ix,headers)
    cost=(native/'cost.jsonl').read_bytes()
    require(cost.startswith(oldcost) and (native/'terminal.json').read_bytes()==pub,'different root ledger or terminal')
    current=json.loads((native/'continuation.json').read_bytes());term=json.loads(pub)
    inp=json.loads((native/'input-identity.json').read_bytes());parents=json.loads((native/DOCS[4]).read_bytes())
    require(len(req['source_sha256'])==242 and all(req['source_sha256'].get(old.ROOT+n)==v for n,v in inp['sha256'].items())
            and digest(plain(inp).encode())==current['identity']==term['input_identity']==IDENT and
            term['reason']=='exact_next_unpaid_at_clock' and term['error'] is None and term['run']==RUN
            and term['records']==current['records'] and term['retained']==current['retained'] and
            term['phase_index']==current['index']==0 and term['accepted']==current['accepted']==0 and
            term['parents']==parents==prev['parent_fee_and_frontier'] and
            term['current']['q']==current['current']['q']==array_id(current['q'])==CURRENT and
            term['current']['phase']==current['current']['phase']==1.0 and term['current']['degree']==current['degree']==5 and
            plain(term['next'])==plain(NEXT) and not term['all_declared_finite'] and
            not term['continuous_spatial_and_phase_certificate'],'different current identity, parents or unpaid subspace')
    stack=[];trailing=[];counts=defaultdict(Counter);new_faults=[];new=0
    tail=cost[len(oldcost):].splitlines()
    require(tail and json.loads(tail[0])==first,'missing actual checked first start')
    for line in tail:
        row=json.loads(line);k,e=row['kind'],row['event'];key=plain([IDENT,k,row['key']])
        require(row['run']==RUN and e in ('start','saved','failed','deferred'),'foreign charge')
        c=counts[k];c[e]+=1
        if e=='start':stack.append(key);trailing=[];continue
        require(stack and stack.pop()==key and math.isfinite(row['scientific_seconds']) and
                row['scientific_seconds']>=0,'unequal nested operation or scientific charge')
        c['scientific_seconds']+=row['scientific_seconds']
        if e!='saved':
            new_faults.append(row)
            if e=='deferred':trailing.append(key)
            continue
        trailing=[];name='paid/'+k+'-'+digest(key.encode())+'.npz'
        require(name not in saved and name=='paid/'+row['file'] and headers[name]==key and ix[name][0]==row['bytes'] and
                math.isfinite(row['archive_seconds']) and row['archive_seconds']>=0,'different new paid object')
        c['archive_seconds']+=row['archive_seconds'];new+=1
        saved[name]=dict(run=RUN,kind=k,key=row['key'],bytes=ix[name][0],sha256=ix[name][1])
    require(not stack and new==RUNS[RUN] and len(saved)==sum(RUNS.values()) and set(saved)==set(headers) and
            counts[LEAF]['saved']==134 and
            {k[9:]:v for k,v in term['unit_counts'].items() if k.startswith('finished_')}==
            {k:v['saved'] for k,v in counts.items() if v['saved']} and
            {k[8:]:v for k,v in term['unit_counts'].items() if k.startswith('started_')}==
            {k:v['start'] for k,v in counts.items() if v['start']} and
            'paid/'+NEXT['kind']+'-'+digest(plain([IDENT,NEXT['kind'],NEXT['key']]).encode())+'.npz' not in saved,
            'enumerated scientific fees, complete leaves or unpaid next differ')
    fees[RUN]={k:dict(v) for k,v in counts.items()}
    events=dict(failed_or_deferred=issues['failed_or_deferred']+new_faults,
        open_at_eof={**issues['open_at_eof'],RUN:[]},terminal_deferred_outer_to_inner=[json.loads(k) for k in reversed(trailing)])
    objects={'all-original-member-index.json':ix,'all-native-semantic-operands.json':saved,
             'complete-cost-by-run-and-kind.json':fees,'full-failures-and-terminal-stack.json':events,
             'complete-original-transport.json':transport}
    meta={}
    for n,value in objects.items():
        write(out/n,value);meta[n]=pin((out/n).read_bytes())
    provider=dict(original=SOURCE,original_request=REQUEST,printed_terminal=PUBLISHED,transport=transport,
        native_root={k:ix[k] for k in DOCS},full_cost=pin(cost),identity=IDENT,original_scientific_bindings=242,
        native_units_per_run=RUNS,entire_paid_objects=len(saved),new_completed_leaves=134,complete_leaves=408,
        first_failure=prev['first_failure'],first_ring_objects=73,previous_provider=PREVIOUS_PROVIDER,
        previous_full_cost=prev['full_cost'],first_actual_start=first,metadata_members=meta,accepted=0,
        parent_fee_and_frontier=parents,current_vector=CURRENT,saved_current=pin(plain(current['current']).encode()),
        memory_current=pin(plain(term['current']).encode()),exact_next_unpaid=NEXT,scientific_evaluations=0,old_log_reads=0)
    write(out/'r852-complete-242-native-provider.json',provider);(out/'original-242-request.json').write_bytes(reqbody)
    return {k:v for k,v in provider.items() if k not in ('parent_fee_and_frontier','transport','first_failure')} | dict(
        provider=pin((out/'r852-complete-242-native-provider.json').read_bytes()),whole=transport['whole'],
        members=transport['members'],files=transport['files'],expanded_bytes=transport['expanded_bytes'],
        terminal_deferred_outer_to_inner=events['terminal_deferred_outer_to_inner'])


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==old.REPO.lower(),
            'use the actual naturally completed original')
    p=argparse.ArgumentParser()
    for k in ('request','printed','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    print('R852_FULL_242_NATIVE_CHECKPOINT',plain(verify(a.out,a.request,a.printed)),flush=True)


if __name__=='__main__':main()
