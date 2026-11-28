"""Restore the specified naturally completed R760 allocation and its two immutable parent ZIPs."""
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

from completed_artifact_prefetch_20261128 import REPO, digest, emit, plain, receive, require, space, utc


def scientific_key(identity,kind,key):
    return 'paid/'+kind+'-'+digest(plain([identity,kind,key]).encode())+'.npz'


def restore_paid9(archive, spec, state, parent, first):
    begin=time.monotonic()
    stage=state.with_name(state.name+'.restoring')
    require(not state.exists() and not stage.exists(),'restore requires a fresh destination')
    with zipfile.ZipFile(archive) as zp:
        all_members=zp.infolist()
        members={it.filename:it for it in all_members}
        require(len(members)==len(all_members),'duplicate stored R760 member')
        for name,it in members.items():
            pp=PurePosixPath(name)
            require(pp.parts and not pp.is_absolute() and '..' not in pp.parts and '\\' not in name
                    and '\x00' not in name and stat.S_IFMT(it.external_attr>>16)
                    in (0,stat.S_IFREG,stat.S_IFDIR),'invalid completed R760 restoration member')
        require({p for p in members if p=='input-identity.json' or p.endswith('/input-identity.json')}
                =={'input-identity.json','r760-first-original/input-identity.json'},
                'unexpected primary or historical input identity')
        def read(n):
            require(members[n].file_size<=32*2**20,'excessive R760 administrative document')
            b=zp.read(n)
            return json.loads(b),dict(member=n,bytes=len(b),sha256=digest(b))
        doc={};ids={}
        for n in ('input-identity','terminal','continuation','source-identity'):
            doc[n],ids[n]=read(n+'.json')
        identity=spec['input_identity'];inp,term,state0=map(doc.get,('input-identity','terminal','continuation'))
        require(digest(plain(inp).encode())==identity and len(inp['sha256'])==31
                and inp['settings']['R750_parent']==parent,'different R760 frozen scientific inputs')
        require(ids['terminal']['sha256']==spec['expected_artifact_terminal_sha256'] and
                ids['terminal']['bytes']==spec['expected_artifact_terminal_bytes'] and term['input_identity']==identity
                and term['run']==str(spec['run_id'])+'-1' and term['error'] is None
                and term['active_operation']==spec['active_operation'],'different original terminal or pending operation')
        require(len(state0['records'])==spec['finished_phase_records'] and
                [state0[k] for k in ('accepted','phase_index','iteration','line','degree')]==[9,2,1,0,5]
                and state0['current']['q']==spec['active_operation']['key'][3]
                and state0['current']['phase']==.008,'different exact R760 continuation')
        for name in ('q','current_q'):
            q=state0[name]
            require(len(q)==1752 and digest(struct.pack('<1752d',*q))==state0['current']['q']['sha256'],
                    'different current R760 control bytes')
        memo,_=read('r760-first-checkpoint-inheritance.json')
        require(memo['artifact_sha256']==first['artifact_sha256'] and memo['child_identity']==identity
                and len(memo['units'])==12,'different first twelve unchanged scientific units')
        paid={'paid/'+row['new_file'] for row in memo['units']}
        counts=Counter()
        with zp.open('cost.jsonl') as f:
            for raw in f:
                row=json.loads(raw)
                if row['event']!='saved':continue
                path=scientific_key(identity,row['kind'],row['key'])
                require(path=='paid/'+row['file'] and path in members and members[path].file_size==row['bytes'],
                        'incompatible saved scientific receipt')
                counts[row['kind']]+=1;paid.add(path)
        require(paid=={x for x in members if x.startswith('paid/') and not members[x].is_dir()},
                'missing or unidentified paid scientific object')
        key=term['active_operation']['key']
        require(counts['nine_angular_derivatives']==13 and counts['full_sparse_jacobian']==12
                and counts['r750_complete_curl_csr']==12 and counts['tsqr_svd']==12
                and scientific_key(identity,'nine_angular_derivatives',key) in paid
                and scientific_key(identity,'r750_complete_curl_csr',key) not in paid,
                'R760 thirteenth original operator is at a different paid stage')
        total=sum(it.file_size for it in all_members)
        capacity=space(state.parent,total)
        stage.mkdir()
        for it in all_members:
            dest=stage.joinpath(*PurePosixPath(it.filename).parts)
            if it.is_dir():dest.mkdir(parents=True,exist_ok=True);continue
            dest.parent.mkdir(parents=True,exist_ok=True)
            with zp.open(it) as src,dest.open('xb') as out:
                shutil.copyfileobj(src,out,length=2**20)
        previous=stage/'previous-terminals';previous.mkdir(exist_ok=True)
        path=previous/(term['run']+'.json')
        if path.exists():require(path.read_bytes()==(stage/'terminal.json').read_bytes(),'different historical terminal')
        else:shutil.copyfile(stage/'terminal.json',path)
        stage.replace(state)
    receipt={**spec,'terminal_sha256':ids['terminal']['sha256'],'continuation_sha256':ids['continuation']['sha256'],
             'source_identity_sha256':ids['source-identity']['sha256'],'selected_documents':ids,
             'member_count':len(members),'restored_original_bytes':total,'verified_paid_members':len(paid),
             'measured_disk_capacity':capacity,'administrative_seconds':time.monotonic()-begin,
             'scientific_evaluations':0,'old_log_requests':0}
    return receipt


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('checkpoint-metadata','first-metadata','first-zip','parent-metadata','parent-zip','state'):
        parser.add_argument('--'+arg,required=True)
    args=parser.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower()
            and os.environ.get('GITHUB_RUN_ID','').isdigit(),'R760 administrative restore requires public Actions')
    begin=time.monotonic();sid=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
    specs=[json.loads(Path(p).read_text()) for p in (args.checkpoint_metadata,args.first_metadata,args.parent_metadata)]
    spec,first,parent=specs
    require(spec['artifact_id']==15278898865 and spec['artifact_sha256']=='320747e22403835169f091197d208edcf827da0dc63c680d6f80fcc37a61d2d5'
            and first['artifact_id']==15277979068 and parent['artifact_id']==15276188258,'unexpected R760 lineage')
    state=Path(args.state)
    archive=Path(os.environ['RUNNER_TEMP'])/('r760-paid9-'+str(spec['artifact_id'])+'.zip')
    report=dict(consumer_run=sid,started_at=utc(),scientific_evaluations=0,old_log_requests=0)
    report['completed_checkpoint']=receive(spec,archive)
    donor=restore_paid9(archive,spec,state,parent,first)
    donor['strong_etag']=report['completed_checkpoint']['strong_etag']
    transport=state/'transport';transport.mkdir(exist_ok=True)
    (transport/'r760-original-nine-accepts-donor.json').write_text(plain(donor)+'\n')
    archive.unlink()
    report['exact_restore']=donor
    out=transport/(sid+'-three-original-archives.json')
    out.write_text(plain(report)+'\n')
    for role,meta,path in (('first_original',first,args.first_zip),('R750_parent',parent,args.parent_zip)):
        report[role]=receive(meta,Path(path))
        out.write_text(plain(report)+'\n')
    report.update(completed_at=utc(),administrative_seconds=time.monotonic()-begin,
                  transport_complete=True,signed_addresses_and_credentials_written=False)
    out.write_text(plain(report)+'\n');emit(report)


if __name__=='__main__':
    try:main()
    except Exception as exc:
        emit(dict(transport_complete=False,scientific_evaluations=0,error_type=type(exc).__name__,
                  error=str(exc) if isinstance(exc,ValueError) else 'original R760 transport failed'))
        raise SystemExit(2) from None
