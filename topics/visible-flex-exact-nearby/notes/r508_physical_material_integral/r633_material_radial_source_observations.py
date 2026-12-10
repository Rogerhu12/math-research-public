"""Measure six new radial tests on named elements using their saved element exteriors."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from material_terminal_centered_scalar import w, nn
from material_terminal_complete_angular_sweep import (
    ORDER, batched_pivot, close, initialize, pack_port, unpack_input,
)
from material_terminal_complete_element_observations import EPS, n, raw_material
from material_terminal_load_budget import radial_file
from r633_critical_six_radial_moments import exterior, one, prices


KEYS=("P0","P1","Y0","Y1","fourier","ferr","rowRadius","errors","field","negative")
TARGETS=(0,141,1216,3035,3080,3159,4118)


def produce(root,side,indices,out):
    if side not in (-1,1) or not set(indices)<=set(TARGETS) or len(set(indices))!=len(indices):
        raise ValueError("unexpected physical targets")
    source=unpack_input(root,side)
    rd=radial_file(source.radial)
    nodes=np.r_[rd[:,0],rd[-1,1]]
    h=np.diff(nodes)
    p=6 if side<0 else 4
    def weight(i):
        extent=(h[i-1] if i else 0)+(h[i] if i<len(h) else 0)
        return np.asarray(extent*w*(1+nn**2)/56,float)
    build,anchor=raw_material(source,rd)
    catalog=json.loads(one(root/"faces",f"physical-exteriors-{side}.json").read_bytes())
    manifest={int(i):(name,sha) for i,name,sha in catalog}
    for i in indices:
        name,digest=manifest[i]
        data=one(root/"faces",name)
        if name!=f"exterior-{side}-{i}.npz" or hashlib.sha256(data.read_bytes()).hexdigest()!=digest:
            raise ValueError("different original exterior")
        with np.load(data) as f: left,right=exterior(f,0,p),exterior(f,1,p)
        with np.load(one(root/"old",f"graph-{side}-{i}.npz")) as f:
            if not np.array_equal(f["nodes"],nodes[i:i+2]) or float(f["width"])!=float(h[i]):
                raise ValueError("incompatible original seven heights")
            packed={k:f[k] for k in f.files}
        blocks,cols=build(i)
        ww=np.r_[np.concatenate([4*w/(h[i]*(2*k-1)) for k in ORDER[:5]]),weight(i),weight(i+1),np.ones(p)]
        mat,old_x,old_d,old_er,core=initialize(blocks,cols,ww,p,nodes[i]==anchor)
        del old_x,old_d,old_er,blocks,cols
        rows=[];diags=[];errs=[]
        j=np.arange(n)
        for k in range(6):
            x=np.zeros((7*n+p,n))
            if k==0:
                x[ORDER.index(0)*n+j,j]=-EPS
                x[ORDER.index(1)*n+j,j]=EPS
            else:
                x[ORDER.index(k+1)*n+j,j]=EPS
            rows.append((x,np.zeros_like(x)));diags.append((np.zeros((n,n)),np.zeros((n,n))))
            errs.append(np.r_[core,np.zeros(n)])
        errs=np.asarray(errs)
        for q in range(5):
            mat,rows,diags,charge,_,negative=batched_pivot(mat,rows,diags,ww[q*n:],True,5)
            if negative:raise ArithmeticError("indefinite radial bubble")
            errs[:,q*n:]+=np.asarray(charge)
        end=close(mat,rows,diags,errs,ww,left,right)
        for k,(cell_matrix,radius,field,count) in enumerate(end,7):
            ret=pack_port(cell_matrix,radius,field,count,packed["gram"])
            packed.update({key+str(k):ret[key] for key in KEYS})
        path=out/f"thirteen-material-ports-{side}-{i}.npz"
        np.savez_compressed(path,**packed)
        print("SIX_NEW_MATERIAL_MOMENTS",side,i,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)


def pair(root,out):
    for i in TARGETS:
        def parts(sign):
            with np.load(one(root,f"thirteen-material-ports-{sign}-{i}.npz")) as f:
                return f["nodes"].tolist(),[dict({k:f[k+str(m)] for k in KEYS},gram=f["gram"]) for m in range(13)]
        a,lower=parts(-1);b,upper=parts(1)
        if a!=b:raise ValueError("unequal material cell")
        rows=[prices(x,y) for x,y in zip(lower,upper,strict=True)]
        table,gs,gauge,floor=map(np.asarray,zip(*rows,strict=True))
        dst=out/f"six-full-material-observations-{i}.npz"
        np.savez_compressed(dst,cell=i,nodes=a,radii=table.astype(float)*(1+1e-12),
                            source=gs.astype(float)*(1+1e-12),gauge=gauge.astype(float)*(1-1e-12),
                            floor=floor.astype(float))
        print("ACTUAL_THIRTEEN_PHYSICAL_READS",i,a,float(np.min(gauge)),float(np.max(gs)),
              hashlib.sha256(dst.read_bytes()).hexdigest(),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("op",choices=["face","pair"]);p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--side",type=int);p.add_argument("--cells",type=int,nargs="+")
    o=p.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    if o.op=="face":produce(o.root,o.side,o.cells,o.out)
    else:pair(o.root,o.out)
