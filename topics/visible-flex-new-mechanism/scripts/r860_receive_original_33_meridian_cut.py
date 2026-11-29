"""Verify every original R855 paid33 byte and expose its genuine outer cut to R860."""
import argparse
import ast
from collections import Counter
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import stat
import struct
import zipfile
from completed_artifact_prefetch_20261128 import REPO,receive,require


ORIGIN=dict(run_id=46237181654,job_id=141265683936,head_sha='8b440c69437431a6b590ad85274ec3be4c5113e4',
            naturally_completed_at='2026-11-29T07:16:28Z',expected_conclusion='failure',
            artifact_id=15300820417,artifact_bytes=436322,
            artifact_sha256='5e08a99eebd312c042c097fb446a7509f3dc432785086cc895f13036a5a8c38b')
SOURCE='17628423e4162125cb43c7c9a58ec71c8463d199063d7d38a672810e3917379a'
LITERAL='d148e3e7e50c10713652bde8f84f023722f66a0135b9de7c97f195881335a4de'
CUT_KEY=[.82,4,12]


def sh(a):return hashlib.sha256(a).hexdigest()
def compact(o):return json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def safe(v):
    f=PurePosixPath(v.filename)
    require(not f.is_absolute() and '..' not in f.parts and f.as_posix()==v.filename.rstrip('/')
            and '\\' not in v.filename and not v.flag_bits&1
            and stat.S_IFMT(v.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),'invalid original file')
    return f


def array_member(archive,name):
    raw=archive.read(name)
    require(raw[:6]==b'\x93NUMPY','not an original NumPy array')
    version=raw[6:8];n=2 if version==b'\x01\x00' else 4
    require(version in (b'\x01\x00',b'\x02\x00',b'\x03\x00'),'unexpected numpy format version')
    length=int.from_bytes(raw[8:8+n],'little')
    header=ast.literal_eval(raw[8+n:8+n+length].decode('utf8' if version[0]==3 else 'latin1'))
    return header,raw[8+n+length:]


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'public naturally completed source only')
    dest=args.out;tmp=dest.with_name(dest.name+'.receiving')
    require(not dest.exists() and not tmp.exists(),'ambiguous starting directory')
    tmp.mkdir(parents=True)
    receipt=receive(ORIGIN,tmp/'r855-original.zip')
    inventory={}
    with zipfile.ZipFile(tmp/'r855-original.zip') as z:
        infos=z.infolist();names=[safe(v).as_posix() for v in infos]
        require(len(set(names))==len(names),'duplicate original member')
        finals=[v for v in infos if PurePosixPath(v.filename).name=='final.json']
        require(len(finals)==1,'a unique original final is required')
        prefix=PurePosixPath(finals[0].filename).parent
        for v in infos:
            if v.is_dir():continue
            name=safe(v).relative_to(prefix).as_posix()
            raw=z.read(v);dst=tmp/'native'/name;dst.parent.mkdir(parents=True,exist_ok=True)
            with dst.open('xb') as out:out.write(raw)
            inventory[name]=dict(bytes=len(raw),sha256=sh(raw),CRC32=v.CRC,archive_name=v.filename)
    require(len(inventory)==38,'different original file count')
    base=tmp/'native';end_raw=(base/'final.json').read_bytes()
    require(end_raw.endswith(b'\n') and len(end_raw)==543 and sh(end_raw[:-1])==LITERAL,'different actual terminal bytes')
    end=json.loads(end_raw);input0=json.loads((base/'input-identity.json').read_bytes())
    require(sh(compact(input0))==end['identity']==SOURCE and not end['completed_schedule']
            and end['current']=={'accepted':[],'levels':[]} and end['new_units']==33
            and end['scientific_seconds']==3.711745960999991,'different original R855 input or charges')
    ledger=[json.loads(row) for row in (base/'cost.jsonl').read_bytes().splitlines()]
    kinds=Counter();events=Counter();paid=set();cut=None;observed_failure=[]
    for row in ledger:
        k=row['kind'];key=row['key'];evt=row['event'];events[evt]+=1
        if evt=='failed':observed_failure.append({'kind':k,'key':key})
        if evt!='saved':continue
        filename=k+'-'+sh(compact([SOURCE,k,key]))+'.npz'
        require(filename==row['file'] and filename not in paid,'different or duplicate original scientific key')
        rec=inventory['units/'+filename]
        require(row['bytes']==rec['bytes'],'different original paid array length')
        with zipfile.ZipFile(base/'units'/filename) as obj:
            h,data=array_member(obj,'meta.npy')
            require(h['descr']=='|u1' and h['shape']==(len(data),),'bad original unit metadata')
            meta=json.loads(data)
            require(meta['id']==SOURCE and meta['kind']==k and compact(meta['key'])==compact(key),
                    'different original unit identity')
            require(obj.testzip() is None,'damaged original native member')
            if k=='true_scaled_outer_material_radial_jets' and key==CUT_KEY:
                require(cut is None and set(meta['data'])=={'@'},'ambiguous cap source')
                name=str(meta['data']['@'])+'.npy';aa,raw=array_member(obj,name)
                require(aa['descr']=='<f8' and aa['shape']==(9,) and len(raw)==72,'incorrect actual mother representation')
                cut=dict(unit='units/'+filename,native_pin=rec,data_member=name,nine_f64le_sha256=sh(raw),
                         original_float64_hex=[float(x).hex() for x in struct.unpack('<9d',raw)],
                         original_kind=k,original_key=key)
        kinds[k]+=1;paid.add(filename)
    old={PurePosixPath(k).name for k in inventory if k.startswith('units/') and k.endswith('.npz')}
    require(paid==old and cut and events=={'start':34,'saved':33,'failed':1}
            and observed_failure==[end['next_original_unit']] and
            end['next_original_unit']=={'kind':'deep_wall_unbalanced_world_ray_and_length_samples','key':[145,81,4,12,19]}
            and kinds=={'literal_radial_Hermite_coefficients_and_primitive':13,
                        'true_scaled_outer_material_radial_jets':1,'deep_wall_unbalanced_world_ray_and_length_samples':19},
            'original complete scientific frontier or costs differ')
    report=dict(official=ORIGIN,transport=receipt,inventory=inventory,source_identity=SOURCE,
                native_final=inventory['final.json'],original_cost=inventory['cost.jsonl'],
                original_scientific_seconds=end['scientific_seconds'],original_archive_io=end['archive_io_seconds'],
                actual_cut=cut,original_failed=end['next_original_unit'],events=dict(events),kinds=dict(kinds),
                original_scientific_units=33,new_evaluations=0,old_log_reads=0)
    (tmp/'r860-parent.json').write_bytes(compact(report)+b'\n')
    tmp.rename(dest)
    print('R860_ORIGINAL_MOTHER '+compact({k:report[k] for k in ('actual_cut','events','original_failed',
          'source_identity','original_scientific_seconds','new_evaluations')}).decode(),flush=True)
if __name__=='__main__':main()
