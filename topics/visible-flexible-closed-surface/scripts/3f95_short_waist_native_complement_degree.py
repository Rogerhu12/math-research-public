"""Determine the degree of cylindrical ray projection of each native closed position."""
import argparse
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np

s=importlib.util.spec_from_file_location("cover",Path(__file__).with_name("3f95_short_waist_native_complement_gram.py"))
C=importlib.util.module_from_spec(s);s.loader.exec_module(C)
A,I,S,rat=C.A,C.I,C.S,C.rat

def normsum(v):
    x=I(0)
    for a in v:x=x+I(np.maximum(abs(a.l),abs(a.h)))
    return x

def circle(raw):
    p=A.pack(raw[0]);k=(len(p.l)-1)//2
    radius=I(float(raw[0,1,0].real)*2)
    l=p.l.copy();h=p.h.copy()
    for row,axis in ((1,0),(k+1,1)):
        z=p[row,axis]-radius
        l[row,axis],h[row,axis]=z.l,z.h
    amp=S.norm2([normsum(I(l[:,i],h[:,i])) for i in (0,1)]).sqrt()
    return radius-amp,radius+amp

def determine(o):
    if A.digest(o.front)!=C.FRONT or A.digest(o.archive)!=o.expected:raise ValueError("inputs")
    with np.load(o.front,allow_pickle=False) as f,np.load(o.archive,allow_pickle=False) as g:
        c=f["coef"].copy();v=list(map(Q,f["v"]))
        if str(g["target"])!=C.TARGET or str(g["front"])!=C.FRONT or not np.array_equal(g["c5"][-1],c[0]):raise ValueError("seam")
        lo,_=circle(c[-1]);_,hi=circle(g["c3"][0])
        if lo.l<=rat(S.axis).h or hi.h>=rat(S.axis).l:raise ValueError("two horizontal circles")
        if np.any(c[-1,0,:,2]):raise ValueError("outer circle height")
    zmin=1.e100
    for i,(a,b) in enumerate(zip(v,v[1:])):
        left,right=A.pack(c[i]),A.pack(c[i+1])
        if i==len(v)-2:
            rl=right.l.copy();rh=right.h.copy()
            q=rat(Q(400,391))*right[1,0,2]
            rl[2,0,2],rh[2,0,2]=q.l,q.h
            right=I(rl,rh)
        co=A.hermite(a,b,left,right)
        dz=[(j+1)*p[:,2]/rat(b-a) for j,p in enumerate(co[1:])]
        for j in range(4):
            y=A.at(dz,S.box(Q(j,4),Q(j+1,4)))
            bound=y[0]-normsum(y[1:])
            zmin=min(zmin,float(bound.l))
    if zmin<=0:raise ValueError("annulus height direction")
    return dict(field=o.expected,front=C.FRONT,source=A.digest(__file__),outer_radial_lower=float(lo.l),
                inner_radial_upper=float(hi.h),central_vertical_speed_lower=zmin,central_panels=4*(len(v)-1))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("archive","front"):p.add_argument(key,type=Path)
    p.add_argument("--expected",required=True)
    print(json.dumps(determine(p.parse_args())))
