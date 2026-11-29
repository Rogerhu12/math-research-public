"""True terminal PVA of the long negative R327 sleeve joined to a shifted R329 M15 disk."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
def module(n):
    p=ROOT/(n+".py");sp=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def ends_for(state,port,height):
    br=module("3f95_short_curvature_bridge");mat=module("2ecf-r262-material-curvature-k617-cut")
    with np.load(state) as z:
        if int(z["nativeAngular"])!=6144 or z["deltaSpectrum"].shape!=(2,3,3073,3):raise ValueError("Wrong native long physical inlet")
        C=z["deltaSpectrum"][-1].copy();end=float(z["end"])
    class Ends(br.Endpoints):
        def left(self,u):
            v=super().left(u);v[0,0,:,2]+=end;return v
    e=Ends.__new__(Ends);e.cs=C;e.core=SimpleNamespace(geo=mat.NormalCurve())
    e.port=json.loads(port.read_text());co=np.array(e.port["cylindricalRadialPVA"])
    co[0,2,0]+=height-e.port["correctedAxisHeight"]
    e.rm=[(i,3*j) for i in range(3) for j in range(co.shape[2]) if j or i!=1]
    e.rc=np.stack([co[:,i,j//3] for i,j in e.rm],axis=1);e.cache={}
    e.state_sha=hashlib.sha256(state.read_bytes()).hexdigest();e.port_sha=hashlib.sha256((hashlib.sha256(port.read_bytes()).hexdigest()+"/"+float(height).hex()+"/"+hashlib.sha256(Path(__file__).read_bytes()).hexdigest()).encode()).hexdigest()
    return br,e
def run(o):
    rp=module("3f95_strong_replay_raised");t=np.unique(np.r_[np.linspace(0,1,o.radial),.095]);u=np.linspace(0,np.pi/3,o.angles)
    keys=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)];out=[]
    for H in o.heights:
        br,ends=ends_for(o.state,o.port,H);replay=rp.Replay(br,ends,u)
        for L in o.lengths:
            field=(L,3,0,np.zeros((2,2)));worst=dict(support=1e9,norm=0.,mixed=0.,curvature=0.,shapeError=0.,area=1e9)
            for j in range(0,len(t),12):
                v=t[j:j+12];P,V,U,A,B,D=replay.jets(field,v,keys)
                E,F,G=[(x*y).sum(axis=2) for x,y in ((V,V),(U,V),(U,U))]
                N=np.cross(U,V);area=np.linalg.norm(N,axis=2);N/=area[:,:,None]
                l,m,n=[(N*x).sum(axis=2) for x in (A,B,D)]
                tr=(G*l-2*F*m+E*n)/area**2
                K=abs(tr)/2+np.sqrt(np.maximum(0.,tr**2/4-(l*n-m*m)/area**2))
                e0,g0=E.mean(axis=1)[:,None],G.mean(axis=1)[:,None]
                e=E/e0-1;g=G/g0-1;er=abs(e+g)/2+np.hypot((e-g)/2,F/np.sqrt(e0*g0))
                supp=(N*P).sum(axis=2);data=dict(support=supp,norm=np.linalg.norm(P,axis=2),curvature=K,area=area,shapeError=er,
                    mixed=np.hypot(2.197+np.linalg.norm(P[:,:,:2],axis=2),.233+P[:,:,2]))
                for name,z in data.items():
                    low=name in ("support","area");i,k=np.unravel_index(z.argmin() if low else z.argmax(),z.shape)
                    value=float(z[i,k])
                    if (value<worst[name] if low else value>worst[name]):worst[name]=value;worst[name+"At"]=[float(v[i]),float(u[k])]
            row=dict(height=H,length=L,**worst);out.append(row);print(H,L,worst["support"],worst["curvature"],worst["norm"],worst["shapeError"],flush=True)
    with o.out.open("x") as f:json.dump(dict(rows=out,stateSHA=ends.state_sha,sourceSHA=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),f,indent=2);f.write("\n")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for x in ("state","port","out"):p.add_argument(x,type=Path)
    p.add_argument("--heights",type=float,nargs="+",default=[1.42,1.55,1.66,1.72,1.75])
    p.add_argument("--lengths",type=float,nargs="+",default=[.79,.94,1.1,1.23,1.38])
    p.add_argument("--radial",type=int,default=145);p.add_argument("--angles",type=int,default=149)
    run(p.parse_args())
