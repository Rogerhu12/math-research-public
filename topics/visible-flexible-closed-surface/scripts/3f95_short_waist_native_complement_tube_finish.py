"""Continue the exact native angular forest after paying the separate global diameter."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    out=importlib.util.module_from_spec(spec);spec.loader.exec_module(out);return out

G=module("3f95_short_waist_native_complement_geometry")
C,A,S,I,rat=G.C,G.A,G.S,G.I,G.rat
LEGACY="1eca099a18a8ae0d9971d4eccb4ed6952a2dd8c92a47da9018071e4b3db28f33"
DIAMETER="0a22a2920203ee0c6f090a7756ee6d6182109c84ea60bfea1d9827d6c56464b4"

def complete(o):
    old=json.loads(o.prior.read_text());D=json.loads(o.diameter.read_text())
    field=A.digest(o.archive);front=A.digest(o.front);src=A.digest(__file__)
    dia_sha=A.digest(o.diameter)
    if field!=o.expected or front!=C.FRONT or old["field"]!=field or old["front"]!=front:
        raise ValueError("field or central annulus")
    if D["source"]!=DIAMETER or D["field"]!=field or D["front"]!=front or not 0<D["diameter_upper"]<3.7:
        raise ValueError("the independent diameter proof is required")
    if A.digest(G.__file__)!=LEGACY or old["source"] not in (LEGACY,src):
        raise ValueError("unequal geometry producers")
    if old["source"]==src and old["diameter"]!=dia_sha:raise ValueError("diameter ancestry")
    if o.angles<=0 or o.angles%2 or o.split<1:raise ValueError("even full circle and positive radial partition")
    full=Q(old["total"]);paid=Q(old["paid"])
    rows=old["pending"]
    if paid+sum((Q(h)-Q(l) for _,_,l,h,*_ in rows),Q())!=full:raise ValueError("prior coverage")
    best=old["extrema"].copy()
    todo=[];debt={};inherited=0;tests=0
    def record(j,i,a,b,vals):
        nonlocal paid
        if len(vals)!=6 or not np.all(np.isfinite(vals)):raise ValueError("no finite bounds")
        k,off,rho,size,z,support=vals
        if k>0 and off>0 and rho>.37 and z>0:
            paid+=b-a
            best[:]=[(max if n==3 else min)(o,v) for n,(o,v) in enumerate(zip(best,vals))]
            return True
        return False
    for j,i,l,h,*vals in rows:
        a,b=Q(l),Q(h)
        if record(j,i,a,b,vals):inherited+=1
        else:debt.setdefault((j,i),[]).append((a,b))
    with np.load(o.archive,allow_pickle=False) as f:
        if str(f["target"])!=C.TARGET or str(f["front"])!=front:raise ValueError("fixed target")
        charts={j:C.chart_coordinates(f,j) for j in (3,4,5)}
        deg=f["c3"].shape[2]-1
    if full!=2+charts[5][0][-1]:raise ValueError("total mass")
    bank=G.G.Cells(o.angles,deg)
    for (j,i),leaves in sorted(debt.items()):
        axis,arr=charts[j];a,b=axis[i:i+2];w=rat(b-a)
        coef=A.hermite(a,b,arr[i],arr[i+1])
        dv=[(k+1)*v/w for k,v in enumerate(coef[1:])]
        da=[(k+1)*v/w for k,v in enumerate(dv[1:])]
        table=[[bank.eval(c,d) for c in z] for z,d in ((coef,0),(dv,0),(coef,1),(da,0),(dv,1),(coef,2))]
        for l,h in leaves:
            if not a<=l<h<=b:raise ValueError("cell outside radial edge")
            for n in range(o.split):
                lo=l+(h-l)*n/o.split;hi=l+(h-l)*(n+1)/o.split
                t=S.box((lo-a)/(b-a),(hi-a)/(b-a));marked=j==4 and lo<Q(13,120) and hi>Q(7,120)
                X=G.physical(j,table,t,S.box(lo,hi),marked)
                cur,support,off,rho=G.T.features(X,-1)
                direct=-1.
                if (support<=.37 or off>=1) and rho>.37:direct=G.offset_test(X)
                margin=max(direct,min(support-.37,1-off))
                size=float(np.max(S.norm2(X[0]).h));z=float(-np.max(X[0][2].h))
                if j==3 and i==0:z=max(z,float(-np.max(X[1][2].h)))
                vals=[cur,margin,rho,size,z,support]
                if not record(j,i,lo,hi,vals):todo.append([j,i,str(lo),str(hi),*vals])
                tests+=1
    if paid+sum((Q(h)-Q(l) for _,_,l,h,*_ in todo),Q())!=full:raise ArithmeticError("missing leaf")
    result=dict(field=field,front=front,source=src,diameter=dia_sha,prior=A.digest(o.prior),
                angles=o.angles,split=o.split,paid=str(paid),total=str(full),extrema=best,
                diameter_released=inherited,tests=tests,pending=todo)
    o.out.write_text(json.dumps(result)+"\n")
    print(json.dumps({**result,"pending":len(todo)}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("archive","front","prior","diameter","out"):p.add_argument(key,type=Path)
    p.add_argument("--angles",type=int,default=2304);p.add_argument("--split",type=int,default=3)
    p.add_argument("--expected",required=True)
    complete(p.parse_args())
