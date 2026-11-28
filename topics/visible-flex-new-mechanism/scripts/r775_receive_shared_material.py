"""Pure I/O for the exact physical R750 source and every former ring and compensated pulse used by R775."""
import argparse
import json
import os
from pathlib import Path
import time
import zipfile

from completed_artifact_prefetch_20261128 import REPO, digest, emit, plain, require, utc, verified_metadata
from r754_ranged_zip import RangedArchive


R754 = dict(run_id=46181463183,job_id=141091752179,artifact_id=15278616826,
            artifact_bytes=9903931804,artifact_sha256='cfce7b4f5de710a1fea1352c8e3490a819d77c84f05864a9a92ddfe10245caf3',
            head_sha='dd0075aa62b269242b3b883e9ba7ec7c70fd6056',naturally_completed_at='2026-11-28T19:52:43Z',
            input_identity='cbe3599a59cc97a6b6d4238d909ab0602926cc84d4f0f5c627fa928cefbc1786')
PHASES = (0.,.002,.008,.02,.08,.2,.4,.65,.85,1.)
COMMON = ('r688_actual_r664_window_collars.py','r688_true_caps_and_reference_sections.py',
          'r732_compensated_pulses.py','r732_closed_ring.py','r732_physical_disk.py',
          'r733_inserted_meridian.py','r733_physical_disk.py','r740_weak_material_disk.py',
          'r743_early_material_disk.py')


def write_once(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        require(path.read_bytes()==data,'different stored original '+path.name)
    else:
        path.write_bytes(data)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--r750-receipt',required=True)
    p.add_argument('--state',required=True)
    args=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'use the public Actions administrative runner')
    state=Path(args.state)/'original-material'
    spec=json.loads(Path(args.r750_receipt).read_text())
    require(spec['input_identity']=='2c6e610dcfc7f58328aa9dd3e51799df6ded740e4007caafec0ef69848a48197'
            and spec['artifact_id']==15276188258,'different R750 original physical provider')
    want=[('source_build',[])]+[(kind,[v]) for v in PHASES if v>0. for kind in ('phase_ring','phase_pulses')]
    available={}; common=None; reports=[]; sources=[]
    start=time.monotonic()
    for name, meta in (('R750',spec),('R754',R754)):
        provider=verified_metadata(meta)
        with RangedArchive(meta,authenticated=True) as reader, zipfile.ZipFile(reader) as z:
            members=set(z.namelist())
            require(len(members)==len(z.infolist()),'ambiguous original ZIP')
            inp={}
            for n in ('input-identity','source-identity','terminal','continuation'):
                member=n+'.json'
                require(z.getinfo(member).file_size<=32*2**20,'excessive original document')
                b=z.read(member)
                inp[n]=json.loads(b)
                write_once(state/name/member,b)
                if name=='R750':
                    require(digest(b)==meta['selected_documents'][n]['sha256'],'different original R750 document')
            identity=digest(plain(inp['input-identity']).encode())
            require(identity==meta['input_identity'] and inp['terminal']['input_identity']==identity
                    and inp['terminal']['run']==str(meta['run_id'])+'-1','different original scientific run')
            hashes={n:inp['input-identity']['sha256'][n] for n in COMMON}
            for n,bound in hashes.items():
                require(digest((Path(__file__).parent/n).read_bytes())==bound,'changed common scientific source '+n)
            if common is not None:
                require(common==hashes,'nonidentical R750 and R754 compensated source definitions')
            common=hashes
            require(inp['input-identity']['build']==dict(baseline=.0052,modes=8192,steps=12,order=48),
                    'different original weak material settings')
            if name=='R750':
                rec=next(row for row in inp['continuation']['records'] if row['phase']==0.)
                qkey=[0.,rec['degree'],rec['q']]
                want.extend((kind,qkey) for kind in ('qualification','sampled_shell_hull'))
            for kind,key in want:
                k=plain([kind,key])
                if k in available:
                    continue
                semantic=[identity,kind,key]
                member='paid/'+kind+'-'+digest(plain(semantic).encode())+'.npz'
                if member not in members:
                    continue
                require(z.getinfo(member).file_size<=256*2**20,'excessive stored physical primitive')
                b=z.read(member)
                write_once(state/name/member,b)
                available[k]=dict(provider=name,member=member,bytes=len(b),sha256=digest(b),semantic=semantic)
            sources.append(dict(provider=name,identity=identity,artifact_sha256=meta['artifact_sha256'],
                                run_id=meta['run_id'],job_id=meta['job_id'],artifact_id=meta['artifact_id']))
            reports.append(dict(provider=provider,strong_etag=reader.etag,bytes=reader.bytes_received,
                                requests=reader.ranges,whole_ZIP_sha256_recomputed=False))
    require(len(available)==len(want),'an original optical ring/pulse or actual physical build is still missing')
    receipt=dict(schema='R775-fixed-original-material-members-v1',sources=sources,objects=available,common=common)
    write_once(state/'material-receipt.json',(plain(receipt)+'\n').encode())
    out=dict(started_from_two_natural_jobs=True,completed_at=utc(),administrative_seconds=time.monotonic()-start,
             scientific_evaluations=0,original_log_requests=0,reports=reports)
    sid=os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
    write_once(state/(sid+'-transport.json'),(plain(out)+'\n').encode())
    emit(out)


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        emit(dict(transport_complete=False,scientific_evaluations=0,error_type=type(exc).__name__,
                  error=str(exc) if isinstance(exc,ValueError) else 'original material transfer failed'))
        raise SystemExit(2) from None
