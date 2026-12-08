"""Apply the three signed R596 meridian Hessian functionals to both original low trials."""
import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import numpy as np


def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def one(root,name):
    p,=root.rglob(name)
    return p


def poly_lib():
    path=Path(__file__).resolve().parents[1]/"2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py"
    spec=importlib.util.spec_from_file_location("material_polynomial_bounds",path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


b=poly_lib()
weights=np.r_[1.,np.full(46,.5)]
trials=[("negative-newton.bin","08193f119493fd303f34ecfcc782d15b2bf322eb04533a072f69203ea4661d10",3e-9),
        ("unit-shell.bin","ca70cbdbcbc4b5e7af1316376722883ed4d2620ef5b42c47a541432b3bcc28e0",.057)]


def lane(z):
    return b.Ball([c[:,None] for c in z.c],np.asarray(z.e)[:,None])


def width(l,r):
    return b.box(np.nextafter(r-l,-np.inf),np.nextafter(r-l,np.inf))


def bound_norm(z):
    v=z.norm()
    return np.sqrt(np.sum(v*v*weights,axis=1))*(1+1e-12)+1e-160


def evaluate(row,grid,values,dd):
    if row.shape[1]!=472 or not np.all(row[:-1,1]==row[1:,0]):
        raise ValueError("incomplete Hessian density shard")
    l0,r0=row[0,0],row[-1,1]
    times=np.union1d(np.r_[row[:,0],row[-1,1]],grid[(grid>l0)&(grid<r0)])
    l,r=times[:-1],times[1:]
    i=np.searchsorted(grid,l,side="right")-1
    j=np.searchsorted(row[:,1],l,side="right")
    if np.any(grid[i]>l) or np.any(grid[i+1]<r) or np.any(row[j,0]>l) or np.any(row[j,1]<r):
        raise ValueError("physical clock inclusion")
    # A constant test-density vector pairs to zero with (h-linear h)' on a
    # whole original cell. On the two partial cells of a shard use zero.
    anchor=np.zeros((len(grid)-1,47))
    which,ix=np.unique(i,return_index=True)
    complete=(grid[which]>=l0)&(grid[which+1]<=r0)
    anchor[which[complete]]=row[j[ix[complete]],237:284]
    acc=[];error=[];shape=[]
    for k in range(0,len(l),96):
        sl=slice(k,k+96);left=l[sl];right=r[sl];ig=i[sl];ir=j[sl]
        a=row[ir,0];d=row[ir,1];h=width(left,right)
        t=lane(b.coordinates(left,right,a,d,False))
        T=lane(b.coordinates(left,right,grid[ig],grid[ig+1],True))
        def field(first):
            c=[b.plain(row[ir,first+47*v:first+47*(v+1)]) for v in range(4)]
            return b.compose(c,t,row[ir,first+188:first+235])
        f,g=field(2),field(237)
        H=width(grid[ig],grid[ig+1]);dv=b.plus(b.plain(values[ig+1]),b.plain(values[ig]),-1)
        parent=grid[ig+1]-grid[ig]
        inv=b.box(np.nextafter(1/np.nextafter(parent,np.inf),-np.inf)[:,None],
                  np.nextafter(1/np.nextafter(parent,-np.inf),np.inf)[:,None])
        v=b.plus(b.plain(values[ig]),b.times(dv,T));p=b.times(dv,inv)
        vec=b.plus(b.times(f,v),b.times(g,p))
        means,err=b.average(b.times(h,b.inner(vec,b.plain(weights))))
        sc=h.norm()*dd*(H.norm()**2*bound_norm(f)/8
                         +H.norm()*bound_norm(b.plus(g,b.plain(anchor[ig]),-1)))*(1+1e-12)+1e-150
        acc.extend(means);error.extend(err);shape.extend(sc)
    m=math.fsum(acc)
    rnd=(math.fsum(error)+1.e-12*math.fsum(abs(v) for v in acc)+1.e-130)*(1+1e-12)
    rem=math.fsum(shape)*(1+1e-12)+1e-130
    return [m,rnd,rem]


def main(o):
    grid=np.array(json.loads(one(o.inputs,"directional-head.json").read_text())["grid"])
    if len(grid)!=19602 or np.min(np.diff(grid))<=0:raise ValueError("unexpected base grid")
    selected=[]
    for name,sha,dd in trials:
        path=one(o.inputs,name)
        if digest(path)!=sha:raise ValueError("different material response")
        v=np.fromfile(path,dtype="<f8")
        if len(v)!=len(grid)*47+2:raise ValueError("response dimensions")
        selected.append((v[:-2].reshape(len(grid),47),dd))
    docs=sorted((json.loads(p.read_text())["first"],p) for p in o.rows.rglob("report.json"))
    if len(docs)!=8:raise ValueError("missing certified Hessian pieces")
    centers=[[[] for _ in range(2)] for _ in range(3)];duals=[[] for _ in range(3)]
    ends=[[] for _ in range(3)];span=0;last=grid[0]
    for first,path in docs:
        item=json.loads(path.read_text())
        if first!=span:raise ValueError("quadrature element gap")
        start=last
        for k in range(3):
            p=path.parent/f"rows{k}.bin"
            with p.open("rb") as f:
                if f.read(8)!=b"HESSR046":raise ValueError("density header")
            if digest(p)!=item["hashes"][k] or p.stat().st_size!=8+472*8*item["cells"]:
                raise ValueError("wrong density")
            rows=np.memmap(p,dtype="<f8",offset=8,mode="r").reshape(-1,472)
            if rows[0,0]!=start:raise ValueError("different clock")
            last=rows[-1,1]
            for role,(v,dd) in enumerate(selected):
                centers[k][role].append(evaluate(rows,grid,v,dd))
            duals[k].append(item["dualSquared"][k]);ends[k]+=item["endSquared"][k]
        span=item["end"]
    if span!=4119 or last!=grid[-1]:raise ValueError("incomplete material interval")
    result=[]
    for pieces,ds,es in zip(centers,duals,ends):
        blocks=[]
        for part in pieces:
            c=math.fsum(a[0] for a in part)
            e=(math.fsum(a[1]+a[2] for a in part)+1e-12*math.fsum(abs(a[0]) for a in part))*(1+1e-12)+1e-125
            blocks.append([c,e])
        if [a[0] for a in es]!=[-1,1]:raise ValueError("two real edge terms required")
        dual=math.sqrt(math.fsum(ds))*(1+1e-12)+1e-125
        err=(blocks[0][1]+1.8463061e-7*(abs(blocks[1][0])+blocks[1][1])
             +dual*3.263535e-12)*(1+1e-12)+1e-125
        result.append(dict(trialCentersAndErrors=blocks,fullDual=dual,interiorCenter=blocks[0][0],
                           interiorRadius=err,cutDerivativeMultipliers=[math.sqrt(a[1])*(1+1e-12)+1e-125 for a in es]))
    print(json.dumps(dict(pairs=[[1,1],[1,3],[3,3]],results=result)),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("inputs","rows"):p.add_argument("--"+key,required=True,type=Path)
    main(p.parse_args())
