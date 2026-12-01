"""Enclose the complete complementary Gram of three native R395 position charts."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location("annulus",Path(__file__).with_name("3f95_short_waist_equator_front_gram_cover.py"))
A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)
I,S,T,rat=A.I,A.S,A.T,A.rat
FRONT="47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596"
TARGET="R395-original-angular-mean-and-original-inner-marks"

def scalar(v):
    return I(np.asarray(v.l).reshape(-1)[0],np.asarray(v.h).reshape(-1)[0])

def metric(root,j,left,right):
    if j==3:l,r=1-right,1-left;kind="inner";sign=-1
    else:l,r=left,right;kind="flat" if j==4 else "outer";sign=1
    _,raw=T.radial_root([(l,r)],kind,root,r<=S.d)
    r,rv,rw,z,zv,zw,b,bv,bw,c,cv,cw=map(scalar,raw)
    a=rat(S.eps**2/2)
    e=rv.square()+zv.square()+a*(10*bv.square()+cv.square())
    g=r.square()+a*(64*b.square()+9*c.square())
    de=2*sign*(rv*rw+zv*zw+a*(10*bv*bw+cv*cw))
    dg=2*sign*(r*rv+a*(64*b*bv+9*c*cv))
    return e,g,de,dg

def chart_coordinates(raw,j):
    c=raw["c"+str(j)]
    axis=list(map(Q,raw["x"+str(j)].tolist()))
    if not all(b>a for a,b in zip(axis,axis[1:])) or axis[0]!=0:raise ValueError("native nodes")
    xyz=[A.pack(v) for v in c]
    if j==3:
        lhs=xyz[0].l.copy();rhs=xyz[0].h.copy()
        lhs[0,:,2]=rhs[0,:,2]=0.
        lhs[1,:,:2]=rhs[1,:,:2]=0.
        w=rat(Q(-400,391))*xyz[0][1,:,2]
        lhs[2,:,2]=w.l;rhs[2,:,2]=w.h
        xyz[0]=I(lhs,rhs)
    if j!=4:
        k=-1 if j==3 else 0
        peg=A.pack(raw["c4"][0 if j==3 else -1])
        scale=[I(1),rat(Q(25,4))*I(2).sqrt(),rat(Q(625,8))]
        xyz[k]=I(np.stack([(peg[a]*scale[a]).l for a in range(3)]),np.stack([(peg[a]*scale[a]).h for a in range(3)]))
    return axis,xyz

def main(o):
    if o.angles%2 or o.split<1:raise ValueError("even circle and positive subdivisions required")
    if A.digest(o.archive)!=o.expected or A.digest(o.front)!=FRONT:raise ValueError("physical source mismatch")
    with np.load(o.archive,allow_pickle=False) as raw,np.load(o.front,allow_pickle=False) as front:
        if str(raw["front"])!=FRONT or str(raw["target"])!=TARGET:raise ValueError("fixed R395 family")
        if not np.array_equal(raw["c5"][-1],front["coef"][0]) or raw["x5"][-1]!=front["v"][0]:raise ValueError("R433 boundary changed")
        bodies={j:chart_coordinates(raw,j) for j in (3,4,5)};degree=raw["c3"].shape[2]-1
        if any(raw["c"+str(j)].shape[1:]!=(3,degree+1,3) for j in (3,4,5)):raise ValueError("fields")
    bank=A.Nodes(o.angles,degree);norm=1-(A.N.M.E.PI*(2*degree)/o.angles).square()/2
    if norm.l<=.4:raise ValueError("angular norming")
    root=S.F.Bound()
    output=[];U=0.;L=0.;mass=Q();total=Q()
    for j in (3,4,5):
        axis,data=bodies[j]
        splits=({1-S.d} if j==3 else {Q(1,6)} if j==4
                else {S.d}|{v for a,b,*_ in root.pieces for v in (a,b)})
        cur=0.;lower=0.;where=None;cells=0
        for i,(a,b) in enumerate(zip(axis,axis[1:])):
            pc=A.hermite(a,b,data[i],data[i+1]);h=rat(b-a)
            V=[bank.eval((k+1)*pc[k+1]/h,0) for k in range(5)]
            Uu=[bank.eval(c,1) for c in pc]
            E,F,G=A.product(V,V),A.product(V,Uu),A.product(Uu,Uu)
            dE=[(k+1)*c/h for k,c in enumerate(E[1:])]
            dF=[(k+1)*c/h for k,c in enumerate(F[1:])]
            dG=[(k+1)*c/h for k,c in enumerate(G[1:])]
            cuts=sorted({a+(b-a)*k/o.split for k in range(o.split+1)}|{v for v in splits if a<v<b})
            for l,r in zip(cuts,cuts[1:]):
                mid=(l+r)/2;t=rat((mid-a)/(b-a));box=S.box((l-a)/(b-a),(r-a)/(b-a));w=S.box(l-mid,r-mid)
                e0,g0,_,_=metric(root,j,mid,mid);e,g,de,dg=metric(root,j,l,r)
                ec=A.at(E,t)-e0;gc=A.at(G,t)-g0;fc=A.at(F,t)
                ee=(ec+w*(A.at(dE,box)-de))/e
                gg=(gc+w*(A.at(dG,box)-dg))/g
                ff=(fc+w*A.at(dF,box))/(e*g).sqrt()
                op=((ee+gg).square().sqrt()+((ee-gg).square()+4*ff.square()).sqrt())/(2*norm)
                val=float(op.h.max())
                ee0,gg0,ff0=ec/e0,gc/g0,fc/(e0*g0).sqrt()
                pl=((ee0+gg0).square().sqrt()+((ee0-gg0).square()+4*ff0.square()).sqrt())/2
                # Bare samples away from the spatial supports of the four material marks.
                if j!=4 or l>=Q(1,6):
                    lower=max(lower,float(pl.l.max()))
                if j==4 and l<Q(13,120) and r>Q(7,120):
                    # At r in [1.007,1.013], the fixed target differs from the bare
                    # plane by db tensor db.  This exact quadratic term cancels.
                    # |db| <= 2*1e-7/.003*(4/3+6) on every actual marked disk.
                    grad=rat(2*Q(1,10**7)/Q(3,1000)*(Q(4,3)+6))
                    val=float((I(val)+2*(1+I(val)).sqrt()*grad).h)
                if not np.isfinite(val):raise ArithmeticError("unbounded cell")
                if val>cur:cur=val;where=[i,str(l),str(r)]
                cells+=1;mass+=r-l
        total+=axis[-1]-axis[0]
        output.append(dict(chart=j,cells=cells,upper=cur,lower=lower,where=where))
        U=max(U,cur);L=max(L,lower)
        print("completed chart",output[-1],flush=True)
    if mass!=total or total!=2+bodies[5][0][-1]:raise ArithmeticError("incomplete meridian")
    U=max(U,5.755678e-7)
    report=dict(archive=o.expected,source=A.digest(__file__),front=FRONT,angular=o.angles,split=o.split,charts=output,
                bare_and_marked_whole=U,unmarked_actual_point_lower=L,meridian_mass=str(mass),reflected_charts=3)
    o.out.write_text(json.dumps(report)+"\n");print(json.dumps(report),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("archive","front","out"):p.add_argument(name,type=Path)
    p.add_argument("--expected",required=True);p.add_argument("--angles",type=int,default=1536);p.add_argument("--split",type=int,default=3)
    main(p.parse_args())

