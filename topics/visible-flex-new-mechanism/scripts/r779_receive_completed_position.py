"""Receive the specified naturally completed R775 position archive and its original physical material bundle."""
import argparse
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import stat
import time
import zipfile

from completed_artifact_prefetch_20261128 import REPO,digest,emit,plain,receive,require,space,utc


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('parent-receipt','parent-zip','state'):
        p.add_argument('--'+name,required=True)
    a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower()
            and os.environ.get('GITHUB_RUN_ID','').isdigit(),'requires the public Actions runner')
    spec=json.loads(Path(a.parent_receipt).read_bytes())
    require(spec['run_id']==46193116519 and spec['head_sha']=='36de551aa8a0397c4376a98be4e4b9194b07b6d0',
            'different initial R775 physical position job')
    out=Path(a.state);out.mkdir(parents=True,exist_ok=True)
    report=dict(started_at=utc(),scientific_evaluations=0,old_log_requests=0)
    start=time.monotonic();archive=Path(a.parent_zip)
    report['R775']=receive(spec,archive)
    with zipfile.ZipFile(archive) as z:
        infos=z.infolist();names={item.filename for item in infos}
        require(len(names)==len(infos),'ambiguous first R775 checkpoint')
        for n in ('input-identity.json','terminal.json','continuation.json','original-material/material-receipt.json'):
            require(n in names and z.getinfo(n).file_size<24*2**20,'missing R775 source or bounded parent document')
        term=z.read('terminal.json');ident=json.loads(z.read('input-identity.json'))
        receipt=z.read('original-material/material-receipt.json')
        require(digest(term)==spec['expected_artifact_terminal_sha256'] and
                digest(plain(ident).encode())==spec['input_identity'] and json.loads(term)['input_identity']==spec['input_identity']
                and ident['settings']['material_receipt_sha256']==digest(receipt),'different original R775 physics or trajectory')
        material=json.loads(receipt)
        require(material['schema']=='R775-fixed-original-material-members-v1' and len(material['objects'])==21,
                'different original compensated R750 and R754 material objects')
        active=[v for v in infos if v.filename.startswith('original-material/') and not v.is_dir()]
        capacity=space(out,sum(v.file_size for v in active))
        bounds={}
        for info in active:
            pp=PurePosixPath(info.filename)
            require(not pp.is_absolute() and '..' not in pp.parts and pp.as_posix()==info.filename
                    and '\\' not in info.filename and stat.S_IFMT(info.external_attr>>16) in (0,stat.S_IFREG),
                    'unexpected R775 physical material path')
            path=out.joinpath(*pp.parts);path.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256()
            with z.open(info) as src,path.open('xb') as dest:
                for part in iter(lambda:src.read(2**20),b''):
                    h.update(part);dest.write(part)
            bounds[info.filename]=(path.stat().st_size,h.hexdigest())
        for v in material['objects'].values():
            name='original-material/'+v['provider']+'/'+v['member']
            require(bounds.get(name)==(v['bytes'],v['sha256']),'changed original physical material object')
        report.update(material_objects=21,all_copied_physical_members=len(active),measured_disk_capacity=capacity,
                      original_cost_sha256=digest(z.read('cost.jsonl')),R775_terminal_sha256=digest(term),
                      R775_continuation_sha256=digest(z.read('continuation.json')))
    report.update(completed_at=utc(),administrative_seconds=time.monotonic()-start,
                  signed_addresses_and_credentials_written=False)
    record=out/'transport';record.mkdir(exist_ok=True)
    (record/(os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']+'.json')).write_text(plain(report)+'\n')
    emit(report)


if __name__=='__main__':
    try:main()
    except Exception as exc:
        emit(dict(transport_complete=False,error_type=type(exc).__name__,scientific_evaluations=0,
                  error=str(exc) if isinstance(exc,ValueError) else 'completed R775 parent transport failed'))
        raise SystemExit(2) from None
