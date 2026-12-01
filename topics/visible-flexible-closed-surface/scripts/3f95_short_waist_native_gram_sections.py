"""Independently cover and assemble native Gram on a partition of the exact radial panels."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

s=importlib.util.spec_from_file_location("C",Path(__file__).with_name("3f95_short_waist_native_complement_gram.py"))
C=importlib.util.module_from_spec(s);s.loader.exec_module(C)
A,I,S,rat=C.A,C.I,C.S,C.rat

def open_field(o):
    if A.digest(o.archive)!=o.expected or A.digest(o.front)!=C.FRONT:raise ValueError("archives")
    f=np.load(o.archive,allow_pickle=False)
    with np.load(o.front,allow_pickle=False) as g:
        if str(f["target"])!=C.TARGET or str(f["front"])!=C.FRONT or not np.array_equal(f["c5"][-1],g["coef"][0]) or f["x5"][-1]!=g["v"][0]:raise ValueError("whole family")
    return f

def run(o):
    j=o.chart
    with open_field(o) as f:
        x,c=C.chart_coordinates(f,j)
        k=f["c3"].shape[2]-1
    if not (0<=o.first<o.last<len(x) and o.angles>0 and o.angles%2==0 and o.split>=1):raise ValueError("layout")
    root=S.F.Bound();bank=A.Nodes(o.angles,k);fac=1-(A.N.M.E.PI*(2*k)/o.angles).square()/2
    if fac.l<=.4:raise ValueError("angular norming")
    cuts=({1-S.d} if j==3 else {Q(1,6)} if j==4 else {S.d}|{v for a,b,*_ in root.pieces for v in (a,b)})
    lam=0.;low=0.;mass=Q();count=0
    for i in range(o.first,o.last):
        a,b=x[i:i+2];h=rat(b-a);p=A.hermite(a,b,c[i],c[i+1])
        V=[bank.eval((q+1)*v/h,0) for q,v in enumerate(p[1:])];U=[bank.eval(v,1) for v in p]
        mat=[A.product(V,V),A.product(V,U),A.product(U,U)];der=[[(q+1)*v/h for q,v in enumerate(row[1:])] for row in mat]
        points=sorted({a+(b-a)*v/o.split for v in range(o.split+1)}|{v for v in cuts if a<v<b})
        for l,r in zip(points,points[1:]):
            mid=(l+r)/2;t=rat((mid-a)/(b-a));uu=S.box((l-a)/(b-a),(r-a)/(b-a));ds=S.box(l-mid,r-mid)
            e0,g0,_,_=C.metric(root,j,mid,mid);e,g,de,dg=C.metric(root,j,l,r)
            ee,ff,gg=[A.at(row,t) for row in mat];ee=ee-e0;gg=gg-g0
            x0,y0,z0=ee/e0,ff/(e0*g0).sqrt(),gg/g0
            d1,d12,d2=[A.at(row,uu) for row in der]
            x1,y1,z1=(ee+ds*(d1-de))/e,(ff+ds*d12)/(e*g).sqrt(),(gg+ds*(d2-dg))/g
            def norm(p,q,s):return ((p+s).square().sqrt()+((p-s).square()+4*q.square()).sqrt())/2
            high=float((norm(x1,y1,z1)/fac).h.max())
            if j!=4 or l>=Q(1,6):low=max(low,float(norm(x0,y0,z0).l.max()))
            if j==4 and l<Q(13,120) and r>Q(7,120):
                grad=rat(2*Q(1,10**7)/Q(3,1000)*(Q(4,3)+6));high=float((I(high)+2*(1+I(high)).sqrt()*grad).h)
            if not np.isfinite(high):raise ValueError("finite cell")
            lam=max(lam,high);mass+=r-l;count+=1
    if mass!=x[o.last]-x[o.first]:raise ValueError("width")
    return dict(chart=j,first=o.first,last=o.last,angles=o.angles,split=o.split,upper=lam,lower=low,width=str(mass),cells=count)

def assemble(o):
    with open_field(o) as f:axis={j:list(map(Q,f["x"+str(j)])) for j in (3,4,5)}
    U=5.755678e-7;L=0.;mass=Q();nc=0;hashes=[];src=A.digest(__file__)
    for j,x in axis.items():
        rows=[]
        for path in o.parts.glob("piece-*.json"):
            d=json.loads(path.read_text())
            if d["chart"]==j:rows.append((d["first"],path,d))
        idx=0
        for i,path,d in sorted(rows):
            end=d["last"]
            if not (d["field"]==o.expected and d["front"]==C.FRONT and d["source"]==src and i==idx and i<end<len(x) and 0<=d["lower"]<=d["upper"] and np.isfinite(d["upper"]) and Q(d["width"])==x[end]-x[i]):raise ValueError("unmatched panel group")
            U=max(U,d["upper"]);L=max(L,d["lower"]);nc+=d["cells"];mass+=x[end]-x[i];hashes.append(A.digest(path));idx=end
        if idx!=len(x)-1:raise ValueError("incomplete chart")
    if mass!=2+axis[5][-1]:raise ValueError("incomplete torus")
    return dict(whole_upper=U,point_lower=L,width=str(mass),cells=nc,parts=hashes)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("archive","front","out"):p.add_argument(k,type=Path)
    p.add_argument("--expected",required=True);p.add_argument("--chart",type=int,choices=(3,4,5))
    p.add_argument("--first",type=int);p.add_argument("--last",type=int);p.add_argument("--parts",type=Path)
    p.add_argument("--angles",type=int,default=2304);p.add_argument("--split",type=int,default=4)
    o=p.parse_args();out=assemble(o) if o.parts else run(o);out.update(source=A.digest(__file__),field=o.expected,front=C.FRONT)
    o.out.write_text(json.dumps(out)+"\n");print(json.dumps({k:(len(v) if k=="parts" else v) for k,v in out.items()}))

