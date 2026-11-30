"""Record or replay the historic joint optimizer response when rebuilding d1/f834."""
import argparse
import ast
from contextlib import contextmanager
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np

ROOT = Path(__file__).resolve().parent
RECOVERY = "065ab14b3de59c50f587f42a7a90a9d25b45471797789319cb14e2bae8a446d4"
EXCHANGE = "cf826372204f05ed2508c34164deb67064671ee5219b360c29b165b827a42222"
STAGE = "verified-historic-d1-joint-controls"


def digest_file(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def array_sha(a):
    return hashlib.sha256(np.ascontiguousarray(a,dtype="<f8").tobytes()).hexdigest()


def encode(x,peak):
    x = np.asarray(x,dtype=np.float64)
    if x.ndim!=1 or len(x)>900 or not np.isfinite(x).all() or not np.isfinite(peak):
        raise ValueError("Unexpected selected optimization control")
    # Positive zeros are implicit. Preserve the sign of a negative zero.
    ix = np.flatnonzero(x.view(np.uint64))
    return dict(count=len(x),nonzero_or_negative_zero=[[int(i),float(x[i]).hex()] for i in ix],
                control_SHA256=array_sha(x),reported_linear_peak_hex=float(peak).hex())


def decode(raw,length):
    if raw["count"]!=length or length>900:
        raise ValueError("Different recorded decision dimension")
    x = np.zeros(length)
    previous = -1
    for i,h in raw["nonzero_or_negative_zero"]:
        if isinstance(i,bool) or not isinstance(i,int) or not previous<i<length:
            raise ValueError("Wrong or repeated decision index")
        x[i] = float.fromhex(h)
        if not np.isfinite(x[i]) or x[i].hex()!=h or not x.view(np.uint64)[i]:
            raise ValueError("Invalid literal decision coefficient")
        previous=i
    peak=float.fromhex(raw["reported_linear_peak_hex"])
    if not np.isfinite(peak) or array_sha(x)!=raw["control_SHA256"]:
        raise ArithmeticError("The stored optimizer response does not reproduce")
    return x,peak


def get_record(path):
    records=[]
    for line in Path(path).read_text().splitlines():
        i=line.find("{")
        if i<0:
            continue
        try:
            rec=json.loads(line[i:])
        except json.JSONDecodeError:
            continue
        if rec.get("stage")==STAGE:
            records.append(rec)
    if len(records)!=1:
        raise ValueError(("Require exactly one verified predecessor control record",len(records)))
    return records[0]


def source_for(rebuilding,replay):
    if digest_file(rebuilding.__file__)!=RECOVERY:
        raise ValueError("The original joint reconstruction source is different")
    joint=ROOT/"3f95_strong_99958_joint_schur.py"
    if digest_file(joint)!=rebuilding.OLD or digest_file(ROOT/"3f95_strong_99958_schur_exchange.py")!=EXCHANGE:
        raise ValueError("Historic joint or exchange solver source is different")
    # Retain the archived write order, sign, metadata, fixed 3/4 factor and
    # output schema verbatim. Only the acquisition of the chosen control changes.
    root=ast.parse(Path(rebuilding.__file__).read_text())
    tails=[node.value for node in ast.walk(root) if isinstance(node,ast.Constant)
           and isinstance(node.value,str) and node.value.startswith('    mode="joint"\n')]
    if len(tails)!=1:
        raise ValueError("The frozen reconstruction tail is ambiguous")
    call="    x,pk=exch.search(sets,mode,base,nc,sp,mo,np.zeros(nd),say)"
    if tails[0].count(call)!=1:
        raise ValueError("The frozen joint response site is different")
    tail=tails[0].replace(call,"    x,pk=selected(ids,ds,labels,L,cap,sp,mo,nc,nd,lambda: exch.search(sets,mode,base,nc,sp,mo,np.zeros(nd),say))")
    text=joint.read_text()
    marker="    def design(t,u):" if replay else '    for mode in ("chart","joint"):'
    if text.count(marker)!=1:
        raise ValueError("The frozen direction or search boundary is ambiguous")
    return compile(text[:text.index(marker)]+tail,str(joint),"exec"),joint


def recover(rebuilding,inputs,out,record,emit):
    p,c=out.with_suffix(".physical.npz"),out.with_suffix(".chart.npz")
    if digest_file(inputs[-1])!=rebuilding.W96:
        raise ValueError("The actual W96 parent is different")
    if p.exists() and c.exists() and (digest_file(p),digest_file(c))==(rebuilding.D1,rebuilding.F8):
        emit("existing-verified-historic-d1-pair",physical=rebuilding.D1,chart=rebuilding.F8)
        return p,c
    if p.exists() or c.exists():
        raise FileExistsError("An unmatched predecessor file exists")
    code,joint=source_for(rebuilding,record is not None)
    captured={}
    def select(ids,ds,labels,L,cap,sp,mo,nc,nd,solve):
        basis=dict(inputs=list(ids),joint_source=rebuilding.OLD,exchange_source=EXCHANGE,recovery_source=RECOVERY,
                   spans=int(sp),modes=int(mo),chart_count=int(nc),total=int(nd),length=float(L).hex(),
                   support=float(cap).hex(),physical_columns_shape=list(ds.shape),
                   physical_columns_SHA256=array_sha(ds),
                   physical_column_definitions=[[a,float(b).hex(),float(c).hex()] for a,b,c in labels],
                   applied_fraction_hex=(.75).hex())
        if record is None:
            x,peak=solve()
            packet=encode(x,peak)
            if len(x)!=nd or array_sha(decode(packet,nd)[0])!=array_sha(x):
                raise ArithmeticError("The computed and recorded control differ")
        else:
            if record["physical"]!=rebuilding.D1 or record["chart"]!=rebuilding.F8:
                raise ValueError("The requested control record belongs to a different position or chart")
            if record["basis"]!=basis:
                # Only a genuine changed numerical direction basis can enter
                # the independently qualified physical fallback of the caller.
                prev=dict(record["basis"])
                old=prev.pop("physical_columns_SHA256",None)
                new=dict(basis)
                new.pop("physical_columns_SHA256")
                if prev!=new or not isinstance(old,str) or len(old)!=64:
                    raise ValueError("The joint control record has a different source or layout")
                raise ArithmeticError(("Actual selected joint identities differ",old,basis["physical_columns_SHA256"]))
            packet=record["control"]
            x,peak=decode(packet,nd)
        captured.update(basis=basis,control=packet)
        return x,peak
    env={"__file__":str(joint),"__name__":"_historic_joint_control","selected":select}
    exec(code,env)
    opt=SimpleNamespace(**dict(zip(("collar","port","frozen","seed","core","overlay"),inputs)),
                        out=out,spans=20,modes=16,exchange=True)
    env["run"](opt)
    if (digest_file(p),digest_file(c))!=(rebuilding.D1,rebuilding.F8):
        raise ArithmeticError(("Actual selected joint identities differ",digest_file(p),digest_file(c)))
    if not captured:
        raise ArithmeticError("The actual joint did not use an optimizer control")
    emit(STAGE,physical=rebuilding.D1,chart=rebuilding.F8,mode="replay" if record else "record",
         adapter=digest_file(__file__),**captured)
    return p,c


@contextmanager
def attach(solver,record):
    canon=solver.prod.canon
    original=canon.mod
    def load(name):
        obj=original(name)
        if name!="3f95_strong_99958_resume_joint":
            return obj
        return SimpleNamespace(recover=lambda paths,path:recover(obj,paths,path,record,solver.emit))
    canon.mod=load
    try:
        yield
    finally:
        canon.mod=original


def load_solver():
    path=ROOT/"3f95_strong_99958_sobolev_continuation.py"
    sp=importlib.util.spec_from_file_location("joint_control_sobolev",path)
    solver=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(solver)
    return solver


def fixture(solver):
    mod=solver.prod.canon.mod("3f95_strong_99958_resume_joint")
    for use in (False,True):
        code,joint=source_for(mod,use)
        env={"__name__":"_joint_short_test","__file__":str(joint),"selected":None}
        exec(code,env)
        assert callable(env["run"])
    x=np.array([0.,-0.,1.,-1.,np.nextafter(0.,1.),np.pi])
    enc=encode(x,.00031)
    y,p=decode(json.loads(json.dumps(enc)),len(x))
    if array_sha(y)!=array_sha(x) or p!=.00031:
        raise AssertionError("The short control roundtrip failed")
    return dict(two_scientific_entrypoints_compiled=True,exact_binary_controls=len(x),negative_zero=True)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode",choices=("record","replay","fixture"))
    ap.add_argument("--control-log",type=Path)
    # Separate the validated adapter flags from the unchanged production CLI.
    args=sys.argv[1:]
    split=args.index("--") if "--" in args else len(args)
    o=ap.parse_args(args[:split])
    downstream=args[split+1:]
    solver=load_solver()
    if o.mode=="fixture":
        print(json.dumps(fixture(solver)),flush=True)
        return
    if not downstream or downstream[0]!="production" or (o.mode=="replay")!=(o.control_log is not None):
        ap.error("Use record -- production ... or replay --control-log ORIGINAL_LOG -- production ...")
    record=get_record(o.control_log) if o.mode=="replay" else None
    path=Path(solver.__file__)
    arm=ast.parse(path.read_text()).body[-1]
    if not isinstance(arm,ast.If) or ast.unparse(arm.test)!="__name__ == '__main__'":
        raise ValueError("The production CLI parser changed")
    scope=dict(solver.__dict__,__name__="__main__")
    sys.argv=[str(path),*downstream]
    with attach(solver,record):
        exec(compile(ast.Module(body=arm.body,type_ignores=[]),str(path),"exec"),scope)


if __name__=="__main__":
    main()
