"""R825 closed schedule. Hash the complete natural artifact and retain every original unit and its authentic 962 prefix."""
import argparse,hashlib,json,os,stat,struct,time,zipfile
from pathlib import Path,PurePosixPath

from completed_artifact_prefetch_20261128 import receive,require,plain

ORIGINAL=dict(run_id=46223698377,job_id=141223865550,head_sha='435ba094f51298939b70b403d59027e088aef80b',
    naturally_completed_at='2026-11-29T04:19:41Z',expected_conclusion='success',artifact_id=15294654687,
    artifact_bytes=1886216258,artifact_sha256='4f2eedc692919f7990742b7b4d87165168a0a9a89a1522905f0c299e283a382d')
FP='7129cd0f713aafd153524b077c874e0b0ac59d2d62221db4c4cafa802f04a577'
FIRST_UNITS='38df1e421103ab9c533e4088a3a3cee936f760fc0029f92a8f6f6c8d970b8bc1'
FIRST_FINAL='f5cf68e196204684c8b97e6645d442cc1ad6e83413c4505db9e155902e2763f1'


def digest(blob):return hashlib.sha256(blob).hexdigest()


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'only the public destination may receive this completed allocation')
    p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);arg=p.parse_args()
    out=arg.out
    require(not out.exists(),'refusing to replace a prior metadata reception')
    out.mkdir(parents=True)
    archive=out/'complete-original-r825-7996.zip'
    start=time.monotonic();transport=receive(ORIGINAL,archive)
    inventory={};docs={}
    with zipfile.ZipFile(archive) as z:
        for ent in z.infolist():
            n=ent.filename;path=PurePosixPath(n)
            require(n not in inventory and not path.is_absolute() and '..' not in path.parts and
                    '\\' not in n and '\x00' not in n and stat.S_IFMT(ent.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
                    'unexpected original archive member')
            if ent.is_dir():inventory[n]=dict(bytes=0,crc32=ent.CRC,directory=True);continue
            h=hashlib.sha256();length=0
            keep=n in ('first-failed-962/units.jsonl','first-failed-962/final.json') or len(path.parts)==1 and n.endswith(('.json','.jsonl'))
            dest=out/'documents'/n if keep else None
            if dest is not None:dest.parent.mkdir(parents=True,exist_ok=True)
            f=dest.open('xb') if dest is not None else None
            try:
                with z.open(ent) as stream:
                    while True:
                        part=stream.read(1024*1024)
                        if not part:break
                        length+=len(part);h.update(part)
                        if f is not None:f.write(part)
            finally:
                if f is not None:f.close()
            require(length==ent.file_size,'different expanded member length')
            inventory[n]=dict(bytes=length,sha256=h.hexdigest(),crc32=ent.CRC)
            if len(path.parts)==1 and keep:docs[n]=inventory[n]
    require(inventory['first-failed-962/units.jsonl']['sha256']==FIRST_UNITS and
            inventory['first-failed-962/final.json']['sha256']==FIRST_FINAL,'prior scientific failure differs')
    old=(out/'documents/first-failed-962/units.jsonl').read_bytes()
    full=(out/'documents/units.jsonl').read_bytes();final=json.loads((out/'documents/final.json').read_bytes())
    require(len(old)==6109341 and full.startswith(old) and len(old.splitlines())==962,'lost literal 962-unit prefix')
    require(final['identity']==FP and final['kind']=='terminal' and final['error'] is None and final['next'] is None
            and final['actual_accepts']==0 and final['last_accepted'] is None and final['retained_units']==7996
            and final['new_units']==7034 and final['complete_columns']==1786 and final['complete_spectra']==3,
            'different naturally closed schedule')
    require(final['exclusive_science_seconds']==359.16528631000233,'different true scientific time')
    paid={};files=set();fees=[];ncols=0;spectra=[];groups={};checks=[]
    for raw in full.splitlines():
        v=json.loads(raw);k=v['key'];d=v['data'];sec=v['seconds']
        require(k not in paid and v['fingerprint']==FP and sec>=0,'invalid original fee row')
        fees.append(sec);paid[k]=d;name='_'.join(k.split('_')[:2])
        counts=groups.setdefault(name,[0,0.]);counts[0]+=1;counts[1]+=sec
        if isinstance(d,dict) and d.get('kind')=='npz':
            n='a_'+digest(k.encode())+'.npz'
            require(n==d['name'] and n not in files and n in inventory and
                (d['bytes'],d['sha256'])==(inventory[n]['bytes'],inventory[n]['sha256']),'different true NPZ '+k)
            files.add(n)
        if isinstance(d,dict) and d.get('kind')=='accepted_column':ncols+=1
        if k.endswith('_full_spectrum'):spectra.append(k)
        if '_complete_check_result_' in k:checks.append(dict(key=k,read=d))
    require(ncols==1786 and len(spectra)==3 and len(paid)==7996 and
            abs(sum(fees)-final['exclusive_science_seconds'])<1.e-9 and
            all(v['target'] in paid for v in paid.values() if isinstance(v,dict) and v.get('kind')=='accepted_column') and
            all(k in files for k in inventory if k.startswith('a_') and k.endswith('.npz')),
            'incomplete native ledger, spectrum or target linkage')
    path=[]
    for st in final['actual']['history']:
        if st['level']!=1.:continue
        i=st['stage'];depth=st['depth'];n=st['dimension'];lev=5 if i==0 else 0
        data=b''.join(struct.pack('<d',1. if i==0 and j==0 else 0.) for j in range(n))
        qhash=digest(data);tag=digest(repr((n,)).encode()+data)
        prefix=f'r825_s{i}_d{depth}_lambda{lev}_0x1.0000000000000p+0'
        pose=prefix+'_world_spectrum_'+tag;pair=prefix+'_q_'+tag+'_actual_pair'
        require(all(k in paid and isinstance(paid[k],dict) and paid[k].get('kind')=='npz' for k in (pose,pair))
                and not st['accepted'],'unknown fixed target or non-initial physical selection')
        path.append(dict(stage=i,depth=depth,x_size=n,x_f64le=qhash,position=pose,pair=pair,accepted_key=None,
                         position_member=paid[pose],pair_member=paid[pair],status=st['status'],
                         classification='actual full paid physical initial coordinate, zero R825 acceptances'))
    require([v['stage'] for v in path]==[0,1,2] and len(final['actual']['x'])==path[-1]['x_size']
            and digest(b''.join(struct.pack('<d',v) for v in final['actual']['x']))==path[-1]['x_f64le'],
            'missing closed three-stage marked initial surfaces')
    record=dict(source=ORIGINAL,identity=FP,strong_etag=transport['strong_etag'],documents=docs,
        member_count=len(inventory),uncompressed_bytes=sum(v['bytes'] for v in inventory.values()),
        native_npz=len(files),all_actual_units=len(paid),new_units=7034,actual_accepts=0,complete_columns=ncols,
        complete_spectra=spectra,source_saved_next=None,exclusive_science_seconds=final['exclusive_science_seconds'],
        original_962_scientific_seconds=26.735806991000857,allocation_wall=final['allocation_wall'],
        all_groups=groups,actual_independent_checks=checks,all_fixed_target_initials=path,selected_parent=path[-1],
        original_962_literal_bytes=len(old),original_962_literal_sha256=digest(old),
        inventory_sha256=digest(plain(inventory).encode()),all_new_scientific_evaluations=0,old_log_reads=0)
    for name,obj in (('all-native-member-identities.json',inventory),('original-native-summary.json',record),
                     ('administrative-reception.json',dict(archive=transport,elapsed=time.monotonic()-start,scientific_evaluations=0))):
        (out/name).write_text(plain(obj)+'\n')
    print('R825_ORIGINAL_7996_COMPLETE',plain(record),flush=True)


if __name__=='__main__':main()
