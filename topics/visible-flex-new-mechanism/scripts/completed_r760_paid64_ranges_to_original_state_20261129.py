"""Restore the original R760 paid64 state from immutable contiguous byte ranges."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import time
import zipfile

from completed_artifact_prefetch_20261128 import REPO,emit,plain,require,space,utc,verified_metadata
from completed_r760_paid64_endpoint_prefetch_20261129 import checked_member, verify
from completed_r760_paid64_transport_ranges_20261129 import (
    SPAN,atomic,identity,items,paths,retry,validate,
)

class LocalRanges(io.RawIOBase):
    """A source ZIP represented by the still needed exact byte ranges on disk."""
    def __init__(self,rows):
        super().__init__();self.parts=rows;self.length=sum(b-a for a,b,_ in rows)
        self.pos=0;self.index=-1;self.handle=None;self.deleted=0

    def close_current(self):
        if self.handle is not None:self.handle.close()
        self.handle=None;self.index=-1

    def close(self):
        self.close_current()
        super().close()

    def readable(self):return True
    def seekable(self):return True
    def tell(self):return self.pos

    def seek(self,offset,whence=os.SEEK_SET):
        where=({os.SEEK_SET:0,os.SEEK_CUR:self.pos,os.SEEK_END:self.length}[whence])+offset
        if where<0:raise ValueError('negative source archive position')
        self.pos=where
        return where

    def read(self,n=-1):
        n=self.length-self.pos if n<0 else min(n,self.length-self.pos)
        if n<=0:return b''
        pieces=[]
        while n:
            k=self.pos//SPAN;a,b,p=self.parts[k]
            if self.index!=k:
                self.close_current();self.handle=p.open('rb');self.index=k
            self.handle.seek(self.pos-a);length=min(n,b-self.pos);v=self.handle.read(length)
            require(len(v)==length,'short local validated range')
            pieces.append(v);self.pos+=length;n-=length
        return b''.join(pieces)

    def release(self,next_header):
        while self.deleted<len(self.parts) and self.parts[self.deleted][1]<=next_header:
            if self.index==self.deleted:self.close_current()
            self.parts[self.deleted][2].unlink()
            self.deleted+=1

def open_sources(root,sources,rows):
    result=[[] for _ in sources];tags=[s.get('strong_etag') for s in sources]
    proofs=[];original=[hashlib.sha256() for _ in sources]
    for i,(k,s,a,b) in enumerate(rows):
        data,meta=paths(root,i)
        doc,_,_=validate(data,meta,identity(i,s,a,b),tags[k],complete=True)
        tags[k]=doc['strong_etag']
        with data.open('rb') as r:
            for block in iter(lambda:r.read(4*2**20),b''):original[k].update(block)
        result[k].append((a,b,data));proofs.append(dict(source=doc['source'],bytes=b-a,
                        strong_etag=tags[k],source_range_sha256=doc['committed_sha256']))
    for k,s in enumerate(sources):
        require(original[k].hexdigest()==s['artifact_sha256'],'original whole ZIP differs')
    return result,proofs

def donors_on_disk(spec,parts):
    for donor,rows in zip(spec['external_donors'],parts):
        final=Path(donor['destination']);temp=final.with_name(final.name+'.assembling')
        require(not temp.exists() and not final.exists(),'unexpected immutable donor path')
        rows[0][2].replace(temp)
        with temp.open('ab') as out:
            for a,b,path in rows[1:]:
                space(temp.parent,b-a)
                with path.open('rb') as f:shutil.copyfileobj(f,out,length=2**20)
                out.flush();os.fsync(out.fileno());path.unlink()
        require(temp.stat().st_size==rows[-1][1],'incomplete original donor archive')
        temp.replace(final)

def restore(stage,spec,parts):
    with LocalRanges(parts) as reader,zipfile.ZipFile(reader) as z:
        members=sorted(z.infolist(),key=lambda entry:entry.header_offset)
        names={m.filename for m in members}
        require(len(names)==len(members)==spec['member_count'],'different original source member table')
        roots={n for n in names if n=='input-identity.json' or n.endswith('/input-identity.json')}
        require(roots==set(spec['input_identity_members']),'different original source identities')
        require(sum(m.file_size for m in members)==spec['uncompressed_bytes'],'different original uncompressed bytes')
        total=0;peak=0
        for m in members:
            checked_member(m);total+=m.file_size
            peak=max(peak,total-(m.header_offset//SPAN)*SPAN)
        # Only one original member is open at once. Released ranges are held durably
        # in their independent public transport artifacts throughout the scientific job.
        capacity=space(stage.parent,max(peak,total-reader.length+6*2**30))
        stage.mkdir()
        for i,m in enumerate(members):
            reader.release(m.header_offset)
            dest=stage.joinpath(*checked_member(m).parts)
            if m.is_dir():dest.mkdir(parents=True,exist_ok=True);continue
            dest.parent.mkdir(parents=True,exist_ok=True)
            with z.open(m) as f,dest.open('xb') as out:shutil.copyfileobj(f,out,length=2**20)
            require(dest.stat().st_size==m.file_size,'different restored original member length')
        reader.release(reader.length)
    return dict(verified_full_original_zip_sha256=spec['artifact_sha256'],
                original_uncompressed_bytes=total,original_member_count=len(members),
                space_after_raw_staging=capacity,peak_additional_member_bytes=peak)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--metadata',required=True);ap.add_argument('--state',required=True)
    a=ap.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ['GITHUB_REPOSITORY'].lower()==REPO.lower()
            and os.environ['GITHUB_RUN_ID'].isdigit(),'public Actions restore required')
    spec,sources,rows=items(a.metadata);stage=Path(a.state+'.restoring');root=Path(a.state)
    require(not stage.exists() and not root.exists(),'scientific destination already exists')
    started=time.monotonic();sid=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
    providers=[retry('reconfirm original naturally completed artifact',lambda:verified_metadata(s)) for s in sources]
    parts,proofs=open_sources(Path('range-full'),sources,rows)
    donors_on_disk(spec,parts[1:])
    r=restore(stage,spec,parts[0])
    state=verify(stage,spec)
    report=dict(consumer_run=sid,providers=providers,original_ranges=proofs,checkpoint=r,exact_restore=state,
                all_original_zip_sha256=[s['artifact_sha256'] for s in sources],
                original_paid64_input_identity=spec['input_identity'],old_log_requests=0,scientific_evaluations=0,
                completed_at=utc(),administrative_seconds=time.monotonic()-started,transport_complete=True)
    (stage/'transport').mkdir(exist_ok=True)
    atomic(stage/'transport'/(sid+'-full-range-transport.json'),report)
    stage.replace(root)
    emit(dict(consumer_run=sid,full_archives=3,ranges=len(rows),verified_paid=state['verified_root_paid_members'],
              transport_complete=True,administrative_seconds=report['administrative_seconds'],scientific_evaluations=0))

if __name__=='__main__':
    try:main()
    except Exception as exc:
        emit(dict(transport_complete=False,scientific_evaluations=0,error_type=type(exc).__name__,
                  safe_reason=str(exc) if type(exc) in (ValueError,OSError) else 'archive restoration interrupted'))
        raise SystemExit(2) from None
