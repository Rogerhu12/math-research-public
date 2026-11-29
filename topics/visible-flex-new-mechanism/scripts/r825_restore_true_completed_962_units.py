"""Verify all native bytes of the original failed R825 allocation without opening an array."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import time
import zipfile

import completed_artifact_prefetch_20261128 as tr

SOURCE = dict(run_id=46221035956,job_id=141215557918,head_sha='e349ea22471b162311115389e959d761791266fc',
    naturally_completed_at='2026-11-29T03:39:57Z',expected_conclusion='failure',artifact_id=15294495685,
    artifact_bytes=58895085,artifact_sha256='1b6bbdd2ca9e4fb8046a47689dac0a1d0c92f6e68f2020f46dddc4ea032acbd8')
IDENTITY='7129cd0f713aafd153524b077c874e0b0ac59d2d62221db4c4cafa802f04a577'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write(path,value):
    path.write_text(json.dumps(value,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=('metadata','restore'),required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--provider',type=Path)
    args=parser.parse_args()
    require=tr.require
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==tr.REPO.lower(),
            'Receive native bytes only in the public GitHub Actions allocation.')
    require((args.mode=='restore')==(args.provider is not None),'Restore requires the completed native metadata.')
    pin=json.loads(args.provider.read_bytes()) if args.provider else None
    if pin:
        require(pin['source']==SOURCE and pin['identity']==IDENTITY,'Different original allocation.')
    spec=dict(SOURCE)
    if pin:spec['strong_etag']=pin['strong_etag']
    require(not args.out.exists(),'Do not replace a completed or pending state.')
    args.out.mkdir(parents=True)
    download=Path(os.environ['RUNNER_TEMP'])/'r825-original-962-verified.zip'
    started=time.monotonic()
    received=tr.receive(spec,download)
    inventory={};docs={};seen={};arrays={};bytype={};bygroup={};directions=[];spectra=[]
    with zipfile.ZipFile(download) as archive:
        for info in archive.infolist():
            n=info.filename;parts=PurePosixPath(n)
            require(n not in inventory and not parts.is_absolute() and '..' not in parts.parts and
                    '\\' not in n and '\x00' not in n and stat.S_IFMT(info.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
                    'Invalid original native path.')
            if info.is_dir():
                inventory[n]=dict(bytes=0,crc32=info.CRC,directory=True);continue
            data=archive.read(info)
            inventory[n]=dict(bytes=len(data),sha256=sha(data),crc32=info.CRC)
            if len(parts.parts)==1 and n.endswith(('.json','.jsonl')):docs[n]=inventory[n]
            if args.mode=='restore' or n in docs:
                target=args.out/n;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
        require({'units.jsonl','final.json'}<=docs.keys(),'Missing original root receipts.')
    final=json.loads((args.out/'final.json').read_bytes())
    require(final['kind']=='scientific_error' and final['identity']==IDENTITY and
            (final['retained_units'],final['new_units'],final['actual_accepts'],final['complete_columns'],final['complete_spectra'])
            ==(962,962,0,154,1) and final['actual'] is None and final['next'] is None
            and 'boolean' in final['error'].lower() and '55' in final['error'] and '14' in final['error'],
            'Different native failure or completed work.')
    seconds=0.
    with (args.out/'units.jsonl').open('rb') as stream:
        for line in stream:
            unit=json.loads(line);key=unit['key'];v=unit['data'];fee=unit['seconds']
            require(unit['fingerprint']==IDENTITY and key not in seen and fee>=0,'Different or duplicated paid unit.')
            seen[key]=len(seen);seconds+=fee
            kind=v.get('kind') if isinstance(v,dict) else None
            bytype[str(kind)]=bytype.get(str(kind),0)+1
            group=key.split('_',2)[:2];group='_'.join(group);z=bygroup.setdefault(group,{'units':0,'seconds':0.})
            z['units']+=1;z['seconds']+=fee
            if kind=='npz':
                name='a_'+sha(key.encode())+'.npz'
                require(name==v['name'] and name not in arrays and inventory[name]['sha256']==v['sha256']
                        and inventory[name]['bytes']==v['bytes'],'Different paid NPZ '+key)
                arrays[name]=key
            if kind=='accepted_column':directions.append((key,v['target']))
            if key.endswith('_full_spectrum'):spectra.append(key)
    require(len(seen)==962 and len(directions)==154 and len(spectra)==1 and
            all(t in seen for _,t in directions) and all(n in arrays for n in inventory if n.startswith('a_') and n.endswith('.npz')),
            'An original retained column, spectrum or payload is missing.')
    require(abs(seconds-final['exclusive_science_seconds'])<1.e-10,'Original total unit fee differs.')
    record=dict(source=SOURCE,identity=IDENTITY,strong_etag=received['strong_etag'],member_count=len(inventory),
                uncompressed_bytes=sum(v['bytes'] for v in inventory.values()),documents=docs,
                inventory_sha256=sha(tr.plain(inventory).encode()),native_npz=len(arrays),
                all_actual_units=len(seen),complete_columns=len(directions),complete_spectra=spectra,
                last_original_keys=list(seen)[-12:],first_original_keys=list(seen)[:6],groups=bygroup,
                data_kinds=bytype,actual_accepts=0,exclusive_science_seconds=seconds,
                allocation_wall=final['allocation_wall'],error=final['error'],
                no_original_pending_key_was_saved=True,all_new_scientific_evaluations=0,old_log_reads=0)
    if pin:
        for k in ('strong_etag','member_count','uncompressed_bytes','documents','inventory_sha256','native_npz','complete_spectra','last_original_keys'):
            require(record[k]==pin[k],'Different bound original metadata '+k)
        history=args.out/'first-failed-962'
        history.mkdir()
        for name in docs:shutil.copyfile(args.out/name,history/name)
    else:
        history=args.out
        download.replace(history/'original-complete-962.zip')
    write(history/'all-native-member-identities.json',inventory);write(history/'original-native-summary.json',record)
    write(history/'administrative-reception.json',dict(archive=received,elapsed=time.monotonic()-started,scientific_evaluations=0))
    print('R825_ORIGINAL_962_COMPLETE '+tr.plain(record),flush=True)


if __name__=='__main__':
    main()
