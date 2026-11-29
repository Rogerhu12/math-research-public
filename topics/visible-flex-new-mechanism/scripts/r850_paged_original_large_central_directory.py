"""Page the declared ZIP64 central directory for the one verified R850-251 archive."""
import hashlib
import json
from pathlib import Path
import struct
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import receive as transfer
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
import r827_r850_r852_complete_three_native_return_archives as native

ORIGINAL=native.CASES['850']['source']
FAILURE=dict(run_id=46301891367,job_id=141468431341,head_sha='15634eef318e244e5e513a20b396bc70973a4834',
             naturally_completed_at='2026-11-29T19:37:16Z',expected_conclusion='failure',
             artifact_id=15326008606,artifact_bytes=1511,
             artifact_sha256='8fb54b8ff11a33bca7b74edff71ca1c9324911bfbc80996e1f482cbd77fb169a')
WINDOW=4<<20
MAX_DIRECTORY=384<<20
check=native.check


class PagedDirectory(OrderedOriginal):
    def __init__(self,spec):
        check(all(spec.get(k)==v for k,v in ORIGINAL.items()),'paging requires the exact R850-251 source')
        super().__init__(spec)
        try:self.locate()
        except BaseException:
            self.close()
            raise

    def locate(self):
        # The immutable upload uses one disk. Validate both the legacy footer and the ZIP64
        # locator/end record before admitting the central directory's one larger logical read.
        tail=min(self.length,65535+22)
        self.seek(self.length-tail)
        raw=super().read(tail)
        matches=[]
        for i in range(len(raw)-22,-1,-1):
            if raw[i:i+4]!=b'PK\x05\x06':continue
            sig,disk,start,n0,n1,sz32,off32,comment=struct.unpack_from('<4s4H2IH',raw,i)
            if i+22+comment==len(raw):matches.append((self.length-tail+i,disk,start,n0,n1,sz32,off32))
        check(len(matches)==1,'missing or ambiguous original end of central directory')
        end,disk,start,n0,n1,sz32,off32=matches[0]
        check(disk==start==0 and end>=76,'multi-disk or missing original ZIP64 footer')
        self.seek(end-20);sig,disk,off,disks=struct.unpack('<4sIQI',super().read(20))
        check(sig==b'PK\x06\x07' and disk==0 and disks==1 and 0<=off<=end-76,'invalid original ZIP64 locator')
        self.seek(off)
        sig,record,_,_,disk,start,first,all_entries,size,at=struct.unpack('<4sQ2H2I4Q',super().read(56))
        check(sig==b'PK\x06\x06' and disk==start==0 and off+12+record==end-20 and record==44 and
              first==all_entries and 485585<=first<=1000000 and n0 in (65535,first) and n1 in (65535,first)
              and sz32 in (size,0xffffffff) and off32 in (at,0xffffffff) and at+size==off
              and 46*first<=size<=MAX_DIRECTORY and size>96*(1<<20),
              'different original directory geometry or unbounded directory')
        self.seek(at)
        check(super().read(4)==b'PK\x01\x02','invalid declared central header')
        self.directory_start=at;self.directory_size=size;self.directory_count=first
        self.directory_hash=None;self.directory_pages=0;self.seek(0)

    def read(self,size=-1):
        if size<=96*(1<<20) or self.work is not None:
            return super().read(size)
        check(self.pos==self.directory_start and size==self.directory_size and self.directory_hash is None,
              'large read outside the one validated central directory')
        buf=bytearray();h=hashlib.sha256()
        while len(buf)<size:
            k=min(WINDOW,size-len(buf));piece=super().read(k)
            check(len(piece)==k,'short original directory page')
            h.update(piece);buf.extend(piece);self.directory_pages+=1
        self.directory_hash=h.hexdigest()
        return bytes(buf)

    def verify(self):
        check(self.work is not None and self.directory_hash is not None,'missing authenticated original directory')
        # These bytes are already within the same ordered whole-source stream. Reuse the
        # existing page cache, rechecking the original directory digest before the whole SHA.
        self.seek(self.directory_start);rest=self.directory_size;h=hashlib.sha256()
        while rest:
            k=min(WINDOW,rest);piece=super().read(k)
            check(len(piece)==k,'incomplete final ordered directory range');h.update(piece);rest-=k
        check(h.hexdigest()==self.directory_hash,'original directory and ordered bytes differ')
        result=super().verify()
        result['verified_directory']=dict(start=self.directory_start,bytes=self.directory_size,
            entries=self.directory_count,sha256=self.directory_hash,pages=self.directory_pages,
            maximum_logical_page=WINDOW,zip64_record_payload_bytes=44)
        return result


def install():
    check(native.OrderedOriginal in (OrderedOriginal,PagedDirectory),'different retained transport')
    native.OrderedOriginal=PagedDirectory


def failed_input(path):
    path.mkdir(exist_ok=False,parents=True)
    archive=path/'original-failed-administrative.zip'
    native.dump(path/'official-allocation.json',transfer(FAILURE,archive))
    with ZipFile(archive) as z:
        native.inventory(z.infolist())
        members={e.filename:native.binding(z.read(e)) for e in z.infolist() if not e.is_dir()}
        entries=[n for n in members if Path(n).name=='administrative-failure.json']
        check(len(entries)==1,'missing unique original administrative failure')
        failed=json.loads(z.read(entries[0]))
        check(failed['science']==0 and 'unexpected unbounded ZIP read' in failed['error'] and
              'r796_fast_verified_reusable_cartesian_archive.py' in failed['traceback'],
              'different original administrative failure or new scientific work')
        native.dump(path/'retained-failure.json',dict(source=FAILURE,members=members,
                    original_failure=failed,previous_science=0))


if __name__=='__main__':
    failed_input(Path('administrative-input')/'original-large-directory-failure')
    install()
    native.main()
