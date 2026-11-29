"""Receive all R827-148 native members, including the disk-limited predecessor and its original fees."""
import argparse
import json
import os
import traceback
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
from r827_complete_disk_failure_native_checkpoint import (
    OrderedOriginal, REPO, ROOTS, binding, check, copy_member, digest, dump, inventory,
    original_paid_header, plain, prefix_equal, verified_metadata,
)
from r827_r829_complete_natural_records import ledger

BASE = Path('topics/visible-flex-new-mechanism/computations')
REQUEST = BASE/'request-r827-original-complete-disk-limited-checkpoint-trial-20261129.json'
PRIOR = BASE/'r827-disk-limited-complete-native-and-verified-read-only-donor-pins-20261129.json'
NATIVE = BASE/'r827-actual148-complete-material-trial-return-20261129.json'
HIST = 'previous-natural/46257200675/'
SPEC = dict(run_id=46273120289, job_id=141378288372, head_sha='f21557a311108a5a3dfda8e69d736ac05baeb596',
            naturally_completed_at='2026-11-29T15:52:20Z', expected_conclusion='success', artifact_id=15318285735,
            artifact_bytes=55805639809, artifact_sha256='ae82b8ce7e78ff943b90a1a7d0a3c209186e9ddb60862292f29419200c4bcfcb')
IDENTITY = '8b08b2c1789b944f2b970f2b947e23d9e9276f473a6f650cef004c2aa506b24e'
CURRENT = 'b07e50bd73644063ba2da890d7047e59fef4e32116bdba5ce32ee071712e27d7'
INNER = '70902a4359cf82879535163b81791e8ec122778458d66345acbdeb0e583f5353'
RING = '97dd964fba227fd32fdaf7fa8a1a79ff136ee48dd6ee393225cce57f68a28026'
STEP = 'r827_one_complete_material_step_or_physical_observation'
NEXT = 'r827_parent_actual_angular_columns_at_full_ring_knots'
COL = 'r827_true_all_column_Householder_leaf'


def read(path):
    return json.loads(path.read_bytes())


def signature(values):
    a=np.asarray(values,dtype='<f8',order='C')
    return dict(dtype='<f8',shape=list(a.shape),sha256=digest(a.tobytes(order='C')))


def verify_predecessor(docs,files,cfg):
    old=cfg['original']
    def history(name):return docs/(HIST+name)
    check(files[HIST+'original-metadata-receipt.json']==cfg['metadata_member'] and
          read(history('original-metadata-receipt.json'))==old and
          history('source-and-complete-metadata-allocation.json').read_bytes()==PRIOR.read_bytes(),
          'different preceding receipt or allocation')
    for name,pin in (old['appendices']|old['native_roots']).items():
        check(files[HIST+name]==pin,'changed preceding document '+name)
    inventory0=read(history('all-file-sha256.json'))
    headers0=read(history('all-native-paid-headers.json'))
    restore=read(history('source-receipt.json'))
    check(restore['ordered_source']==old['whole_source'] or
          (restore['ordered_source']['sha256']==old['whole_source']['sha256'] and
           restore['ordered_source']['strong_etag']==old['whole_source']['strong_etag'] and
           restore['ordered_source']['bytes']==old['whole_source']['bytes']),
          'different original restored archive')
    check(restore['all_fees']==old['fees'] and restore['exact_original_unpaid']==old['fees']['exact_next'] and
          restore['scientific_units']==0 and old['fees']['saved']==38349 and
          old['original_error']=="OSError(28, 'No space left on device')",
          'different disk exhaustion, charges or failed frontier')
    moved=set(restore['original_unrecorded_claims_quarantined'])
    for n,pin in inventory0.items():
        if n in ROOTS:where=HIST+n
        elif n in moved:where=HIST+'original-unrecorded-bytes/'+n
        else:where=n
        check(files.get(where)==pin,'missing complete historical member '+n)
    for canonical,sources in restore['complete_temporary_objects_linked_under_native_name'].items():
        check(all(files[canonical]==inventory0[n] for n in sources),'different promoted original')
    for name in (p for p in files if p.startswith('previous-natural/') and p.count('/')==2 and p.endswith('/cost.jsonl')):
        prefix_equal(docs/name,docs/'cost.jsonl')
    return headers0,restore


def accepted(docs,files,headers,saved,oldq,q):
    (name,)=[n for n,h in headers.items() if h['kind']==STEP]
    check(saved[name]==files[name],'missing completed trial record')
    with np.load(docs/name,allow_pickle=False) as z:
        head=json.loads(z['meta'].tobytes())
        tree=head['tree']
        check(tree[0]=='dict','invalid accepted trial structure')
        fields={k[1]:v for k,v in tree[1] if k[0]=='scalar'}
        check(fields['reason']==['scalar','accepted_actual_finite_step'],'different physical observation')
        def array(key):
            kind,member=fields[key]
            check(kind=='array','expected native numeric array '+key)
            return np.asarray(z[member])
        a=signature(array('original_q'));b=signature(array('accepted_q'))
        check(a==oldq and b==q and head['semantic'][2]==[1.0,5,1,a],
              'accepted step does not connect the measured predecessor and the current state')
        return dict(member=name,pin=files[name],original=a,accepted=b,
                    four_rms=array('actual_four_rms').tolist(),four_max=array('actual_four_peaks').tolist())


def analyze(docs,files,headers,cfg):
    raw=(docs/'terminal.json').read_bytes()
    check(raw==NATIVE.read_bytes() and binding(raw)==dict(bytes=7941,sha256='18ad6f4ef889668456ebb194b9b1fa3aeac3ca248e6d3bb10c73165f84dc251a'),
          'different native terminal bytes')
    end=json.loads(raw);state=read(docs/'continuation.json');inp=read(docs/'input-identity.json')
    check(end['input_identity']==state['identity']==digest(plain(inp).encode())==IDENTITY and
          end['run']=='46273120289-1' and end['reason']=='exact_next_unpaid_at_clock' and end['error'] is None and
          end['current']==state['current'] and end['parents']==read(docs/ROOTS[-1]) and
          end['records']==state['records'] and end['retained']==state['retained'] and
          end['accepted']==state['accepted']==1 and end['phase_index']==state['index']==0 and
          inp['settings']['iterations']==8 and inp['settings']['level']==1,'different natural physical endpoint')
    curr=signature(state['q']);front=end['next']
    expect=[1.0,5,1,2,dict(shape=[3268],dtype='<f8',sha256=INNER),'0x1.a1cac083126e9p-5',
            dict(shape=[809],dtype='<f8',sha256=RING),1620,1632]
    check(curr==end['current']['q']==dict(shape=[3269],dtype='<f8',sha256=CURRENT) and
          front['kind']==NEXT and front['run']==end['run'] and plain(front['key'])==plain(expect),
          'changed accepted controls or unpaid ring direction')
    previous,restored=verify_predecessor(docs,files,cfg)
    check(all(headers.get(n)==h for n,h in previous.items()),'changed historical paid header')
    active={n:p for n,p in files.items() if n.startswith('paid/')}
    local=ledger(docs/'cost.jsonl',IDENTITY,{n:p['bytes'] for n,p in files.items()},front,end['run'])
    for ev,prefix in [('start','started_'),('saved','finished_')]:
        want={k[len(prefix):]:v for k,v in end['unit_counts'].items() if k.startswith(prefix)}
        check(local['this_run'][ev]==want,'different local '+ev+' counts')
    check(len(active)==len(headers)==local['events']['saved']==60689 and
          sum(local['this_run']['saved'].values())==22340 and sum(local['this_run']['start'].values())==22341 and
          local['this_run']['saved'][COL]==99 and local['this_run']['saved'][STEP]==1,'incomplete local fees and leaves')
    rec=accepted(docs,files,headers,active,cfg['original']['original_current']['q'],curr)
    check(rec['four_rms']==end['current']['rms'] and rec['four_max']==end['current']['maximum'],
          'different original measured trial and current observation')
    tail=[]
    with (docs/'cost.jsonl').open('rb') as f:
        for i,line in enumerate(f,1):
            row=json.loads(line)
            if row['run']!=end['run'] or row['event']!='deferred':continue
            tail.append(dict(line=i,original=row))
    return dict(current=end['current'],accepted_step=rec,exact_next=front,
                archive_unpaid_name=local['exact_unpaid_member'],terminal_deferred_inner_to_outer=tail,
                original_failures=cfg['original']['fees'],quarantine_receipt=restored,
                events=local['events'],saved_by_kind=local['saved_by_kind'],run_counts=local['this_run']),local['groups']


def receive(out):
    check(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
          'authenticated original only')
    req=REQUEST.read_bytes();rq=json.loads(req)
    check(binding(req)==dict(bytes=31496,sha256='0efa50e931f139aae14afaed1b933a926fcd845194b424587edf52856f5ed2da') and
          len(rq['source_sha256'])==148 and digest(PRIOR.read_bytes())==rq['source_sha256'][PRIOR.as_posix()] and
          rq['common_parameters']['seconds']==1800,'different actual 148-source allocation')
    official=verified_metadata(SPEC)
    dump(out/'official-scientific-allocation.json',official)
    docs=out/'native';docs.mkdir()
    files={};headers={};spec=dict(SPEC)
    with TemporaryDirectory(dir=out.parent) as scratch,OrderedOriginal(spec) as reader,ZipFile(reader) as archive:
        infos=archive.infolist();index=inventory(infos)
        check(all(not e.flag_bits&1 for e in infos),'encrypted original member')
        tag=reader.directory.etag
        check(isinstance(tag,str) and len(tag)>2 and tag[0]==tag[-1]=='"' and not tag.startswith('W/'),
              'central directory did not supply a strong ETag')
        spec['strong_etag']=tag
        dump(out/'central-directory-range-identity.json',dict(source=SPEC,strong_etag=tag,entries=len(infos),
             central_range_requests=reader.directory.ranges,central_bytes_received=reader.directory.bytes_received))
        reader.ordered()
        for e in sorted(infos,key=lambda info:info.header_offset):
            if e.is_dir():continue
            n=e.filename;ispaid=n.startswith('paid/')
            keep=not ispaid or n.startswith('paid/'+STEP+'-')
            dst=docs/n if keep else Path(scratch)/'current-member'
            files[n]=copy_member(archive,e,dst)
            if ispaid:
                headers[n]=original_paid_header(dst,IDENTITY)
                check(n=='paid/'+headers[n]['canonical'],'different physical object name '+n)
            if not keep:dst.unlink()
        receipt=reader.verify()
    data,groups=analyze(docs,files,headers,read(PRIOR))
    app={}
    for n,v in [('original-member-index.json',index),('all-file-sha256.json',files),
                ('all-native-paid-headers.json',headers),('fee-groups.json',groups)]:
        app[n]=dump(out/n,v)
    report=dict(source=SPEC,official=official,whole=receipt,original_request=binding(req),
                native_roots={n:files[n] for n in ROOTS},appendices=app,expanded_bytes=sum(z['bytes'] for z in index),
                central_members=len(index),regular_files=len(files),native_paid=len(headers),actual=data,
                preserved_previous_fees=38349,new_original_fees=22340,science_performed_by_reader=0,old_log_reads=0)
    pin=dump(out/'complete-r827-148-original-provider.json',report)
    print('R827_COMPLETE_148_ORIGINAL '+plain(dict(provider_member=pin,source=SPEC,whole=receipt,
          native_roots=report['native_roots'],appendices=app,regular_files=len(files),native_paid=len(headers),
          accepted=data['accepted_step'],next=data['exact_next'],deferred=data['terminal_deferred_inner_to_outer'],
          prior_native=38349,new_original=22340,metadata_science=0)),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);out=p.parse_args().out
    out.mkdir(parents=True,exist_ok=True)
    prior_artifact_failure=out/'first-148-metadata-natural-failure.log'
    check(binding(prior_artifact_failure.read_bytes())==dict(bytes=24171,sha256='81fb2d8d35e972befa5e10189236c0c5b8afa47b27ef42af8140d0ae24d7ca46'),
          'different saved administrative failure')
    evidence=dict(scientific_source=SPEC,previous_metadata=dict(run_id=46284761519,job_id=141414761190,
         head_sha='282dde365aac1eff618153b3b4880c2e1b98f3b8',naturally_completed_at='2026-11-29T16:35:07Z',
         conclusion='failure',official_artifacts=[],archived_first=binding(prior_artifact_failure.read_bytes()),
         failed_call='OrderedOriginal.ordered',error="KeyError: 'strong_etag'",scientific_evaluations=0),
         current_run=os.environ.get('GITHUB_RUN_ID'),new_scientific_evaluations=0)
    dump(out/'source-and-previous-metadata-failure.json',evidence)
    try:
        receive(out)
    except BaseException as error:
        dump(out/'current-administrative-failure.json',dict(source=SPEC,
             run=os.environ.get('GITHUB_RUN_ID'),exception=repr(error),traceback=traceback.format_exc(),
             completed_provider=(out/'complete-r827-148-original-provider.json').is_file(),science=0))
        raise


if __name__=='__main__':main()
