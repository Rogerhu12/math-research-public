"""R772 original artifact transport; preserve the old archives and never request a run log."""
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import stat
import time
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import receive,require,plain


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and
            os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public' and
            os.environ.get('GITHUB_RUN_ID','').isdigit(),'Original transport requires this public Actions job.')
    req=json.loads(Path(os.environ['R772_REQUEST']).read_bytes())
    inputs=req['completed_sources']
    old=json.loads(Path(inputs['r745_exact_member_manifest']).read_bytes())
    pinned=old['completed_sources']['files']
    small,big=inputs['r745_receiver'],inputs['r766_original']
    receipt0=old['completed_sources']['receiver']
    require((small['run_id'],small['job_id'],small['head_sha'],small['artifact_id'],small['artifact_bytes'],small['artifact_sha256'])==
            tuple(receipt0[k] for k in ('run','job','head','artifact','zip_bytes','zip_sha256')),
            'The R745 input transport differs from its original published source.')
    root=Path(os.environ['RUNNER_TEMP']);target=root/'r772-input';paid=root/'r772-paid'
    target.mkdir();paid.mkdir(exist_ok=True)
    path=paid/'original-byte-transport.json';start=time.monotonic()
    report=dict(consumer_run=os.environ['GITHUB_RUN_ID'],consumer_attempt=os.environ.get('GITHUB_RUN_ATTEMPT','1'),
                archives=[],members={},completed=False,new_scientific_evaluations=0,old_log_requests=0)
    try:
        archive=root/'r772-r745-completed.zip'
        report['archives'].append(receive(small,archive))
        expected=dict(pinned)
        expected['completed-input-transport.json']=dict(bytes=22450,sha256='e8cb1def019ab586a5f2ac032dd2cf98ae58197f92709a69fd136884653f910a')
        with ZipFile(archive) as z:
            members=z.infolist();names=[x.filename for x in members]
            require(len(names)==len(set(names)),'Repeated archive member.')
            for item in members:
                name=PurePosixPath(item.filename)
                require(not name.is_absolute() and '..' not in name.parts and '\\' not in item.filename and
                        '\x00' not in item.filename and stat.S_IFMT(item.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
                        'Unrecognized original byte object.')
            for name,info in expected.items():
                matches=[k for k in names if k==name or k.endswith('/'+name)]
                require(len(matches)==1,'Ambiguous original member '+name)
                original=matches[0];member=z.getinfo(original)
                require(member.file_size==info['bytes'],'Original uncompressed byte length differs.')
                raw=z.read(member)
                require(hashlib.sha256(raw).hexdigest()==info['sha256'],'Original scientific byte digest differs.')
                dest=target/name;dest.parent.mkdir(parents=True,exist_ok=True)
                with dest.open('xb') as out:out.write(raw)
                report['members'][name]=dict(original=original,**info)
        archive.unlink()
        path.write_text(plain(report)+'\n')
        report['archives'].append(receive(big,target/'r766-original.zip'))
        report['completed']=True
    finally:
        report['administrative_seconds']=time.monotonic()-start
        path.write_text(plain(report)+'\n')
        print('R772_ORIGINAL_INPUT_TRANSPORT '+plain(dict(completed=report['completed'],
              received_complete_archives=len(report['archives']),verified_original_members=len(report['members']),
              administrative_seconds=report['administrative_seconds'],new_scientific_evaluations=0,old_log_requests=0)),flush=True)


if __name__=='__main__':
    try:main()
    except Exception as exc:
        print('R772_ORIGINAL_INPUT_FAILURE '+plain(dict(error_type=type(exc).__name__,
              detail=str(exc) if isinstance(exc,ValueError) else 'Original artifact transport failed.',
              new_scientific_evaluations=0)),flush=True)
        raise SystemExit(2) from None
