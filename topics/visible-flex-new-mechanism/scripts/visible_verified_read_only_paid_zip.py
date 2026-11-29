"""Expose checked immutable ZIP members at their original paths using a bounded donor cache.

The mount is read-only. The scientific checkpoint is an ordinary, separately
writable directory and its entire contents are archived by the original uploader.
"""
import argparse
from collections import OrderedDict
import errno
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import time
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, require, verified_metadata
from r754_ranged_zip import RangedArchive


def atomic_json(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.new')
    tmp.write_text(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n')
    tmp.replace(path)


def main():
    from fuse import FUSE, FuseOSError, Operations
    p=argparse.ArgumentParser()
    for key in ('source','members','cache','mount','receipt'):
        p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--bytes',type=int,required=True)
    a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'public original-science donor transport only')
    spec=json.loads(a.source.read_bytes())
    original=verified_metadata(spec)
    declared=json.loads(a.members.read_bytes())
    # All entries are first checked against a complete authenticated ZIP or
    # against the existing signed snapshot of that complete ZIP.
    mount_names={}
    for name,pin in declared.items():
        if not name.startswith('paid/'):continue
        rel=PurePosixPath(name)
        require(len(rel.parts)==2 and rel.parts[0]=='paid' and rel.name.endswith('.npz') and
                rel.as_posix()==name and len(bytes.fromhex(pin[1]))==32,'unsafe donor inventory entry')
        mount_names[rel.name]=pin
    require(mount_names and a.bytes>0 and a.cache.is_dir() and not any(a.cache.iterdir()) and
            a.mount.is_dir() and not any(a.mount.iterdir()),'ambiguous original mounting directories')
    st=a.mount.stat()
    with RangedArchive(spec,authenticated=True) as stream,ZipFile(stream) as archive:
        require(stream.etag==spec['strong_etag'],'changed original donor central-directory ETag')
        names=archive.namelist()
        require(len(names)==len(set(names)) and all(archive.getinfo('paid/'+n).file_size==v[0]
                for n,v in mount_names.items()),'original donor files or sizes differ')

        class ReadOnly(Operations):
            def __init__(self):
                self.cached=OrderedDict();self.handles={};self.readers={};self.size=0;self.peak=0
                self.opens=0;self.loads=0;self.verified_bytes=0;self.evictions=0;self.errors=0
                self.start=time.monotonic()

            def getattr(self,path,fh=None):
                if path=='/':mode=stat.S_IFDIR|0o555;size=0;nlink=2
                elif path[1:] in mount_names:mode=stat.S_IFREG|0o444;size=mount_names[path[1:]][0];nlink=1
                else:raise FuseOSError(errno.ENOENT)
                return dict(st_mode=mode,st_nlink=nlink,st_size=size,st_uid=st.st_uid,st_gid=st.st_gid,
                            st_atime=st.st_mtime,st_mtime=st.st_mtime,st_ctime=st.st_mtime)
            def readdir(self,path,fh):
                if path!='/':raise FuseOSError(errno.ENOTDIR)
                return ['.','..',*mount_names]
            def access(self,path,mode):
                self.getattr(path)
                if mode&os.W_OK:raise FuseOSError(errno.EROFS)
                return 0
            def make_room(self,count):
                for n in list(self.cached):
                    if self.size+count<=a.bytes:break
                    if not self.readers.get(n):
                        (a.cache/n).unlink()
                        self.size-=self.cached.pop(n);self.evictions+=1
                # A single oversized original or concurrent pinned handles may
                # exceed the target. The signed disk floor is still enforced.
                if shutil.disk_usage(a.cache).free<count+2*2**30:raise FuseOSError(errno.ENOSPC)
            def fetch(self,n):
                if n in self.cached:
                    self.cached.move_to_end(n);return
                count,expected=mount_names[n];self.make_room(count)
                cache_file=a.cache/n;temp=a.cache/(n+'.receiving');h=hashlib.sha256();size=0
                try:
                    with archive.open('paid/'+n) as src,temp.open('xb') as dest:
                        for b in iter(lambda:src.read(2**20),b''):
                            dest.write(b);h.update(b);size+=len(b)
                    require(size==count and h.hexdigest()==expected,'different immutable donor payload '+n)
                    temp.replace(cache_file)
                except Exception as error:
                    temp.unlink(missing_ok=True);self.errors+=1
                    self.record_status('verified cache fill failed',dict(member=n,error=repr(error)))
                    raise FuseOSError(errno.EIO) from None
                self.cached[n]=size;self.size+=size;self.peak=max(self.peak,self.size)
                self.loads+=1;self.verified_bytes+=size
            def open(self,path,flags):
                if flags & os.O_ACCMODE!=os.O_RDONLY:raise FuseOSError(errno.EROFS)
                n=path[1:]
                if n not in mount_names:raise FuseOSError(errno.ENOENT)
                self.fetch(n);fd=os.open(a.cache/n,os.O_RDONLY)
                self.handles[fd]=n;self.readers[n]=self.readers.get(n,0)+1;self.opens+=1
                return fd
            def read(self,path,size,offset,fh):
                return os.pread(fh,size,offset)
            def release(self,path,fh):
                n=self.handles.pop(fh);os.close(fh);self.readers[n]-=1
                if not self.readers[n]:del self.readers[n]
                return 0
            def record_status(self,status,detail=None):
                atomic_json(a.receipt,dict(status=status,source=original,source_etag=stream.etag,
                     declared_paid_members=len(mount_names),reads_opened=self.opens,
                     members_fetched_and_sha256_verified=self.loads,verified_bytes=self.verified_bytes,
                     evicted_redundant_cache_entries=self.evictions,peak_local_payload_bytes=self.peak,
                     target_cache_bytes=a.bytes,range_requests=stream.ranges,range_bytes=stream.bytes_received,
                     errors=self.errors,detail=detail,scientific_evaluations=0,old_logs_read=0,
                     administrative_seconds=time.monotonic()-self.start))
            def init(self,path):
                self.record_status('mounted')
            def destroy(self,path):
                self.record_status('closed')
        FUSE(ReadOnly(),str(a.mount.resolve()),foreground=True,ro=True,nothreads=True,
             fsname='verified-original-paid',default_permissions=True,nosuid=True,nodev=True)


if __name__=='__main__':main()
