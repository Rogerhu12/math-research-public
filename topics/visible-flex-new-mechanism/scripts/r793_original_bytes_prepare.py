"""Receive the verified whole R780 artifact and optionally restore genuine paid R793 objects."""
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import stat
import time
from zipfile import ZipFile
from completed_artifact_prefetch_20261128 import plain,receive,require


ORIGINAL=dict(run_id=46199294994,job_id=141147650982,head_sha='825d464c41b2b9d06ef8ea39c9c3b6202cf551b4',
              naturally_completed_at='2026-11-28T23:04:07Z',expected_conclusion='success',artifact_id=15284672601,
              artifact_bytes=106371761,artifact_sha256='2d55cb1780e49c40b1d51605518f69d3ccd919505d0cc7d50bba3633c22de155')


def members(z):
    items=z.infolist();names={m.filename for m in items}
    require(len(items)==len(names),'Duplicate archive path.')
    for m in items:
        p=PurePosixPath(m.filename)
        require(not p.is_absolute() and '..' not in p.parts and chr(92) not in m.filename and
                stat.S_IFMT(m.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),'Unsupported archive path.')
    return [m for m in items if not m.is_dir()]


def copy(z,item,target):
    h=hashlib.sha256();n=0
    with z.open(item) as f,target.open('xb') as g:
        while piece:=f.read(1<<20):
            g.write(piece);h.update(piece);n+=len(piece)
    require(n==item.file_size,'Truncated verified archive member.')
    return [n,h.hexdigest()]


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public','Public Actions required.')
    request=json.loads(Path(os.environ['R793_REQUEST']).read_bytes())
    source=Path('r793-sources');source.mkdir();temp=Path(os.environ['RUNNER_TEMP'])
    paid=temp/'r793-paid';paid.mkdir(exist_ok=True)
    t=time.monotonic();receipt=dict(complete=False,original_logs=0,scientific_evaluations=0,members={})
    try:
        path=temp/'r793-r780-source.zip';receipt['original_archive']=receive(ORIGINAL,path)
        with ZipFile(path) as z:
            items=members(z)
            for name in ('final.json','units.jsonl'):
                hits=[m for m in items if PurePosixPath(m.filename).name==name]
                require(len(hits)==1,'Ambiguous R780 '+name)
                receipt['members'][name]=copy(z,hits[0],source/name)
            require(receipt['members']['final.json']==[31286,'f2e6bd3ab5162ca953a2a9ddc7717f73513dad609f6e5a13c2d854ac3862985a'],'Incorrect R780 FINAL literal.')
        path.unlink()
        if request.get('resume_r793_artifact'):
            spec=request['resume_r793_artifact'];path=temp/'r793-original-continuation.zip'
            receipt['resumed_archive']=receive(spec,path);actual={}
            with ZipFile(path) as z:
                for m in members(z):
                    name=PurePosixPath(m.filename).name
                    if name=='units.jsonl' or (name.startswith('six_') and name.endswith('.json.gz')):
                        require(name not in actual,'Duplicate scientific basename in R793 continuation.')
                        actual[name]=copy(z,m,paid/name)
            require('units.jsonl' in actual,'Missing original R793 journal.')
            with (paid/'units.jsonl').open('rb') as f:
                for line in f:
                    unit=json.loads(line)
                    if unit['key'].startswith('six_'):
                        v=unit['value']
                        require(actual[v['name']]==[v['bytes'],v['sha256']],'Missing original charged six-jet member.')
            path.unlink();receipt['restored_units_file']=actual['units.jsonl'];receipt['restored_six_count']=len(actual)-1
        receipt['complete']=True
    finally:
        receipt['io_seconds']=time.monotonic()-t
        (paid/'original-byte-transport.json').write_text(plain(receipt)+'\n')
        print('R793_ORIGINAL_INPUT_TRANSPORT '+plain(receipt),flush=True)


if __name__=='__main__':main()
