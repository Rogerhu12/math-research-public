"""Streamed angular interval proof for a changed local physical R338 field.

Every current child is selected by its global integer angular index at the
original radius and angular widths. Identical t>=.36 comes from R338.
"""
import argparse
from hashlib import sha256
import importlib.util
import json
import math
import os
from pathlib import Path
from types import SimpleNamespace
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[k]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
def read_checked(name,expect):
    p=ROOT/(name+".py");raw=p.read_bytes()
    if sha256(raw).hexdigest()!=expect:raise ValueError("Wrong registered source "+name)
    return raw.decode(),p
def once(src,a,b):
    if src.count(a)!=1:raise ValueError("Ambiguous source instrumentation: "+a)
    return src.replace(a,b)
def run(o):
    s,p=read_checked("3f95_strong_outer_bridge_geometry","16d34c7c22aea7dc1e3eb908f216e0073f61d6a35a1ce3242587ab58d2d0c7c7")
    inc,ip=read_checked("3f95_strong_inlet_bridge_geometry","98eec5d5e066ec5351f5bf6d43b2c151ae39564ee69c4cd0b7eb0b384237271e")
    streamsp=importlib.util.spec_from_file_location("stream_inlet",ROOT/"3f95_strong_streamed_inlet.py")
    stream=importlib.util.module_from_spec(streamsp);streamsp.loader.exec_module(stream)
    # Use a sparse angular batch. Every midpoint retains denominator N from
    # the parent proof and every enclosure retains its true exact half width.
    s=once(s,"phase=np.zeros((2,n,len(k)))","phase=np.zeros((2,len(SELECT),len(k)))")
    s=once(s,"for i in range(n):\n        u=","for sample,i in enumerate(SELECT):\n        u=")
    s=once(s,"phase[p,i,k==3*m]","phase[p,sample,k==3*m]")
    s=once(s,"np.zeros((n,3,len(k)))","np.zeros((len(SELECT),3,len(k)))")
    s=once(s,"        inm=module(\"3f95_strong_inlet_bridge_geometry\")","        inm=INLET")
    s=once(s,'with np.load(o.collar) as z:correction=z["deltaSpectrum"][-1].copy()','correction=ends.core.spectrum[-1]')
    if inc.count("for i in range(n):")!=2:raise ValueError("Unexpected inlet angular tables")
    inc=inc.replace("for i in range(n):","for i in SELECT:")
    s=once(s,"        if T<Q(.095) and inlet is None:continue","        if T>=REND:continue\n        if T<Q(.095) and inlet is None:continue")
    s=once(s,"sub=max(1,math.ceil(float(W)*o.radial))","sub=max(1,math.ceil(float(W)*o.radial))*FACTOR")
    s=once(s,"            z0=Q(ii,sub);","""            parent=(str(T),ii//2)
            if PARENTS is not None and parent not in PARENTS:continue
            needed=np.ones(len(SELECT),dtype=bool) if PARENTS is None else np.isin(SELECT//2,PARENTS[parent])
            if not needed.any():continue
            z0=Q(ii,sub);""")
    s=once(s,"            if np.any(~ok)","""            accept=ok&needed
            failed=SELECT[(~ok)&needed]
            if len(failed):CHILDREN.setdefault((str(T),ii),[]).extend(failed.tolist())
            ok=ok|(~needed)
            if np.any(~ok)""")
    s=once(s,"missing+=int((~ok).sum());cells+=N","missing+=int((~ok).sum());cells+=int(needed.sum())")
    s=once(s,'            for key,q in (("support"', '            if not accept.any():continue\n            for key,q in (("support"')
    s=once(s,'float(np.min(q)))','float(np.min(q[accept])))')
    for st in ("pn","mix"):s=once(s,"float(np.max("+st+"[1]))","float(np.max("+st+"[1][accept]))")
    env=dict(__name__="batched_geometry",__file__=str(p));exec(compile(s,str(p),"exec"),env)
    inner=dict(__name__="batched_inlet",__file__=str(ip));exec(compile(inc,str(ip),"exec"),inner)
    env["INLET"]=SimpleNamespace(**{k:v for k,v in inner.items() if not k.startswith("_")})
    rp=env["rp"];rp.digest=stream.digest
    br,mat,ends=stream.physical_ports(rp,o.collar,o.port,1.55)
    rp.physical_ports=lambda c,p,h:(br,mat,ends)
    with np.load(o.local) as z:
        if tuple(z["region"])!=(0.,.36) or int(z["modes"])>80:raise ValueError("Outside the R338 axial support or R336 modal cone")
    # Build exact-rational splines once. This is a list of small interval
    # coefficient arrays, never a grid of per-cell jets.
    source_build=env["build"];cache=None
    def build(*args):
        nonlocal cache
        if cache is None:cache=[(t,w,cs) for t,w,cs in source_build(*args) if t<env["REND"]]
        return iter(cache)
    env.update(build=build,REND=env["Q"](.36))
    base=o.angles;parents=None;stages=[];tot=0
    for depth in range(o.depth+1):
        o.angles=base*2**depth
        if parents is None:ids=np.arange(o.angles)
        else:
            previous=np.unique(np.array([j for js in parents.values() for j in js]))
            ids=np.sort(np.r_[2*previous,2*previous+1])
        children={};count=0;unresolved=0;bounds={}
        for off in range(0,len(ids),o.batch):
            # Python int is required by mpmath interval construction.
            select=np.array(ids[off:off+o.batch],dtype=int)
            inner["SELECT"]=[int(i) for i in select]
            env.update(SELECT=select,PARENTS=parents,CHILDREN=children,FACTOR=2**depth)
            r=env["verify"](o)
            count+=r["cells"];unresolved+=r["unresolved"]
            for k,v in r["bounds"].items():
                if k in ("norm","mixed"):bounds[k]=max(bounds.get(k,0.),v)
                else:bounds[k]=min(bounds.get(k,math.inf),v)
        if any(len(js)!=len(set(js)) for js in children.values()):raise ArithmeticError("Overlapping batches")
        if sum(map(len,children.values()))!=unresolved:raise ArithmeticError("Inconsistent failure set")
        if parents is not None and count!=4*sum(map(len,parents.values())):raise ArithmeticError("Missing child")
        if parents is None:
            initial=base*sum(max(1,math.ceil(float(w)*o.radial)) for t,w,c in cache)
            if count!=initial:raise ArithmeticError("Initial angular or radial gap")
        tot+=count;stage=dict(depth=depth,cells=count,unresolved=unresolved,angularRows=len(ids),acceptedBounds=bounds)
        stages.append(stage);print(json.dumps(stage),flush=True)
        with o.out.with_suffix(".progress.json").open("w") as f:json.dump(stages,f)
        parents=children
        if not children:break
    return dict(checkedAxis=[0,.36],sameOutside="R338",localSHA=stream.digest(o.local),seedSHA=stream.digest(o.seed),collarSHA=stream.digest(o.collar),
                portSHA=stream.digest(o.port),sourceSHA=stream.digest(Path(__file__)),frenetSHA=stream.digest(o.frenet),
                base=[o.radial,base],steps=stages,total=tot,leaves=sum(q["cells"]-q["unresolved"] for q in stages),
                remaining=sum(map(len,parents.values())))
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","seed","frenet","local","out"):ap.add_argument(n,type=Path)
    ap.add_argument("--angles",type=int,default=320);ap.add_argument("--radial",type=int,default=2000)
    ap.add_argument("--batch",type=int,default=256);ap.add_argument("--depth",type=int,default=5)
    ap.add_argument("--collar-modes",type=int,default=320)
    ap.set_defaults(height=1.55,kappa=8.68,inlet_only=False)
    o=ap.parse_args();r=run(o)
    with o.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
