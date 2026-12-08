"""Integrate the full measured reference Gauss coefficient in the two signed Hessian comparisons."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from material_terminal_wave_energy import digest,table

def blocks(path,header,columns,expected):
    if digest(path)!=expected:raise ValueError("different physical tape")
    with path.open("rb") as stream:
        if stream.read(8)!=header:raise ValueError("different data header")
        data=np.fromfile(stream,"<f8").reshape(-1,columns)
    if len(data)!=4119 or np.min(data[:,2:])<0 or not np.all(np.isfinite(data)):
        raise ValueError("incomplete positive data")
    return data

def run(o):
    e=blocks(o.energies,b"MEREN001",12,"68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868")
    a=np.zeros(len(e))
    for tag,sha in (("low","eb1b6d57f43903216667b10a4dc60a7caab442c76e088b7061bffa85cae3fc65"),
                    ("middle","195cf5411db7bacdd51092cd150168697314bc4bfb1b7f6a3bb0b1fdf5e783d9"),
                    ("high","cf6e4ed13774491813124fd01caeb03ac22d1265934823e5367021e076ecf4be")):
        path=o.bands/f"material-source-band-{tag}"/"body.ranges"
        terms=blocks(path,b"HBRANG01",3,sha)
        if not np.array_equal(terms[:,:2],e[:,:2]):raise ValueError("different panel clock")
        a=(a+terms[:,2])*(1+1e-14)+1e-160
    if digest(o.old)!="35f83d264e56584daa1319db69f0badfca1bee950faa7c2a6514a535eb501165" or digest(o.new)!="1a4e7b5935feabfce00c94d5cad38f102c24c684f756cd6d7467e535937913d2":
        raise ValueError("different nonlinear physical costs")
    full=table(o.old);sep=table(o.new)
    total=np.zeros((3,4));by_source=np.zeros((3,2))
    wave_bound=float(np.max(a))
    for i,row in enumerate(e):
        l,r=row[:2];t,ang,v=row[2:8].reshape(3,2)
        raw=row[8:12]
        old=full(l,r);q=sep(l,r)
        source=(q[4]*a[i]+q[5]*2.349866e-11)*(1+1e-12)+1e-140
        cost=q[:4]+raw
        cost[2]=min(old[2],q[2]+source)*(1+1e-12)+raw[2]+1e-140
        for k,(m,n) in enumerate(((0,0),(0,1),(1,1))):
            feature=np.array([t[m]*t[n],t[m]*ang[n]+ang[m]*t[n],ang[m]*ang[n],v[m]*v[n]])*(1+1e-12)+1e-142
            total[k]=(total[k]+cost*feature)*(1+1e-13)+1e-144
            by_source[k]=(by_source[k]+np.array([q[4]*a[i],q[5]*2.349866e-11])*feature[2])*(1+1e-13)+1e-145
    ans=dict(cells=len(e),peakRetainedSource=wave_bound,signedRadius=(total.sum(axis=1)*(1+1e-12)).tolist(),
             fourComponents=total.tolist(),referenceRetainedAndTail=by_source.tolist())
    print(json.dumps(ans),flush=True)
    o.out.write_text(json.dumps(ans)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("energies","bands","old","new","out"):p.add_argument("--"+k,type=Path,required=True)
    run(p.parse_args())
