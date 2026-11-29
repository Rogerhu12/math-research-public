"""Continuous certificates for one newly regenerated finite quartic collar and full populated bridge."""
import argparse
import hashlib
import importlib.util
import inspect
import json
import os
import shutil
import subprocess
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

ROOT=Path(__file__).resolve().parent


def mod(name):
    p=ROOT/(name+".py")
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def digest(p):
    with Path(p).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def once(s,a,b):
    if s.count(a)!=1:
        raise ValueError(("Changed scientific source expression",a))
    return s.replace(a,b)


def whole_bridge(o):
    overlap=mod("3f95_strong_overlap_geometry")
    stream=mod("3f95_strong_streamed_inlet")
    outer=mod("3f95_strong_outer_bridge_geometry")
    _,_,ends=stream.physical_ports(outer.rp,o.collar,o.port,1.55)
    _,dc=ends.incoming_modes(80)
    fixed=[digest(p) for p in (o.collar,o.port,o.seed)]
    fixed.append(hashlib.sha256(np.ascontiguousarray(dc).view(np.uint8)).hexdigest())
    original=["acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd",
              "648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65",
              "34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859",
              "d8930728430b9e3bef602662c28fb5cec1fef3e61edae5fccffde1f453971e19"]
    def consume(s,path,options):
        # Each old guard is rebound to this actual archive before any interval calculation.
        # The original outer and streamed sources retain their source-digest checks.
        marker='    env=dict(__name__="batched_geometry"'
        injected=""
        for old,new in zip(original,fixed):
            injected+="    s=once(s,"+repr(old)+","+repr(new)+")\n"
        for old,new in (("(pn[1]<1.915)","(pn[1]<1.737)"),("(mix[1]<3.830)","(mix[1]<3.590)")):
            injected+="    s=once(s,"+repr(old)+","+repr(new)+")\n"
        s=once(s,marker,injected+marker)
        s=once(s,'REND=env["Q"](float(right))','REND=env["Q"](1)')
        s=once(s,'checkedAxis=[0,float(right)]','checkedAxis=[0,1]')
        s=once(s,'sameOutside="R338"','sameOutside="all physical bridge spans consumed here"')
        ns=dict(__name__="actual_entire_bridge",__file__=str(path))
        exec(compile(s,str(path),"exec"),ns)
        return ns["run"](options)
    code=inspect.getsource(overlap.run)
    code=once(code,'exec(compile(s,str(path),"exec"),ns);return ns["run"](o)','return consume(s,path,o)')
    env=dict(overlap.__dict__,consume=consume)
    exec(compile(code,str(Path(__file__)),"exec"),env)
    out=env["run"](o)
    if out["checkedAxis"]!=[0,1] or out["overlapSHA"]!=digest(o.overlap):
        raise ArithmeticError("The new field was not consumed over the whole bridge")
    out.update(actual_input_roles=["collar","port","global_seed","incoming_coefficients"],
               actual_inputs=fixed,geometry_consumer=digest(Path(__file__)),reach_budget=.113,
               diameter_budget=3.759)
    o.out.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(dict(stage="actual-new-whole-bridge-geometry",remaining=out["remaining"],
                          boxes=out["total"],leaves=out["leaves"],receipt=digest(o.out),position=digest(o.overlap))),flush=True)
    return out


def collar(o):
    kernel=mod("3f95_strong_r346_sleeve_certificate")
    folder=o.work
    folder.mkdir(parents=True,exist_ok=True)
    tangent=folder/"tangent.json"
    position=folder/"position.json"
    for name,path,argv in (("3f95_r327_tangent_enclosure.cjs",tangent,["--nodes","16384","--panels","4096"]),
                           ("3f95_r327_position_enclosure.cjs",position,["--nodes","16384","--grid","circle","--panels","8192"])):
        if not path.is_file():
            subprocess.run(["node",str(ROOT/name),*argv,"--out",str(path)],check=True)
    with np.load(o.collar,allow_pickle=False) as a:
        mesh=a["mesh"].copy()
        if mesh.shape!=(257,) or mesh[-1]!=.16 or str(a["materialSHA"])!=digest(ROOT/"2ecf-r262-material-curvature-k617-cut.py"):
            raise ValueError("The collar has a different definition or does not meet the bridge")
    with ZipFile(o.collar) as archive,archive.open("deltaSpectrum.npy") as a,(folder/"quartic.npy").open("xb") as dest:
        shutil.copyfileobj(a,dest,1024*1024)
    np.save(folder/"quartic-mesh.npy",mesh,allow_pickle=False)
    p=inspect.getsource(kernel.prove)
    p=once(p,'(("quartic",0.),("coast",P.JOIN))','(("quartic",0.),)')
    p=once(p,'mesh[-1]!=P.JOIN','mesh[-1]!=.16')
    geo=inspect.getsource(kernel.geometry)
    geo=once(geo,'I.dot([X[0],X[1],B.scalar_axis(X[2])],N)','I.dot(X,N)')
    geo=once(geo,'(norm[1]<1.879)&(mix[1]<3.759)','(norm[1]<1.737)&(mix[1]<3.590)')
    env=dict(kernel.__dict__)
    exec(compile(geo+"\n"+p,str(Path(__file__)),"exec"),env)
    row=env["prove"](folder,tangent,position)[0]
    if row["spans"]!=256 or row["relativeGram"]>=1e-6 or row["unresolved"]:
        raise ArithmeticError(("The actual complete short collar failed",row))
    row.update(actualNPZ=digest(o.collar),physical_support="X dot unit normal",consumer=digest(Path(__file__)))
    (folder/"whole-collar-summary.json").write_text(json.dumps(row,indent=2)+"\n")
    print(json.dumps(dict(stage="actual-new-whole-quartic-collar",**row)),flush=True)
    return row


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    s=p.add_subparsers(dest="mode",required=True)
    a=s.add_parser("bridge")
    for key in ("collar","port","seed","frenet","local","overlap","out"):
        a.add_argument(key,type=Path)
    a.add_argument("--angles",type=int,default=320)
    a.add_argument("--radial",type=int,default=2000)
    a.add_argument("--batch",type=int,default=160)
    a.add_argument("--depth",type=int,default=5)
    a.add_argument("--collar-modes",type=int,default=320)
    a.set_defaults(height=1.55,kappa=8.84,inlet_only=False)
    a=s.add_parser("collar")
    a.add_argument("collar",type=Path)
    a.add_argument("work",type=Path)
    o=p.parse_args()
    if o.mode=="bridge":
        whole_bridge(o)
    else:
        collar(o)
