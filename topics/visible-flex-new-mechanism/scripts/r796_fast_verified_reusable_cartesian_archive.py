"""Pure public Actions transport for the naturally completed original R796 Cartesian material.

The builder verifies the whole original ZIP and places its existing selected member bytes into
sequential payloads. A consumer verifies the new provider and original manifest independently.
"""
import argparse
import concurrent.futures
import hashlib
import http.client
import json
import io
import os
from pathlib import Path, PurePosixPath
import shutil
import threading
import time
import urllib.error
import urllib.request
import zipfile

import completed_artifact_prefetch_20261128 as transport
from r754_ranged_zip import NoRedirect, RangedArchive, signed_url
from r760_completed_paid23_prefetch import checked_member
from r802_receive_completed_cartesian import REUSED

EXPECTED=(46209257383,141179001679,'2ae950602bb7690dae6a78f72153a030b0117e85',
          15289584468,33151317187,'c5d2d2b592ddb9cda2ea535c80ff76e7e71b4d262affca704c177ae6b5c4ae1a',
          '"0x8DF4DBA8F20FFF0"')
SELECTED_NPZ=17741
SELECTED_NPZ_BYTES=21486783397
PART=1024**3
PAGE=32*1024**2
CHUNK=2*1024**2
WORKERS=8
require=transport.require
plain=transport.plain


def write(path,obj):
    path.write_text(plain(obj)+'\n',encoding='utf8')


def sha_file(path):
    h=hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda:source.read(CHUNK),b''):h.update(block)
    return h.hexdigest()


def original(path):
    spec=json.loads(path.read_bytes())
    keys=('run_id','job_id','head_sha','artifact_id','artifact_bytes','artifact_sha256','strong_etag')
    require(tuple(spec[k] for k in keys)==EXPECTED and spec['native_prefix']=='',
            'different completed original R796 source')
    require(spec['archive_members']==52762 and spec['uncompressed_bytes']==33242262173,
            'different complete original ZIP inventory')
    return spec


class OrderedOriginal(io.RawIOBase):
    """Use bounded original tail reads for the index, then one complete ordered eight-worker stream."""
    def __init__(self,spec):
        super().__init__()
        self.spec=spec;self.length=spec['artifact_bytes'];self.pos=0
        self.directory=RangedArchive(spec,authenticated=True)
        self.work=None;self.pool=None;self.local=threading.local()
        self.h=hashlib.sha256();self.hashed=0;self.retries=0;self.successful=0
        self.cache=None;self.current=-1;self.total=(self.length+PAGE-1)//PAGE
        self.start=time.monotonic()

    def readable(self):return True
    def seekable(self):return True
    def tell(self):return self.pos

    def seek(self,offset,whence=os.SEEK_SET):
        new={os.SEEK_SET:0,os.SEEK_CUR:self.pos,os.SEEK_END:self.length}[whence]+offset
        if new<0:raise ValueError('negative source position')
        self.pos=new;return new

    def transfer(self,k):
        first=k*PAGE;stop=min(self.length,first+PAGE);spec=self.spec;local=self.local
        for attempt in range(8):
            try:
                if not getattr(local,'address',None) or time.monotonic()-local.opened>180:
                    local.address=signed_url(spec['artifact_id']);local.opened=time.monotonic()
                req=urllib.request.Request(local.address,headers={
                    'Range':f'bytes={first}-{stop-1}','Accept-Encoding':'identity','If-Match':spec['strong_etag']})
                with urllib.request.build_opener(NoRedirect).open(req,timeout=75) as src:
                    require(src.status==206 and src.headers.get('Content-Range')==f'bytes {first}-{stop-1}/{self.length}'
                            and src.headers.get('ETag')==spec['strong_etag']
                            and src.headers.get('Content-Encoding','identity')=='identity',
                            'different source range, size, encoding or ETag')
                    value=src.read(stop-first+1)
                    if len(value)!=stop-first:raise OSError('short original source range')
                    return value,attempt
            except urllib.error.HTTPError as exc:
                status=exc.code;exc.close()
                if status not in (401,403,408,429,500,502,503,504):raise OSError('provider HTTP '+str(status)) from None
                local.address=None
            except (urllib.error.URLError,OSError,http.client.HTTPException):
                local.address=None
            if attempt<7:time.sleep(min(25.,2.**attempt))
        raise OSError('eight incomplete source range attempts at '+str(first))

    def ordered(self):
        require(self.work is None and self.directory.etag==self.spec['strong_etag'],'different central-directory ETag')
        self.dir_ranges=self.directory.ranges;self.dir_bytes=self.directory.bytes_received
        self.directory.cache.clear();self.directory.close()
        self.pool=concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS)
        self.work={k:self.pool.submit(self.transfer,k) for k in range(min(self.total,WORKERS))}
        self.pos=0

    def page(self,n):
        require(0<=n<self.total and n>=self.current,'source member reader crossed an already released page')
        while self.current<n:
            k=self.current+1
            data,attempt=self.work.pop(k).result()
            self.h.update(data);self.hashed+=len(data);self.retries+=attempt;self.successful+=1
            self.current=k;self.cache=data
            if k+WORKERS<self.total:self.work[k+WORKERS]=self.pool.submit(self.transfer,k+WORKERS)
        return self.cache

    def read(self,size=-1):
        end=self.length if size<0 else min(self.length,self.pos+size)
        require(0<=self.pos and end-self.pos<=96*2**20,'unexpected unbounded ZIP read')
        if end<=self.pos:return b''
        if self.work is None:
            self.directory.seek(self.pos);raw=self.directory.read(end-self.pos);self.pos+=len(raw);return raw
        parts=[]
        while self.pos<end:
            k,off=divmod(self.pos,PAGE);value=self.page(k);take=min(end-self.pos,len(value)-off)
            parts.append(value[off:off+take]);self.pos+=take
        return b''.join(parts)

    def verify(self):
        self.page(self.total-1)
        require(self.hashed==self.length and self.h.hexdigest()==self.spec['artifact_sha256'],
                'complete quarantined original ZIP SHA differs')
        return dict(bytes=self.hashed,sha256=self.h.hexdigest(),strong_etag=self.spec['strong_etag'],
                    successful_ranges=self.successful,additional_attempts=self.retries,workers=WORKERS,
                    maximum_range=PAGE,directory_ranges=self.dir_ranges,directory_bytes=self.dir_bytes,
                    ordered_full_zip_passes=1,local_zip_bytes=0,receive_hash_and_extract_seconds=time.monotonic()-self.start)

    def close(self):
        if self.pool is not None:self.pool.shutdown(wait=True,cancel_futures=True);self.pool=None
        self.directory.close();super().close()


def selected(name,roots):
    return name in roots or (name.startswith('paid/') and name.endswith('.npz') and
           any(name.startswith('paid/'+kind+'-') for kind in REUSED))


def require_state(doc,spec):
    read=lambda n:json.loads(doc[n])
    inp,st,t=map(read,('input-identity.json','continuation.json','terminal.json'))
    require(transport.digest(plain(inp).encode())==spec['input_identity']==t['input_identity']
            and t['original_parent_identity']==spec['meridian_identity']
            and t['run'].split('-')[0]==str(spec['run_id']) and t['error']==spec['terminal_error']
            and t['accepted']==st['accepted']==spec['accepted'] and t['phase_index']==st['index']==spec['phase_index']
            and st['degree']==spec['actual_saved_degree'] and t['active_operation']==spec['actual_saved_next']
            and len(st['records'])==spec['saved_records'],'different original R796 paid state or frontier')


def prepare(spec, out):
    provider=transport.verified_metadata(spec);start=time.monotonic()
    final=out;out=final.with_name(final.name+'.receiving')
    require(not out.exists() and not final.exists(),'ambiguous output cache or quarantine');out.mkdir(parents=True)
    roots=spec['native_member_sha256'];size=SELECTED_NPZ_BYTES+sum(spec['native_member_bytes'].values())
    measured=transport.space(out.parent,size+2**27)
    rows=[];parts=[];docs={};chunksize=0;writer=None;digest=None
    def finish():
        nonlocal writer
        if writer is not None:
            writer.close();parts.append([f'part-{len(parts):03}.bin',chunksize,digest.hexdigest()]);writer=None
    try:
        with OrderedOriginal(spec) as reader,zipfile.ZipFile(reader) as ar:
            infos=ar.infolist();allnames=[i.filename for i in infos]
            require(len(infos)==len(set(allnames))==spec['archive_members'] and
                    sum(i.file_size for i in infos)==spec['uncompressed_bytes'],'different original entire inventory')
            for i in infos:checked_member(i)
            inv=[[i.filename,i.file_size,i.compress_size,i.CRC] for i in infos if not i.is_dir()]
            write(out/'original-member-inventory.json',inv)
            keep=sorted((i for i in infos if not i.is_dir() and selected(i.filename,roots)),key=lambda i:i.header_offset)
            require(len(keep)==SELECTED_NPZ+len(roots) and sum(i.file_size for i in keep)==size,
                    'original charge-derived selected object count or bytes differs')
            reader.ordered()
            for i in keep:
                if writer is None or chunksize and chunksize+i.file_size>PART:
                    finish();chunksize=0;digest=hashlib.sha256();writer=(out/f'part-{len(parts):03}.bin').open('xb')
                offset=chunksize;h=hashlib.sha256();doc=bytearray() if i.filename in roots and i.filename!='cost.jsonl' else None
                with ar.open(i) as src:
                    for block in iter(lambda:src.read(CHUNK),b''):
                        writer.write(block);digest.update(block);h.update(block);chunksize+=len(block)
                        if doc is not None:doc.extend(block)
                n=chunksize-offset;sha=h.hexdigest()
                require(n==i.file_size and (i.filename not in roots or
                        (sha==roots[i.filename] and n==spec['native_member_bytes'][i.filename])),
                        'different authenticated original object or native record')
                if doc is not None:docs[i.filename]=doc
                rows.append([i.filename,n,sha,len(parts),offset])
            transfer=reader.verify()
        finish();require_state(docs,spec)
    finally:
        if writer is not None:writer.close()
    write(out/'selected-original-layout.json',rows)
    data=dict(schema='r796-native-Cartesian-material-reuse-v1',original=spec,original_provider=provider,
              source_zip=transfer,original_member_inventory_sha256=sha_file(out/'original-member-inventory.json'),
              selected_layout_sha256=sha_file(out/'selected-original-layout.json'),payloads=parts,
              selected_files=len(rows),selected_bytes=size,native_roots=roots,retained_native_kinds=list(REUSED),
              original_build_run=os.environ['GITHUB_RUN_ID'],original_build_attempt=os.environ['GITHUB_RUN_ATTEMPT'],
              original_build_head=os.environ['GITHUB_SHA'],free_space=measured,science=0,old_log_reads=0,
              administrative_seconds=time.monotonic()-start)
    write(out/'receipt.json',data)
    out.rename(final)
    transport.emit(dict(complete=True,source_zip=transfer,parts=len(parts),files=len(rows),bytes=size,science=0,
                        receipt_sha256=sha_file(final/'receipt.json'),layout_sha256=data['selected_layout_sha256'],
                        original_member_inventory_sha256=data['original_member_inventory_sha256']))


def restore(spec,pin,cache,target,admin):
    start=time.monotonic();source=transport.verified_metadata(spec)
    own=json.loads(pin.read_bytes());derived=transport.verified_metadata(own['snapshot_provider'])
    report=cache/'receipt.json'
    require(sha_file(report)==own['snapshot_receipt_sha256'],'different produced cache receipt')
    rec=json.loads(report.read_bytes())
    require(rec['schema']=='r796-native-Cartesian-material-reuse-v1' and rec['original']==spec and
            rec['source_zip']['sha256']==spec['artifact_sha256'] and rec['source_zip']['bytes']==spec['artifact_bytes']
            and rec['source_zip']['strong_etag']==spec['strong_etag'] and
            rec['original_build_run']==str(own['snapshot_provider']['run_id']) and
            rec['original_build_head']==own['snapshot_provider']['head_sha'] and
            rec['native_roots']==spec['native_member_sha256'] and rec['retained_native_kinds']==list(REUSED)
            and rec['science']==0,'different native builder or scientific source')
    layout=cache/'selected-original-layout.json';inventory=cache/'original-member-inventory.json'
    require(sha_file(layout)==rec['selected_layout_sha256'] and sha_file(inventory)==rec['original_member_inventory_sha256'],
            'original selected byte index or source inventory differs')
    rows=json.loads(layout.read_bytes());inv=json.loads(inventory.read_bytes())
    sizes={v[0]:v[1] for v in inv if selected(v[0],spec['native_member_sha256'])}
    require(len(sizes)==len(rows)==rec['selected_files']==SELECTED_NPZ+4 and set(sizes)=={v[0] for v in rows} and
            sum(sizes.values())==rec['selected_bytes']==SELECTED_NPZ_BYTES+sum(spec['native_member_bytes'].values()),
            'different original selected material inventory')
    tmp=target.with_name(target.name+'.receiving')
    require(not tmp.exists() and not target.exists(),'ambiguous Cartesian destination');tmp.mkdir(parents=True)
    # The same-volume download is released payload by payload. The peak extra space is one unwrapped payload.
    require(cache.stat().st_dev==tmp.stat().st_dev,'decoded cache and original donor require the same volume')
    disk=transport.space(tmp,max(x[1] for x in rec['payloads'])+2**27)
    hashes={};j=0
    for n,(part,total,expected) in enumerate(rec['payloads']):
        require(part==f'part-{n:03}.bin','different payload index')
        fn=cache/part;size=0;H=hashlib.sha256()
        with fn.open('rb') as inp:
            while j<len(rows) and rows[j][3]==n:
                rel,count,sha,_,offset=rows[j];relpath=PurePosixPath(rel)
                require(not relpath.is_absolute() and '..' not in relpath.parts and '\\' not in rel and
                        relpath.as_posix()==rel and sizes[rel]==count and offset==size,'ambiguous original member/extent')
                out=tmp/rel;out.parent.mkdir(parents=True,exist_ok=True);left=count;h=hashlib.sha256()
                with out.open('xb') as dst:
                    while left:
                        block=inp.read(min(CHUNK,left));require(bool(block),'short transport payload')
                        dst.write(block);left-=len(block);h.update(block);H.update(block)
                require(h.hexdigest()==sha and (rel not in spec['native_member_sha256'] or sha==spec['native_member_sha256'][rel]),
                        'restored original member SHA differs')
                hashes[rel]=[count,sha];size+=count;j+=1
            require(not inp.read(1) and size==total and H.hexdigest()==expected,'different complete transport payload')
        fn.unlink()
    require(j==len(rows),'missing original payloads')
    require_state({k:(tmp/k).read_bytes() for k in spec['native_member_sha256'] if k!='cost.jsonl'},spec)
    shutil.copyfile(inventory,tmp/'member-inventory.json')
    write(tmp/'staged-member-sha256.json',hashes);write(tmp/'completed-provider-receipt.json',spec);tmp.rename(target)
    admin=admin/'administrative-input';admin.mkdir(parents=True,exist_ok=True)
    out=dict(original_provider=source,snapshot_provider=derived,selected_objects=len(rows),selected_bytes=rec['selected_bytes'],
             original_zip_sha256_at_verified_builder=rec['source_zip']['sha256'],fresh_complete_original_zip_hash=False,
             every_staged_member_sha256_recalculated=True,snapshot_receipt_sha256=own['snapshot_receipt_sha256'],
             original_full_cost_sha256=hashes['cost.jsonl'],space=disk,science=0,old_log_reads=0,
             administrative_seconds=time.monotonic()-start)
    write(admin/('r802-cartesian-'+os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']+'.json'),out)
    transport.emit(out)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower()
            and os.environ['GITHUB_RUN_ID'].isdigit(),'public byte transport required')
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','restore']);p.add_argument('--original',type=Path,required=True)
    p.add_argument('--cache',type=Path,required=True);p.add_argument('--snapshot-pin',type=Path)
    p.add_argument('--cartesian',type=Path);p.add_argument('--state',type=Path);a=p.parse_args();spec=original(a.original)
    if a.mode=='prepare':prepare(spec,a.cache)
    else:
        require(a.snapshot_pin and a.cartesian and a.state,'receiving a new canonical transport requires its natural source pin')
        restore(spec,a.snapshot_pin,a.cache,a.cartesian,a.state)


if __name__=='__main__':
    main()
