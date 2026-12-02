"""Recover a previously hashed G4 polar-cap coordinate grid across CPU math libraries.

Every admitted axis must reproduce the archived full SHA-256. The scanned
expressions supply candidate floating point realizations of the same cap law;
the archived hashes determine which realization can be used.
"""
import base64
import copy
import ctypes
import hashlib
from itertools import product
import math

import numpy as np
from scipy.optimize import brentq

from amplitude_free_spline import _arc
from amplitude_native_quadrature import _augment, _gauss
from q151_ritz import DC, HALF, R


def digest(x):
    return hashlib.sha256(np.ascontiguousarray(x,dtype="<f8").tobytes()).hexdigest()


def pack(plan):
    q,w=plan.radial["cap"]
    axes={"q":q,"w":w,"peak_q":plan.peak_q["cap"]}
    return dict(format="little endian float64 / base64",axes={
        name:dict(count=len(v),sha256=digest(v),data=base64.b64encode(
            np.ascontiguousarray(v,dtype="<f8").tobytes()).decode("ascii"))
        for name,v in axes.items()})


def from_pack(witness):
    axes=[]
    if witness.get("format")!="little endian float64 / base64":
        raise ValueError("Invalid cap-axis format")
    for key in ("q","w","peak_q"):
        v=witness["axes"][key]
        if not 1<=v["count"]<=2000:
            raise ValueError("Invalid archived cap-axis length")
        raw=base64.b64decode(v["data"],validate=True)
        if len(raw)!=8*v["count"] or hashlib.sha256(raw).hexdigest()!=v["sha256"]:
            raise ValueError("Invalid cap-axis binary digest")
        axes.append(np.frombuffer(raw,dtype="<f8").copy())
    return axes


def near_equal(first,second):
    first=np.asarray(first);second=np.asarray(second)
    if first.shape!=second.shape or np.any(first<=0) or np.any(second<=0):
        return None
    return int(np.max(abs(first.view(np.int64)-second.view(np.int64))))


def admit(plan,archived,axes):
    q,w,peak=axes
    if ([digest(q),digest(w),digest(peak)]!=[archived["positive_axis_sha256"]["cap_q"],
            archived["positive_axis_sha256"]["cap_wq"],archived["peak_axis_sha256"]["cap_q"]]):
        return None
    restored=copy.copy(plan)
    restored.radial=dict(plan.radial,cap=(q,w));restored.peak_q=dict(plan.peak_q,cap=peak)
    restored._metadata=restored._make_metadata()
    meta=restored.metadata()
    if (meta["positive_axis_sha256"]!=archived["positive_axis_sha256"]
            or meta["peak_axis_sha256"]!=archived["peak_axis_sha256"]
            or meta["integration_sha256"]!=archived["integration_sha256"]
            or meta["peak_rule_sha256"]!=archived["peak_rule_sha256"]):
        raise ValueError("The combined restored rule still differs from the archived axes")
    return restored


def powers():
    t=np.linspace(-9.,-5.,17)
    libc=ctypes.CDLL(None)
    entries=[("numpy_geomspace",np.geomspace(1e-9,1e-5,17)),
             ("numpy_power",np.power(10.,t)),
             ("numpy_scalar",np.array([np.power(10.,a) for a in t])),
             ("math_pow",np.array([math.pow(10.,a) for a in t])),
             ("extended_power",np.power(np.longdouble(10),t.astype(np.longdouble)).astype(float))]
    if hasattr(libc,"exp10"):
        fn=libc.exp10;fn.argtypes=[ctypes.c_double];fn.restype=ctypes.c_double
        entries.append(("libm_exp10",np.array([fn(float(a)) for a in t])))
    # SIMDised power may dispatch differently on prefix, bulk and scalar tail.
    entries.extend((f"numpy_prefix_{shift}",np.power(10.,np.r_[np.zeros(shift),t])[-len(t):])
                   for shift in range(1,9))
    entries.extend((f"numpy_suffix_{shift}",np.power(10.,np.r_[t,np.zeros(shift)])[:len(t)])
                   for shift in range(1,9))
    seen=set()
    for name,v in entries:
        v=v.copy();v[0]=1e-9;v[-1]=1e-5
        sig=digest(v)
        if sig not in seen:
            seen.add(sig);yield name,v


def ulps(value,count):
    bits=int(np.float64(value).view(np.int64))
    offsets=[0]+[s*d for d in range(1,count+1) for s in (-1,1)]
    return [(off,np.int64(bits+off).view(np.float64)) for off in offsets]


def restore(plan,archived,witness=None,root_ulps=6):
    meta=plan.metadata()
    local=[*plan.radial["cap"],plan.peak_q["cap"]]
    direct=admit(plan,archived,local)
    if direct is not None:
        return direct,dict(method="direct",candidate_count=1,local_max_ulp=[0,0,0])
    if plan.config!=archived["rule"] or plan.order!=4 or plan.config.get("radial_common_n")!=48:
        raise ValueError("The archived and requested physical rules differ")
    for group,ignore in (("positive_axis_sha256",{"cap_q","cap_wq"}),("peak_axis_sha256",{"cap_q"})):
        for k in set(meta[group])-ignore:
            if meta[group][k]!=archived[group][k]:
                raise ValueError("A non-cap axis differs: "+k)
    def result(axes,source,count):
        same=admit(plan,archived,axes)
        if same is None:
            return None
        return same,dict(method=source,candidate_count=count,
                         local_max_ulp=[near_equal(a,b) for a,b in zip(local,axes)])
    if witness:
        same=result(from_pack(witness),"archived_binary_cap_axes",1)
        if same is not None:
            return same
    t=np.unique(np.abs(np.linspace(-1.,1.,49)))
    roots=[brentq(lambda x:_arc(x)-d,0.,R) for d in HALF*(1.-t) if 1e-12<d<DC-1e-12]
    # Merge machine-equal mirrors exactly as the source rule does.
    roots=_augment(np.array([0.,R]),roots)[1:-1]
    if len(roots)!=3:
        raise ValueError("Expected three extra N48 cap knots")
    choices=[ulps(x,root_ulps) for x in roots]
    target=archived["positive_axis_sha256"]["cap_wq"]
    count=0
    for label,pole in powers():
        inner=np.unique(np.r_[pole,np.linspace(1e-5,R,65)])
        base=np.sort(np.r_[inner,roots])
        ids=[int(np.flatnonzero(base==x)[0]) for x in roots]
        extras=np.r_[pole,np.linspace(1e-5,R,97)]
        for trial in product(*choices):
            offsets,values=zip(*trial)
            base[ids]=values
            q,w=_gauss(base,4);count+=1
            if digest(w)!=target:
                continue
            peak=np.unique(np.r_[q,base,extras])
            matched=result((q,w,peak),label+":"+str(offsets),count)
            if matched:
                return matched
    raise ValueError(f"No exact archived cap realization among {count} candidates")


def main():
    import argparse,json
    from pathlib import Path
    from q151_geometry import Q151Geometry
    from amplitude_native_quadrature import NativeQuadrature
    from run_amplitude import write
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache",required=True,type=Path)
    p.add_argument("--receipt",required=True,type=Path)
    p.add_argument("--index",required=True,type=int)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--source-witness",type=Path)
    args=p.parse_args()
    doc=json.loads(args.receipt.read_text())
    rb=doc["records"][args.index]["native_readback"]
    cfg=doc["parameters"]
    plan=NativeQuadrature(Q151Geometry.from_cache(args.cache),cfg["readback_gauss"],
                          cfg["readback_n_angle"],cfg["native_quadrature"])
    donor=json.loads(args.source_witness.read_text()).get("packed_cap_axes") if args.source_witness else None
    report=dict(schema=1,archived_metadata=rb["native_quadrature"],local_metadata=plan.metadata(),
                local_packed_cap_axes=pack(plan),compare_method="archived per-axis and combined hashes, no tolerance")
    try:
        match,how=restore(plan,rb["native_quadrature"],donor)
    except ValueError as err:
        report.update(status="exact_axes_not_recovered",reason=str(err))
        write(args.out,report)
        raise
    report.update(status="exact_axes_recovered",reconstruction=how,packed_cap_axes=pack(match))
    write(args.out,report)
    print(json.dumps(dict(status=report["status"],reconstruction=how,
                          integration_sha256=match.metadata()["integration_sha256"],
                          peak_rule_sha256=match.metadata()["peak_rule_sha256"])))


if __name__=="__main__":
    main()
