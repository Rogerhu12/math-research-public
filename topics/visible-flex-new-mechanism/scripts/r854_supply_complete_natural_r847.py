"""Byte-only supply of a complete naturally finished R847 science allocation.

The original ZIP stays intact. All old scalar factors, fields, trials, dense columns
and spectra remain in that ZIP. A consumer materializes an NPZ only when using
its exact original key; this module never imports a scientific reader or a log.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import stat
import time
import zipfile
from completed_artifact_prefetch_20261128 import receive,plain,require,space,REPO


def archive_name(info):
    name=info.filename;path=PurePosixPath(name)
    require(path.parts and not path.is_absolute() and '..' not in path.parts
            and '\\' not in name and path.as_posix()==name.rstrip('/') and not info.flag_bits&1
            and stat.S_IFMT(info.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
            'unsafe or ambiguous native archive member')
    return name


def copy_checked(z,x,dst):
    h=hashlib.sha256();n=0;dst.parent.mkdir(parents=True,exist_ok=True)
    with z.open(x) as f,dst.open('xb') as g:
        for chunk in iter(lambda:f.read(2**20),b''):
            g.write(chunk);h.update(chunk);n+=len(chunk)
    require(n==x.file_size,'different archived member byte count')
    return dict(bytes=n,sha256=h.hexdigest())


def main():
    p=argparse.ArgumentParser();p.add_argument('--request',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path);p.add_argument('--paid-root',required=True,type=Path);a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'use the original public provider')
    rq=json.loads(a.request.read_bytes());prov=json.loads(Path(rq['completed_r847_provider']).read_bytes())
    spec=prov['archive'];prefix=prov['member_prefix']
    require(not prefix or (prefix.endswith('/') and prefix==PurePosixPath(prefix).as_posix()+'/'),
            'noncanonical archive prefix')
    require(not a.out.exists(),'refusing to replace an existing upstream allocation')
    temp=a.out.with_name(a.out.name+'.receiving');temp.mkdir(parents=True,exist_ok=False)
    archive=temp/'original.zip';start=time.monotonic();exact=receive(spec,archive)
    inv=hashlib.sha256();extracted={}
    with zipfile.ZipFile(archive) as z:
        members=z.infolist();names=[archive_name(v) for v in members]
        require(len(names)==len(set(names))==prov['members'] and sum(x.file_size for x in members)==prov['expanded_bytes'],
                'full original archive inventory differs')
        by_name=dict(zip(names,members,strict=True))
        src=prefix+'source-data/'
        wanted={prefix+'final.json',prefix+'units.jsonl'}|{n for n in names if n.startswith(src) and not by_name[n].is_dir()}
        require(set(wanted)<=set(names),'missing original control object')
        space(temp,sum(by_name[n].file_size for n in wanted))
        for n in sorted(wanted):
            rel=n[len(prefix):];extracted[rel]=copy_checked(z,by_name[n],temp/rel)
            if rel in prov['native']:require(extracted[rel]==prov['native'][rel],'different original control bytes '+rel)
        require(all(n in extracted and extracted[n]==p for n,p in prov['native'].items()),
                'declared source control not materialized')
        final=json.loads((temp/'final.json').read_bytes());data={};physical=[]
        with (temp/'units.jsonl').open('rb') as f:
            for l in f:
                row=json.loads(l);d=row['data'];key=row['key']
                require(key not in data and row['fingerprint']==final['fingerprint'] and row['seconds']>=0,
                        'mixed or duplicate original cost records')
                data[key]=row['seconds']
                if not isinstance(d,dict) or d.get('kind')!='npz':continue
                name='a_'+hashlib.sha256(key.encode()).hexdigest()+'.npz'
                require(d['name']==name and prefix+name in by_name and by_name[prefix+name].file_size==d['bytes'],
                        'missing original paid array '+key)
                physical.append(name)
        require(final['fingerprint']==prov['fingerprint'] and len(data)==final['native_units']
                and final['new_science_seconds']==sum(data.values()),'incomplete native cost')
        require(len(physical)==len(set(physical)) and
                set(physical)=={n[len(prefix):] for n in names if n.startswith(prefix+'a_') and '/' not in n[len(prefix):] and n.endswith('.npz')},
                'unaccounted original radial/physical array')
        for n in sorted(names):
            x=by_name[n];inv.update((plain([n,x.file_size,x.compress_size,x.CRC])+'\n').encode())
    result=dict(source_run=spec['run_id'],source_job=spec['job_id'],fingerprint=final['fingerprint'],
        verified_zip_bytes=exact['bytes'],verified_zip_sha256=exact['full_zip_sha256'],member_prefix=prefix,
        true_all_member_names_sizes_crc_digest=inv.hexdigest(),complete_members=len(names),stored_native_arrays=len(physical),
        full_original_cost_seconds=sum(data.values()),full_cost_fingerprint=extracted['units.jsonl'],
        control_files=extracted,transport=exact,original_paid_frontier=final['next'],original_status=final['kind'],
        new_scientific_evaluations=0,old_log_requests=0,administrative_seconds=time.monotonic()-start)
    (temp/'archive-receipt.json').write_text(plain(result)+'\n',encoding='utf8')
    temp.rename(a.out)
    # The next public artifact is self-contained even after the original artifact's
    # retention expires. Hard links preserve the full ZIP and controls without
    # allocating a second copy on the same RUNNER_TEMP filesystem.
    dest=a.paid_root/'inherited-r847';dest.mkdir(parents=True,exist_ok=False)
    for name in ['original.zip','archive-receipt.json',*sorted(extracted)]:
        target=dest/name;target.parent.mkdir(parents=True,exist_ok=True)
        os.link(a.out/name,target)
    print('R854_COMPLETE_R847_NATIVE_SUPPLY',plain(result),flush=True)


if __name__=='__main__':main()
