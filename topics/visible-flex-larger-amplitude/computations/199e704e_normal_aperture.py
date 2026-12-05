"""Exact antipodal-distance lower bounds for two concentric material shoulder bands."""
import argparse
import importlib
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
from c9e73f4a_native_cartesian import restored
from c9e73f4a_normal_fit import METRIC,digest
gram=importlib.import_module('199e704e_normal_cauchy_gram')
base=importlib.import_module('199e704e_normal_vector')

def bounds(edges,profile,outer_left,band_left,band_right,outer_right,claim):
    a,x,y,b=map(Q,(outer_left,band_left,band_right,outer_right))
    cuts=sorted(set([a,x,y,b]+[z for z in edges if a<z<b]))
    left=Q(0);right=Q(0);minimum=None
    for l,r in zip(cuts,cuts[1:]):
        A,R=profile(l,r)
        if A[0]-sum(abs(t) for t in A[1:])<=0:raise ValueError('meridian rank')
        lower=R[0]-sum(abs(t) for t in R[1:])
        if lower<=0:raise ValueError('parallel rank')
        minimum=lower if minimum is None else min(lower,minimum)
        integral=(r-l)*sum(c/(j+1) for j,c in enumerate(A))
        if r<=x:left+=integral
        if l>=y:right+=integral
    d=min(2*left,2*right,3*minimum)
    if d<=Q(claim):raise ArithmeticError('distance certificate failed')
    # pi < 355/113 and the positive square root is monotone.
    if Q(claim)**2*(1-Q(1,1000000))<=(Q('0.256926')*Q(355,113))**2:
        raise ArithmeticError('reach threshold failed')
    print('cells',len(cuts)-1,'left',float(left),'right',float(right),'r_min',float(minimum),'strict_distance',claim)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('inputs',type=Path);a=p.parse_args()
    args=SimpleNamespace(**{k:a.inputs/name for k,name in base.FILES.items()})
    if digest(args.frozen)!=METRIC:raise ValueError('wrong fixed target ancestor')
    _,ch,c=restored(args);edges,profile=gram.profile(ch,c)
    bounds(edges,profile,'0','.22369','.441','.80','.80722400')
    bounds(edges,profile,'.025','.3','.3','.65','.9964497')
