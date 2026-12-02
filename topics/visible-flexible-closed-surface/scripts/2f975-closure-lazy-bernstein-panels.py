"""Construct the original directed quintic Bernstein panels only when a consumer requests them."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import numpy as np


def install(T,capacity=10):
    if capacity<=0:raise ValueError('positive panel cache required')
    original=T.Coeff;I,S=T.I,T.S;nodes=[Q(j,5) for j in range(6)]
    inv=T.inv_q([[math.comb(5,i)*v**i*(1-v)**(5-i) for i in range(6)] for v in nodes])
    @lru_cache(maxsize=96)
    def weights(n,mult,j):return T.six_weights(j,inv,n,mult)
    class Coeff(original):
        def __init__(self,path,rad):
            with np.load(path,allow_pickle=False) as raw:
                c=raw['c'];self.ks=raw['ks'];self.n=int(raw['spans']);self.mult=int(raw['equator_multiplicity']) if 'equator_multiplicity' in raw else 1
                if c.dtype!=np.float64 or not np.isfinite(c).all() or float(raw['eps'])!=1/400:raise ValueError('unexpected physical packet')
                if np.any(self.ks!=np.arange(1,len(self.ks)+1)) or len(raw['roots'])!=2 or not float(S.F.lo)<raw['roots'][0]<float(S.F.hi) or raw['roots'][1]!=.2:raise ValueError('foreign outer waist')
                if self.mult not in (1,3) or self.mult==3 and self.n%2:raise ValueError('invalid equatorial knot sequence')
                self.sha=hashlib.sha256(c.tobytes()).hexdigest();tensor=np.pad(c.reshape(self.n+self.mult-2,1+2*len(self.ks),3),((3,3),(0,0),(0,0)))
            self.arc=T.Arc(rad);n,mult=self.n,self.mult
            class Panels:
                def __len__(_):return n
                @lru_cache(maxsize=capacity)
                def __getitem__(_,j):
                    if j<0:j+=n
                    if not 0<=j<n:raise IndexError(j)
                    left=j+(mult-1 if 2*j>=n else 0)
                    ctrl=T.stack([sum(T.rat(w)*I(z) for w,z in zip(row,tensor[left:left+6],strict=True)) for row in weights(n,mult,j)])
                    first=(ctrl[1:]-ctrl[:-1])*(5*n);second=(first[1:]-first[:-1])*(4*n);third=(second[1:]-second[:-1])*(3*n)
                    return [ctrl,first,second],[T.floorv(first),T.floorv(second),T.floorv(third)]
            self.bez=Panels()
    T.Coeff=Coeff


def main():
    p=argparse.ArgumentParser();p.add_argument('--kind',choices=['d3-two','c3-two','c3-five'],required=True)
    for n in ['native','reference','overlay','packet','out']:p.add_argument(n,type=Path)
    p.add_argument('--radius',type=Q,required=True)
    for n,v in [('rad',48),('angles',96),('phase',8),('batch',4),('tile',32),('arc',4096)]:p.add_argument('--'+n,type=int,default=v)
    o=p.parse_args();path=Path(__file__).with_name('2f975-closure-moving-shoulder-tube.py');s=importlib.util.spec_from_file_location('shoulder',path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);install(m.T);m.run(o)
    d=json.loads(o.out.read_text());d['lazy_bernstein_source']=m.F.sha(__file__);o.out.write_text(json.dumps(d));print(json.dumps(d),flush=True)


if __name__=='__main__':main()
