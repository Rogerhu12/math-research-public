"""Administrative reception of one naturally completed R791 archive for a new R796 physical computation."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import time
import zipfile

import completed_artifact_prefetch_20261128 as transport


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--provider',required=True);parser.add_argument('--parent',required=True)
    parser.add_argument('--state',required=True);args=parser.parse_args()
    check=transport.require
    check(os.environ.get('GITHUB_ACTIONS')=='true' and
          os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower() and
          os.environ.get('GITHUB_RUN_ID','').isdigit(),'only the public Actions transport')
    spec=json.loads(Path(args.provider).read_text());root=Path(args.parent)
    check(not root.exists(),'do not replace an existing completed donor')
    state=Path(args.state);state.mkdir(parents=True,exist_ok=True)
    io=state/'administrative-input';io.mkdir(exist_ok=True)
    archive=root.with_suffix('.zip')
    name=os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
    report_path=io/(name+'.json')
    report_path.write_text(transport.plain(dict(stage='receiving_completed_original',scientific_evaluations=0,original_logs_read=0))+'\n')
    received=transport.receive(spec,archive);start=time.monotonic();tmp=root.with_suffix('.restoring')
    report_path.write_text(transport.plain(dict(stage='full_original_zip_verified',provider=received,
                                             scientific_evaluations=0,original_logs_read=0))+'\n')
    check(not tmp.exists(),'ambiguous pre-existing transfer')
    with zipfile.ZipFile(archive) as z:
        infos=z.infolist();names=[e.filename for e in infos]
        check(len(names)==len(set(names)),'duplicate original member name')
        for e in infos:
            name=e.filename;parts=PurePosixPath(name)
            check(parts.parts and not parts.is_absolute() and '..' not in parts.parts and chr(92) not in name and
                  chr(0) not in name and stat.S_IFMT(e.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
                  'unsafe original member')
        # The received R791 archive has its own three pinned documents at the root.
        # Earlier original-material ancestors intentionally retain their own continuations.
        matches=[n for n in names if n=='continuation.json']
        check(len(matches)==1,'ambiguous completed R791 continuation')
        prefix=matches[0][:-len('continuation.json')]
        docs={};digests={}
        for name in ('input-identity','terminal','continuation'):
            raw=z.read(prefix+name+'.json')
            check(len(raw)<64*2**20,'unexpected R791 metadata size')
            check(transport.digest(raw)==spec['native_member_sha256'][name+'.json'],'different pinned R791 document')
            docs[name]=json.loads(raw);digests[name]=dict(bytes=len(raw),sha256=transport.digest(raw))
        identity=transport.digest(transport.plain(docs['input-identity']).encode())
        check(identity==spec['input_identity']==docs['terminal']['identity'],'wrong R791 input identity')
        t=docs['terminal'];c=docs['continuation']
        check(t['run'].split('-')[0]==str(spec['run_id']) and t['error']==spec['terminal_error'] and
              t['accepted']==c['accepted']==spec['accepted'] and t['index']==c['index']==spec['phase_index'],
              'original measured coefficients or exact terminal position in schedule differ')
        # Retain both measured endpoint receipts at the precise terminal q, even if the last saved
        # current summary still describes the accepted candidate's predecessor.
        endpoint_files=set()
        i=c['index'];schedule=docs['input-identity']['phases']
        if i<len(schedule):
            import struct
            qb=b''.join(struct.pack('<d',float(v)) for v in c['q'])
            qid=dict(dtype='<f8',shape=[len(c['q'])],sha256=transport.digest(qb))
            for ref in (0,1):
                sem=[identity,'full_hard_endpoint',[schedule[i],c['degree'],ref,qid]]
                endpoint_files.add('paid/full_hard_endpoint-'+transport.digest(transport.plain(sem).encode())+'.npz')
        keep=[]
        for e in infos:
            if e.is_dir() or not e.filename.startswith(prefix):continue
            rel=e.filename[len(prefix):]
            if (rel in ('input-identity.json','terminal.json','continuation.json','cost.jsonl') or rel in endpoint_files or
                    rel.startswith('original-material/') or rel.startswith('paid/actual_meridian_frame-') or
                    rel.startswith('paid/original_hard_position_and_frame-')):
                keep.append((e,rel))
        total=sum(e.file_size for e,_ in keep);capacity=transport.space(tmp.parent,total)
        tmp.mkdir()
        for e,rel in keep:
            dst=tmp.joinpath(*PurePosixPath(rel).parts);dst.parent.mkdir(parents=True,exist_ok=True)
            with z.open(e) as src,dst.open('xb') as out:shutil.copyfileobj(src,out,length=2**20)
        material=tmp/'original-material'/'material-receipt.json'
        check(material.is_file() and transport.digest(material.read_bytes())==t['source_receipt'],
              'actual inherited R750/R754 material receipt differs')
        # Stable source input across future runs. Per-consumer times remain a separate receipt.
        (tmp/'completed-provider-receipt.json').write_text(transport.plain(spec)+'\n')
        tmp.replace(root)
    archive.unlink()
    report=dict(provider=received,restored=len(keep),restored_bytes=total,metadata=digests,
                full_original_members=len(infos),measured_capacity=capacity,
                restore_seconds=time.monotonic()-start,original_science_recomputed=0,original_logs_read=0)
    name=os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
    (io/(name+'.json')).write_text(transport.plain(report)+'\n')
    transport.emit(report)


if __name__=='__main__':main()
