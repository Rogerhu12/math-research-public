"""Physical R338 correction crossing the former artificial t=.36 clamp."""
import argparse
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parent
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
def module(name):
    path=ROOT/(name+".py");sp=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);return mod
def once(s,a,b):
    if s.count(a)!=1:raise ValueError("Unexpected source boundary: "+a)
    return s.replace(a,b)
def overlap(s,o):
    s=once(s,"    n=o.spans;M=max(o.bands)","    previous_region=[a,b];a,b=o.window\n    n=o.spans;M=max(o.bands)")
    s=once(s,'    if (len(old)+1)%n:raise ValueError("The small correction must be representable on the parent grid")',
              '    if not 0<=a<previous_region[1]<b<=1:raise ValueError("Requested overlap must cross the old artificial edge")')
    s=once(s,'loc.extension(br,[a,b],oldm,old,v,u,keys,L)','loc.extension(br,previous_region,oldm,old,v,u,keys,L)')
    # Preserve all original radial knots for base and meridian integration.
    s=s.replace("np.linspace(a,b,len(old)+2)","np.linspace(*previous_region,len(old)+2)")
    s=once(s,'        u=np.unique(np.r_[','        t=t[(t>=a)&(t<=b)]\n        u=np.unique(np.r_[')
    start=s.index('    t=np.linspace(0,1,8*(len(old)+1)+1)')
    end=s.index('    result=dict(stateSHA',start)
    s=s[:start]+"""    out=np.zeros((n-1,3*M+2))
    target_desc=[(i,3*j) for j in range(M+1) for i in range(3) if i!=1 or j]
    out[:,[target_desc.index(pair) for pair in desc]]=x.reshape(n-1,channels)
    with o.out.with_suffix(".npz").open("xb") as f:
        np.savez_compressed(f,overlapC=out,window=[a,b],modes=M,seedSHA=stream.digest(o.seed),frozenSHA=stream.digest(o.frozen),
                            previousSHA=stream.digest(o.previous),effectiveMouthSHA=tag,sourceSHA=stream.digest(Path(__file__)))
"""+s[end:]
    return s

def solve(o):
    p=ROOT/"3f95_strong_conditioned_xyz.py";s=p.read_text()
    s=once(s,'    exec(compile(s,str(path),"exec"),env);env["run"](o)',
             '    s=overlap(s,o)\n    exec(compile(s,str(path),"exec"),env);env["run"](o)')
    env=dict(__name__="overlap_solver",__file__=str(Path(__file__)),overlap=overlap)
    exec(compile(s,str(p),"exec"),env);env["run"](o)

def observe(o):
    p=ROOT/"3f95_strong_raised_global_metric.py";s=p.read_text()
    if sha256(s.encode()).hexdigest()!="228f55bff86becafb879c9bd584b2e2aeec0bb21d19485210a4a32304b237e44":raise ValueError("Wrong frozen-metric evaluator")
    s=once(s,'        with np.load(p,allow_pickle=False) as z:', '        with np.load(o.previous if p==o.overlap else p,allow_pickle=False) as z:')
    s=once(s,'            local.append((z["region"].tolist(),int(z["modes"]),z["C"].copy()))','''            pieces=[(z["region"].tolist(),int(z["modes"]),z["C"].copy())]
            if p==o.overlap:
                with np.load(p,allow_pickle=False) as extra:
                    if str(extra["previousSHA"])!=rp.digest(o.previous):raise ValueError("Wrong physical predecessor")
                    pieces.append((extra["window"].tolist(),int(extra["modes"]),extra["overlapC"].copy()))
            local.append(pieces)''')
    s=once(s,'for (a,b),m,C in local','for pieces in local for (a,b),m,C in (pieces if o.allknots else pieces[:1])')
    s=once(s,'''            for ll,(region,m,C) in enumerate(local):
                z=loc.extension(br,region,m,C,v,angles,keys,L)
                measure([f+x for f,x in zip(sj,z)],rows[ll+2])''','''            for ll,pieces in enumerate(local):
                physical=sj
                for region,m,C in pieces:
                    z=loc.extension(br,region,m,C,v,angles,keys,L)
                    physical=[f+x for f,x in zip(physical,z)]
                measure(physical,rows[ll+2])''')
    env=dict(__name__="overlap_evaluator",__file__=str(p));exec(compile(s,str(p),"exec"),env)
    stream=module("3f95_strong_streamed_inlet");rp=env["rp"];rp.digest=stream.digest
    rp.physical_ports=lambda c,p,h:stream.physical_ports(rp,c,p,h)
    o.global_seed=o.seed;o.local=[o.previous,o.overlap]
    result=dict()
    for include in (False,True):
        o.allknots=include;row=env["run"](o);result["allKnots" if include else "originalGrid"]=row
    result["observerSHA"]=stream.digest(Path(__file__))
    with o.out.open("x") as f:json.dump(result,f,indent=2);f.write("\n")
    print(json.dumps({k:row["wholeAndSeam"][-1] for k,row in result.items() if isinstance(row,dict)}))
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest="command",required=True)
    sol=sub.add_parser("solve");obs=sub.add_parser("observe")
    for parser in (sol,obs):
        for k in ("collar","port","frozen","seed","previous","out"):parser.add_argument(k,type=Path)
    sol.add_argument("--bands",nargs="+",type=int,default=[0,1,2,3,4,5,6,7,8,9,10,12,15,21,26,34])
    sol.add_argument("--window",nargs=2,type=float,default=[0.,.72]);sol.add_argument("--spans",type=int,default=24)
    sol.add_argument("--steps",type=int,default=24);sol.add_argument("--ridge",type=float,default=.00005)
    sol.add_argument("--factor",type=float,default=.93);sol.add_argument("--ceiling",type=float,default=8.64)
    sol.add_argument("--peak-weight",type=float,default=16.);sol.add_argument("--kw",type=float,default=.008)
    sol.add_argument("--soft",type=float,default=.0001);sol.add_argument("--length-rows",action="store_true")
    sol.set_defaults(freq_scale=25.)
    obs.add_argument("--overlap",type=Path,required=True);obs.set_defaults(radial=481,angles=193,native=47)
    o=ap.parse_args();(solve if o.command=="solve" else observe)(o)
