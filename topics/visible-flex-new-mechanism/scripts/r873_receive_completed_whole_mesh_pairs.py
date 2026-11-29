"""Read the real R865 meshes once from a completed official archive. No scientific evaluations."""
import argparse
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path,PurePosixPath
from time import monotonic
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO,receive


KIND='r865_same_upper_arrays_new_complete_bottom_two_phase_images'


def digest(raw):
    return sha256(raw).hexdigest()


def plain(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)


def demand(check,message):
    if not check:raise ValueError(message)


def gather(pin,output):
    original=pin['original']
    start=monotonic()
    output.mkdir(parents=True,exist_ok=False)
    source_zip=output/'complete-r865-542-original.zip'
    transport=receive(original,source_zip)
    with ZipFile(source_zip) as archive:
        inventory=archive.infolist()
        names={x.filename for x in inventory}
        demand(len(names)==len(inventory),'duplicate original archive member')
        prefix=pin.get('archive_prefix','')
        demand(not prefix or PurePosixPath(prefix.rstrip('/')).as_posix()+'/'==prefix and
               '..' not in PurePosixPath(prefix).parts and not prefix.startswith('/'),'bad archive prefix')
        bad=archive.testzip()
        demand(bad is None,'native CRC failure in original R865 archive: '+str(bad))
        def take(src,dest):
            raw=archive.read(prefix+src)
            file=output/dest
            file.parent.mkdir(parents=True,exist_ok=True)
            file.write_bytes(raw)
            return raw
        final_raw=take('final.json','final.json')
        demand(final_raw.endswith(b'\n') and len(final_raw)==pin['printed_final_bytes']+1 and
               digest(final_raw[:-1])==pin['printed_final_sha256'],'different completed native R865 final')
        final=json.loads(final_raw)
        ident=final['identity']
        identity_raw=take('input-identity.json','input-identity.json')
        identity=json.loads(identity_raw)
        demand(digest(plain(identity).encode())==ident==pin['input_identity'] and
               identity['definition']=='R865 complete broad stationary bottom and full group alignment' and
               identity['source_q']==final['source_R860_q'],'different original shape input')
        ledger=take('cost.jsonl','cost.jsonl')
        rows=[json.loads(line) for line in ledger.splitlines()]
        kept=[];all_saved=set();all_counts=Counter()
        for row in rows:
            all_counts[(row['kind'],row['event'])]+=1
            if row['event']!='saved':continue
            kind,key=row['kind'],row['key']
            name=kind+'-'+digest(plain([ident,kind,key]).encode())+'.npz'
            demand(row['file']==name and name not in all_saved,'ambiguous original paid row')
            member=prefix+'units/'+name
            demand(member in names and archive.getinfo(member).file_size==row['bytes'],'missing paid member')
            all_saved.add(name)
            if kind!=KIND:continue
            demand(len(key)==3 and key[0]=='r860-terminal-439' and key[1]==identity['source_q'],
                   'different original full-mesh operand')
            raw=take('units/'+name,'units/'+name)
            kept.append(dict(file=name,key=key,size=len(raw),sha256=digest(raw)))
        demand(len(all_saved)==final['paid_units']==542 and len(kept)==2 and final['error'] is None and final['pending'] is None,
               'parent has no complete mesh or its native ledger differs')
        original_npz={n[len(prefix+'units/'):] for n in names if n.startswith(prefix+'units/') and n.endswith('.npz')}
        demand(original_npz==all_saved,'native unit directory differs from the ledger')
        cp=None
        if prefix+'continuation.json' in names:
            cp=digest(take('continuation.json','continuation.json'))
        index=plain([[i.filename,i.file_size,i.compress_size,i.CRC,i.header_offset] for i in inventory]).encode()
        receipt=dict(original=original,provider=transport['provider'],strong_etag=transport['strong_etag'],
                     printed_final_sha256=pin['printed_final_sha256'],
                     count=len(inventory),directory_sha256=digest(index),input_identity=ident,
                     native_final_sha256=digest(final_raw),input_identity_file_sha256=digest(identity_raw),
                     source_q=identity['source_q'],continuation_sha256=cp,ledger_sha256=digest(ledger),
                     ledger_bytes=len(ledger),ledger_rows=len(rows),unit_count=len(all_saved),
                     by_kind_event=[[k,e,n] for (k,e),n in sorted(all_counts.items())],
                     members=kept,parent_pending=final['pending'],parent_failure=final['error'],
                     original_source_costs={k:v for k,v in final.items() if 'seconds' in k or k.startswith('source_')},
                     complete_original_transport=transport,
                     archive_sha256_recomputed=True,scientific_evaluations=0,old_log_reads=0,
                     administrative_seconds=monotonic()-start)
    (output/'selected-meshes.json').write_text(plain(receipt)+'\n')
    return receipt


if __name__=='__main__':
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!=REPO.lower():
        raise SystemExit('R873 receives its original arrays on the public workflow')
    parser=argparse.ArgumentParser()
    parser.add_argument('--pin',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args()
    receipt=gather(json.loads(args.pin.read_bytes()),args.out)
    print('R873_NATIVE_MESH_RECEIPT',plain(receipt),flush=True)
