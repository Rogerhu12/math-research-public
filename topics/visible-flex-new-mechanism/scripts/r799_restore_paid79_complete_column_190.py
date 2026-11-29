"""Restore the R799 partial source exactly at its original stage-2 column 190.

No science is imported. Strong-ETag reads bind the complete archive hash.
Every archived typed scientific object is checked at its native journal key.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import time
import zipfile
from completed_artifact_prefetch_20261128 import require,plain,space,verified_metadata
from r760_completed_paid23_prefetch import CheckpointBytes,checked_member

FP='863dcd270c55263b5de6bdd8efb75b0d39af461b0a2cc0e14187d51ef83b5d69'
PENDING='r799_s2_i14_complete_column_190'


def encoded(z):
    return json.dumps(z,ensure_ascii=True,separators=(',',':'),allow_nan=False).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def checked(raw,spec):
    return len(raw)==spec['bytes'] and sha(raw)==spec['sha256']


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Only a public allocation may restore this scientific work.')
    start=time.monotonic();req=json.loads(Path(os.environ['R799_RESUME_REQUEST']).read_bytes())
    spec=req['completed_allocation'];anc=json.loads(Path(os.environ['R799_REQUEST']).read_bytes())
    cfg=json.loads(Path(anc['common_parameters']['configuration']).read_bytes())
    require(sha(encoded(dict(sources=anc['source_sha256'],originals=anc['completed_sources'],config=cfg)))==FP,
            'The original full scientific identity changed.')
    root=Path(os.environ['RUNNER_TEMP'])/'r799-paid';fresh=root/'transport.json'
    require(root.is_dir() and fresh.is_file() and json.loads(fresh.read_bytes())['completed']
            and not (root/'units.jsonl').exists(),'Wrong new allocation input directory.')
    history=root/'previous-natural'/str(spec['run_id']);history.mkdir(parents=True,exist_ok=False)
    fresh.rename(history/'fresh-R792-transport.json')
    report=dict(source=spec['run_id'],original_log_reads=0,new_science=0,complete=False)
    try:
        provider=verified_metadata(spec)
        with CheckpointBytes(spec) as rd,zipfile.ZipFile(rd) as ar:
            require(rd.etag==spec['strong_etag'],'The original provider ETag changed.')
            infos=ar.infolist();names={v.filename for v in infos}
            require(len(names)==len(infos) and len(names)==spec['member_count'],'Complete native output index differs.')
            bytes0=sum(i.file_size for i in infos)
            require(bytes0==spec['uncompressed_bytes'],'Original complete unpacked byte count differs.')
            for i in infos:
                pp=checked_member(i)
                require(len(pp.parts)==1 and not i.is_dir(),'Unexpected directory in first R799 archive.')
            capacity=space(root,bytes0)
            fr=ar.read('final.json');ur=ar.read('units.jsonl')
            require(checked(fr,spec['final']) and checked(ur,spec['units']),'Native natural R799 metadata changed.')
            final=json.loads(fr);units={};refs={}
            for ln in ur.splitlines():
                row=json.loads(ln);k=row['key']
                require(row['fingerprint']==FP and k not in units,'Duplicate or wrong original scientific unit.')
                units[k]=row
                d=row['data']
                if isinstance(d,dict) and d.get('kind')=='npz':
                    n=d['name'];require(n=='a_'+sha(k.encode())+'.npz' and n not in refs,'Wrong native typed object naming.')
                    refs[n]=d
            require(len(units)==final['retained_units']==90783 and final['fingerprint']==FP
                    and final['kind']=='paid_partial' and final['next']==PENDING and final['actual'] is None
                    and final['real_accepts']==79 and final['complete_columns']==27496 and final['complete_svd']==79,
                    'Not the actual partially completed full model.')
            previous=final['last_accepted'];q=previous['x']
            require((previous['stage'],previous['iteration'],len(q))==(2,13,934)
                    and sha(struct.pack('<934d',*q))==spec['x_sha256']
                    and units['r799_s2_i13_accepted']['data']==previous,'Different original accepted full parameter vector.')
            require(all('r799_s2_i14_complete_column_'+str(j) in units for j in range(190))
                    and PENDING not in units and not any(k.startswith('r799_s2_i14_actual_svd') for k in units),
                    'Wrong original paid column frontier.')
            require(names==set(refs)|{'final.json','units.jsonl','transport.json','completed_R792_original_fees.json'},
                    'Extra or missing first-allocation scientific object.')
            for it in sorted(infos,key=lambda v:v.header_offset):
                rd.hash_until(it.header_offset);name=it.filename;dest=root/name
                require(not dest.exists(),'Refusing to replace a current native scientific object.')
                with ar.open(it) as inp,dest.open('xb') as out:
                    digest=hashlib.sha256();n=0
                    for raw in iter(lambda:inp.read(1024**2),b''):
                        n+=len(raw);digest.update(raw);out.write(raw)
                require(n==it.file_size,'Truncated completed object.')
                if name in spec['documents']:
                    require((n,digest.hexdigest())==(spec['documents'][name]['bytes'],spec['documents'][name]['sha256']),'Incorrect original administrative or scientific metadata.')
                if name in refs:
                    require((n,digest.hexdigest())==(refs[name]['bytes'],refs[name]['sha256']),'Wrong immutable object '+name)
            rd.hash_until(rd.length)
            require(rd.hashed==rd.length and rd.ordered.hexdigest()==spec['artifact_sha256'],'Whole former allocation ZIP differs.')
            report.update(provider=provider,zip_sha256=rd.ordered.hexdigest(),etag=rd.etag,member_count=len(names),
                          unpacked_bytes=bytes0,unique_typed_objects=len(refs),verified_units=len(units),
                          exact_pending=PENDING,retained_original_0_through_189=True,measured_capacity=capacity,
                          original_science_seconds=final['exclusive_science_seconds'],original_wall=final['allocation_wall'],
                          accepted_x_sha256=spec['x_sha256'],ranged_bytes_received=rd.bytes_received,ranges=rd.ranges)
        for name in ('final.json','units.jsonl','transport.json','completed_R792_original_fees.json'):
            shutil.copyfile(root/name,history/name)
        pick=Path(os.environ['RUNNER_TEMP'])/'r799-selected-for-r809';pick.mkdir(exist_ok=False)
        keys=['new_transfer_full_angle_projection']+[f'r799_s2_i13_trial_0_0_0_actual_geometry_{i}' for i in (0,1)]
        subset={}
        for key in keys:
            rec=units[key]['data'];name=rec['name']
            os.link(root/name,pick/name);subset[key]=rec
        for name in ('final.json','units.jsonl','completed_R792_original_fees.json'):
            os.link(history/name,pick/name)
        (pick/'original-accepted-member-receipts.json').write_text(plain(dict(original_zip=spec,selected=subset))+'\n')
        report['complete']=True
    finally:
        report['new_administrative_seconds']=time.monotonic()-start
        (root/'first-R799-original-restoration.json').write_text(plain(report)+'\n')
        print('R799_EXACT_RESTORE',plain(report),flush=True)


if __name__=='__main__':main()
