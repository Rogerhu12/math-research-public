"""Certify a composite physical field with two overlapping axial supports."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent

def run(o):
    path=ROOT/"3f95_strong_streamed_bridge_geometry.py"
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!="e90faeac9dde2cf752644e00881fe0f145ab11c83e1e03dc3449b306d315285a":
        raise ValueError("Registered streamed interval consumer changed")
    s=raw.decode()
    def replace(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError("Ambiguous composite proof insertion")
        s=s.replace(a,b)
    # The original build forms a list (origin,width,exact spline coefficients).
    # Add the new independent spline before its common union-of-knots loop.
    replace('    env=dict(__name__="batched_geometry"', '''
    marker="    knots={Q(0),Q(1),Q(.095)}"
    s=once(s,marker,"    c,a,b,mm=OVERLAP\\n    groups.append((Q(a),Q(b)-Q(a),spline(len(c)+1,mm,c)))\\n"+marker)
    env=dict(__name__="batched_geometry"''')
    replace('    env["INLET"]=SimpleNamespace', '''    with np.load(o.overlap,allow_pickle=False) as extra:
        if str(extra["previousSHA"])!=stream.digest(o.local) or str(extra["seedSHA"])!=stream.digest(o.seed):
            raise ValueError("Composite field does not match its actual parent")
        left,right=extra["window"]
        if not 0<=left<.36<right<=1 or int(extra["modes"])>80:raise ValueError("Unsupported compound support")
        env["OVERLAP"]=(extra["overlapC"].copy(),left,right,int(extra["modes"]))
    env["INLET"]=SimpleNamespace''')
    replace('REND=env["Q"](.36)','REND=env["Q"](float(right))')
    replace('return dict(checkedAxis=[0,.36],','return dict(overlapSHA=stream.digest(o.overlap),checkedAxis=[0,float(right)],')
    ns=dict(__name__="overlapping_closed_geometry",__file__=str(Path(__file__)))
    exec(compile(s,str(path),"exec"),ns);return ns["run"](o)
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","seed","frenet","local","overlap","out"):ap.add_argument(n,type=Path)
    ap.add_argument("--angles",type=int,default=320);ap.add_argument("--radial",type=int,default=2000)
    ap.add_argument("--batch",type=int,default=160);ap.add_argument("--depth",type=int,default=5)
    ap.add_argument("--collar-modes",type=int,default=320);ap.set_defaults(height=1.55,kappa=8.68,inlet_only=False)
    o=ap.parse_args();r=run(o)
    with o.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
