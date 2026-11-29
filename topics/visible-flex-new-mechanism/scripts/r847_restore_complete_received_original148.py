"""Recover every original byte from R847's naturally finished pre-science import failure."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import zipfile
import completed_artifact_prefetch_20261128 as transport

def sha(b):return hashlib.sha256(b).hexdigest()

def main():
    transport.require(os.environ.get('GITHUB_ACTIONS')=='true' and
        os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),'public original input recovery required')
    a=argparse.ArgumentParser();a.add_argument('--request',type=Path,required=True)
    a.add_argument('--out',type=Path,required=True);args=a.parse_args()
    request=json.loads(args.request.read_bytes())
    spec=json.loads(Path(request['failed_original_provider']).read_bytes())
    old_raw=Path(spec['original_request']['path']).read_bytes()
    transport.require(len(old_raw)==spec['original_request']['bytes'] and sha(old_raw)==spec['original_request']['sha256'],
                      'different exact original 148 request')
    old=json.loads(old_raw)
    transport.require(len(old['source_sha256'])==148 and
        all(request['source_sha256'].get(k)==v for k,v in old['source_sha256'].items()) and
        request['common_parameters']==old['common_parameters'] and request['runtime']==old['runtime'],
        'changed original scientific input or allocation')
    transport.require(not args.out.exists(),'ambiguous existing R847 journal')
    archive=args.out.with_name(args.out.name+'-original148.zip')
    receipt=transport.receive(spec,archive)
    stage=args.out.with_name(args.out.name+'.receiving')
    transport.require(not stage.exists(),'ambiguous original recovery directory');stage.mkdir()
    files={}
    with zipfile.ZipFile(archive) as z:
        entries=z.infolist();names=[x.filename for x in entries]
        transport.require(len(names)==len(set(names)) and
            sum(not x.is_dir() for x in entries)==spec['original_files'],'different original complete inventory')
        for x in entries:
            name=x.filename;rel=PurePosixPath(name);mode=(x.external_attr>>16)&0xffff
            transport.require(not rel.is_absolute() and '..' not in rel.parts and '\\' not in name and
                rel.as_posix()==name.rstrip('/') and not x.flag_bits&1 and
                stat.S_IFMT(mode) in (0,stat.S_IFREG,stat.S_IFDIR),
                'unsafe or ambiguous original member')
            dst=stage/name
            if x.is_dir():dst.mkdir(parents=True,exist_ok=True);continue
            dst.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256();n=0
            with z.open(x) as inp,dst.open('xb') as out:
                for block in iter(lambda:inp.read(2*1024**2),b''):
                    out.write(block);h.update(block);n+=len(block)
            transport.require(n==x.file_size,'different original member size')
            files[name]=dict(bytes=n,sha256=h.hexdigest())
    transport.require(not (stage/'units.jsonl').exists() and not (stage/'final.json').exists(),
                      'original failure unexpectedly contains paid R847 science')
    source=stage/'source-data'
    rec=json.loads((source/'receipt.json').read_bytes())
    original=json.loads((source/'source-provider.json').read_bytes())
    end=json.loads((source/'final.json').read_bytes())
    transport.require(rec['inherited_836_unit_count']==14309 and rec['inherited_825_unit_count']==7996 and
        original['identity']==end['fingerprint'] and end['accepted']==0 and
        rec['source_files']==spec['received_originals']['chosen'],
        'different saved native material input or charge')
    for name,v in rec['source_files'].items():
        key='source-data/'+name+'.npz'
        transport.require(files[key]=={k:v[k] for k in ('bytes','sha256')},
                          'different literal original transferred field')
    master=source/'original-r792-master.npz';pin=old['master']
    transport.require(master.stat().st_size==pin['bytes'] and sha(master.read_bytes())==pin['sha256'],
                      'different actual original R792 radial length')
    admin=stage/'administrative-input';admin.mkdir()
    report=dict(original=spec,received=receipt,all_original_members=files,
                prior_R847_scientific_units=0,new_scientific_evaluations=0,old_log_reads=0,
                all_148_bindings_unchanged=True,original_allocation_unchanged=True)
    (admin/'original148-recovery.json').write_text(transport.plain(report)+'\n',encoding='utf8')
    shutil.copyfile(Path(os.environ['RUNNER_TEMP'])/'r847-full-import-upload-bootstrap.json',
                    admin/'new-upload-bootstrap.json')
    stage.rename(args.out);archive.unlink()
    print('R847_ORIGINAL148_COMPLETE_RESTORED',transport.plain(report),flush=True)

if __name__=='__main__':
    main()
