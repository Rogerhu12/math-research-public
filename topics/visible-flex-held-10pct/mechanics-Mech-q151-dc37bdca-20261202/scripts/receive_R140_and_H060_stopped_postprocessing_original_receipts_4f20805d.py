"""Copy four original small JSON receipts from two completely signed archives."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

def sha(data):
    return hashlib.sha256(data).hexdigest()

def safe_name(name):
    p=Path(name)
    if p.is_absolute() or '..' in p.parts or p.as_posix()!=name:
        raise ValueError('Invalid relative receipt name')
    return p

def main(a):
    raw=a.plan.read_bytes()
    if len(raw)>=100000 or sha(raw)!=a.plan_sha256:
        raise ValueError('Different signed import plan')
    p=json.loads(raw)
    a.out.mkdir(parents=True,exist_ok=True)
    result=dict(schema='q151-exact-small-json-artifact-import-v1',
                worker_sha256=sha(Path(__file__).read_bytes()),
                request_sha256=a.plan_sha256,new_integrations=0,new_equilibria=0,
                inputs=[],members=[])
    for spec in p['archives']:
        file=a.archives/safe_name(spec['local_archive'])
        data=file.read_bytes()
        if len(data)!=spec['archive_bytes'] or sha(data)!=spec['archive_sha256']:
            raise ValueError('Different complete original archive')
        identity={k:v for k,v in spec.items() if k not in ('members','local_archive')}
        result['inputs'].append(identity)
        with ZipFile(file) as z:
            if len(z.namelist())!=len(set(z.namelist())):
                raise ValueError('Duplicate archive member')
            for row in spec['members']:
                safe_name(row['member'])
                info=z.getinfo(row['member'])
                if info.file_size>=100000 or not row['member'].endswith('.json'):
                    raise ValueError('Not a small original JSON receipt')
                body=z.read(row['member'])
                if len(body)!=row['bytes'] or sha(body)!=row['sha256']:
                    raise ValueError('Different original JSON member')
                json.loads(body)
                destination=a.out/safe_name(row['output'])
                if destination.exists() and destination.read_bytes()!=body:
                    raise ValueError('Different existing imported member')
                destination.parent.mkdir(parents=True,exist_ok=True)
                destination.write_bytes(body)
                result['members'].append(dict(archive_id=spec['archive_id'],**row,
                    git_blob=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()))
    (a.out/'import.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(members=len(result['members']),new_integrations=0,new_equilibria=0)))

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','archives','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    main(cli.parse_args())
