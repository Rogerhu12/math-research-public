"""Pay the geometry of an R433 complement by its literal Cartesian Hermite/Fourier jets."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj

C=load("3f95_short_waist_native_complement_gram")
G=load("3f95_short_waist_equator_front_geometry")
A,I,S,T,rat=C.A,C.I,C.S,C.T,C.rat
# One interval implementation owns all operands emitted by the angular bank.
G.G,G.I,G.S,G.rat=A,I,S,rat

def physical(j,tables,table,scale,mark):
    fields=[A.at(a,table) for a in tables]
    X=[[v[k] for k in range(3)] for v in fields]
    if mark:
        for z,b in zip(X,T.footprint(scale,0,0)):
            z[2]=z[2]+b
    return X

def offset_test(X):
    p,v,u=X[:3]
    normal=T.scales(-1,S.cross(v,u))
    length=S.norm2(normal).sqrt()
    if np.any(length.l<=0):return -np.inf
    n=[q/length for q in normal]
    pn=S.dot(p,n);a=S.dot(p[:2],n[:2]);b=S.norm2(n[:2])
    lower=np.inf
    for i in range(64):
        w=S.box(S.tube*(Q(i,32)-1),S.tube*(Q(i+1,32)-1))
        rho=S.norm2([p[j]+w*n[j] for j in (0,1)]).sqrt()
        if np.any(rho.l<=0):return -np.inf
        C=pn+w-rat(S.axis)*(a+w*b)/rho
        lower=min(lower,float(np.min(C.l)))
    return lower

def main(o):
    path=o.archive
    if A.digest(path)!=o.expected or A.digest(o.front)!=C.FRONT:raise ValueError("field/annulus")
    with np.load(path,allow_pickle=False) as f,np.load(o.front,allow_pickle=False) as ft:
        if str(f["target"])!=C.TARGET or str(f["front"])!=C.FRONT or not np.array_equal(f["c5"][-1],ft["coef"][0]) or f["x5"][-1]!=ft["v"][0]:
            raise ValueError("fixed-metric opening")
        body={j:C.chart_coordinates(f,j) for j in (3,4,5)};degree=f["c3"].shape[2]-1
    if o.angles%2 or o.split<1:raise ValueError("even full circle and positive subdivision")
    # The original R433 annulus has its own complete curvature and normal-offset certificate.
    bank=G.Cells(o.angles,degree)
    prior=None;prefix=[];paid=Q();full=Q(2)+body[5][0][-1]
    source=A.digest(__file__)
    if o.prior:
        prior=json.loads(o.prior.read_text())
        if prior["field"]!=o.expected or prior["front"]!=C.FRONT or prior["source"]!=source:
            raise ValueError("foreign frontier")
        paid=Q(prior["paid"])
        pending={(row[0],row[1]):[] for row in prior["pending"]}
        for j,i,lo,hi,*_ in prior["pending"]:pending[j,i].append((Q(lo),Q(hi)))
        if paid+sum((hi-lo for v in pending.values() for lo,hi in v),Q())!=full:raise ValueError("incomplete old coverage")
        prefix=prior["extrema"]
    else:pending=None
    best=prefix or [1e100,1e100,1e100,0.,1e100,1e100]
    todo=[];tested=0;newmass=Q()
    for j in (3,4,5):
        axis,data=body[j]
        for i,(a,b) in enumerate(zip(axis,axis[1:])):
            if pending is not None and (j,i) not in pending:continue
            roots=[(a,b)] if pending is None else pending[j,i]
            pc=A.hermite(a,b,data[i],data[i+1]);h=rat(b-a)
            dv=[(k+1)*v/h for k,v in enumerate(pc[1:])]
            da=[(k+1)*v/h for k,v in enumerate(dv[1:])]
            tables=[[bank.eval(v,d) for v in z] for z,d in ((pc,0),(dv,0),(pc,1),(da,0),(dv,1),(pc,2))]
            for l,r in roots:
                extra=([Q(7,120),Q(13,120)] if j==4 else [])
                cuts=sorted({l+(r-l)*k/o.split for k in range(o.split+1)}|{q for q in extra if l<q<r})
                for lo,hi in zip(cuts,cuts[1:]):
                    t=S.box((lo-a)/(b-a),(hi-a)/(b-a));native=S.box(lo,hi)
                    marked=j==4 and lo<Q(13,120) and hi>Q(7,120)
                    X=physical(j,tables,t,native,marked)
                    cur,support,off,rho=T.features(X,-1)
                    # The first certificate uses a Lipschitz estimate for all normal distances.
                    # Near the small inner ring price the exact radial support on every distance instead.
                    direct=-1.
                    if (support<=.37 or off>=1.) and rho>.37:
                        direct=offset_test(X)
                    off_margin=max(min(support-.37,1-off),direct)
                    p=X[0];norm=float(np.max(S.norm2(p).h))
                    # All three charts parameterize the lower half. An interval reaching
                    # the horizontal equator may certify the strict sign through its derivative.
                    zmargin=float(-np.max(p[2].h))
                    if j==3 and i==0:zmargin=max(zmargin,float(-np.max(X[1][2].h)))
                    vals=[cur,off_margin,rho,norm,zmargin,support]
                    if not all(np.isfinite(x) for x in vals):raise ArithmeticError("nonfinite cell")
                    if cur<=0 or off_margin<=0 or rho<=.37 or norm>=3.4225 or zmargin<=0:
                        todo.append([j,i,str(lo),str(hi),*vals])
                    else:
                        newmass+=hi-lo
                        for k,val in enumerate(vals):
                            best[k]=(max if k==3 else min)(best[k],val)
                    tested+=1
        print("geometry chart",j,"processed",tested,"remaining",len(todo),flush=True)
    paid+=newmass
    if paid+sum((Q(r[3])-Q(r[2]) for r in todo),Q())!=full:raise ArithmeticError("native coverage")
    result=dict(field=o.expected,front=C.FRONT,source=source,paid=str(paid),total=str(full),angles=o.angles,split=o.split,
                extrema=best,tests=tested,pending=todo,prior=A.digest(o.prior) if o.prior else None)
    o.out.write_text(json.dumps(result)+"\n");print(json.dumps({**result,"pending":len(todo)}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("archive","front","out"):p.add_argument(name,type=Path)
    p.add_argument("--expected",required=True);p.add_argument("--angles",type=int,default=1536)
    p.add_argument("--split",type=int,default=4);p.add_argument("--prior",type=Path)
    main(p.parse_args())

