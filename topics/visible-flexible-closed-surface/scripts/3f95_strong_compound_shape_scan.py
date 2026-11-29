"""Independent dense scan of actual two-window closed-bridge curvature."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
def load(n):
    sp=importlib.util.spec_from_file_location(n,ROOT/(n+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def scan(o):
    loc=load("3f95_strong_local_bridge");st=load("3f95_strong_streamed_inlet");rp=loc.replay;br,_,ends=st.physical_ports(rp,o.collar,o.port,1.55)
    tag=hashlib.sha256(f"{st.digest(o.port)}/{float(1.55).hex()}/{st.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    seed=rp.read_state(o.seed,st.digest(o.collar),tag);L=seed[0]
    t=np.linspace(o.start,o.stop,o.radial);u=np.linspace(0,np.pi/3,o.angles);states=[]
    for core,wide in zip(o.core,o.wide,strict=True):
        with np.load(core) as z:corez=(z["region"].copy(),int(z["modes"]),z["C"].copy())
        with np.load(wide) as z:
            if str(z["previousSHA"])!=st.digest(core):raise ValueError("Wrong composite")
            widez=(z["window"].copy(),int(z["modes"]),z["overlapC"].copy())
        states.append((corez,widez))
    worst=[dict(absK=0.) for s in states]
    keys=[(1,0),(0,1),(2,0),(1,1),(0,2)]
    for j in range(0,len(u),64):
        a=u[j:j+64];obs=rp.Replay(br,ends,a)
        for i in range(0,len(t),24):
            v=t[i:i+24];base=obs.jets(seed,v,keys)
            for (core,wide),r in zip(states,worst):
                inner=loc.extension(br,*core,v,a,keys,L);outer=loc.extension(br,*wide,v,a,keys,L)
                V,U,A,B,D=[f+x+y for f,x,y in zip(base,inner,outer)]
                E,F,G=[(x*y).sum(axis=2) for x,y in ((V,V),(V,U),(U,U))]
                N=np.cross(V,U);ar=np.linalg.norm(N,axis=2);N/=ar[:,:,None]
                l,m,n=[(N*x).sum(axis=2) for x in (A,B,D)]
                tr=(G*l-2*F*m+E*n)/ar**2;K=abs(tr)/2+np.sqrt(np.maximum(0.,tr**2/4-(l*n-m*m)/ar**2))
                ii,jj=np.unravel_index(K.argmax(),K.shape)
                if K[ii,jj]>r["absK"]:r.update(absK=float(K[ii,jj]),t=float(v[ii]),u=float(a[jj]))
    return dict(curvature=worst,states=[[st.digest(x),st.digest(w)] for x,w in zip(o.core,o.wide)],grid=[o.start,o.stop,o.radial,o.angles],sourceSHA=st.digest(Path(__file__)))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for x in ("collar","port","seed","out"):p.add_argument(x,type=Path)
    p.add_argument("--core",nargs="+",type=Path,required=True);p.add_argument("--wide",nargs="+",type=Path,required=True)
    p.add_argument("--start",type=float,default=.235);p.add_argument("--stop",type=float,default=.37)
    p.add_argument("--radial",type=int,default=901);p.add_argument("--angles",type=int,default=1201)
    o=p.parse_args();r=scan(o)
    with o.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
    print(r)
