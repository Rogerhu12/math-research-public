"""Receive the single already-completed R851 administrative compact archive for R858/R859."""
import argparse
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import stat
import zipfile
from completed_artifact_prefetch_20261128 import REPO,receive,require,space


def digest(b):
    return hashlib.sha256(b).hexdigest()


def safe(member):
    name=member.filename;p=PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts and '\\' not in name and
            p.as_posix()==name.rstrip('/') and not member.flag_bits&1 and
            stat.S_IFMT(member.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
            'invalid compact archive member')
    return name


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--request',type=Path,required=True)
    arg=parser.parse_args();req=json.loads(arg.request.read_bytes());scope=req['scope']
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'naturally completed compact receipt is used on the public runner')
    root=Path('completed-r851-natural-input');tmp=root.with_name(root.name+'.receiving')
    require(not root.exists() and not tmp.exists(),'ambiguous compact destination')
    tmp.mkdir();zip_path=tmp/'compact.zip'
    transfer=receive(scope['completed_compact_artifact'],zip_path)
    native=tmp/'input';native.mkdir()
    with zipfile.ZipFile(zip_path) as z:
        rows={safe(v):v for v in z.infolist()}
        require(len(rows)==len(z.infolist()),'duplicate compact archive names')
        tag='complete-r851-natural-provider.json'
        hits=[k for k in rows if k==tag or k.endswith('/'+tag)]
        require(len(hits)==1,'missing completed natural provider')
        member=hits[0];prefix=member[:-len(tag)]
        raw=z.read(member);pin=scope['completed_r851_provider']
        require(len(raw)==pin['bytes'] and digest(raw)==pin['sha256'],'completed natural provider differs')
        report=json.loads(raw)
        require(report['source']==scope['original_r851_artifact'] and report['new_science']==0 and
                report['old_log_requests']==0,'unexpected transport ancestry')
        path='selected-original-units.json';data=z.read(prefix+path);p=report[path]
        require(len(data)==p['bytes'] and digest(data)==p['sha256'],'different selected-unit listing')
        names={k:{j:v[j] for j in ('bytes','sha256')} for k,v in json.loads(data).items()}
        names.update(report['original_state']);names.update({'cost.jsonl':report['all_costs'],
            'final.json':report['native_final'],tag:pin,path:p,
            'all-original-member-inventory.json':report['all-original-member-inventory.json']})
        space(native,sum(v['bytes'] for v in names.values()))
        for name,p in names.items():
            dest=(native/name).resolve()
            require(native.resolve() in dest.parents and prefix+name in rows and rows[prefix+name].file_size==p['bytes'],
                    'incomplete compact native member')
            dest.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256();n=0
            with z.open(prefix+name) as f,dest.open('xb') as out:
                for block in iter(lambda:f.read(2**20),b''):
                    h.update(block);n+=len(block);out.write(block)
            require(n==p['bytes'] and h.hexdigest()==p['sha256'],'different original bytes in compact member')
    (native/'successor-administrative-transport.json').write_text(json.dumps(transfer,sort_keys=True)+'\n')
    native.rename(root);zip_path.unlink();tmp.rmdir()
    print('R858_COMPLETED_COMPACT',len(names),scope['completed_compact_artifact']['artifact_sha256'],flush=True)
if __name__=='__main__':main()
