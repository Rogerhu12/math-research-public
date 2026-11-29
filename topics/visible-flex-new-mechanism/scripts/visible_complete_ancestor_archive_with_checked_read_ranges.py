"""Expose one completed artifact as the actual regular ZIP member of a new checkpoint."""
import argparse
import errno
import json
import os
from pathlib import Path
import stat
import time

from fuse import FUSE, FuseOSError, Operations
from completed_artifact_prefetch_20261128 import verified_metadata
from r754_ranged_zip import RangedArchive
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal, PAGE

NAME='original-checkpoint.zip'


def save(path, obj):
    temp=path.with_suffix('.tmp')
    temp.write_text(json.dumps(obj,sort_keys=True)+'\n')
    os.replace(temp,path)


class Archive(Operations):
    def __init__(self,spec,receipt):
        self.spec=spec;self.receipt=receipt;self.size=int(spec['artifact_bytes'])
        self.ordered=OrderedOriginal(spec)
        # Discover the strong validator on the original authenticated URL before opening the workers.
        self.ordered.directory.read(1)
        if self.ordered.directory.etag!=spec['strong_etag']:
            raise ValueError('completed archive validator differs')
        self.ordered.ordered()
        self.random=RangedArchive(spec,authenticated=True)
        self.cover=[];self.verified=None;self.reads=0;self.errors=0;self.opened=int(time.time())
        self.write_receipt('mounted')

    def write_receipt(self,status):
        save(self.receipt,dict(status=status,source=self.spec,logical_file=NAME,actual_range_union=self.cover,
             read_calls=self.reads,errors=self.errors,original_whole=self.verified,scientific_units=0))

    def getattr(self,path,fh=None):
        if path not in ('/','/'+NAME):raise FuseOSError(errno.ENOENT)
        folder=path=='/'
        return dict(st_mode=(stat.S_IFDIR|0o555) if folder else (stat.S_IFREG|0o444),
            st_nlink=2 if folder else 1,st_size=0 if folder else self.size,st_uid=os.getuid(),
            st_gid=os.getgid(),st_atime=self.opened,st_mtime=self.opened,st_ctime=self.opened)

    def readdir(self,path,fh):
        if path!='/':raise FuseOSError(errno.ENOENT)
        return ['.','..',NAME]

    def open(self,path,flags):
        if path!='/'+NAME:raise FuseOSError(errno.ENOENT)
        if flags & (os.O_WRONLY|os.O_RDWR|os.O_TRUNC|os.O_APPEND|os.O_CREAT):raise FuseOSError(errno.EROFS)
        return 0

    def read(self,path,size,offset,fh):
        if path!='/'+NAME:raise FuseOSError(errno.ENOENT)
        end=min(offset+size,self.size)
        if end<=offset:return b''
        try:
            page=offset//PAGE
            source=(self.ordered if self.ordered.current<=page<=self.ordered.current+2 else self.random)
            source.seek(offset);result=source.read(end-offset)
            if len(result)!=end-offset:raise IOError('short immutable ZIP span')
            if source is self.random and self.random.etag!=self.spec['strong_etag']:
                raise IOError('different random span validator')
            ranges=sorted(self.cover+[[offset,end]]);union=[]
            for a,b in ranges:
                if not union or union[-1][1]<a:union.append([a,b])
                else:union[-1][1]=max(b,union[-1][1])
            self.cover=union;self.reads+=1
            if self.verified is None and self.cover==[[0,self.size]]:
                self.verified=self.ordered.verify();self.write_receipt('complete_whole_returned')
            return result
        except Exception:
            self.errors+=1;self.write_receipt('read_error');raise

    def destroy(self,path):
        self.ordered.close();self.random.close();self.write_receipt('closed')


def main():
    ap=argparse.ArgumentParser()
    for n in ('source','mount','receipt'):ap.add_argument('--'+n,type=Path,required=True)
    a=ap.parse_args();spec=json.loads(a.source.read_bytes())
    verified_metadata(spec)
    a.mount.mkdir(parents=True,exist_ok=True)
    if any(a.mount.iterdir()) or os.path.ismount(a.mount):raise ValueError('archive mount is occupied')
    a.receipt.parent.mkdir(parents=True,exist_ok=True)
    # Serialize underlying seeks. The single official uploader reads this regular file sequentially.
    FUSE(Archive(spec,a.receipt),str(a.mount),foreground=True,nothreads=True,ro=True,
         fsname='complete-original-archive',direct_io=True)


if __name__=='__main__':main()
