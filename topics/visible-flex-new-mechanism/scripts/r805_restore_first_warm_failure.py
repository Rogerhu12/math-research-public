"""Pure-byte restoration of the naturally failed original R805 warm-derivative allocation."""
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import time
import zipfile

from completed_artifact_prefetch_20261128 import require,plain,verified_metadata,space
from r760_completed_paid23_prefetch import CheckpointBytes,checked_member


NATIVE='d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf'
Q='cb534e1813795415fccf64beadeb8fb8a1bd19f4e6d8890c14b0a2b4443ea3b9'
RUN=46213772494
EXPECTED_NEXT='r802_real_warm_S_energy_and_two_U_slopes'


def digest(b):return hashlib.sha256(b).hexdigest()


def verify(stage,spec):
    docs={}
    for n in ('input-identity.json','terminal.json','continuation.json','cost.jsonl'):
        raw=(stage/n).read_bytes();pin=spec['native_members'][n]
        require((len(raw),digest(raw))==(pin['bytes'],pin['sha256']),'Different native document '+n)
        if n!='cost.jsonl':docs[n]=json.loads(raw)
    inp,term,state=(docs[n+'.json'] for n in ('input-identity','terminal','continuation'))
    require(digest(plain(inp).encode())==NATIVE==spec['input_identity']==term['input_identity'],
            'Different immutable R805 mathematical/source identity.')
    key=[1.,5,1,2,dict(dtype='<f8',sha256=Q,shape=[3250])];failure=term['active_operation']
    require(term['run']==str(RUN)+'-1' and term['reason']=='scientific_or_interface_failure'
            and term['error']==spec['terminal_error'] and term['accepted']==state['accepted']==0
            and term['phase_index']==state['index']==0 and term['current'] is None and state['degree']==5
            and not state['warm'] and state['phase_order'][0]==1. and len(state['records'])==0
            and digest(struct.pack('<3250d',*state['q']))==Q and failure['kind']==EXPECTED_NEXT
            and failure['key']==key and failure['run']==term['run'],'Different original failed material operation.')
    started=Counter();finished=Counter();fails=[];objects={};fees=Counter()
    with (stage/'cost.jsonl').open('rb') as f:
        for raw in f:
            row=json.loads(raw);kind=row['kind'];event=row['event'];k=row['key']
            require(row['run']==term['run'],'Mixed original cost ledger.')
            semantic=kind+'-'+digest(plain([NATIVE,kind,k]).encode())+'.npz'
            if event=='start':started[kind]+=1
            elif event=='saved':
                require(row['file']==semantic and semantic not in objects and
                        (stage/'paid'/semantic).stat().st_size==row['bytes'],'Wrong or missing paid native object.')
                objects[semantic]=row['bytes'];finished[kind]+=1
                fees['saved_scientific_seconds']+=row['scientific_seconds']
                fees['saved_archive_seconds']+=row['archive_seconds']
            elif event=='failed':
                fails.append(row);fees['failed_scientific_seconds']+=row['scientific_seconds']
            else:raise ValueError('Unexpected event in the completed original R805 ledger.')
    paid={v.name for v in (stage/'paid').iterdir() if v.is_file()}
    require(set(objects)==paid and sum(started.values())==256 and sum(finished.values())==255
            and len(fails)==1 and fails[0]['kind']==EXPECTED_NEXT and fails[0]['key']==key
            and started==finished+Counter({EXPECTED_NEXT:1}) and
            all(term['events'].get('finished_'+k)==v for k,v in finished.items()) and
            all(term['events'].get('started_'+k)==v for k,v in started.items()),
            'Incomplete original science or its unique charged failure.')
    require(not any(z.startswith(EXPECTED_NEXT+'-') for z in paid),
            'The failed first witness was already presented as a successful native object.')
    return dict(failed_unit=failure,original_input_identity=NATIVE,finished=sum(finished.values()),
                started=sum(started.values()),unique_paid_npz=len(paid),exact_kind_counts=dict(finished),
                original_cost_totals=dict(fees),original_wall=term['wall'],original_archive_io=term['archive_io'])


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and
            os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Only a public Actions allocation may restore the original endpoint.')
    spec=json.loads(Path(os.environ['R805_EXACT_FIRST_CHECKPOINT']).read_bytes())
    require(spec['run_id']==RUN and spec['expected_conclusion']=='failure','Wrong original R805 job.')
    state=Path(os.environ['R805_EXACT_STATE']);stage=state.with_suffix('.original-receiving')
    require(not state.exists() and not stage.exists(),'Restore before receiving the two original geometry donors.')
    state.mkdir();admin=state/'administrative-input';admin.mkdir();name=admin/'r805-original-first-restore.json'
    start=time.monotonic();report=dict(run_id=RUN,complete=False,scientific_evaluations=0,old_logs_read=0)
    name.write_text(plain(report)+'\n')
    try:
        provider=verified_metadata(spec)
        with CheckpointBytes(spec) as rd,zipfile.ZipFile(rd) as z:
            items=z.infolist();names={i.filename for i in items}
            count=sum(i.file_size for i in items)
            require(rd.etag==spec['strong_etag'] and len(names)==len(items)==spec['member_count']
                    and count==spec['uncompressed_bytes'],'Different entirety of the original native allocation.')
            capacity=space(state.parent,count+6*2**30);stage.mkdir()
            for it in sorted(items,key=lambda a:a.header_offset):
                pp=checked_member(it);dst=stage.joinpath(*pp.parts);rd.hash_until(it.header_offset)
                if it.is_dir():dst.mkdir(parents=True,exist_ok=True);continue
                dst.parent.mkdir(parents=True,exist_ok=True)
                with z.open(it) as source,dst.open('xb') as output:shutil.copyfileobj(source,output,2**20)
                require(dst.stat().st_size==it.file_size,'Truncated original member '+it.filename)
            rd.hash_until(rd.length)
            require(rd.hashed==rd.length and rd.ordered.hexdigest()==spec['artifact_sha256'],
                    'Wrong original full ZIP hash.')
            audit=verify(stage,spec)
            report.update(**audit,provider=provider,original_zip_sha256=rd.ordered.hexdigest(),etag=rd.etag,
                          member_count=len(names),unpacked_bytes=count,ranges=rd.ranges,range_bytes=rd.bytes_received,
                          measured_capacity=capacity,duplicate_full_download_bytes=0)
        history=stage/'previous-natural'/str(RUN);history.mkdir(parents=True,exist_ok=False)
        for path in stage.iterdir():
            if path.is_file():shutil.copyfile(path,history/path.name)
        # A fresh small status was placed in the output tree before network I/O.
        # Move its temporary parent aside solely after the full original is verified.
        if not (stage/'administrative-input').exists():(stage/'administrative-input').mkdir()
        oldname=stage/'administrative-input'/name.name
        require(not oldname.exists(),'Native original uses the new administrative receipt name.')
        name.replace(oldname);admin.rmdir();state.rmdir();stage.replace(state)
        report['complete']=True
        (state/'previous-natural'/str(RUN)/'checked-native-restoration.json').write_text(plain(report)+'\n')
    finally:
        report['administrative_seconds']=time.monotonic()-start
        name.parent.mkdir(parents=True,exist_ok=True);name.write_text(plain(report)+'\n')
        print('R805_FIRST_EXACT_RESTORE '+plain(report),flush=True)


if __name__=='__main__':main()
