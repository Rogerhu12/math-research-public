"""Integrate the fixed physical first-phase mean, separately on both sides.
The interval budget reported here is additive before division by 3*pi.
"""
import argparse
import json
import math
from pathlib import Path
import time
import numpy as np
from r508_material_scalar import Ball, Scalar, AngleField, EPS
from r508_material_inner import innerD2
from r508_material_field import check_complex_modals,price

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("directory",type=Path)
    parser.add_argument("--inner-only",action="store_true")
    parser.add_argument("--shards",type=int,default=1)
    parser.add_argument("--shard",type=int,default=0)
    parser.add_argument("--test-cells",type=int)
    opts=parser.parse_args();d=opts.directory
    if not 0<=opts.shard<opts.shards:raise ValueError("invalid shard")
    Z=Scalar(d/"meta.json",d/"jets.bin");R=json.loads((d/"roots.json").read_text())
    if opts.inner_only:
        A=AngleField(Z,8192,arcs=True)
        for j in range(2):
            p=innerD2(A,j,R[j])
            print(json.dumps({"side":j,"all_t_2e-5_D2":[float(x) for x in p.hull()]}),flush=True)
        return
    A=AngleField(Z,2048)
    root=[Ball.endpoints(*r["root"]) for r in R];dim=0;cnt=0;inc=0;spent=time.monotonic()
    d0=[Ball.endpoints(*r["d0"]) for r in R];d1=[Ball.endpoints(*r["d1"]) for r in R]
    lcut=np.nextafter(root[0].c+1.99999e-5,-np.inf);rcut=np.nextafter(root[1].c-1.99999e-5,np.inf)
    pivot=5.45;last=None;previous=-1
    value=[Ball(0.),Ball(0.)];accepted=[0,0];maxdepth=0;bad=[]
    loSeen=None;hiSeen=None
    def walk(i,row,l,r,side,regime,depth):
        nonlocal dim,cnt,maxdepth
        tm=min(abs(l-root[side].c),abs(r-root[side].c));len0=r-l
        p=None;fault=None
        local=tm<.002
        if tm>0 and len0<=(.009 if local else .2)*tm:
            try:p=price(A,i,row,l,r,root[side],1-2*side,regime,d0[side],d1[side])
            except ArithmeticError as e:
                fault=str(e)
                if depth>=35:raise
        if p is not None and (p.r<=(.009+.000015*tm**(-1.5))*len0 or depth>=(15 if local else 6) or len0<=3e-9):
            value[side]=value[side]+p;accepted[side]+=1;maxdepth=max(maxdepth,depth)
            if p.r>1e-5:
                bad.append((float(p.r),float(l),float(r),i));bad.sort(reverse=True);del bad[8:]
            return
        if depth>=35 or np.nextafter(l,np.inf)>=r:
            raise ArithmeticError(f"unresolved cell side={side}, i={i}, tau={l},{r}, radius={None if p is None else p.r}, last={fault}")
        mid=(l+r)*.5;walk(i,row,l,mid,side,regime,depth+1);walk(i,row,mid,r,side,regime,depth+1)
    with (d/"metric.ndjson").open() as f:
        for line in f:
            row=json.loads(line);a,b=row["l"],row["r"]
            if last is not None and a!=last:raise ArithmeticError("gap in metric")
            last=b;l=max(a,lcut);r=min(b,rcut)
            if l>=r:continue
            if loSeen is None:loSeen=l
            hiSeen=r
            cuts=[l]+[x for x in (5.05,pivot,6.) if l<x<r]+[r]
            for left,right in zip(cuts,cuts[1:]):
                midpoint=(left+right)*.5;side=int(midpoint>=pivot);ii=int(np.searchsorted(Z.times,midpoint)-1)
                if Z.times[ii]>left or Z.times[ii+1]<right:raise ArithmeticError("not one scalar cell")
                span=hiSeen-loSeen;slot=inc%opts.shards;inc+=1
                if slot!=opts.shard:continue
                reg="before" if midpoint<=5.05 else ("after" if midpoint>=6 else "within")
                if ii!=previous:check_complex_modals(A,ii,reg);previous=ii
                walk(ii,row,left,right,side,reg,0);cnt+=1
                if cnt%40==0:print(json.dumps({"shard":opts.shard,"metric":cnt,"tau":right,"panels":accepted,"maxdepth":maxdepth,"seconds":round(time.monotonic()-spent,2)}),flush=True)
                if opts.test_cells and cnt>=opts.test_cells:
                    print("TEST",[(float(v.c),float(v.r)) for v in value],flush=True);return
    if loSeen!=lcut or hiSeen!=rcut:raise ArithmeticError("incomplete exterior interval")
    out={"side_integrals":[[float(np.nextafter(v.c-v.r,-np.inf)),float(np.nextafter(v.c+v.r,np.inf))] for v in value],"cells":cnt,"accepted":accepted,"maxdepth":maxdepth,"shard":opts.shard,"shards":opts.shards,"range":[lcut,pivot,rcut],"largestIndividualWidths":bad}
    print("EXTERIOR",json.dumps(out),flush=True)
    (d/f"exterior-{opts.shard}.json").write_text(json.dumps(out))
if __name__=="__main__":main()
