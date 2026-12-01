"""Bound all farthest-pair directions using nested nets on the three positive cube faces."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

path=Path(__file__).with_name("3f95_short_waist_native_complement_diameter.py")
spec=importlib.util.spec_from_file_location("diameter",path)
D=importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)


def directions(nodes,m):
    for axis,a,b in nodes:
        row=[a,b]
        row.insert(axis,m)
        yield row


def width(points,query,m):
    # Project both half-surfaces. A three-product rounded dot on either half
    # has error at most 64*m*2^-52 since the true sampled coordinates are <=4.
    a=np.asarray(query,dtype=float)
    lo=np.full(len(a),np.inf)
    hi=np.full(len(a),-np.inf)
    for zsign in (1,-1):
        w=a.copy()
        w[:,2]*=zsign
        for block in range(0,len(points),512):
            dots=points[block:block+512]@w.T
            lo=np.minimum(lo,dots.min(axis=0))
            hi=np.maximum(hi,dots.max(axis=0))
    error=D.rat(Q(128*m,2**52))
    return (D.I(hi)-D.I(lo)+error)/D.I((a*a).sum(axis=1)).sqrt()


def calculate(o):
    points,coords,pad,_,_=D.point_cloud(o)
    position_error=D.I(coords)+D.I(pad)+D.rat(Q(1,10**7))
    m=o.mesh
    if not 2<=m<=400 or not 0<=o.levels<=10 or m*2**o.levels>100000:
        raise ValueError("cube lattice coordinates")
    nodes={(k,x,y) for k in range(3) for x in range(-m,m+1) for y in range(-m,m+1)}
    paid=0.
    log=[]
    for level in range(o.levels+1):
        ids=sorted(nodes)
        pending=[]
        largest=0.
        for s in range(0,len(ids),512):
            block=ids[s:s+512]
            wid=width(points,list(directions(block,m)),m)
            # For the true diameter vector, angle to its nearest cube point
            # has cos >= 1-1/(4m^2). A chart of the cube has norm at least 1
            # along every segment, so radial unit normalization is 1-Lipschitz.
            bound=((wid+2*position_error)/D.rat(1-Q(1,4*m*m))).h
            if not np.all(np.isfinite(bound)):raise ArithmeticError("direction bound")
            largest=max(largest,float(np.max(bound)))
            for key,value in zip(block,bound):
                if level==o.levels or value<=o.goal:
                    paid=max(paid,float(value))
                else:
                    pending.append(key)
        log.append(dict(m=m,nodes=len(ids),pending=len(pending),max_bound=largest))
        print(json.dumps(log[-1]),flush=True)
        if not pending:break
        nodes={(k,2*x+dx,2*y+dy) for k,x,y in pending for dx in (-1,0,1)
               for dy in (-1,0,1) if abs(2*x+dx)<=2*m and abs(2*y+dy)<=2*m}
        m*=2
    return dict(field=o.expected,front=D.C.FRONT,source=D.A.digest(__file__),
                cloud_source=D.A.digest(D.__file__),diameter_upper=paid,
                radial=o.radial,angles=o.angles,position_error=float(position_error.h),
                cloud=len(points),levels=log)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for arg in ("archive","front","out"):p.add_argument(arg,type=Path)
    p.add_argument("--expected",required=True)
    p.add_argument("--angles",type=int,default=384)
    p.add_argument("--radial",type=int,default=2)
    p.add_argument("--mesh",type=int,default=12)
    p.add_argument("--levels",type=int,default=4)
    p.add_argument("--goal",type=float,required=True)
    o=p.parse_args()
    out=calculate(o)
    o.out.write_text(json.dumps(out)+"\n")
    print(json.dumps(out),flush=True)
