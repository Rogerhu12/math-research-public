"""Enclose the actual diameter using polygonal interpolation and exact cube directions."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

s=importlib.util.spec_from_file_location("cover",Path(__file__).with_name("3f95_short_waist_native_complement_gram.py"))
C=importlib.util.module_from_spec(s);s.loader.exec_module(C)
A,I,S,rat=C.A,C.I,C.S,C.rat

def vector_l1(raw,weights):
    mag=np.maximum(abs(raw.l),abs(raw.h))
    k=len(mag)
    high=np.nextafter((weights@mag)*(1+8*k*2**-52)+1e-300,np.inf)
    return S.norm2([I(v) for v in high]).sqrt()

def point_cloud(o):
    with np.load(o.archive,allow_pickle=False) as f,np.load(o.front,allow_pickle=False) as fr:
        if str(f["target"])!=C.TARGET or str(f["front"])!=C.FRONT or A.digest(o.front)!=C.FRONT or A.digest(o.archive)!=o.expected:
            raise ValueError("wrong position")
        if not np.array_equal(f["c5"][-1],fr["coef"][0]) or f["x5"][-1]!=fr["v"][0]:raise ValueError("annulus mismatch")
        charts=[C.chart_coordinates(f,j) for j in (3,4,5)]
        axis=list(map(Q,fr["v"].tolist()))
        packets=[A.pack(z) for z in fr["coef"]]
        end=packets[-1];l=end.l.copy();r=end.h.copy()
        value=rat(Q(400,391))*end[1,0,2]
        l[2,0,2],r[2,0,2]=value.l,value.h
        packets[-1]=I(l,r)
        charts.append((axis,packets));k=fr["coef"].shape[2]-1
    if o.angles<=0 or o.angles%2 or o.radial<1 or o.mesh<2:raise ValueError("sampling lattice")
    bank=A.Nodes(o.angles,k);weights=np.r_[0,np.arange(1,k+1),np.arange(1,k+1)]**2
    cloud=[];pad=0.;radial=0.;angular=0.;coords=0.
    for axis,values in charts:
        for i,(a,b) in enumerate(zip(axis,axis[1:])):
            coef=A.hermite(a,b,values[i],values[i+1])
            d2=[(j+2)*(j+1)*p for j,p in enumerate(coef[2:])]
            for j in range(o.radial):
                l,r=Q(j,o.radial),Q(j+1,o.radial)
                ci=S.box(l,r)
                acceleration=vector_l1(A.at(d2,ci),np.ones_like(weights))
                bend=vector_l1(A.at(coef,ci),weights)
                ev=acceleration*rat((r-l)**2/8)
                eu=bend*(2*A.N.M.E.PI/o.angles).square()/8
                radial=max(radial,float(ev.h));angular=max(angular,float(eu.h))
                pad=max(pad,float((ev+eu).h))
            for j in range(o.radial+int(i==len(axis)-2)):
                t=rat(Q(j,o.radial));p=bank.eval(A.at(coef,t),0)
                middle=(p.l+p.h)/2;radius=np.nextafter(np.maximum(middle-p.l,p.h-middle),np.inf)
                loss=S.norm2([I(float(r.max())) for r in radius]).sqrt()
                coords=max(coords,float(loss.h))
                cloud.append(middle.T)
    points=np.concatenate(cloud)
    if not np.isfinite(points).all() or np.abs(points).max()>4:raise ValueError("point bounds")
    return points,coords,pad,radial,angular

def calculate(o):
    points,coords,pad,radial,angular=point_cloud(o)
    dirs=[]
    for k in range(3):
        for a in range(-o.mesh,o.mesh+1):
            for b in range(-o.mesh,o.mesh+1):
                v=[a,b];v.insert(k,o.mesh);dirs.append(v)
    dirs=np.array(dirs,dtype=float)
    # The exact reflected half at the opposite sign of z shares these support queries.
    H=np.full(len(dirs),-np.inf);L=-H.copy()
    for start in range(0,len(points),512):
        p=points[start:start+512]
        for j in (1,-1):
            w=dirs.copy();w[:,2]*=j
            dots=p@w.T
            H=np.maximum(H,dots.max(axis=0));L=np.minimum(L,dots.min(axis=0))
    # A three-term dot of |coordinate|<=4 with integer |component|<=m costs <64*m*u.
    loss=rat(Q(128*o.mesh,2**52))
    width=(I(H)-I(L)+loss)/I((dirs*dirs).sum(axis=1)).sqrt()
    # Linear interpolation of the two native parameters gives a convex combination
    # of four true corner positions with an absolute Euclidean error bounded by pad.
    cover=(I(float(width.h.max()))+2*(I(coords)+I(pad)+rat(Q(1,10**7))))/rat(1-Q(1,4*o.mesh**2))
    return dict(field=o.expected,front=C.FRONT,source=A.digest(__file__),diameter_upper=float(cover.h),
                radial_remainder=radial,angular_remainder=angular,total_interpolation=pad,node_tolerance=coords,
                max_grid_width=float(width.h.max()),positions=len(points),directions=len(dirs),
                angular=o.angles,native=o.radial,cube_mesh=o.mesh)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for f in ("archive","front"):p.add_argument(f,type=Path)
    p.add_argument("--expected",required=True);p.add_argument("--angles",type=int,default=192)
    p.add_argument("--radial",type=int,default=1);p.add_argument("--mesh",type=int,default=12)
    print(json.dumps(calculate(p.parse_args())))

