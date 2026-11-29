"""Correct the inner actual R338 immersion while retaining a true crossing annulus.

The updated core and the byte-explicit reattached outer coefficients together
identify the position. An unchanged physical outer coefficient gets a new
parent hash so both existing independent observers check its exact predecessor.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
def load(name):
    p=ROOT/(name+".py");sp=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def once(s,a,b):
    if s.count(a)!=1:raise ValueError("Unexpected physical source boundary")
    return s.replace(a,b)
def modify(s,o):
    s=once(s,'    reference=rp.Replay(','''    with np.load(o.overlay,allow_pickle=False) as companion:
        if str(companion["previousSHA"])!=stream.digest(o.previous):raise ValueError("Wrong physical companion")
        additional=(companion["window"].copy(),int(companion["modes"]),companion["overlapC"].copy())
    reference=rp.Replay(''')
    s=once(s,'            for key,z,w in zip(keys,low,high):blocks[key].append(z+w)',
            '''            broad=loc.extension(br,*additional,v,u,keys,L)
            for key,z,w,extra in zip(keys,low,high,broad):blocks[key].append(z+w+extra)''')
    s=once(s,'    xi,wi=np.polynomial.legendre.leggauss(7)',
           '    knots=np.unique(np.r_[knots,np.linspace(*additional[0],len(additional[2])+2)])\n    xi,wi=np.polynomial.legendre.leggauss(7)')
    s=once(s,'    result=dict(stateSHA=','    result=dict(fixedPhysicalCompanion=stream.digest(o.overlay),stateSHA=')
    # Retain independent shifted grids and explicitly cover the newly active inlet.
    s=once(s,"        u=np.unique(np.r_[np.linspace(0,.065,19)","        t=np.unique(np.r_[t,.006+(np.arange(43)+(.238 if check else .799))*.036/43])\n        u=np.unique(np.r_[np.linspace(0,.065,19)")
    return s
def run(o):
    p=ROOT/"3f95_strong_conditioned_xyz.py";s=p.read_text()
    if hashlib.sha256(s.encode()).hexdigest()!="7792880fbf38c261fbdd8ca7afbeafff4be7c508b96a02ba475fe540b9de72b9":raise ValueError("Wrong source")
    s=once(s,'    exec(compile(s,str(path),"exec"),env);env["run"](o)',
                '    s=modify(s,o)\n    exec(compile(s,str(path),"exec"),env);env["run"](o)')
    env=dict(__name__="conditioned_double_window",__file__=str(Path(__file__)),modify=modify)
    exec(compile(s,str(p),"exec"),env);env["run"](o)
    stream=load("3f95_strong_streamed_inlet")
    with np.load(o.overlay) as companion,o.out.with_suffix(".overlay.npz").open("xb") as f:
        np.savez_compressed(f,overlapC=companion["overlapC"],window=companion["window"],modes=companion["modes"],
            seedSHA=companion["seedSHA"],frozenSHA=companion["frozenSHA"],previousSHA=stream.digest(o.out.with_suffix(".npz")),
            effectiveMouthSHA=companion["effectiveMouthSHA"],sourceSHA=stream.digest(Path(__file__)),previousOverlaySHA=stream.digest(o.overlay))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","frozen","seed","previous","overlay","out"):p.add_argument(n,type=Path)
    p.add_argument("--bands",type=int,nargs="+",default=[0,1,2,3,4,5,6,7,8,9,10,12,15,19,24,31,40,48,55,61,68,74,80])
    p.add_argument("--spans",type=int,default=30);p.add_argument("--steps",type=int,default=28)
    p.add_argument("--factor",type=float,default=.94);p.add_argument("--ridge",type=float,default=.00015)
    p.add_argument("--kw",type=float,default=.009);p.add_argument("--peak-weight",type=float,default=14.)
    p.add_argument("--soft",type=float,default=.0002);p.add_argument("--ceiling",type=float,default=8.64)
    p.add_argument("--length-rows",action="store_true");p.set_defaults(freq_scale=25.)
    run(p.parse_args())
