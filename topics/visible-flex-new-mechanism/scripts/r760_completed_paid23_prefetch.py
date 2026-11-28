"""Restore R760's naturally completed 23-accept state to its exact pending original TSQR merge.

Only byte transport runs here. Random central-directory reads bind the member table. The same
strong-ETag ZIP is then traversed in local-header order, CRC checked and hashed end to end.
There is no second on-disk copy of the 22.25 GB checkpoint.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import struct
import time
import zipfile

from completed_artifact_prefetch_20261128 import REPO, digest, emit, plain, receive, require, space, utc, verified_metadata
import r754_ranged_zip as ranged


class CheckpointBytes(ranged.RangedArchive):
    def __init__(self, spec):
        # The administrative process handles one large archive at a time. Its range cache
        # stays below 128 MiB; each member is separately copied to disk in 1 MiB slices.
        ranged.BLOCK=32*2**20
        ranged.LIMIT=4
        super().__init__(spec,authenticated=True)
        self.ordered=hashlib.sha256()
        self.hashed=0

    def fetch(self, number):
        data=super().fetch(number)
        if number*ranged.BLOCK==self.hashed:
            self.ordered.update(data)
            self.hashed+=len(data)
        return data

    def hash_until(self, offset):
        while self.hashed<offset:
            self.fetch(self.hashed//ranged.BLOCK)


def checked_member(info):
    name=info.filename
    pp=PurePosixPath(name)
    canonical=pp.as_posix()+('/' if info.is_dir() else '')
    require(pp.parts and not pp.is_absolute() and '..' not in pp.parts and canonical==name and
            '\\' not in name and '\x00' not in name and stat.S_IFMT(info.external_attr>>16)
            in (0,stat.S_IFREG,stat.S_IFDIR),'invalid original checkpoint path')
    return pp


def extract(spec, stage, parent_size, first_size):
    begin=time.monotonic()
    provider=verified_metadata(spec)
    require(not stage.exists(),'ambiguous previous R760 transfer')
    with CheckpointBytes(spec) as reader,zipfile.ZipFile(reader) as archive:
        items=archive.infolist()
        names={it.filename for it in items}
        require(len(items)==len(names) and {p for p in names if p=='input-identity.json' or
                p.endswith('/input-identity.json')}=={'input-identity.json','r760-first-original/input-identity.json'},
                'different root or nested original input identity')
        members=sorted(items,key=lambda it:it.header_offset)
        for it in members:
            checked_member(it)
        total=sum(it.file_size for it in members)
        capacity=space(stage.parent,total+parent_size+first_size)
        stage.mkdir()
        for it in members:
            reader.hash_until(it.header_offset)
            target=stage.joinpath(*PurePosixPath(it.filename).parts)
            if it.is_dir():
                target.mkdir(parents=True,exist_ok=True)
                continue
            target.parent.mkdir(parents=True,exist_ok=True)
            with archive.open(it) as source,target.open('xb') as stream:
                shutil.copyfileobj(source,stream,length=2**20)
            require(target.stat().st_size==it.file_size,'different uncompressed original member length')
        reader.hash_until(reader.length)
        require(reader.hashed==reader.length and reader.ordered.hexdigest()==spec['artifact_sha256'],
                'complete original checkpoint ZIP SHA256 differs')
        return dict(provider=provider,full_zip_sha256=reader.ordered.hexdigest(),strong_etag=reader.etag,
                    official_zip_bytes_hashed=reader.hashed,ranges=reader.ranges,received_bytes=reader.bytes_received,
                    member_count=len(items),restored_original_bytes=total,measured_disk_capacity=capacity,
                    duplicate_local_zip_bytes=0,elapsed_seconds=time.monotonic()-begin,scientific_evaluations=0)


def verify(stage,spec,first,parent):
    def read(name):
        f=stage/name
        require(f.stat().st_size<=32*2**20,'excessive original scientific metadata')
        raw=f.read_bytes()
        return json.loads(raw),dict(member=name,bytes=len(raw),sha256=digest(raw))
    def unit(kind,key):
        return kind+'-'+digest(plain([identity,kind,key]).encode())+'.npz'
    docs={};bounds={}
    for n in ('input-identity','terminal','continuation','source-identity'):
        docs[n],bounds[n]=read(n+'.json')
    identity=spec['input_identity']
    inp,term,state=(docs[k] for k in ('input-identity','terminal','continuation'))
    require(digest(plain(inp).encode())==identity and len(inp['sha256'])==31 and
            inp['settings']['R750_parent']==parent,'different immutable R760 input or R750 target')
    op=spec['active_operation'];key=op['key'][:4]
    require(bounds['terminal']['bytes']==spec['expected_artifact_terminal_bytes'] and
            bounds['terminal']['sha256']==spec['expected_artifact_terminal_sha256'] and
            term['run']==str(spec['run_id'])+'-1' and term['input_identity']==identity and
            term['error'] is None and term['active_operation']==op,'different original terminal or pending step')
    require(len(state['records'])==3 and
            [state[k] for k in ('accepted','phase_index','iteration','line','degree')]==[23,3,7,0,5] and
            state['current']['q']==key[3] and state['current']['phase']==.02 and
            op['kind']=='tsqr_merge' and op['key'][4:]==[252432,259444,266456],'different saved continuation')
    for field in ('q','current_q'):
        require(len(state[field])==1752 and digest(struct.pack('<1752d',*state[field]))==key[3]['sha256'],
                'different exact 1752-control vector')
    memo,_=read('r760-first-checkpoint-inheritance.json')
    require(memo['artifact_sha256']==first['artifact_sha256'] and memo['child_identity']==identity and
            len(memo['units'])==12,'different original twelve migrated units')
    paid={row['new_file'] for row in memo['units']}
    counts=Counter()
    with (stage/'cost.jsonl').open('rb') as stream:
        for line in stream:
            row=json.loads(line)
            if row['event']!='saved':
                continue
            name=unit(row['kind'],row['key'])
            require(name==row['file'] and (stage/'paid'/name).stat().st_size==row['bytes'],
                    'different cost receipt or restored paid object')
            counts[row['kind']]+=1
            paid.add(name)
    require(paid=={p.name for p in (stage/'paid').iterdir() if p.is_file()},
            'some original paid object or its cost receipt is missing')
    counted={k:v['saved'] for k,v in term['all_archived_cost'].items() if 'saved' in v}
    require(dict(counts)==counted and all(counts[k]==v for k,v in
            {'nine_angular_derivatives':28,'r750_complete_curl_csr':28,'full_sparse_jacobian':28,
             'tsqr_scale':28,'tsqr_leaf':1695,'tsqr_merge':1651,'tsqr_svd':27}.items()),
            'original cumulative scientific costs differ')
    lo,mid,hi=op['key'][4:]
    for kind,sub in [('full_sparse_jacobian',[]),('r750_complete_curl_csr',[]),
                     ('nine_angular_derivatives',[]),('tsqr_scale',['columns']),
                     ('tsqr_leaf',[lo,mid]),('tsqr_leaf',[mid,hi])]:
        require(unit(kind,key+sub) in paid,'exact prerequisite is missing: '+kind)
    require(unit('tsqr_merge',op['key']) not in paid and unit('tsqr_svd',key+['complete']) not in paid,
            'the nominated merge or final SVD was already paid')
    previous=stage/'previous-terminals';previous.mkdir(exist_ok=True)
    dst=previous/(term['run']+'.json')
    if dst.exists():
        require(dst.read_bytes()==(stage/'terminal.json').read_bytes(),'historical terminal differs')
    else:
        shutil.copyfile(stage/'terminal.json',dst)
    return dict(documents=bounds,saved_kind_counts=dict(counts),verified_paid_members=len(paid),
                original_input=identity,retained_23_accepts=23,exact_next=op,already_finished_full_operator=28,
                already_finished_spectra=27,next_children_from_original_paid_bytes=[[lo,mid],[mid,hi]])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('checkpoint-metadata','first-metadata','first-zip','parent-metadata','parent-zip','state'):
        p.add_argument('--'+arg,required=True)
    a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower()
            and os.environ.get('GITHUB_RUN_ID','').isdigit(),'administrative restore requires public Actions')
    spec,first,parent=(json.loads(Path(n).read_bytes()) for n in (a.checkpoint_metadata,a.first_metadata,a.parent_metadata))
    require(spec['artifact_id']==15282331621 and spec['artifact_bytes']==22253004998 and
            spec['artifact_sha256']=='5c4d497511cbfa8b63923ebdab672f3d289b93c1e7f7e676e74cdbfb580cf08d'
            and first['artifact_id']==15277979068 and parent['artifact_id']==15276188258,'unknown original lineage')
    root=Path(a.state)
    require(not root.exists(),'refuse to overwrite existing scientific state')
    stage=root.with_name(root.name+'.restoring')
    sid=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
    start=time.monotonic()
    report=dict(started_at=utc(),consumer_run=sid,scientific_evaluations=0,old_log_requests=0)
    report['original_checkpoint']=extract(spec,stage,parent['artifact_bytes'],first['artifact_bytes'])
    report['exact_restore']=verify(stage,spec,first,parent)
    stage.replace(root)
    transport=root/'transport';transport.mkdir(exist_ok=True)
    out=transport/(sid+'-original-23-accepts.json')
    out.write_text(plain(report)+'\n')
    for role,meta,path in (('first_original',first,a.first_zip),('R750_parent',parent,a.parent_zip)):
        report[role]=receive(meta,Path(path))
        out.write_text(plain(report)+'\n')
    report.update(completed_at=utc(),administrative_seconds=time.monotonic()-start,
                  transport_complete=True,signed_urls_and_credentials_written=False)
    out.write_text(plain(report)+'\n');emit(report)


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        emit(dict(transport_complete=False,scientific_evaluations=0,error_type=type(exc).__name__,
                  error=str(exc) if isinstance(exc,ValueError) else 'completed R760 byte transport failed'))
        raise SystemExit(2) from None
