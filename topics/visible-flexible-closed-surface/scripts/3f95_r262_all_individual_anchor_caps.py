"""All individual anchors of the registered 9ac band versus the R444 pose box."""
import argparse
import hashlib
import importlib.util
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("physical",here/"3f95_r262_d2_planar_band_normal_graph.py")
B=importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
P,G,I,rat=B.P,B.G,B.I,B.rat
FIELD="9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e"
R=Q(193,500)  # D=3.86; R is the rolling radius 0.386 in physical units.


def exact_box(lo,hi):
    return G.S.box(Q(lo),Q(hi))


def vmax(a,b):
    return I(np.maximum(a.l,b.l),np.maximum(a.h,b.h))


def norm(v):
    return sum((x.square() for x in v),I(0))


def contact(q,p,n):
    # a=d+n, c=n-d are the two distinct cap axes at the unknown point.
    d=[(x-y)/rat(R) for x,y in zip(q,p)]
    a=[x+y for x,y in zip(d,n)]
    c=[y-x for x,y in zip(d,n)]
    aa,cc=norm(a),norm(c)
    if np.any(aa.l<=0) or np.any(cc.l<=0):
        return -1.,-1.
    la,lc=aa.sqrt(),cc.sqrt()
    tau=vmax((aa-63)/2,(3-aa)/2)/la
    ups=(3-cc)/(2*lc)
    single=np.minimum(1.-tau.h,1.-ups.h)
    # Downward-round each reported scalar lower bound, also when it only
    # serves to decide that the two spherical caps overlap.
    single=np.nextafter(single,-np.inf)
    cosine=P.dot(a,c)/(la*lc)
    t=vmax(tau,I(-1));u=vmax(ups,I(-1))
    diff=cosine-t*u
    det=(1-t.square())*(1-u.square())-diff.square()
    proof=np.maximum.reduce(((-1-tau).l,(-1-ups).l,(-t-u).l,diff.l,det.l))
    return float(single.min()),float(proof.min())


def prepare(i,knots,rows,bank):
    l,r=knots[i:i+2]
    z=G.hermite(l,r,P.packed(rows[i],False),P.packed(rows[i+1],r==1))
    v=[j*x/rat(r-l) for j,x in enumerate(z) if j]
    return ([bank.eval(x,0) for x in z],[bank.eval(x,0) for x in v],
            [bank.eval(x,1) for x in z])


def certify(o):
    header,knots,rows,_=P.packet(o.packet,FIELD)
    if (header["case"]!="material-margin-prefix-216" or header["parent_coefficient_sha256"]
            !="0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e"):
        raise ValueError("different marked anchor family")
    q=[exact_box("-0.00001","0.00001"),exact_box("1.68599","1.68601"),
       exact_box("-0.93901","-0.93899")]
    pending=[(i,Q(j,8),Q(j+1,8)) for i in range(216) for j in range(8)]
    paid=Q(0); levels=[];min_single=min_pair=float("inf")
    for depth,N in enumerate((2048,4096,8192,16384,32768,65536)):
        bank=B.AngularBoxes(N,40); next_pending=[];accepted=0;tested=0; width=Q(0)
        for i,group in itertools.groupby(pending,key=lambda cell:cell[0]):
            tables=prepare(i,knots,rows,bank)
            for _,lo,hi in group:
                mid=(lo+hi)/2
                cells=((lo,hi),) if depth==0 else ((lo,mid),(mid,hi))
                for left,right in cells:
                    tested+=1
                    box=G.S.box(left,right)
                    p,v,u=[G.at(t,box) for t in tables]
                    w=[-x for x in P.cross(v,u)]
                    area2=norm(w)
                    a,b=-1.,-1.
                    if float(area2.l.min())>0:
                        n=[x/area2.sqrt() for x in w]
                        a,b=contact(q,p,n)
                        c,d=contact(q,[-x for x in p],[-x for x in n])
                        a,b=min(a,c),min(b,d)
                    if np.isfinite(a) and np.isfinite(b) and a>0 and b>0:
                        width+=(right-left)*(knots[i+1]-knots[i]);accepted+=1
                        min_single,min_pair=min(min_single,a),min(min_pair,b)
                    else:
                        next_pending.append((i,left,right))
        pending=next_pending;paid+=width
        remaining=sum(((hi-lo)*(knots[i+1]-knots[i]) for i,lo,hi in pending),Q())
        if paid+remaining!=knots[-1]-knots[0]:
            raise ArithmeticError("lost radial domain")
        item={"angles":N,"tested_radial_cells":tested,"accepted_radial_cells":accepted,
              "remaining_radial_cells":len(pending),"new_width":str(width)}
        levels.append(item)
        print(json.dumps(item),flush=True)
        if not pending:break
    report={"field":FIELD,"parent":header["parent_coefficient_sha256"],"target":P.TARGET,
        "radius":"193/500","diameter":"193/50","box_center":["0","1.686","-.939"],
        "box_half_side":".00001","levels":levels,"paid":str(paid),
        "total":str(knots[-1]-knots[0]),"min_both_single_cap_margins":min_single,
        "min_spherical_intersection_test":min_pair,"pending":len(pending),
        "all_individual_physical_anchors_feasible":not pending,
        "sources":[G.digest(__file__),G.digest(B.__file__),G.digest(P.__file__),G.digest(G.__file__)]}
    o.out.write_text(json.dumps(report)+"\n")
    print(json.dumps({**report,"receipt":hashlib.sha256(o.out.read_bytes()).hexdigest()}),flush=True)
    return int(bool(pending))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("packet",type=Path);p.add_argument("out",type=Path)
    raise SystemExit(certify(p.parse_args()))
