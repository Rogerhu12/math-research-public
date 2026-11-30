"""Directed midpoint enclosure of either complete R395 meridian and submesh primitive endpoints."""
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import importlib.util

import numpy as np

def module(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

G=module('3f95_short_waist_rolled_band_cover')
S,I,rat=G.S,G.I,G.rat

def speed(v,outer,early,second=False):
    side=1 if outer else -1
    b=S.box(S.F.lo,S.F.hi) if outer else rat(Q(1,5))
    w=(2-v.square()).sqrt()
    y=side*v*w
    y1=2*side*(1-v.square())/w
    r1=(rat(S.a)+6*b*S.powi(y,5))*y1
    x=v/rat(S.d)
    z1=-rat(S.c)*(rat(S.d)*S.powi(x,4)*(5-6*x+2*x.square()) if early else 2*v-rat(S.d))
    g=(r1.square()+z1.square()).sqrt()
    if not second:return g
    y2=side*(-4*v/w+2*v*(1-v.square())/S.powi(w,3))
    y3=side*(I(-4)/w-4*v.square()/S.powi(w,3)+2*(1-3*v.square())/S.powi(w,3)+6*v.square()*(1-v.square())/S.powi(w,5))
    r2=(rat(S.a)+6*b*S.powi(y,5))*y2+30*b*S.powi(y,4)*y1.square()
    r3=(rat(S.a)+6*b*S.powi(y,5))*y3+90*b*S.powi(y,4)*y1*y2+120*b*S.powi(y,3)*S.powi(y1,3)
    z2=-rat(S.c)*(S.powi(x,3)*(20-30*x+12*x.square()) if early else 2)
    z3=-rat(60*S.c/S.d)*x.square()*(1-x).square() if early else I(0)
    return g,(r2.square()+z2.square()+r1*r3+z1*z3)/g-(r1*r2+z1*z2).square()/S.powi(g,3)

class Arc:
    def __init__(self,outer,n):
        self.outer=outer
        self.nodes=sorted({Q(i,n) for i in range(n+1)}|{S.d})
        lo=[];hi=[]
        for off in range(0,len(self.nodes)-1,1024):
            rows=list(zip(self.nodes[off:off+1024],self.nodes[off+1:off+1025]))
            for early in (True,False):
                cells=[(l,h) for l,h in rows if (h<=S.d)==early]
                if not cells:continue
                v=S.rows([S.box(l,h) for l,h in cells])
                mid=S.rows([rat((l+h)/2) for l,h in cells])
                width=S.rows([rat(h-l) for l,h in cells])
                a,dd=speed(v,outer,early,True)
                error=I(np.maximum(-dd.l,dd.h))*S.powi(width,3)/24
                integral=speed(mid,outer,early)*width+I(-error.h,error.h)
                direct=a*width
                low=np.maximum(integral.l,direct.l);high=np.minimum(integral.h,direct.h)
                assert np.all(low<=high) and np.all(low>0)
                lo.extend(low.ravel());hi.extend(high.ravel())
        assert len(lo)+1==len(self.nodes)
        gamma=rat(Q(2*len(lo),2**52))
        self.lo=np.maximum(0,S.D.down(np.r_[0,np.cumsum(lo)]*(1-gamma.h)))
        self.hi=S.D.up(np.r_[0,np.cumsum(hi)]*(1+gamma.h))
        self.gap=rat(Q(28,25)-G.U.rb if outer else G.U.r0-1)
        self.length=2*(I(self.lo[-1],self.hi[-1])+self.gap)
    @lru_cache(maxsize=4096)
    def point(self,x):
        i=bisect_right(self.nodes,x)-1
        a=self.nodes[i];prior=I(self.lo[i],self.hi[i])
        if a==x:return prior
        assert a<x<self.nodes[i+1]
        return prior+rat(x-a)*speed(S.box(a,x),self.outer,x<=S.d)
    def primitive(self,l,h):
        return I(self.point(l).l,self.point(h).h)

if __name__=='__main__':
    for outer in (True,False):
        a=Arc(outer,2048);old=G.NativeArc(outer,2048)
        assert a.length.l>=old.length.l and a.length.h<=old.length.h
        print('outer',outer,'length',a.length.l,a.length.h,'old width',(old.length.h-old.length.l).item(),'new width',(a.length.h-a.length.l).item())
