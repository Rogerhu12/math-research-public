#!/usr/bin/env python3
"""Finish the interrupted fourth Hermite Jacobian from both complete mapped derivative pairs."""
import argparse
import hashlib
import json
import mmap
import os
from pathlib import Path

for var in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[var] = "2"

import numpy as np
from scipy.integrate import _bvp
from scipy.sparse import csr_matrix


def ref(path):
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    return dict(path=str(path.resolve()), sha256=digest, bytes=path.stat().st_size)


def read_partial(tensor, first, stop):
    # The radial coordinate is the trailing disk dimension. Bound the number
    # of strided pages touched together, and discard clean pages after copying.
    n, k = tensor.shape[:2]
    out = np.empty((stop-first,n,k))
    for i in range(0,n,8):
        out[:,i:i+8,:] = tensor[i:i+8,:,first:stop].transpose(2,0,1)
        tensor._mmap.madvise(mmap.MADV_DONTNEED)
    return out


def interval_blocks(dy, dm, dp, pm, h, first, stop, middle_already_updated):
    left_right = read_partial(dy,first,stop+1)
    mid = read_partial(dm,first,stop)
    pars = read_partial(dp,first,stop+1)
    mpars = read_partial(pm,first,stop)
    hs = h[first:stop,None,None]
    n = mid.shape[1]
    A, B = np.empty_like(mid), np.empty_like(mid)
    A[:] = -np.eye(n)
    A -= hs/6*(left_right[:-1]+2*mid)
    A -= hs**2/12*_bvp.stacked_matmul(mid,left_right[:-1])
    B[:] = np.eye(n)
    B -= hs/6*(left_right[1:]+2*mid)
    B += hs**2/12*_bvp.stacked_matmul(mid,left_right[1:])
    if not middle_already_updated:
        mpars += .125*hs*_bvp.stacked_matmul(mid,pars[:-1]-pars[1:])
    P = -hs/6*(pars[:-1]+pars[1:]+4*mpars)
    return np.concatenate((A,B,P),axis=2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("stage_command","layout_template","outdir"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    print('input opened',flush=True)
    command = json.loads(args.stage_command.read_text())["command"]
    native = Path(command[command.index("--outdir")+1]).resolve()
    meta = json.loads((native/"latest-unaccepted-nodal-checkpoint.json").read_text())
    raw = native/meta["file"]
    state = ref(raw)
    if state["sha256"] != meta["sha256"]:
        raise ValueError("The original fourth state differs")
    with np.load(raw) as fields:
        n,m = fields["y"].shape
        k = len(fields["p"])
        h = np.diff(fields["x"])
    total,width = n*m+k,2*n+k
    journal = [json.loads(l) for l in (native/"complete-J-partial-storage.jsonl").read_text().splitlines()]
    returned = [(j["ordinal"],j["filled_radial_columns"]) for j in journal if j["event"]=="complete_original_partial_pair_return"]
    if returned != [(1,m),(2,m-1)]:
        raise ValueError("The entire nodal and midpoint derivatives must have returned")
    progress = [sum(j.get("phase")=="after_original_interval_assembly_block" and j["ordinal"]==i
                    for j in journal) for i in (1,2)]
    if progress[0] != progress[1] or progress[0] < 1:
        raise ValueError("Unmatched whole producer batches")
    block = 16
    first_unwritten = block*progress[0]
    print('tensor receipts',returned,progress,flush=True)
    pairs = {}
    paths = {}
    for folder in (native/"mapped-complete-J-partials").glob("complete-partials-*"):
        layout = json.loads((folder/"layout.json").read_text())
        tensors = [np.memmap(folder/label,mode="r",dtype=layout["dtype"],shape=tuple(shape))
                   for label,shape in zip(("dy.bin","dp.bin"),layout["shapes"])]
        pairs[layout["ordinal"]] = tensors
        paths[layout["ordinal"]] = str(folder)
    (dy,dp),(dm,pm) = pairs[1],pairs[2]
    print('tensor mappings returned',flush=True)
    template = json.loads(args.layout_template.read_text())
    if list(template["statistics"]["dimensions"].values()) != [n,m,k]:
        dims=template["statistics"]["dimensions"]
        if (dims["n"],dims["nodes"],dims["parameters"]) != (n,m,k):
            raise ValueError("Unpruned template has other dimensions")
    native_file, = (native/"complete-jacobian-storage").glob("complete-jac-csr-*/all-arrays.bin")
    print('starting native mapping',flush=True)
    src = np.memmap(native_file,mode="r",dtype=np.uint8)
    data,indices,indptr = [np.ndarray(row["shape"],dtype=row["dtype"],buffer=src,offset=row["offset"])
                           for row in template["arrays"]]
    if native_file.stat().st_size != template["file_bytes"] or not np.array_equal(indptr,np.arange(total+1)*width):
        raise ValueError("Unpruned CSR differs from its complete row layout")
    print('native pointer layout checked',flush=True)
    oldv = data.reshape((total,width))
    oldi = indices.reshape((total,width))
    ncoll = (m-1)*n
    endpoint_columns = np.r_[np.arange(n),np.arange((m-1)*n,total)].astype(np.int32)
    if not np.all(oldi[ncoll:]==endpoint_columns) or not np.all(np.isfinite(oldv[ncoll:])):
        raise ValueError("Incomplete native boundary rows")
    endpoint = oldv[ncoll:].copy()
    # The interrupted producer wrote A but had not written B in its next
    # batch. Its in-place midpoint-parameter update occurs strictly after B.
    stop_partial=min(first_unwritten+block,m-1)
    partial = oldv[first_unwritten*n:stop_partial*n].reshape((-1,n,width))
    if np.any(partial[:,:,n:]) or not np.any(partial[:,:,:n]):
        raise ValueError("The interrupted block is not the recorded pre-B state")
    if stop_partial<m-1 and np.any(oldi[stop_partial*n:ncoll:n,2*n]):
        raise ValueError("Input rows beyond the interrupted block have already been touched")
    print('native retained boundary and partial checked',flush=True)
    src._mmap.madvise(mmap.MADV_DONTNEED)
    out=args.outdir.resolve()
    out.mkdir(exist_ok=False)
    dest=out/"all-arrays.bin"
    arr=template["arrays"]
    fd=os.open(dest,os.O_RDWR|os.O_CREAT|os.O_EXCL,0o600)
    os.ftruncate(fd,template["file_bytes"])
    hasher=[hashlib.sha256() for _ in range(3)]
    pointers=np.empty(total+1,dtype=np.int32)
    pointers[0]=0
    nnz=0

    def write(offset, array):
        payload=memoryview(array).cast("B")
        if os.pwrite(fd,payload,offset)!=len(payload):
            raise OSError("Incomplete ordinary-file write")
        return len(payload)

    def append(first, matrix, cols):
        nonlocal nnz
        values=np.ascontiguousarray(matrix.reshape(-1,width))
        if not np.all(np.isfinite(values)):
            raise FloatingPointError("Nonfinite full Jacobian")
        cols=np.ascontiguousarray(np.broadcast_to(cols,values.shape),dtype=np.int32)
        r=len(values)
        local=csr_matrix((values.ravel().copy(),cols.ravel().copy(),width*np.arange(r+1,dtype=np.int32)),
                         shape=(r,total))
        local.eliminate_zeros()
        for j,piece in enumerate((local.data,local.indices)):
            offset=arr[j]["offset"]+nnz*piece.dtype.itemsize
            write(offset,piece)
            hasher[j].update(memoryview(piece).cast("B"))
        pointers[first+1:first+r+1]=nnz+local.indptr[1:]
        nnz+=local.nnz
        os.fdatasync(fd)
        os.posix_fadvise(fd,0,0,os.POSIX_FADV_DONTNEED)
        src._mmap.madvise(mmap.MADV_DONTNEED)

    try:
        for first in range(0,m-1,block):
            stop=min(first+block,m-1)
            offset=np.arange(first,stop)[:,None]*n
            cols=np.empty((stop-first,width),dtype=np.int32)
            cols[:,:2*n]=offset+np.arange(2*n)
            cols[:,2*n:]=np.arange(n*m,total)
            native_block=oldv[first*n:stop*n].reshape((-1,n,width))
            if stop<=first_unwritten:
                if not np.all(oldi[first*n:stop*n].reshape((-1,n,width))==cols[:,None,:]):
                    raise ValueError("Stored producer interval has incomplete indices")
                values=native_block.copy()
                if first in (0,first_unwritten-block):
                    check=interval_blocks(dy,dm,dp,pm,h,first,stop,True)
                    if not np.array_equal(values,check):
                        raise ValueError(f"Native Hermite block comparison failed at {first}: {np.max(abs(values-check))}")
            else:
                values=interval_blocks(dy,dm,dp,pm,h,first,stop,False)
                if first==first_unwritten and not np.array_equal(native_block[:,:,:n],values[:,:,:n]):
                    raise ValueError("The interrupted producer A block differs")
            if first%160==0: print('compact intervals',first,flush=True)
            append(first*n,values,np.broadcast_to(cols[:,None,:],values.shape).reshape((-1,width)))
        append(ncoll,endpoint,endpoint_columns)
        write(arr[2]["offset"],pointers)
        hasher[2].update(pointers)
        os.fdatasync(fd)
    finally:
        os.close(fd)
    hashes={name:d.hexdigest() for name,d in zip(("data","indices","indptr"),hasher)}
    stats=dict(dimensions=dict(n=n,nodes=m,parameters=k),original_zero_compactions=1,
               post_original_zero_compaction_nnz=int(nnz),post_original_zero_compaction_CSR_hashes=hashes,
               compaction="One complete disjoint-row pass of scipy.sparse.csr_matrix.eliminate_zeros",
               original_intervals_copied=first_unwritten,complete_intervals_written=m-1,
               native_full_boundary_rows=n+k,reassembled_intervals=m-1-first_unwritten)
    layout=dict(arrays=[dict(field=z["field"],dtype=z["dtype"],offset=z["offset"],
                             shape=[total+1 if z["field"]=="indptr" else nnz]) for z in arr],
                file_bytes=template["file_bytes"],statistics=stats)
    manifest=out/"layout.json"
    manifest.write_text(json.dumps(layout,indent=2)+"\n")
    record=dict(actual_command=command,actual_pre_J_checkpoint=state,actual_manifest=layout,
                manifest=ref(manifest),backing_file=str(dest),input_full_derivative_pairs=paths,
                original_stage=ref(args.stage_command),retained_endpoint_source=str(native_file))
    (out/"candidate.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps(stats),flush=True)


if __name__ == "__main__":
    main()
