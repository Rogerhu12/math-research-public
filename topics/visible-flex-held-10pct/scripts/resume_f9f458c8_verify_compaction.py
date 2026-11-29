#!/usr/bin/env python3
"""Verify a surviving compact CSR by recovering all original pre-elimination bytes."""
import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np


def ref(path):
    with path.open("rb") as f:
        h=hashlib.file_digest(f,"sha256").hexdigest()
    return dict(path=str(path.resolve()),sha256=h,bytes=path.stat().st_size)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage_command",type=Path)
    parser.add_argument("outdir",type=Path)
    args=parser.parse_args()
    cmd=json.loads(args.stage_command.read_text())["command"]
    stage=Path(cmd[cmd.index("--outdir")+1]).resolve()
    meta=json.loads((stage/"latest-unaccepted-nodal-checkpoint.json").read_text())
    raw=ref(stage/meta["file"])
    if raw["sha256"]!=meta["sha256"]:
        raise ValueError("Original pre-J field changed")
    folder,=(stage/"complete-jacobian-storage").glob("complete-jac-csr-*")
    layout=json.loads((folder/"layout.json").read_text())
    source=folder/"all-arrays.bin"
    stats=layout["statistics"]
    n,m,k=(stats["dimensions"][key] for key in ("n","nodes","parameters"))
    width,total=2*n+k,n*m+k
    ncoll=n*(m-1)
    rows0=stats["complete_intervals_written"]
    trace=[json.loads(l) for l in stage.with_name(stage.name+"-direct-csr.jsonl").read_text().splitlines()]
    if rows0!=m-1 or not stats["assembly_complete"] or not any(row.get("assembly_complete") and row.get("backing_file")==str(source) for row in trace):
        raise ValueError("The complete native CSR assembly did not return")
    if source.stat().st_size!=layout["file_bytes"]:
        raise ValueError("Original backing extent changed")
    arrays=layout["arrays"]
    initial={name:hashlib.sha256() for name in ("data","indices","indptr")}
    compact={name:hashlib.sha256() for name in initial}
    with source.open("rb") as f:
        def read(j,start,stop):
            dtype=np.dtype(arrays[j]["dtype"])
            b=os.pread(f.fileno(),(stop-start)*dtype.itemsize,arrays[j]["offset"]+start*dtype.itemsize)
            if len(b)!=(stop-start)*dtype.itemsize:
                raise ValueError("Incomplete original CSR storage read")
            return np.frombuffer(b,dtype=dtype)
        ptr=read(2,0,total+1)
        if ptr[0]!=0 or np.any(np.diff(ptr)<1) or np.any(np.diff(ptr)>width):
            raise ValueError("Incomplete compact row pointers")
        expected_ptr=np.arange(total+1,dtype=ptr.dtype)*width
        initial["indptr"].update(expected_ptr)
        compact["indptr"].update(ptr)
        groups=[(i*n,min(i+16,m-1)*n) for i in range(0,m-1,16)]+[(ncoll,total)]
        for lo,hi in groups:
            length=hi-lo
            values=read(0,int(ptr[lo]),int(ptr[hi]))
            columns=read(1,int(ptr[lo]),int(ptr[hi]))
            if not np.all(np.isfinite(values)) or np.any(values==0):
                raise ValueError("Compact payload has a zero or nonfinite coefficient")
            compact["data"].update(values)
            compact["indices"].update(columns)
            rr=np.repeat(np.arange(length,dtype=np.int32),np.diff(ptr[lo:hi+1]))
            if lo<ncoll:
                left=((lo+rr)//n)*n
                pos=np.where(columns>=n*m,2*n+columns-n*m,columns-left)
                fullcols=np.empty((length,width),dtype=columns.dtype)
                fullcols[:,:2*n]=((lo+np.arange(length))//n*n)[:,None]+np.arange(2*n)
                fullcols[:,2*n:]=np.arange(n*m,total)
                # In the original Hermite formulas structural parameter zeros
                # have the negative sign of -h/6. The entire original digest
                # below independently tests that convention at every location.
                dense=np.zeros((length,width))
                dense[:,2*n:]=-0.
                if np.any(pos<0) or np.any(pos>=width):
                    raise ValueError("Nonlocal compact collocation coefficient")
                dense[rr,pos]=values
            else:
                col=np.r_[np.arange(n),np.arange((m-1)*n,total)].astype(columns.dtype)
                fullcols=np.broadcast_to(col,(length,width)).copy()
                pos=np.where(columns<n,columns,n+columns-(m-1)*n)
                # The full endpoint is beyond the compact prefix. Its unpruned
                # bytes survive, including the signs of all omitted zeros.
                if lo*width<ptr[-1]:
                    raise ValueError("The complete original endpoint overlaps the compact prefix")
                dense=read(0,lo*width,hi*width).reshape(length,width)
                if not np.array_equal(dense[rr,pos],values) or np.count_nonzero(dense)!=len(values):
                    raise ValueError("Full original endpoint differs from compact endpoint")
            if not np.array_equal(fullcols[rr,pos],columns):
                raise ValueError("Indices differ from original column locations")
            initial["data"].update(dense)
            initial["indices"].update(fullcols)
            os.posix_fadvise(f.fileno(),0,0,os.POSIX_FADV_DONTNEED)
    recovered={k:v.hexdigest() for k,v in initial.items()}
    if recovered!=stats["initial_CSR_hashes"]:
        raise ValueError(f"Re-expanded native pre-elimination CSR hashes differ: {recovered}")
    effective={k:v.hexdigest() for k,v in compact.items()}
    args.outdir.mkdir(exist_ok=False)
    copied=dict(stats,original_zero_compactions=1,post_original_zero_compaction_nnz=int(ptr[-1]),
                post_original_zero_compaction_CSR_hashes=effective,
                exact_unpruned_producer_hashes_reconstructed=recovered,
                native_outer_postprune_receipt_returned=False,
                compaction_verified="All original unpruned array bytes reconstructed from the effective rows and verified against the original pre-elimination receipt")
    validated=dict(layout,statistics=copied)
    manifest=args.outdir/"layout.json"
    manifest.write_text(json.dumps(validated,indent=2)+"\n")
    record=dict(actual_command=cmd,actual_pre_J_checkpoint=raw,actual_manifest=validated,
                manifest=ref(manifest),backing_file=str(source),actual_native_manifest=ref(folder/"layout.json"),
                original_stage_command=ref(args.stage_command))
    (args.outdir/"candidate.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps(dict(original=recovered,effective=effective,nnz=int(ptr[-1]))),flush=True)


if __name__=="__main__":
    main()
