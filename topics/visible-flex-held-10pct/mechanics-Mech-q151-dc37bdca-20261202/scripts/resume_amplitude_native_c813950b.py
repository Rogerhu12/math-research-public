"""Resume original-span correction from hashed fixed-C checkpoints without a compact solve."""
import argparse
import ctypes
import fcntl
import gc
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def read(path):
    return json.loads(path.read_text())


def verify(path, expected):
    if not path.is_file() or digest(path)!=expected:
        raise ValueError(f"Missing or mismatched hash: {path}")


def compact_file(states, record):
    entry = record["state"]
    path = states/entry["file"]
    for p in (path,path.with_name(path.stem+"_solver.npy")):
        if p.is_file() and digest(p)==entry["sha256"]:
            return p
    raise ValueError(f"Compact checkpoint missing: {path}")


def publish(source,dest,expected):
    verify(source,expected)
    if dest.is_file() and digest(dest)==expected:
        return
    tmp = dest.with_name(dest.name+".native-merge-tmp")
    shutil.copyfile(source,tmp)
    verify(tmp,expected)
    os.replace(tmp,dest)


def trim():
    gc.collect()
    fn = getattr(ctypes.CDLL(None),"malloc_trim",None)
    if fn is not None:
        fn(0)


def lifetime_core(seed, active):
    """Check that the active constructor differs only in disposable CSR lifetimes."""
    text=seed.read_text()
    text=text.replace("        mats = _design(b, jets, enrich, scale)\n",
                      "        mats = _design(b, jets, enrich, scale)\n        del b, enrich\n",1)
    old=("        self.J = sparse.vstack(mats[1:], format='csr')[perm]\n"
         "        self.n = self.J.shape[1]\n        del b, enrich\n")
    new=("        stacked = sparse.vstack(mats[1:], format='csr')\n"
         "        del mats[1:]\n        self.J = stacked[perm]\n        del stacked, perm\n"
         "        self.n = self.J.shape[1]\n")
    if old not in text or active.read_text()!=text.replace(old,new,1):
        raise ValueError("Active shell core has changes besides the audited CSR lifetime patch")


def csr_hash(matrix):
    obj=hashlib.sha256()
    obj.update(str(matrix.shape).encode("ascii"))
    for values in (matrix.indptr,matrix.indices,matrix.data):
        obj.update(values.dtype.str.encode("ascii"))
        obj.update(memoryview(values).cast("B"))
    return obj.hexdigest()


def offload_compact(model,parts):
    """Release compact CSR between Newton tangents and final compact diagnostics."""
    from scipy import sparse
    J=model.J
    hash_=csr_hash(J)
    path=parts/("compact-J-"+hash_+".npz")
    tmp=parts/"compact-J-writing.npz"
    sparse.save_npz(tmp,J,compressed=True)
    os.replace(tmp,path)
    nbytes=sum(a.nbytes for a in (J.data,J.indices,J.indptr))
    del J
    model.J=None
    trim()
    def scoped(method):
        def call(*args,**kwargs):
            if model.J is not None:
                return method(*args,**kwargs)
            current=sparse.load_npz(path)
            if csr_hash(current)!=hash_:
                raise ValueError("Offloaded compact CSR changed")
            model.J=current
            try:
                return method(*args,**kwargs)
            finally:
                model.J=None
                del current
                trim()
        return call
    model.hessian=scoped(model.hessian)
    model.record=scoped(model.record)
    return dict(csr_sha256=hash_,csr_nbytes=nbytes,compressed_bytes=path.stat().st_size,
                stored_as=path.name)


def inspect_part(part, original):
    p = part/"receipt.json"
    if not p.is_file():
        return {}
    doc = read(p)
    if doc.get("status")!="complete_original_span_correction_and_inertia":
        return {}
    rows = {}
    for r in doc["records"]:
        key = r["solver_state_before_native_polish"]["sha256"]
        if key not in original:
            raise ValueError("Foreign native checkpoint in staged receipt")
        for entry in (r["state"],r["solver_state_before_native_polish"]):
            verify(part/"states"/entry["file"],entry["sha256"])
        if r["state"]["sha256"]!=r["native_polish"]["state_sha256"] or r["state"]["sha256"]!=r["native_readback"]["state_sha256"]:
            raise ValueError("Staged native result does not match coefficients")
        rows[key]=(part,r)
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("frozen","cache","out","states","parts"):
        p.add_argument("--"+key,required=True,type=Path)
    p.add_argument("--receipts",type=Path,nargs="+",required=True)
    p.add_argument("--chunk-size",type=int,default=1)
    p.add_argument("--low-memory-core",type=Path,help="Audited disposable-CSR constructor patch")
    p.add_argument("--native-source-commit",help="Commit containing this launcher and the effective core")
    p.add_argument("--priority",nargs="*",type=float,default=[1.,.6,0.,.5,.4])
    p.add_argument("--max-chunks",type=int)
    p.add_argument("--check-only",action="store_true")
    a=p.parse_args()
    if a.chunk_size<1 or (a.max_chunks is not None and a.max_chunks<1):
        raise ValueError("Use positive chunk counts")
    a.parts.mkdir(parents=True,exist_ok=True)
    lock=(a.parts/"resume.lock").open("a")
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    sys.path.insert(0,str((a.frozen/"scripts").resolve()))
    active=a.low_memory_core or (a.frozen/"scripts"/"amplitude_free_spline.py")
    if a.low_memory_core:
        lifetime_core(a.frozen/"scripts"/"amplitude_free_spline.py",active)
        spec=importlib.util.spec_from_file_location("amplitude_free_spline",active)
        mod=importlib.util.module_from_spec(spec)
        sys.modules[spec.name]=mod
        spec.loader.exec_module(mod)
    from run_amplitude import FreeShell,finalize,write
    import numpy as np
    model=None
    signatures=None
    verified=False
    offload=None
    done_count=0
    for receipt_path in a.receipts:
        doc=read(receipt_path)
        if doc["branch"]!="fixed" or doc.get("mesh",{}).get("frame")!="polar_caps":
            raise ValueError("This launcher requires fixed-C polar-caps receipts")
        seed_hashes=doc.get("compact_seed_script_sha256",doc["script_sha256"])
        for name,h in seed_hashes.items():
            verify(a.frozen/name,h)
        for name,h in doc["parameter_sha256"].items():
            verify(a.frozen/"parameters"/name,h)
        if not verified:
            for name,h in doc["input_sha256"].items():
                verify(a.cache/name,h)
            verified=True
        mesh,cfg=doc["mesh"],doc["parameters"]
        signature=(doc["size"],doc["h_mm"],mesh,doc["input_sha256"],seed_hashes,doc["parameter_sha256"])
        if signatures is not None and signature!=signatures:
            raise ValueError("Use one saved model and frozen input set per process")
        signatures=signature
        if doc.get("status")=="complete_original_span_correction_and_inertia":
            for r in doc["records"]:
                verify(a.states/r["state"]["file"],r["state"]["sha256"])
                if r["state"]["sha256"]!=r["native_readback"]["state_sha256"] or r["state"]["sha256"]!=r["native_polish"]["state_sha256"]:
                    raise ValueError("Final receipt and native state provenance differ")
            print(f"Already native-finalized {receipt_path.name}",flush=True)
            continue
        if doc.get("status")!="complete_solver_grid" or not cfg.get("native_polish") or not cfg.get("check_stability"):
            raise ValueError("Require complete compact continuation and active native/stability checks")
        originals={r["state"]["sha256"]:r for r in doc["records"]}
        actual_hashes=dict(seed_hashes)
        actual_hashes["scripts/amplitude_free_spline.py"]=digest(active)
        actual_hashes["scripts/"+Path(__file__).name]=digest(Path(__file__))
        provenance=dict(compact_seed_source_commit=doc["source_commit"],compact_seed_script_sha256=seed_hashes,
            source_commit=a.native_source_commit or "uncommitted-composite-with-explicit-file-hashes",
            script_sha256=actual_hashes,
            native_execution_source=dict(unchanged_dependencies_source_commit=doc["source_commit"],
                effective_file_sha256=actual_hashes,constructor_lifetime_patch=bool(a.low_memory_core),
                compact_csr_storage="lossless compressed CSR; SHA verified on every reload",
                launcher_sha256=digest(Path(__file__))))
        if len(originals)!=len(doc["records"]):
            raise ValueError("Duplicate coefficient hashes in one fixed-amplitude lane")
        for r in originals.values():
            compact_file(a.states,r)
            if not r["converged"] or not r["stable_fixed_C"]:
                raise ValueError("Unresolved compact state must be handled separately")
        folder=a.parts/receipt_path.stem
        folder.mkdir(exist_ok=True)
        completed={}
        for part in sorted(folder.glob("part-*")):
            completed.update(inspect_part(part,originals))
        rank={round(v,12):i for i,v in enumerate(a.priority)}
        pending=sorted((r for h,r in originals.items() if h not in completed),
                       key=lambda r:rank.get(round(r["fraction"],12),len(rank)))
        print(json.dumps(dict(event="resume_native",receipt=receipt_path.name,compact=len(originals),
              staged=len(completed),pending=len(pending),chunk=a.chunk_size)),flush=True)
        if a.check_only:
            continue
        for index in range(0,len(pending),a.chunk_size):
            if a.max_chunks is not None and done_count>=a.max_chunks:
                break
            if model is None:
                model=FreeShell(a.cache,doc["size"],doc["h_mm"],mesh["n_meridian"],mesh["n_angular"],
                    **{k:mesh[k] for k in ("quad","source_stride","split_source","radial_refine",
                         "family_order","frame","gauge_n_angle","control_n_angle") if k in mesh})
                # Position bases are used only by the full-area gauge's record path.
                # Keep the compact differential map for Newton corrections and H0.
                del model.position_basis
                offload=offload_compact(model,a.parts)
                trim()
                print(json.dumps(dict(event="compact_csr_offloaded",**offload)),flush=True)
            rr=pending[index:index+a.chunk_size]
            id_="-".join(r["state"]["sha256"] for r in rr)
            part=folder/("part-"+hashlib.sha256(id_.encode()).hexdigest()[:20])
            coeffs=part/"states"
            coeffs.mkdir(parents=True,exist_ok=True)
            xs=[]
            for r in rr:
                src=compact_file(a.states,r)
                dest=coeffs/r["state"]["file"]
                # finalize writes through this pathname; a hard link would modify the original.
                shutil.copyfile(src,dest)
                x=np.load(dest,allow_pickle=False)
                if x.shape!=(model.n,) or not np.isfinite(x).all():
                    raise ValueError("Invalid coefficient array")
                xs.append(x)
            controls=[dict(kind="fixed",alpha_deg=r["alpha_deg"],fraction=r["fraction"]) for r in rr]
            receipt=part/"receipt.json"
            staged=dict(doc,records=rr,native_resume_parent_receipt=receipt_path.name,
                        native_resume_parent_sha256=digest(receipt_path),compact_csr_offload=offload)
            staged.update(provenance)
            write(receipt,staged)
            case=dict(id=doc["case_id"],size=doc["size"],h_mm=doc["h_mm"])
            print(json.dumps(dict(event="native_part_start",fractions=[r["fraction"] for r in rr],
                                  part=str(part))),flush=True)
            finalize(model,xs,controls,[(receipt,list(range(len(rr))))],case,mesh,cfg,
                     part,coeffs,a.cache,"fixed")
            completed.update(inspect_part(part,originals))
            if any(r["state"]["sha256"] not in completed for r in rr):
                raise RuntimeError("Partial native chunk")
            done_count+=1
            trim()
            print(json.dumps(dict(event="native_part_complete",completed=len(completed),
                                  total=len(originals),part=str(part))),flush=True)
        if len(completed)==len(originals):
            final=[]
            origins={}
            for r in doc["records"]:
                part,native=completed[r["state"]["sha256"]]
                if part.name not in origins:
                    part_doc=read(part/"receipt.json")
                    if (part_doc["input_sha256"]!=doc["input_sha256"] or part_doc["parameters"]!=cfg or
                            part_doc["mesh"]!=mesh or part_doc["compact_seed_script_sha256"]!=seed_hashes):
                        raise ValueError("Staged native checkpoint has a mismatched seed model")
                    origins[part.name]=dict(receipt_sha256=digest(part/"receipt.json"),
                        source_commit=part_doc["source_commit"],script_sha256=part_doc["script_sha256"])
                for entry in (native["solver_state_before_native_polish"],native["state"]):
                    publish(part/"states"/entry["file"],a.states/entry["file"],entry["sha256"])
                native["native_resume_part"]=part.name
                final.append(native)
            doc.update(records=final,native_polish_applied_after_compact_continuation=True,
                       status="complete_original_span_correction_and_inertia",
                       native_resume_launcher_sha256=digest(Path(__file__)))
            doc.update(provenance)
            doc["native_part_sources"]=origins
            write(receipt_path,doc)
            print(f"Published {receipt_path.name}",flush=True)
        if a.max_chunks is not None and done_count>=a.max_chunks:
            break


if __name__=="__main__":
    main()

