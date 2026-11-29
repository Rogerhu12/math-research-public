#!/usr/bin/env python3
"""Run the original adaptive BVP with bounded storage for its complete Jacobian and QR."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import resource
import sys
import time

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "2"
import numpy as np
import resume_f9f458c8_stream_qr as stream
from resume_f9f458c8_stream_qr import DiskQR, PagedCSR, sha
from scipy.integrate import _bvp
from scipy.sparse import csr_matrix


def dump(path, record):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(record, indent=2, allow_nan=False)+"\n")
    temp.replace(path)


def full_operator(folder, x, h, y, p, middle, jac, bc_jac):
    """Assemble each original Hermite row, in order, using its complete analytic derivatives."""
    n, m = y.shape
    k = len(p)
    total, width = n*m+k, 2*n+k
    offsets = [0, total*width*8, total*width*12]
    length = offsets[2] + (total+1)*4
    path = folder/"all-arrays.bin"
    descriptor = os.open(path, os.O_WRONLY|os.O_EXCL|os.O_CREAT, 0o600)
    os.ftruncate(descriptor, length)
    digests = [hashlib.sha256() for _ in range(3)]
    pointer = np.zeros(total+1, dtype=np.int32)
    nnz = 0
    middle_x = x[:-1] + .5*h
    identity = np.eye(n)

    def write(offset, array):
        payload = memoryview(np.ascontiguousarray(array)).cast("B")
        if os.pwrite(descriptor, payload, offset) != len(payload):
            raise OSError("Short Jacobian write")

    def append(first, values, columns):
        nonlocal nnz
        values = np.ascontiguousarray(values).reshape(-1,width)
        if not np.isfinite(values).all():
            raise FloatingPointError("Nonfinite full Hermite Jacobian")
        columns = np.ascontiguousarray(np.broadcast_to(columns, values.shape),dtype=np.int32)
        rows = len(values)
        chunk = csr_matrix((values.ravel(), columns.ravel().copy(),
                            width*np.arange(rows+1,dtype=np.int32)), shape=(rows,total))
        chunk.eliminate_zeros()
        for i, data in enumerate((chunk.data,chunk.indices)):
            write(offsets[i]+nnz*data.itemsize,data)
            digests[i].update(data)
        pointer[first+1:first+rows+1] = nnz+chunk.indptr[1:]
        nnz += chunk.nnz
        os.fdatasync(descriptor)
        os.posix_fadvise(descriptor,0,0,os.POSIX_FADV_DONTNEED)

    def derivative(points, fields, first, stop):
        state, pars = jac(points[first:stop],fields[:,first:stop],p)
        return tuple(np.ascontiguousarray(a.transpose(2,0,1)) for a in (state,pars))

    try:
        current = derivative(x,y,0,min(8,m))
        for first in range(0,m-1,8):
            stop = min(first+8,m-1)
            if stop==first+8:
                following = derivative(x,y,stop,min(stop+8,m))
                nodal, pars = (np.concatenate((a,b[:1])) for a,b in zip(current,following))
                current = following
            else:
                nodal, pars = current
            mid, midp = derivative(middle_x,middle,first,stop)
            step = h[first:stop,None,None]
            left, right = np.empty_like(mid), np.empty_like(mid)
            left[:] = -identity
            left -= step/6*(nodal[:-1]+2*mid)
            left -= step**2/12*_bvp.stacked_matmul(mid,nodal[:-1])
            right[:] = identity
            right -= step/6*(nodal[1:]+2*mid)
            right += step**2/12*_bvp.stacked_matmul(mid,nodal[1:])
            midp += .125*step*_bvp.stacked_matmul(mid,pars[:-1]-pars[1:])
            control = -step/6*(pars[:-1]+pars[1:]+4*midp)
            values = np.concatenate((left,right,control),axis=2)
            cols = np.empty((stop-first,width), dtype=np.int32)
            cols[:,:2*n] = np.arange(first,stop)[:,None]*n+np.arange(2*n)
            cols[:,2*n:] = np.arange(n*m,total)
            append(first*n,values,np.broadcast_to(cols[:,None,:],values.shape).reshape(-1,width))
        derivatives = bc_jac(y[:,0],y[:,-1],p)
        endpoint = np.hstack(derivatives)
        append((m-1)*n, endpoint, np.r_[np.arange(n),np.arange((m-1)*n,total)])
        write(offsets[2],pointer)
        digests[2].update(pointer)
        os.fdatasync(descriptor)
    finally:
        os.close(descriptor)
    names = ("data","indices","indptr")
    hashes = {name:d.hexdigest() for name,d in zip(names,digests)}
    stats = dict(dimensions=dict(n=n,nodes=m,parameters=k),original_zero_compactions=1,
                 post_original_zero_compaction_nnz=nnz,post_original_zero_compaction_CSR_hashes=hashes)
    arrays = [dict(field=name,shape=[total+1 if i==2 else nnz],dtype="<f8" if i==0 else "<i4",
                   offset=offsets[i]) for i,name in enumerate(names)]
    manifest = dict(arrays=arrays, file_bytes=length, statistics=stats)
    layout = folder/"layout.json"
    dump(layout,manifest)
    return dict(actual_manifest=manifest,manifest=dict(path=str(layout),sha256=sha(layout)),
                backing_file=str(path))


class CompactQR(DiskQR):
    """Retain all solve records and discard each intermediate lower block after its parent commits."""
    def __init__(self, matrix, folder):
        full_save = stream.save_record
        self.consumed_lowers = []
        def store(path, **arrays):
            full_save(path.with_suffix(".lower.npz"),bottom=arrays.pop("bottom"))
            full_save(path,**arrays)
            for used in self.consumed_lowers:
                used.unlink()
            self.consumed_lowers.clear()
        stream.save_record = store
        try:
            super().__init__(matrix,folder)
        finally:
            stream.save_record = full_save

    def edge(self,key):
        lo,hi,path = key
        if path is None:
            return super().edge(key)
        lower = path.with_suffix(".lower.npz")
        with np.load(lower) as data:
            block = data["bottom"]
        if lo!=0 or hi!=self.m-1:
            self.consumed_lowers.append(lower)
        n=self.n
        return block[:,:n],block[:,n:2*n],block[:,2*n:]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("stage_command","initial","outdir"):
        p.add_argument(key,type=Path)
    p.add_argument("--target-lambda",type=float)
    args = p.parse_args()
    stage = json.loads(args.stage_command.read_text())
    command = stage["command"]
    opt = lambda flag:command[command.index("--"+flag)+1]
    original = Path(opt("core-module")).resolve().parents[1]
    design = original/"resume_20261128/design"
    sys.path[:0] = [str(design),str(original/"resume_20261128/analytic"),str(original/"resume_m3")]
    import prefix_resource_driver_v5 as base
    import accepted_newton_nodal_checkpoint as checkpoint
    from material_core_integral_row_batches import install as integrals
    from material_support_dead_array_release import install as release
    work = args.outdir.resolve()
    work.mkdir(exist_ok=False)
    field = work/"original-prefix"
    start = time.monotonic()
    def event(name, **data):
        with (work/"linear-events.jsonl").open("a") as out:
            out.write(json.dumps(dict(event=name,elapsed=time.monotonic()-start,**data),allow_nan=False)+"\n")
    cfg = json.loads(Path(opt("core-config")).read_text())
    if args.target_lambda is not None:
        if not 0 < args.target_lambda <= 1:
            raise ValueError("Expected 0 < lambda <= 1")
        cfg["homotopy"] = args.target_lambda
    core = work/"core-config.json"
    dump(core,cfg)
    source = args.initial.resolve()
    with np.load(source) as data:
        scales = data["pscale"].copy()
    keys = ("source-topic","short-bridge","profile","chart","port","core-module","amplitude",
            "warp-reference","modes","angular","audit-angular","nodes","max-nodes","tol","bc-tol","physical-bc-tol")
    options = [arg for k in keys for arg in ("--"+k,opt(k))]
    options += ["--core-config",str(core),"--raw-restart",str(source),"--outdir",str(field)]
    sources={str(q):sha(q) for q in (Path(__file__).resolve(),args.stage_command.resolve(),source,core)}
    dump(work/"inputs.json",dict(stage=str(args.stage_command.resolve()),options=options,sources=sources))
    index = 0
    previous = None
    def prepare(n, m, k, fun, bc, fun_jac, bc_jac, x, h):
        def collocation(y,p):
            return _bvp.collocation_fun(fun,y,p,x,h)
        def jac(y,p,ym,f,fm,br):
            nonlocal index,previous
            if previous is not None:
                for pair in (previous/"qr").glob("pair-?????-?????*.npz"):
                    pair.unlink()
                (previous/"all-arrays.bin").unlink()
            index += 1
            folder = work/f"linear-{index:03d}"
            folder.mkdir()
            event("assembling",number=index,nodes=m)
            result = full_operator(folder,x,h,y,p,ym,fun_jac,bc_jac)
            point = json.loads((field/"latest-unaccepted-nodal-checkpoint.json").read_text())
            result.update(actual_pre_J_checkpoint=dict(path=str(field/point["file"]),sha256=point["sha256"]),
                          actual_command=options)
            dump(folder/"candidate.json",result)
            event("assembled",number=index,statistics=result["actual_manifest"]["statistics"])
            previous = folder
            return result
        return collocation,jac

    saved_prepare = _bvp.prepare_sys
    _bvp.prepare_sys = prepare
    original_load = base.previous.load_module
    portable = original/"resume_m3/portable_prefix_continue.py"
    def loader(name, path):
        module = original_load(name,path)
        if Path(path).resolve()!=portable:
            return module
        load_source = module.module
        def source_module(label,file):
            value = load_source(label,file)
            if Path(file).name=="material_support_factory.py":
                material = sys.modules[value.MaterialFlattenedSupportCore.__module__]
                integrals(material)
                release(material)
            return value
        module.module = source_module
        original_solve = module.solve_bvp
        def solve(fun,bc,x,y,p,**kwargs):
            import f6curve_domain_newton as domain
            old_factor = domain.splu
            def factor(candidate):
                matrix = PagedCSR(candidate)
                obj = CompactQR(matrix,previous/"qr")
                event("factor_return",number=index,matrix_infinity=obj.matrix_inf,
                      complete_pairs=obj.stats["complete_pairs"],rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
                return obj
            stats, restore = checkpoint.install(domain,field,scales,sources)
            domain.splu = factor
            try:
                return original_solve(fun,bc,x,y,p,**kwargs)
            finally:
                domain.splu = old_factor
                restore()
                dump(work/"accepted-steps.json",stats)
        module.solve_bvp = solve
        return module
    base.previous.load_module = loader
    try:
        sys.argv = [str(design/"prefix_resource_driver_v5.py"),"--rhs-block",opt("rhs-block"),*options]
        base.main()
    finally:
        _bvp.prepare_sys = saved_prepare
        base.previous.load_module = original_load


if __name__=="__main__":
    main()
