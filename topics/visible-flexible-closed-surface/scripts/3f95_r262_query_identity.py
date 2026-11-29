#!/usr/bin/env python3
"""Stable, lossless identity for the original x86 x87 exact-source NPZ.

Sort members and serialize them as little-endian NPY 2.0 arrays in a ZIP_STORED
archive with fixed metadata. Discard only bytes 10..15 of the explicitly named
x87 ABI's 16-byte storage slots. The 80 payload bits and all other array data
are retained bit-for-bit. Digest the complete archive while streaming. The
original input, its proof bindings, and solver code are untouched.
"""
import argparse
import hashlib
import io
import json
import math
from pathlib import Path
import sys
import zipfile

import numpy as np


class DigestSink:
    """A non-seekable output produces the same ZIP data descriptors in each mode."""
    def __init__(self,output):
        self.output=output
        self.digest=hashlib.sha256()
        self.offset=0

    def write(self,data):
        if self.output is not None:
            self.output.write(data)
        self.digest.update(data)
        self.offset+=len(data)
        return len(data)

    def tell(self):
        return self.offset

    def flush(self):
        if self.output is not None:
            self.output.flush()


def source_identity(source,output=None):
    if (sys.byteorder!='little' or np.dtype(np.longdouble).itemsize!=16 or
            np.finfo(np.longdouble).nmant!=63):
        raise ValueError('The input provenance and this validator require little-endian x87-extended in 16 bytes')
    sink=DigestSink(output)
    members={}
    with zipfile.ZipFile(source) as original,zipfile.ZipFile(sink,'w') as archive:
        names=original.namelist()
        if len(names)!=len(set(names)):
            raise ValueError('Duplicate NPZ members')
        for filename in sorted(names):
            name=filename.removesuffix('.npy')
            if filename!=name+'.npy' or not name.isidentifier():
                raise ValueError('Unexpected archive member name')
            with original.open(filename) as inp:
                version=np.lib.format.read_magic(inp)
                readers={(1,0):np.lib.format.read_array_header_1_0,
                         (2,0):np.lib.format.read_array_header_2_0}
                shape,fortran,dtype=readers[version](inp)
                if fortran or dtype.kind not in 'fiUu' or dtype.str[0]!='<':
                    raise ValueError('Unexpected original ordering or dtype '+str(dtype))
                header=io.BytesIO()
                np.lib.format.write_array_header_2_0(header,{'descr':dtype.str,
                    'fortran_order':False,'shape':shape})
                meta=zipfile.ZipInfo(filename,(1980,1,1,0,0,0))
                meta.create_system=3
                meta.external_attr=0o600<<16
                meta.compress_type=zipfile.ZIP_STORED
                member=hashlib.sha256()
                with archive.open(meta,'w') as out:
                    h=header.getvalue()
                    out.write(h)
                    member.update(h)
                    rows=max(1,(1<<20)//dtype.itemsize)
                    remaining=math.prod(shape)
                    while remaining:
                        n=min(remaining,rows)
                        raw=inp.read(n*dtype.itemsize)
                        if len(raw)!=n*dtype.itemsize:
                            raise EOFError('Short NPY payload')
                        if dtype==np.longdouble:
                            chunk=np.frombuffer(raw,np.uint8).reshape(n,16).copy()
                            chunk[:,10:]=0
                            raw=memoryview(chunk).cast('B')
                        out.write(raw)
                        member.update(raw)
                        remaining-=n
                    if inp.read(1):
                        raise ValueError('Oversized NPY payload')
                members[name]=member.hexdigest()
    return {'abi':'little-endian-x87-80-in-16','format':'sorted-npy2-fixed-stored-zip-v1',
            'canonical_archive_sha256':sink.digest.hexdigest(),'canonical_archive_bytes':sink.offset,
            'member_npy_sha256':members}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',required=True,type=Path)
    p.add_argument('--out',type=Path,help='Optional new local normalized NPZ; default streams its SHA only')
    a=p.parse_args()
    if a.out is None:
        r=source_identity(a.source)
    else:
        with a.out.open('xb') as data:
            r=source_identity(a.source,data)
    with a.source.open('rb') as source:
        r['original_archive_sha256']=hashlib.file_digest(source,'sha256').hexdigest()
    print(json.dumps(r,sort_keys=True))


if __name__=='__main__':
    main()
