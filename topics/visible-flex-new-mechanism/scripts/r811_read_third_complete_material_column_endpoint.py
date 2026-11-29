"""Read all directory records and every literal JSON document of the completed r811-112 allocation."""
from collections import Counter
import argparse
import json
import os
from pathlib import Path
import struct
import time
from zipfile import ZipFile
from r754_ranged_zip import REPO, RangedArchive, api
from r850_read_second_complete_native_archive_and_costs import (
    binding, check, copy_member, digest, inventory, ledger, plain, prefix_equal)

SOURCE = dict(run_id=46254744181, job_id=141320715230, head_sha='2b6ea86e81c8a95171dbfd94194b3c349e57cedf',
              naturally_completed_at='2026-11-29T12:04:56Z', expected_conclusion='success',
              artifact_id=15309549249, artifact_bytes=39368117735,
              artifact_sha256='bc7ee6886f0eaa7649865dd258895a926220ec1ecd858b889473a903f40ac931')
REQUEST = 'topics/visible-flex-new-mechanism/computations/request-r811-second-complete-material-column-resume-20261129.json'
PROVIDER = 'topics/visible-flex-new-mechanism/computations/r811-second-original-full-material-checkpoint-20261129.json'
ROOTS = ('terminal.json', 'continuation.json', 'input-identity.json', 'cost.jsonl')
PRE = 'previous-natural/46228171997/'
IDENT = '177f8a31e2781f19b065d9a892366019263b73ee1032d74a340fda630e3d201b'
NEXT = json.loads('{"key":[1.0,5,1,"train",1,{"dtype":"<f8","sha256":"efaef3795c48ad33bac4670b4c0ddc1a95cb712a09c5f110f8527140050eefc6","shape":[3251]},282,288,165,220,2080,2096],"kind":"r811_full_material_column_range","run":"46254744181-1"}')
LIVE_Q = {"dtype":"<f8","sha256":"efaef3795c48ad33bac4670b4c0ddc1a95cb712a09c5f110f8527140050eefc6","shape":[3251]}
LEAF = 'r811_current_complete_material_Householder_leaf'


def previous(native, entries, documents, fixed):
    history = native/PRE
    raw = (history/'complete-r811-second-natural-native-provider.json').read_bytes()
    check(binding(raw) == fixed['metadata_provider_member'], 'changed original received metadata')
    meta = json.loads(raw)
    check(meta['source'] == fixed['original'] and
          meta['scientific_evaluations'] == meta['old_log_reads'] == 0,
          'changed original allocator or cost attribution')
    olddocs = meta['native_documents']
    for name, pin in olddocs.items():
        if name in ROOTS:
            check(documents[PRE+name] == pin, 'changed archived native root '+name)
        elif name.startswith('previous-natural/'):
            check(documents[name] == pin, 'changed historical native document '+name)
    check(binding((history/'all-original-member-inventory.json').read_bytes()) == meta['full_member_index'],
          'different complete prior member directory')
    prior_index = json.loads((history/'all-original-member-inventory.json').read_bytes())
    hashes = json.loads((history/'all-original-member-hashes.json').read_bytes())
    check(len(prior_index) == meta['archive_members'] and len(hashes) == sum(not v['name'].endswith('/') for v in prior_index),
          'incomplete prior full native hash inventory')
    prior_paid = 0
    for old in prior_index:
        n = old['name']
        if n.endswith('/'):
            continue
        length, sha = hashes[n]
        check(length == old['bytes'] and len(bytes.fromhex(sha)) == 32, 'malformed old member SHA '+n)
        if n in olddocs:
            check(dict(bytes=length, sha256=sha) == olddocs[n], 'changed archived document hash '+n)
        if n.startswith('paid/'):
            now = entries[n]
            check(n.endswith('.npz') and now['CRC32'] == old['CRC32'] and now['bytes'] == length,
                  'old native object differs in complete directory '+n)
            prior_paid += 1
    check(prior_paid == 86180, 'different prior native inventory size')
    prefix_equal(history/'cost.jsonl', native/'cost.jsonl')
    restoration = json.loads((history/'restored-checkpoint-receipt.json').read_bytes())
    check(restoration['all_paid_native_headers'] == prior_paid and
          restoration['received']['whole_zip_sha256'] == meta['source']['artifact_sha256'],
          'different previous full restore')
    return meta


def analyze(native, records, documents, fixed):
    entries = {r['name']:r for r in records}
    prior = previous(native, entries, documents, fixed)
    rawfinal = (native/'terminal.json').read_bytes()
    check(len(rawfinal)==4396 and rawfinal.endswith(b'\n') and
          digest(rawfinal[:-1])=='49d3e4198c57dadc557d8cbd6009680fea93ba0cde3c8b354ff4a31a46d89fd6', 'different native final or recorded output')
    end = json.loads(rawfinal)
    state = json.loads((native/'continuation.json').read_bytes())
    actual_input = json.loads((native/'input-identity.json').read_bytes())
    check(IDENT == digest(plain(actual_input).encode()) == end['input_identity'] and
          end['run'] == '46254744181-1' and end['error'] is None and end['reason'] == 'wall_clock_exact_next_unpaid' and
          end['accepted'] == state['accepted'] == 0 and end['phase_index'] == state['index'] == 0 and
          end['current'] == state['current'] and state['current']['q'] == LIVE_Q and
          len(state['q']) == 3251 and digest(struct.pack('<3251d',*state['q'])) == LIVE_Q['sha256'] and
          plain(end['active_operation']) == plain(NEXT), 'changed actual state or typed pending key')
    check(state['model'] == 'R811 complete marked rings' and state['degree'] == 5 and
          state['iteration'] == state['current']['iteration'] == 0 and
          plain(state['phase_order']) == plain(end['phase_order']) and
          end['native_parent']['input_identity'] == 'd69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf' and
          actual_input['settings']['iterations'] == 8 and actual_input['settings']['level'] == 1,
          'changed ancestor or original schedule')
    counts = ledger(native/'cost.jsonl', IDENT, {n:r['bytes'] for n,r in entries.items()}, NEXT,end['run'])
    events = end['events']
    for ev, prefix in [('saved','finished_'),('start','started_')]:
        expected = {k[len(prefix):]:v for k,v in events.items() if k.startswith(prefix)}
        check(counts['this_run'][ev] == expected, 'changed original completion or start bill')
    prev = prior['actual_state']
    old_events = prev['original_events']
    combined = Counter(old_events)
    for event, by_kind in counts['this_run'].items():
        combined[event] += sum(by_kind.values())
    check(dict(combined) == counts['events'] and counts['this_run']['saved'][LEAF] == 105 and
          counts['saved_by_kind'][LEAF] == prev['all_saved_by_kind'][LEAF]+105,
          'changed earlier fees or complete whole-leaf count')
    return end, counts, prior


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'completed public native source required')
    req=Path(REQUEST).read_bytes()
    check(binding(req)==dict(bytes=24321,sha256='2536964e3c09a55e32b68873cc8b5b5d8870335ae54e0c140fad1a587b9d9db9'),'different actual request')
    body=json.loads(req); provider=Path(PROVIDER).read_bytes()
    check(len(body['source_sha256'])==112 and digest(provider)==body['source_sha256'][PROVIDER],
          'different original request or provider')
    for path,id_key in [('runs','run_id'),('jobs','job_id')]:
        with api('/actions/'+path+'/'+str(SOURCE[id_key])) as f: value=json.load(f)
        check(value['id']==SOURCE[id_key] and value['head_sha']==SOURCE['head_sha'] and
              value['conclusion']=='success' and value['status']=='completed','different official '+path)
        if path=='jobs':
            check(value['run_id']==SOURCE['run_id'] and value['completed_at']==SOURCE['naturally_completed_at'],
                  'different natural job time')
    start=time.monotonic();args.out.mkdir(parents=True,exist_ok=False);native=args.out/'native'
    (args.out/'original-request.json').write_bytes(req)
    with RangedArchive(SOURCE,authenticated=True) as rd, ZipFile(rd) as z:
        items=z.infolist()
        check(not any(i.flag_bits & 1 for i in items),'unexpected encrypted archive member')
        idx=inventory(items)
        data=plain(idx).encode();(args.out/'complete-original-member-index.json').write_bytes(data)
        docs={}
        for i in sorted(items,key=lambda item:item.header_offset):
            if not i.is_dir() and i.filename.endswith(('.json','.jsonl')):
                docs[i.filename]=copy_member(z,i,native/i.filename)
        end,counts,prior=analyze(native,idx,docs,json.loads(provider))
        groups=plain(counts.pop('groups')).encode();(args.out/'all-original-cost-groups.json').write_bytes(groups)
        report=dict(source=SOURCE,official=rd.provider,strong_etag=rd.etag,source_request=binding(req),
             inventory=binding(data),ordered_names_sha256=digest(plain([r['name'] for r in idx]).encode()),
             archive_members=len(idx),original_uncompressed_bytes=sum(r['bytes'] for r in idx),
             documents=docs,cost_groups=binding(groups),counts=counts,current=end['current']['q'],
             exact_next=NEXT,accepted=end['accepted'],previous_metadata=prior['source'],
             previous_native_provider=docs[PRE+'complete-r811-second-natural-native-provider.json'],previous_root=PRE,
             previous_paid=86180,total_leaves=counts['saved_by_kind'][LEAF],new_leaves=105,
             preserved_original_cost_prefix=True,full_source_zip_hash_recomputed=False,
             native_headers_and_complete_payload_hashes_deferred_to_restore=True,old_logs_read=0,science_evaluations=0,
             range_requests=rd.ranges,range_bytes=rd.bytes_received,elapsed=time.monotonic()-start)
    raw=(plain(report)+'\n').encode();(args.out/'complete-r811-112-original-provider.json').write_bytes(raw)
    print('R811_112_COMPLETE_ORIGINAL_METADATA',plain(dict(provider_member=binding(raw),**report)),flush=True)


if __name__=='__main__':
    main()
