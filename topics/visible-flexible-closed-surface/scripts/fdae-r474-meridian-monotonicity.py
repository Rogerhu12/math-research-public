"""Exact dyadic-control lower bound for the derivative of an anchored material warp."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import numpy as np

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("warp",type=Path);args=p.parse_args()
    with np.load(args.warp,allow_pickle=False) as x:
        s=int(x['spans']);a=x['coeff']
        charts=tuple(x["chart_numbers"])
        if charts!=(4,1,5,0) or Q(int(x["curved_v_anchor_num"]),int(x["curved_v_anchor_den"]))!=Q(1,40):raise ValueError("R474 anchor or charts")
    ts=[Q.from_float(float(z)) for z in np.r_[np.zeros(5),np.linspace(0,1,s+1),np.ones(5)]]
    lower=[]
    for chart,h in zip(charts,a,strict=True):
        z=([Q(0)]*3 + [Q.from_float(float(v)) for v in h]+[Q(0)]*3)
        if len(z)!=len(ts)-6:raise ValueError("shape")
        bound=max(abs(5*(v-u)/(ts[j+6]-ts[j+1])) for j,(u,v) in enumerate(zip(z,z[1:])))
        lower.append(1-bound if chart in (4,1) else 1-max(abs(y) for y in z)-Q(39,40)*bound)
    claim=Q((min(lower).numerator*10**12)//min(lower).denominator,10**12)
    print(json.dumps(dict(coefficient=hashlib.sha256(a.tobytes()).hexdigest(),rational=[str(x) for x in lower],
                           decimal_floor_12=f"{float(claim):.12f}",positive=bool(min(lower)>0))))
    if min(lower)<=0:raise ArithmeticError("a positive lower bound was not established")
if __name__=="__main__":main()
