"""Tighten the unmarked native curvature rows by differentiating both Sylvester tests."""
import argparse
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np

def get(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

F=get("3f95_short_waist_native_complement_tube_finish")
G,A,S,I,rat=F.G,F.A,F.S,F.I,F.rat
KEYS=((1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3))

def setup(axis,raw,i,bank):
    a,b=axis[i:i+2];w=rat(b-a)
    co=A.hermite(a,b,raw[i],raw[i+1])
    pol=[co]
    for _ in range(3):pol.append([(k+1)*v/w for k,v in enumerate(pol[-1][1:])])
    k=bank.k;freq=np.r_[0,np.arange(1,k+1),np.arange(1,k+1)]
    boxes={};centers={}
    for d,j in KEYS:
        t=pol[d]
        if j>=2:t=[v*I(-freq[:,None]**2) for v in t]
        centers[d,j]=[bank.nodes.eval(v,j%2) for v in t]
        boxes[d,j]=[bank.eval(v,j%2) for v in t]
    return centers,boxes

def tests(jets,derivatives=False):
    v,u,aa,bb,dd=[jets[k] for k in KEYS[:5]]
    N=S.cross(v,u);norm=S.norm2(N).sqrt();n=[p/norm for p in N]
    g=[S.norm2(v),S.dot(v,u),S.norm2(u)]
    h=[S.dot(n,x) for x in (aa,bb,dd)]
    cap=rat(Q(100,37))
    dI=[];dII=[]
    if derivatives:
        for t in ((1,0),(0,1)):
            v1=jets[1+t[0],t[1]];u1=jets[t[0],1+t[1]]
            vvv=[jets[k[0]+t[0],k[1]+t[1]] for k in KEYS[2:5]]
            N1=[a+b for a,b in zip(S.cross(v1,u),S.cross(v,u1))]
            nd=S.dot(n,N1);n1=[(a-b*nd)/norm for a,b in zip(N1,n)]
            dI.append([2*S.dot(v,v1),S.dot(v1,u)+S.dot(v,u1),2*S.dot(u1,u)])
            dII.append([S.dot(n1,q)+S.dot(n,r) for q,r in zip((aa,bb,dd),vvv)])
    out=[]
    for sign in (-1,1):
        e,f,g0=[cap*q+sign*b for q,b in zip(g,h)]
        if not derivatives:
            out.append((e,g0,e*g0-f.square()))
        else:
            tmp=[]
            for q,r in zip(dI,dII):
                e1,f1,g1=[cap*y+sign*z for y,z in zip(q,r)]
                tmp.append((e1,g1,e1*g0+e*g1-2*f*f1))
            out.append(tmp)
    return out

def evaluate(c,b,t,box,rad,ang):
    center={k:[a for a in A.at(c[k],t)] for k in KEYS[:5]}
    cell={k:[a for a in A.at(b[k],box)] for k in KEYS}
    C=tests(center);D=tests(cell,True)
    vals=[u+q*rad+r*ang for z,der in zip(C,D) for u,q,r in zip(z,der[0],der[1])]
    return min(float(v.l.min()) for v in vals)

def main(o):
    prior=json.loads(o.prior.read_text());src=A.digest(__file__)
    if A.digest(o.archive)!=o.expected or prior["field"]!=o.expected or prior["front"]!=F.C.FRONT:
        raise ValueError("field")
    if prior["source"] not in (A.digest(F.__file__),src) or A.digest(G.__file__)!=F.LEGACY:
        raise ValueError("curvature ancestry")
    if not 0<o.angles or o.angles%2 or o.split<1:raise ValueError("angular/radial lattice")
    paid=Q(prior["paid"]);full=Q(prior["total"]);best=prior["extrema"].copy()
    debt={}
    for j,i,l,h,*vals in prior["pending"]:
        if j!=5 or not(vals[1]>0 and vals[2]>.37 and vals[4]>0):raise ValueError("unpaid other condition")
        debt.setdefault(i,[]).append((Q(l),Q(h),vals))
    if paid+sum((b-a for rows in debt.values() for a,b,_ in rows),Q())!=full:raise ValueError("old mass")
    with np.load(o.archive,allow_pickle=False) as f:
        axis,data=F.C.chart_coordinates(f,5);degree=f["c5"].shape[2]-1
    bank=G.G.Cells(o.angles,degree)
    angle=S.box(-Q(1,o.angles),Q(1,o.angles))*A.N.M.E.PI
    todo=[];new=0
    for i,roots in sorted(debt.items()):
        a,b=axis[i:i+2];cent,box=setup(axis,data,i,bank)
        for left,right,vals in roots:
            for j in range(o.split):
                l=left+(right-left)*j/o.split;r=left+(right-left)*(j+1)/o.split;mid=(l+r)/2
                margin=evaluate(cent,box,rat((mid-a)/(b-a)),S.box((l-a)/(b-a),(r-a)/(b-a)),S.box(l-mid,r-mid),angle)
                if not np.isfinite(margin):raise ValueError("nonfinite")
                v=[max(margin,vals[0]),*vals[1:]]
                if v[0]<=0:todo.append([5,i,str(l),str(r),*v])
                else:
                    paid+=r-l
                    best=[(max if k==3 else min)(x,y) for k,(x,y) in enumerate(zip(best,v))]
                new+=1
    if paid+sum((Q(h)-Q(l) for _,_,l,h,*_ in todo),Q())!=full:raise ValueError("missing cells")
    out=dict(field=o.expected,front=F.C.FRONT,source=src,prior=A.digest(o.prior),diameter=prior["diameter"],
             paid=str(paid),total=str(full),extrema=best,tests=new,angles=o.angles,split=o.split,pending=todo)
    o.out.write_text(json.dumps(out)+"\n");print(json.dumps({**out,"pending":len(todo)}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("archive","prior","out"):p.add_argument(k,type=Path)
    p.add_argument("--expected",required=True);p.add_argument("--angles",type=int,default=1536)
    p.add_argument("--split",type=int,default=1)
    main(p.parse_args())
