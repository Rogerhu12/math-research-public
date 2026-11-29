"""Read all directory records and every literal JSON document of the completed r850-220 allocation."""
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

SOURCE = dict(run_id=46258927895, job_id=141333883158, head_sha='2b102948025e76e0e9bba5f69cccd9cde7903a84',
              naturally_completed_at='2026-11-29T12:57:36Z', expected_conclusion='success',
              artifact_id=15311730934, artifact_bytes=30421395564,
              artifact_sha256='92f191cad43af7292de0c1b9065f2b53b215f753b997affb82bfd3daf3fcc683')
REQUEST = 'topics/visible-flex-new-mechanism/computations/request-r850-complete-318-leaves-original-annulus-20261129.json'
PROVIDER = 'topics/visible-flex-new-mechanism/computations/r850-second-213-complete-native-material-checkpoint-20261129.json'
ROOTS = ('terminal.json', 'continuation.json', 'input-identity.json', 'cost.jsonl', 'original-parent-costs-and-independent-frontiers.json')
PRE = 'previous-natural/46247794692/'
IDENT = 'ad4eec76e0ea0b275b75dfdc7f540e118720e56178e514326d9d472717710273'
NEXT = json.loads('{"key":[1.0,5,1,2,{"dtype":"<f8","sha256":"63c506b89a4b74d225b51a7080ef420638a0a5e5ad52a4eceb9d709bfa225134","shape":[3536]},"0x1.9c31b2b8ddbafp-3",{"dtype":"<f8","sha256":"9574ad6e40d46d916f05c1352dd071d95f0b81344282c2086e6ce8d767c86cd0","shape":[23]},[3464,3476],false],"kind":"r835_literal_displacement_with_true_old_and_new_material_columns","run":"46258927895-1"}')
LIVE_Q = {"dtype":"<f8","sha256":"cc109f74a59a93bfa4540add68325c1b5ce26fe1c151e2535dfed7bcb7d1edd0","shape":[3851]}
LEAF = 'r850_true_all_column_Householder_leaf'


def previous(native, entries, documents, fixed):
    history = native/PRE
    raw = (history/'original-official-native-metadata.json').read_bytes()
    check(binding(raw) == fixed['metadata_member'], 'changed original received metadata')
    meta = json.loads(raw)
    check(meta['source'] == fixed['source'] and
          meta['science_evaluations'] == meta['old_logs_read'] == 0,
          'changed original allocator or cost attribution')
    olddocs = meta['documents']
    for name, pin in olddocs.items():
        if name in ROOTS:
            check(documents[PRE+name] == pin, 'changed archived native root '+name)
        elif name.startswith('previous-natural/'):
            check(documents[name] == pin, 'changed historical native document '+name)
    check(binding((history/'full-original-inventory.json').read_bytes()) == meta['inventory'],
          'different complete prior member directory')
    prior_index = json.loads((history/'full-original-inventory.json').read_bytes())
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
    check(prior_paid == 189567, 'different prior native inventory size')
    prefix_equal(history/'cost.jsonl', native/'cost.jsonl')
    restoration = json.loads((history/'restored-checkpoint-receipt.json').read_bytes())
    check(restoration['retained_scientific_units'] == prior_paid and
          restoration['verified_whole_zip']['sha256'] == meta['source']['artifact_sha256'],
          'different previous full restore')
    return meta


def analyze(native, records, documents, fixed):
    entries = {r['name']:r for r in records}
    prior = previous(native, entries, documents, fixed)
    rawfinal = (native/'terminal.json').read_bytes()
    check(len(rawfinal)==33870 and rawfinal.endswith(b'\n') and
          digest(rawfinal[:-1])=='567ad24e6e13aa92a018d18e106ba3fc0f9dc6c54a8cd43a16c813867929c3af', 'different native final or recorded output')
    end = json.loads(rawfinal)
    state = json.loads((native/'continuation.json').read_bytes())
    actual_input = json.loads((native/'input-identity.json').read_bytes())
    check(IDENT == digest(plain(actual_input).encode()) == end['input_identity'] and
          end['run'] == '46258927895-1' and end['error'] is None and end['reason'] == 'exact_next_unpaid_at_clock' and
          end['accepted'] == state['accepted'] == 0 and end['phase_index'] == state['index'] == 0 and
          end['current'] == state['current'] and state['current']['q'] == LIVE_Q and
          len(state['q']) == 3851 and digest(struct.pack('<3851d',*state['q'])) == LIVE_Q['sha256'] and
          plain(end['next']) == plain(NEXT), 'changed actual state or typed pending key')
    check(state['identity'] == IDENT and end['parents'] == json.loads((native/ROOTS[-1]).read_bytes()) and
          set(actual_input['settings']['receipts']) == {'meridian','cartesian','angular','speed'} and
          state['records'] == end['records'] == [], 'changed native donor frontiers')
    counts = ledger(native/'cost.jsonl', IDENT, {n:r['bytes'] for n,r in entries.items()}, NEXT,end['run'])
    events = end['unit_counts']
    for ev, prefix in [('saved','finished_'),('start','started_')]:
        expected = {k[len(prefix):]:v for k,v in events.items() if k.startswith(prefix)}
        check(counts['this_run'][ev] == expected, 'changed original completion or start bill')
    prev = prior['counts']
    old_events = prev['events']
    combined = Counter(old_events)
    for event, by_kind in counts['this_run'].items():
        combined[event] += sum(by_kind.values())
    check(dict(combined) == counts['events'] and counts['this_run']['saved'][LEAF] == 122 and
          counts['saved_by_kind'][LEAF] == prev['saved_by_kind'][LEAF]+122,
          'changed earlier fees or complete whole-leaf count')
    return end, counts, prior


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'completed public native source required')
    req=Path(REQUEST).read_bytes()
    check(binding(req)==dict(bytes=44212,sha256='943f327f707d24d3964e92ede27a8bedd0d7b57313e36c10f5ffec07a70655c0'),'different actual request')
    body=json.loads(req); provider=Path(PROVIDER).read_bytes()
    check(len(body['source_sha256'])==220 and digest(provider)==body['source_sha256'][PROVIDER],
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
             previous_native_provider=docs[PRE+'original-official-native-metadata.json'],previous_root=PRE,
             previous_paid=189567,total_leaves=counts['saved_by_kind'][LEAF],new_leaves=122,
             preserved_original_cost_prefix=True,full_source_zip_hash_recomputed=False,
             native_headers_and_complete_payload_hashes_deferred_to_restore=True,old_logs_read=0,science_evaluations=0,
             range_requests=rd.ranges,range_bytes=rd.bytes_received,elapsed=time.monotonic()-start)
    raw=(plain(report)+'\n').encode();(args.out/'complete-r850-220-original-provider.json').write_bytes(raw)
    print('R850_220_COMPLETE_ORIGINAL_METADATA',plain(dict(provider_member=binding(raw),**report)),flush=True)


if __name__=='__main__':
    main()
