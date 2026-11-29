"""Restore one pinned natural R760/R765 endpoint, preserving every original byte and fee.

Pure transport and metadata only. The immutable scientific entry and all its original
sources remain unchanged. Full ZIP hashing is streamed without a duplicate ZIP on disk.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import struct
import time
import zipfile

from completed_artifact_prefetch_20261128 import REPO,digest,emit,plain,receive,require,space,utc,verified_metadata
from r760_completed_paid23_prefetch import CheckpointBytes,checked_member

PINNED={
    'R760-paid64':(15291618703,64917174851,'de70b62ba5d7bfd6bf0733cf7577361ea0b60edfb33ae7747756cef604de044e'),
    'R760-paid50':(15288921266,50806996200,'f9c927abe12fad5de42c99fdcf42672df428f1a5ae90f97426599553631ff534'),
    'R760-paid40':(15284164303,40017926813,'5e2ba5816241ee5d31e65b1dcc16d57302dc89c35c8021fb532e024f70543782'),
    'R765-paid12':(15284039889,12466134905,'69fc04c5ec72cb592fe3a124c92dfcaae4a50bbe2be62a698f54713c2886b418')}
FIRST_R765_ID='2552523a80a81de99ae27fe4653d440978991dfb032c976775b7e8b300b820ba'

def file_sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(2**20),b''):h.update(block)
    return h.hexdigest()

def extract(spec,stage,additional_bytes):
    start=time.monotonic();provider=verified_metadata(spec)
    require(not stage.exists(),'ambiguous unfinished original transport')
    with CheckpointBytes(spec) as reader,zipfile.ZipFile(reader) as archive:
        members=sorted(archive.infolist(),key=lambda it:it.header_offset)
        names={it.filename for it in members}
        require(len(members)==len(names)==spec['member_count'],'different original member table')
        roots={p for p in names if p=='input-identity.json' or p.endswith('/input-identity.json')}
        require(roots==set(spec['input_identity_members']),'different original root identities')
        for it in members:checked_member(it)
        total=sum(it.file_size for it in members)
        require(total==spec['uncompressed_bytes'],'different original uncompressed size')
        capacity=space(stage.parent,total+additional_bytes);stage.mkdir()
        for it in members:
            reader.hash_until(it.header_offset)
            target=stage.joinpath(*PurePosixPath(it.filename).parts)
            if it.is_dir():target.mkdir(parents=True,exist_ok=True);continue
            target.parent.mkdir(parents=True,exist_ok=True)
            with archive.open(it) as source,target.open('xb') as dest:shutil.copyfileobj(source,dest,length=2**20)
            require(target.stat().st_size==it.file_size,'different restored original member length')
        reader.hash_until(reader.length)
        require(reader.hashed==reader.length and reader.ordered.hexdigest()==spec['artifact_sha256'],'full original ZIP SHA differs')
        return dict(provider=provider,full_zip_sha256=reader.ordered.hexdigest(),strong_etag=reader.etag,
                    official_zip_bytes_hashed=reader.hashed,received_bytes=reader.bytes_received,ranges=reader.ranges,
                    restored_original_bytes=total,member_count=len(members),measured_disk_capacity=capacity,
                    duplicate_local_zip_bytes=0,scientific_evaluations=0,elapsed_seconds=time.monotonic()-start)

def verify(stage,spec):
    bounds={};docs={}
    for name,pin in spec['original_documents'].items():
        path=stage/name
        require(path.stat().st_size==pin['bytes'] and file_sha(path)==pin['sha256'],'different original document '+name)
        bounds[name]=pin
        if name.endswith('.json'):docs[name]=json.loads(path.read_bytes())
    inp=docs['input-identity.json'];term=docs['terminal.json'];state=docs['continuation.json'];identity=spec['input_identity']
    require(digest(plain(inp).encode())==identity and len(inp['sha256'])==spec['scientific_source_count'],'different original scientific identity')
    scripts=Path(__file__).resolve().parent
    for name,stamp in inp['sha256'].items():
        require(Path(name).name==name and file_sha(scripts/name)==stamp,'changed original scientific source '+name)
    require(term['run']==str(spec['run_id'])+'-1' and term['input_identity']==identity and term['error'] is None
            and term['active_operation']==spec['active_operation'],'different original terminal or unpaid frontier')
    require([state[k] for k in ('accepted','phase_index','iteration','line','degree')]==spec['state_frontier']
            and len(state['records'])==spec['finished_phase_records'],'different original continuation position')
    qid=spec['retained_q'];n=qid['shape'][0]
    for key in ('q','current_q'):
        require(len(state[key])==n and digest(struct.pack('<'+str(n)+'d',*state[key]))==qid['sha256'],'different retained control bytes')
    for key in ('retained_q_values','warm_q_for_next_operation'):
        require(len(term[key])==n and digest(struct.pack('<'+str(n)+'d',*term[key]))==qid['sha256'],'different terminal control bytes')
    counts=Counter();paid=set();old_paid=set();first=None
    def filename(kind,key,fingerprint=identity):return kind+'-'+digest(plain([fingerprint,kind,key]).encode())+'.npz'
    if spec['endpoint'] in ('R760-paid40','R760-paid50','R760-paid64'):
        memo=json.loads((stage/'r760-first-checkpoint-inheritance.json').read_bytes())
        require(memo['child_identity']==identity and len(memo['units'])==12,'different original twelve-unit migration')
        for row in memo['units']:
            require((stage/'paid'/row['new_file']).is_file(),'missing original migrated unit');paid.add(row['new_file'])
    else:
        old=stage/'r765-first-original.zip';pin=spec['nested_first_R765']
        require(old.stat().st_size==pin['bytes'] and file_sha(old)==pin['sha256'],'different immutable first R765 ZIP')
        first=zipfile.ZipFile(old)
        memo=json.loads((stage/'r765-first-checkpoint-overlay.json').read_bytes())
        require(memo['parent_identity']==FIRST_R765_ID and memo['child_identity']==identity and memo['saved_members']==465,
                'different original R765 overlay')
    try:
        with (stage/'cost.jsonl').open('rb') as stream:
            for line in stream:
                row=json.loads(line)
                if row['event']!='saved':continue
                kind,key=row['kind'],row['key'];counts[kind]+=1
                if first is not None and row['run']=='46190302168-1':
                    name=filename(kind,key,FIRST_R765_ID)
                    require(row['file']==name and first.getinfo('paid/'+name).file_size==row['bytes'],'different first R765 paid member')
                    require(name not in old_paid,'duplicate original first R765 fee');old_paid.add(name)
                else:
                    name=filename(kind,key)
                    require(row['file']==name and (stage/'paid'/name).stat().st_size==row['bytes'],'different restored paid object or receipt')
                    require(name not in paid,'duplicate original paid fee');paid.add(name)
        require(paid=={p.name for p in (stage/'paid').iterdir() if p.is_file()},'original paid objects or receipts are missing')
        require(dict(counts)=={k:v['saved'] for k,v in term['all_archived_cost'].items() if 'started' in v},'original cumulative charges differ')
        require(first is None or len(old_paid)==465,'original first R765 objects missing')
        op=spec['active_operation'];require(filename(op['kind'],op['key']) not in paid,'nominated next operation already saved')
    finally:
        if first is not None:first.close()
    previous=stage/'previous-terminals';previous.mkdir(exist_ok=True)
    for name in ('terminal.json','continuation.json','input-identity.json'):
        target=previous/(term['run']+'-'+name)
        if target.exists():require(target.read_bytes()==(stage/name).read_bytes(),'historical original document differs')
        else:shutil.copyfile(stage/name,target)
    return dict(documents=bounds,saved_kind_counts=dict(counts),verified_root_paid_members=len(paid),
                verified_first_R765_members=len(old_paid),original_input=identity,retained_q=qid,exact_next=op,
                accepted=state['accepted'],retained_finished_phases=len(state['records']))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--checkpoint-metadata',required=True);p.add_argument('--state',required=True)
    a=p.parse_args();require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower()
            and os.environ.get('GITHUB_RUN_ID','').isdigit(),'pure restore runs on public Actions')
    spec=json.loads(Path(a.checkpoint_metadata).read_bytes())
    require((spec['artifact_id'],spec['artifact_bytes'],spec['artifact_sha256'])==PINNED[spec['endpoint']],'unknown original endpoint')
    root=Path(a.state);require(not root.exists(),'refuse to overwrite scientific state');stage=root.with_name(root.name+'.restoring')
    donors=[(v,json.loads(Path(v['metadata']).read_bytes())) for v in spec['external_donors']]
    start=time.monotonic();sid=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
    report=dict(started_at=utc(),consumer_run=sid,scientific_evaluations=0,old_log_requests=0)
    report['original_checkpoint']=extract(spec,stage,sum(d['artifact_bytes'] for _,d in donors)+6*2**30)
    report['exact_restore']=verify(stage,spec)
    if spec['endpoint']=='R765-paid12':
        raw=(stage/'transport/immutable-R760-donor.json').read_bytes();donor=json.loads(raw)
        require(donor==json.loads((stage/'input-identity.json').read_bytes())['settings']['paired_R760_donor'],'different immutable R760 donor receipt')
        target=Path(spec['external_R760_receipt']);require(not target.exists(),'ambiguous external donor receipt');target.write_bytes(raw)
    stage.replace(root);transport=root/'transport';transport.mkdir(exist_ok=True)
    record=transport/(sid+'-original-exact-endpoint.json');record.write_text(plain(report)+'\n')
    for descriptor,meta in donors:
        report[descriptor['role']]=receive(meta,Path(descriptor['destination']));record.write_text(plain(report)+'\n')
    report.update(completed_at=utc(),administrative_seconds=time.monotonic()-start,transport_complete=True,
                  signed_urls_or_credentials_written=False)
    record.write_text(plain(report)+'\n');emit(report)

if __name__=='__main__':
    try:main()
    except Exception as exc:
        emit(dict(transport_complete=False,scientific_evaluations=0,error_type=type(exc).__name__,
                  error=str(exc) if isinstance(exc,ValueError) else 'original endpoint byte transport failed'))
        raise SystemExit(2) from None
