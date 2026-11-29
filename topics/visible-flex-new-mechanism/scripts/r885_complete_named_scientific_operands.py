"""Atomic named scientific operands. Every reduction can be resumed from its literal arrays."""
import hashlib,json,os
from pathlib import Path
from time import monotonic_ns
import numpy as np


def raw(x):
    return json.dumps(x,separators=(",",":"),sort_keys=True,allow_nan=False).encode("utf8")


def sha(x):return hashlib.sha256(x).hexdigest()


def aid(x):
    a=np.ascontiguousarray(x)
    return [str(a.dtype),list(a.shape),sha(a.tobytes())]


def put(path,v):
    tmp=path.with_suffix(".tmp")
    tmp.write_bytes(raw(v)+b"\n");os.replace(tmp,path)


class Pause(Exception):pass


def pack(obj,arrays):
    if isinstance(obj,np.ndarray):
        key="array_"+str(len(arrays));arrays[key]=obj
        return {"npz_array":key}
    if isinstance(obj,np.generic):return obj.item()
    if isinstance(obj,dict):return {k:pack(v,arrays) for k,v in obj.items()}
    if isinstance(obj,(tuple,list)):return [pack(v,arrays) for v in obj]
    return obj


def unpack(obj,archive):
    if isinstance(obj,dict):
        if set(obj)=={"npz_array"}:return archive[obj["npz_array"]]
        return {k:unpack(v,archive) for k,v in obj.items()}
    if isinstance(obj,list):return [unpack(v,archive) for v in obj]
    return obj


class Book:
    def __init__(self,root,identity,seconds):
        self.root=root;self.identity=identity;self.end=monotonic_ns()+int(seconds*1e9)
        self.units=root/"units";self.units.mkdir(exist_ok=True,parents=True)
        self.fees=root/"cost.jsonl";self.new=0;self.old=0;self.ns=0;self.io=0;self.next=None
    def unit(self,kind,key,call):
        token=sha(raw([self.identity,kind,key]));path=self.units/(token+".npz")
        stamp=monotonic_ns()
        if path.exists():
            with np.load(path,allow_pickle=False) as z:
                meta=json.loads(z["meta"].tobytes())
                if meta["id"]!=token or meta["identity"]!=self.identity:raise ValueError("different operand")
                failed=meta.get("failure")
                out=None if failed else unpack(meta["value"],z)
            self.io+=monotonic_ns()-stamp;self.old+=1
            if failed:raise ValueError(failed)
            return out
        self.next=[kind,key]
        if stamp>=self.end:raise Pause
        err=None
        try:out=call()
        except (ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as exc:
            err=type(exc).__name__+": "+str(exc);out=None
        elapsed=monotonic_ns()-stamp
        self.ns+=elapsed;self.new+=1;stamp=monotonic_ns()
        arrays={};meta=dict(id=token,identity=self.identity,kind=kind,key=key,scientific_ns=elapsed)
        if err:meta["failure"]=err
        else:meta["value"]=pack(out,arrays)
        arrays["meta"]=np.frombuffer(raw(meta),dtype="u1")
        tmp=path.with_suffix(".partial")
        with tmp.open("wb") as f:np.savez_compressed(f,**arrays)
        os.replace(tmp,path)
        with self.fees.open("ab") as f:f.write(raw([token,kind,elapsed,err])+b"\n")
        self.io+=monotonic_ns()-stamp;self.next=None
        if err:raise ValueError(err)
        return out
