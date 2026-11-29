"""Transport precisely the naturally completed R792 physical master, its unit ledger and endpoint."""
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
from completed_artifact_prefetch_20261128 import plain,receive,require


def checked(raw,c):
    require(len(raw)==c['bytes'] and hashlib.sha256(raw).hexdigest()==c['sha256'],'Pinned original member differs: '+c['name'])
    return raw


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Only a public Actions allocation may prepare this source.')
    req=json.loads(Path(os.environ['R799_REQUEST']).read_bytes());spec=req['completed_sources']['r792']
    tmp=Path(os.environ['RUNNER_TEMP']);archive=tmp/'completed-r792-archive.zip';out=Path('r799-sources')
    out.mkdir(exist_ok=False);ck=tmp/'r799-paid';ck.mkdir(exist_ok=True)
    start=time.monotonic();report=dict(new_science=0,original_log_reads=0,completed=False,members=[])
    try:
        report['transport']=receive(spec,archive)
        data=spec['members'];require(set(data)=={'final','units','master','config'},'Incomplete original physical transfer.')
        with zipfile.ZipFile(archive) as z:
            names=z.namelist();require(len(names)==len(set(names)),'Duplicate zipped source member.')
            for field in ('final','units','master'):
                d=data[field];name=d['name'];require(Path(name).name==name,'Not a portable literal destination.')
                raw=checked(z.read(d['member']),d);(out/name).write_bytes(raw)
                report['members'].append(dict(member=d['member'],bytes=len(raw),sha256=d['sha256']))
        config=data['config'];require(Path(config['name']).name==config['name'],'Unexpected original configuration name.')
        source=Path(spec['original_configuration_path']);raw=checked(source.read_bytes(),config)
        require(req['source_sha256'][str(source)]==config['sha256'],'Prior actual configuration is unbound.')
        (out/config['name']).write_bytes(raw)
        meta=json.loads((out/data['final']['name']).read_bytes());require(meta['fingerprint']==spec['fingerprint'],'Incorrect original task.')
        report['original_science_seconds']=meta['exclusive_science_seconds'];report['completed']=True
        archive.unlink()
    finally:
        report['administrative_seconds']=time.monotonic()-start
        (ck/'transport.json').write_text(plain(report)+'\n');print('R799_TRANSPORT',plain(report),flush=True)


if __name__=='__main__':main()
