"""Read independent successive checkpoint capsules directly from their official ZIP bytes."""
import argparse
from bisect import bisect_right
import hashlib
import io
import json
import os
from pathlib import Path
import struct
from zipfile import ZIP_STORED, ZIP_DEFLATED, ZipFile
import zlib

from r754_ranged_zip import RangedArchive,api
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal


MIB=2**20
BLOCK=MIB
STRIDE=32*MIB
ROOT='ancestor-source/original-checkpoint.zip'


def require(ok,message):
    if not ok:raise ValueError(message)


def hash_reader(f):
    return hashlib.file_digest(f,'sha256').hexdigest()


def local_payload(file,info):
    file.seek(info.header_offset)
    f=file.read(30)
    sig,ver,flags,method,mtime,mdate,crc,compressed,size,n,x=struct.unpack('<4s5H3I2H',f)
    require(sig==b'PK\x03\x04' and not flags&1 and method==info.compress_type,'invalid nested local header')
    name=file.read(n).decode('utf-8' if flags&0x800 else 'cp437')
    require(name==info.orig_filename,'central and local names differ')
    return info.header_offset+30+n+x


class NestedArchive(io.RawIOBase):
    """Index raw DEFLATE states during authentication, or seek directly in ZIP_STORED."""
    def __init__(self,outer,ordered,entry,pin):
        super().__init__()
        self.outer=outer;self.entry=entry;self.length=entry.file_size;self.pos=0
        self.start=local_payload(ordered,entry);self.states=[];self.marks=[]
        require(entry.compress_type in (ZIP_STORED,ZIP_DEFLATED) and self.length==pin['bytes'],
                'unsupported nested compression or unexpected original size')
        if entry.compress_type==ZIP_STORED:require(entry.compress_size==self.length,'inconsistent stored ZIP length')
        inflater=zlib.decompressobj(-15) if entry.compress_type==ZIP_DEFLATED else None
        d=hashlib.sha256();crc=0;out=0;offset=0;ordered.seek(self.start)
        while offset<entry.compress_size:
            if inflater is not None and offset%STRIDE==0:
                self.marks.append(out);self.states.append((offset,inflater.copy()))
            block=ordered.read(min(BLOCK,entry.compress_size-offset))
            require(block,'early EOF in nested original ZIP')
            offset+=len(block)
            for piece in self.decode(inflater,block):
                d.update(piece);crc=zlib.crc32(piece,crc);out+=len(piece)
                require(out<=self.length,'nested output exceeds declared original byte count')
        require(inflater is None or (inflater.eof and not inflater.unused_data and not inflater.unconsumed_tail),
                'incomplete or ambiguous raw deflate stream')
        require(out==self.length and crc==entry.CRC and d.hexdigest()==pin['sha256'],
                'nested original whole CRC or SHA mismatch')
        self.digest=d.hexdigest()

    @staticmethod
    def decode(inflater,block):
        if inflater is None:
            yield block
            return
        while block:
            data=inflater.decompress(block,BLOCK)
            if data:yield data
            block=inflater.unconsumed_tail

    def readable(self):return True
    def seekable(self):return True
    def tell(self):return self.pos
    def seek(self,offset,whence=0):
        n=({0:0,1:self.pos,2:self.length}[whence])+offset
        if n<0:raise ValueError('negative nested archive offset')
        self.pos=n;return n

    def read(self,size=-1):
        end=self.length if size<0 else min(self.length,self.pos+size)
        if end<=self.pos:return b''
        require(end-self.pos<=96*MIB,'unbounded nested read')
        if self.entry.compress_type==ZIP_STORED:
            self.outer.seek(self.start+self.pos);value=self.outer.read(end-self.pos)
        else:
            j=bisect_right(self.marks,self.pos)-1;at=self.marks[j]
            offset,cache=self.states[j];inflater=cache.copy();parts=[]
            self.outer.seek(self.start+offset)
            while at<end:
                block=self.outer.read(min(BLOCK,self.entry.compress_size-offset))
                require(block,'short nested deflate seek')
                offset+=len(block)
                for piece in self.decode(inflater,block):
                    stop=at+len(piece)
                    if stop>self.pos and at<end:parts.append(piece[max(0,self.pos-at):min(len(piece),end-at)])
                    at=stop
                    if at>=end:break
            value=b''.join(parts)
        require(len(value)==end-self.pos,'short nested read')
        self.pos=end;return value


def safe(names):
    for n in names:
        require(n and not n.startswith('/') and not '\\' in n and
                all(p not in ('','.','..') for p in n.rstrip('/').split('/')),'unsafe archive name')


class Capsule:
    """The object retains only the new official source URL and its ETag for all subsequent reads."""
    def __init__(self,spec,original):
        self.spec=dict(spec);self.outer=RangedArchive(self.spec,authenticated=True)
        self.directory=ZipFile(self.outer);files=self.directory.infolist();safe([e.filename for e in files])
        require(len(files)==len(set(e.filename for e in files)),'duplicate outer member')
        self.spec['strong_etag']=self.outer.etag;self.inner=None
        with OrderedOriginal(self.spec) as ordered,ZipFile(ordered) as zipped:
            infos=zipped.infolist();ordered.ordered()
            for e in sorted(infos,key=lambda x:x.header_offset):
                if e.is_dir():continue
                if e.filename==ROOT:self.inner=NestedArchive(self.outer,ordered,e,original)
                else:
                    with zipped.open(e) as f:
                        digest=hash_reader(f)
                    if not hasattr(self,'current_hashes'):self.current_hashes={}
                    self.current_hashes[e.filename]=dict(bytes=e.file_size,sha256=digest)
            self.whole=ordered.verify()
        require(self.inner is not None,'exact original ZIP member missing')
        self.old=ZipFile(self.inner);oldnames=self.old.namelist();safe(oldnames)
        require(len(oldnames)==len(set(oldnames)),'duplicate historical member')
        manifest=json.loads(self.directory.read('checkpoint-map.json'))
        self.current=manifest['current_files'];self.inherited=manifest['inherited_files']
        safe(list(self.current)+list(self.inherited))
        require(manifest['ancestor_archive']==original and not(set(self.current)&set(self.inherited)) and
                set(self.inherited)<=set(oldnames),'invalid ancestor or ambiguous logical path')
        for k,p in self.current.items():
            require(self.current_hashes.get('current/'+k)==p,'different current member '+k)
        require({k for k in self.current_hashes if k.startswith('current/')}=={'current/'+k for k in self.current},
                'unmapped current payload')
        for k,p in self.inherited.items():
            require(self.old.getinfo(k).file_size==p['bytes'],'different previous member size '+k)

    def open(self,name):
        if name in self.current:return self.directory.open('current/'+name)
        if name in self.inherited:return self.old.open(name)
        raise KeyError(name)

    def copy(self,name,destination):
        pin=(self.current if name in self.current else self.inherited)[name]
        h=hashlib.sha256();count=0
        with self.open(name) as src:
            for block in iter(lambda:src.read(BLOCK),b''):
                destination.write(block);h.update(block);count+=len(block)
        require(count==pin['bytes'] and h.hexdigest()==pin['sha256'],'different logical native bytes '+name)

    def close(self):
        self.old.close();self.inner.close();self.directory.close();self.outer.close()


def pilot(args):
    fixture=json.loads(args.fixture.read_bytes());source=dict(bytes=fixture['artifact_bytes'],sha256=fixture['artifact_sha256'])
    with api('/actions/artifacts/'+args.artifact) as f:meta=json.load(f)
    spec=dict(run_id=int(os.environ['GITHUB_RUN_ID']),head_sha=os.environ['GITHUB_SHA'],artifact_id=int(args.artifact),
              artifact_bytes=meta['size_in_bytes'],artifact_sha256=args.sha.removeprefix('sha256:'))
    c=Capsule(spec,source)
    try:
        require(len(c.old.infolist())==fixture['original_archive_members'],'wrong complete original inventory')
        sums={}
        for name,h in fixture['native_member_sha256'].items():
            with c.old.open(name) as f:sums[name]=hash_reader(f)
            require(sums[name]==h,'wrong original '+name)
        for name in [*c.inherited,*c.current]:c.copy(name,io.BytesIO())
        require('cost.jsonl' in c.inherited and 'terminal.json' in c.current,'logical precedence not exercised')
        result=dict(official_new_archive=c.whole,original=source,compression=c.inner.entry.compress_type,
                    member=ROOT,original_members=len(c.old.infolist()),original_root_hashes=sums,
                    current=c.current,inherited=c.inherited,new_from_independent_artifact=True,new_science=0)
        args.out.write_text(json.dumps(result,sort_keys=True)+'\n');print('COMPLETE_NESTED_ARCHIVE_READ',json.dumps(result,sort_keys=True))
    finally:c.close()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--fixture',type=Path,required=True);p.add_argument('--artifact',required=True)
    p.add_argument('--sha',required=True);p.add_argument('--out',type=Path,required=True)
    pilot(p.parse_args())
