"""Evaluate the six real equatorial markers of a corrected rotational shoulder family."""
from fractions import Fraction as Q
import importlib.util
import itertools
from pathlib import Path
import sys

import numpy as np

sp=importlib.util.spec_from_file_location('compatible_positions',Path(__file__).with_name('3f95_strong_waist_rich_revolution_positions.py'))
P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
W=P.A.Witness


class Triangle:
    def __init__(self,native):
        with np.load(native,allow_pickle=False) as z:
            n=int(z['spans']);self.ks=z['ks'];mult=int(z['equator_multiplicity'])
            co=z['c'].reshape(n+mult-2,2*len(self.ks)+1,3)
            self.native=W.half_controls(co,n,mult)
        self.base_floor=Q(W.compute(native)['triangle_rms_lower'])
        root=W.sqrtbox(W.Box(3))*Q(1,2)
        self.cos=[W.Box(n)*Q(1,2) for n in (2,1,-1,-2,-1,1)]
        self.sin=[W.Box(0),root,root,W.Box(0),-root,-root]
        self.high=W.Box('1.5858100','1.5858113')
        self.low=2*W.Box('1.4816970305','1.4816970308')-self.high
        self.base=[self.sample(self.native,self.ks,i) for i in range(6)]

    def sample(self,controls,ks,n):
        tr=[W.Box(1)]+[self.cos[(int(k)*n)%6] for k in ks]+[self.sin[(int(k)*n)%6] for k in ks]
        return [sum(a*b for a,b in zip(tr,col,strict=True)) for col in controls.T]

    def lower(self,packed,s):
        co=W.half_controls(packed.reshape(s.nr,s.nu,3),s.spans,3)
        pair=[]
        for h in (0,1):
            points=[]
            for i in range(6):
                l=(i-h)%6
                z=[a+b for a,b in zip(self.base[l],self.sample(co,s.ks,l),strict=True)]
                rad=self.high if l%2==0 else self.low
                points.append((rad*self.cos[i]+self.cos[h]*z[0]-self.sin[h]*z[1],
                               rad*self.sin[i]+self.sin[h]*z[0]+self.cos[h]*z[1],z[2]))
            pair.append(points)
        low=Q(0)
        for ix in itertools.combinations(range(6),3):
            a,b=[W.sqrtbox(W.variance([p[i] for i in ix])) for p in pair]
            low=max(low,a.l-b.h,b.l-a.h)
        return low

def main():
    # Both original and remapped correction splines have exact parameter 1/2
    # at the six marks. Their radial controls are evaluated independently.
    triangle=Triangle(Path(sys.argv[1]))
    P.displacement=lambda co,s:(triangle.base_floor-triangle.lower(co,s))/2
    P.main()

if __name__=='__main__':main()
