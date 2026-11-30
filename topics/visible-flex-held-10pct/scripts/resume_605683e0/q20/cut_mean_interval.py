#!/usr/bin/env python3
"""Directed dyadic enclosure of the 384-node physical zeroth momentum at full q20."""
import argparse
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from resume import SCRIPTS, read, verified

D=1<<130


class I:
    """Closed intervals with endpoints n/2^130; all operations round outward."""
    __slots__=("l","h")
    def __init__(self,l,h=None):
        if h is None:
            f=F(l)*D
            self.l=f.numerator//f.denominator
            self.h=-(-f.numerator//f.denominator)
        else:
            self.l,self.h=l,h
    def __add__(self,other):
        x=box(other)
        return I(self.l+x.l,self.h+x.h)
    __radd__=__add__
    def __neg__(self):
        return I(-self.h,-self.l)
    def __sub__(self,other):
        return self+(-box(other))
    def __rsub__(self,other):
        return box(other)-self
    def __mul__(self,other):
        x=box(other); t=(self.l*x.l,self.h*x.l,self.l*x.h,self.h*x.h)
        return I(min(t)//D,-(-max(t)//D))
    __rmul__=__mul__
    def inv(self):
        assert self.l*self.h>0
        return I(D**2//self.h,-(-D**2//self.l))
    def __truediv__(self,other):
        return self*box(other).inv()
    def sqrt(self):
        assert self.l>=0
        lo=isqrt(self.l*D);hi=isqrt(self.h*D)
        return I(lo,hi+(hi*hi!=self.h*D))
    def show(self):
        return [str(F(self.l,D)),str(F(self.h,D))]


def box(x):
    return x if isinstance(x,I) else I(x)


def angle_table():
    # cos(pi/3)=1/2; six positive half-angles give cos(pi/192).
    c=I(F(1,2))
    for _ in range(6):
        c=((1+c)/2).sqrt()
    s=(1-c*c).sqrt()
    cos=[I(1)];sin=[I(0)]
    for k in range(1,97):
        a,b=cos[-1],sin[-1]
        cos.append(a*c-b*s);sin.append(b*c+a*s)
    cos[-1]=I(0);sin[-1]=I(1)
    for k in range(97,384):
        j=k%96; quadrant=k//96
        co,si=(( -sin[j],cos[j]),(-cos[j],-sin[j]),(sin[j],-cos[j]))[quadrant-1]
        cos.append(co);sin.append(si)
    return cos,sin


def means(heights,slopes,m,material_zs,r,w,angles,shifts):
    E=1+w*w;rootE=E.sqrt()
    c,s=angles;total=[I(0) for delta in shifts]
    for n in range(384):
        P=sum(-j*h*s[n*j%384] for j,h in zip(m,heights))/(r*w)
        Pt=sum(-j*j*h*c[n*j%384] for j,h in zip(m,heights))/(r*w)
        ur=rootE*(material_zs+sum(a*c[n*j%384] for j,a in zip(m,slopes)))
        S=1-w*w*P*P
        for i,d in enumerate(shifts):
            K=(ur+d)/w-1
            T=2*K+K*K+E*P*P
            u=w*w*T
            sd=(1-u).sqrt()
            fc=u*(2+sd)/(2*sd*(1+sd)*(1+sd))
            gc=w*w*(P*P+S*T/(1+sd))/(S*sd)
            q=(K*K+E*P*P)/2+K*Pt+T*fc+(1+K)*Pt*gc
            total[i]=total[i]+q
    return [(rootE*material_zs+d)/w-1+v/384 for d,v in zip(shifts,total)]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--archive",type=Path,required=True)
    a=ap.parse_args();archive=a.archive.resolve()
    _,full=verified(archive)
    d=read(archive/"q20-H.json")
    r,w=I(d["cut"]["radius"]),I(d["cut"]["backgroundSlope"])
    g=read(SCRIPTS.parent/"notes/2026-11-29-f9f458c8-q20-actual-meridian-distance.json")
    zs=I(F(g["cut"]["shared_mean_z_s_ss"][1]["exact"]))
    angles=angle_table();slopes=list(map(I,d["Hs"]))
    shifts=list(map(I,[F(0),F("5.9e-13"),F("6.2e-13")]))
    rows={}
    for key,h in [("worker",full),("unremeshed_signed_prefix",[-x for x in d["H"]])]:
        m=means(list(map(I,h)),slopes,d["modes"],zs,r,w,angles,shifts)
        assert m[0].h<0 and m[1].h<0<m[2].l
        rows[key]=[dict(physical_mean_slope_added=shift.show(),moment=moment.show(),
                        display=[v/D for v in (moment.l,moment.h)]) for shift,moment in zip(shifts,m)]
    print(json.dumps(dict(scope="Exact mathematical 384-node trigonometric quadrature, native input binary64 treated as rationals; cut only.",
                          denominator_bits=130,rows=rows),indent=2))


if __name__=="__main__":
    main()
