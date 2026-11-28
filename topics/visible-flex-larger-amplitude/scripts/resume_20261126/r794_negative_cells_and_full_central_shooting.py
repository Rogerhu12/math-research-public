#!/usr/bin/env python3
"""Run 57. Actual negative-curvature windows and full developed strips of the fixed R787 central cylinder."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline
import r792_full_width_rectifying_center_shooting as rib
from r742_tilted_disk_two_jets import J,cap_s7
g=rib.g
BASE_STATIONS=rib.stations

def window(name,first,last,alpha,beta):
    a,b=sorted((first,last));return (name,a,b,a+(b-a)*alpha,b-(b-a)*beta)

@lru_cache(maxsize=12)
def windows(side,o):
    P=rib.domain(o)[0];out=[]
    if side==0:
        cut=g.old.old.material(o,True)[0]
        for j,(u,h,sg) in enumerate(g.old.old.clock_spec(True)[0]):
            if sg<0:continue
            a,b=cut+u+.07*h,cut+u+.93*h
            out.extend((window("right-upper-wall-"+str(j),a,b,.17,.17),window("right-lower-wall-"+str(j),P-b,P-a,.17,.17)))
        x=g.m.flat_material_s(np.array([.34,.52]),order=o)
        out.append(window("right-lower-disk-bend",P-x[1],P-x[0],.12,.12))
    else:
        ell,stop,_=g.wall.spec(o);half=g.m.LEFT_LENGTH/2
        def label(beta):
            target=ell-stop-g.wall.WALL_RAMP/2-g.wall.RADIUS*beta;a,b=0.,half
            for _ in range(53):
                m=(a+b)/2
                if m+(ell-half)*cap_s7(J(np.asarray(m/half))).v<target:a=m
                else:b=m
            return (a+b)/2
        hi,lo=label(.21),label(1.29)
        out.extend((window("left-lower-first-stroke",P-hi,P-lo,.18,.18),
                    window("left-upper-first-stroke",P+lo,P+hi,.18,.18)))
    return tuple(sorted(out,key=lambda z:z[1]))

class LocalControls(rib.Controls):
    def __init__(self,length,words,segments,arclength):
        self.length=length;degree=11;cuts=[];ranges=[]
        for _,_,_,low,high in segments:
            a,b=arclength(np.array([low,high]));ranges.append((a,b))
            cuts.extend(np.linspace(a,b,words+degree+1))
        k=np.r_[np.zeros(degree+1),np.unique(cuts),np.full(degree+1,length)]
        count=len(k)-degree-1
        ids=[i for i in range(count) if any(k[i]>=a and k[i+degree+1]<=b for a,b in ranges)]
        mat=np.eye(count)[:,ids];self.n=len(ids)
        self.b=BSpline(k,mat,degree,axis=0);self.db=self.b.derivative();self.db2=self.b.derivative(2)
        self.d=self.db.c[:len(self.db.t)-self.db.k-1]

def stations(a,b,o,n):
    P,dom=rib.domain(o);side=0 if abs(a-dom[0][0])<1e-9 else 1
    orig=BASE_STATIONS(a,b,o,n)
    q=np.unique(np.r_[orig,*[np.linspace(x[1],x[2],max(17,n//8+1)) for x in windows(side,o)]])
    return np.r_[q[:-1][np.diff(q)>5e-12],q[-1]]

class Arc(rib.Arc):
    def __init__(self,side,order,n,words):
        rib.stations=stations
        super().__init__(side,order,n,words,True)
        self.regions=windows(side,order);self.ctrl=LocalControls(self.length,words,self.regions,self.rmap)
