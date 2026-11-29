"""Complete original R847-154 metadata. No scientific imports or log requests."""
import argparse
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import re
import stat
import time
import zipfile

from completed_artifact_prefetch_20261128 import REPO,plain,receive,require

REQUEST_SHA="9f72e35e964373eae1063b90dcb39890f649e9d34e3240969ebbed45cbb817fc"
HEAD="fa67c5d1ad0735792cac76c2ccbecce4a4807f83"
RUN=46233951429
JOB=141255689239


def digest(data):
    return hashlib.sha256(data).hexdigest()


def pack(x):
    return json.dumps(x,ensure_ascii=True,allow_nan=False,separators=(',',':')).encode()


def name_of(x):
    n=x.filename;p=PurePosixPath(n)
    require(p.parts and not p.is_absolute() and '..' not in p.parts and '\\' not in n and
            p.as_posix()==n.rstrip('/') and not x.flag_bits&1 and
            stat.S_IFMT(x.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),'unsafe source member')
    return n


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source-spec',required=True,type=Path);p.add_argument('--request',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path);a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'public administrative receiver only')
    start=time.monotonic();raw=a.request.read_bytes();rq=json.loads(raw)
    spec=json.loads(a.source_spec.read_bytes());source=spec['archive']
    require(digest(raw)==REQUEST_SHA and len(rq['source_sha256'])==154 and
            [source['run_id'],source['job_id'],source['head_sha']]==[RUN,JOB,HEAD],
            'changed original R847 source, job or arithmetic closure')
    def verified_request_file(name):
        data=Path(name).read_bytes()
        require(rq['source_sha256'][name]==digest(data),'different original bound source '+name)
        return json.loads(data)
    cfg=verified_request_file(rq['common_parameters']['configuration'])
    old=verified_request_file(rq['failed_original_provider'])
    tmp=a.out.with_name(a.out.name+'.receiving')
    require(not a.out.exists() and not tmp.exists(),'existing reception')
    tmp.mkdir(parents=True);arc=tmp/'full-original.zip'
    received=receive(source,arc);inventory={};seen={};controls={}
    with zipfile.ZipFile(arc) as z:
        entries=z.infolist();names=[name_of(x) for x in entries]
        require(len(names)==len(set(names)),'duplicate source member')
        roots=[n[:-len('units.jsonl')] for n in names if (n=='units.jsonl' or n.endswith('/units.jsonl'))]
        roots=[r for r in roots if r+'final.json' in names and r+'source-data/receipt.json' in names]
        require(len(roots)==1,'ambiguous scientific root');prefix=roots[0]
        for ent in sorted(entries,key=lambda v:v.header_offset):
            n=ent.filename
            if ent.is_dir():
                inventory[n]=dict(bytes=0,crc32=ent.CRC,directory=True);continue
            rel=n[len(prefix):] if n.startswith(prefix) else None
            control=rel is not None and (rel in ('final.json','units.jsonl') or rel.startswith('source-data/'))
            other=rel is not None and not rel.endswith('.npz')
            out=None
            if control or other:
                path=tmp/'original-documents'/rel;path.parent.mkdir(parents=True,exist_ok=True)
                out=path.open('xb')
            h=hashlib.sha256();count=0
            try:
                with z.open(ent) as inp:
                    for chunk in iter(lambda:inp.read(2**20),b''):
                        count+=len(chunk);h.update(chunk)
                        if out is not None:out.write(chunk)
            finally:
                if out is not None:out.close()
            require(count==ent.file_size,'unpacked member length changed')
            ref=dict(bytes=count,sha256=h.hexdigest())
            inventory[n]=dict(**ref,crc32=ent.CRC)
            if rel is not None:seen[rel]=ref
            if control:controls[rel]=ref
    docs=tmp/'original-documents'
    def obj(n):return json.loads((docs/n).read_bytes())
    final=obj('final.json');raw_units=(docs/'units.jsonl').read_bytes()
    rec=obj('source-data/receipt.json');prior=obj('administrative-input/original148-recovery.json')
    require(prior['original']==old and prior['prior_R847_scientific_units']==0 and
            len(prior['all_original_members'])==13 and
            all(seen.get(n)==v for n,v in prior['all_original_members'].items()),
            'the original 13 pre-science material members were not retained')
    require(controls['final.json']==spec['complete_stdout_json_without_LF'] and
            rec['inherited_836_unit_count']==14309 and rec['inherited_825_unit_count']==7996 and
            rec['source_files']==old['received_originals']['chosen'],'different source endpoints or natural final')
    fp=digest(pack(dict(source=rq['source_sha256'],input=rec['source_files'],cfg=cfg)))
    require(final['fingerprint']==fp and final['kind'] in ('terminal','paid_partial','scientific_error') and
            final['inherited_source']==rec and final['prior_r836_units']==14309 and final['prior_r825_units']==7996 and
            final['failed_962_included'] and final['original_r836_acceptances']==0,'different native cost identity')
    keys=set();arrays=set();acc=[];last=None;cost=[];col=specs=0;by={}
    for line in raw_units.splitlines():
        row=json.loads(line);k=row['key'];v=row['data'];s=row['seconds']
        require(k not in keys and row['fingerprint']==fp and s>=0,'duplicate or mixed native cost')
        keys.add(k);cost.append(s)
        group='_'.join(k.split('_')[:2]);item=by.setdefault(group,{'units':0,'seconds':0.})
        item['units']+=1;item['seconds']+=s
        if k.endswith('_accepted') or '_real_seed_accept_' in k:acc.append(k);last=v
        if k.endswith('_full_spectrum'):specs+=1
        if isinstance(v,dict) and v.get('kind')=='accepted_column':col+=1
        if not isinstance(v,dict) or v.get('kind')!='npz':continue
        name='a_'+digest(k.encode())+'.npz'
        require(v['name']==name and name not in arrays and seen.get(name)=={i:v[i] for i in ('bytes','sha256')},
                'paid native array mismatch '+k)
        arrays.add(name)
    require(arrays=={n for n in seen if re.fullmatch(r'a_[0-9a-f]{64}\.npz',n)} and
            len(keys)==final['native_units'] and len(acc)==final['accepted'] and last==final['last_acceptance'] and
            col==final['full_columns'] and specs==final['complete_outer_spectra'] and sum(cost)==final['new_science_seconds'],
            'natural journal counts, acceptances, spectra or exclusive time differ')
    if final['kind']=='paid_partial':
        require(isinstance(final['next'],str) and final['next'] and final['next'] not in keys,
                'partial endpoint lacks an unpaid next native key')
    elif final['kind']=='terminal':
        require(final['next'] is None,'completed schedule has a pending native key')
    inv=plain(inventory).encode()+b'\n'
    (tmp/'all-native-member-inventory.json').write_bytes(inv)
    provider=dict(archive=dict(source,strong_etag=received['strong_etag']),member_prefix=prefix,
        members=len(inventory),expanded_bytes=sum(v['bytes'] for v in inventory.values()),native=controls,
        fingerprint=fp,original_request_sha256=REQUEST_SHA,kind=final['kind'],next=final['next'],
        accepted=len(acc),last_accepted_key=acc[-1] if acc else None,native_units=len(keys),native_arrays=len(arrays),
        full_columns=col,complete_spectra=specs,exclusive_science_seconds=sum(cost),allocation_wall=final['allocation_wall'],
        inventory=dict(bytes=len(inv),sha256=digest(inv)),groups=by,original_836_units=14309,original_825_units=7996,
        original_962_included=True,original_148_science=0,administrative_seconds=time.monotonic()-start,
        transport=received,new_science=0,old_log_reads=0)
    output=plain(provider)+'\n';(tmp/'complete-r847-154-provider.json').write_text(output,encoding='utf8')
    tmp.rename(a.out);print('R847_154_COMPLETE_ORIGINAL_PROVIDER',output.rstrip('\n'),flush=True)


if __name__=='__main__':main()
