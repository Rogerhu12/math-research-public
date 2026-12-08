"""Reuse the 75 validated period enclosures to quantify a jointly movable two-parameter conformal target."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json
import numpy as np


def up(x):
    return F(float(np.nextafter(float(x),np.inf)))


def down(x):
    return F(float(np.nextafter(float(x),-np.inf)))


def target_disk():
    p=Path('previous');w=Path('world');w.mkdir(exist_ok=True)
    report,slices,left=json.loads((p/'every-physical-time-period-newton-ball-and-remaining-addresses.json').read_text())
    assert not left and len(slices)==75 and all(i==d==0 for j,i,d,*_ in slices)
    root5=F(isqrt(5<<160)+1,1<<80)
    values=[]
    for j,_,_,nu,eta,R,q in slices:
        N,E,rad,Q=up(nu),up(eta),down(R),up(q)
        base=rad*(1-Q)/N-E
        assert base>0
        best=(base,rad,Q)
        # q=nu*L(R)*R and L(S)=L(0)*(1+sqrt(5)*S)/(1-sqrt(5)*S)^3.
        # The retained outward bound Q/rad dominates nu*L(0), regardless of rounding of the saved rows.
        for k in range(1,165):
            S=F(k,32768)
            if S<rad:continue
            a=root5*S;assert a<1
            contraction=Q*S/rad*(1+a)/(1-a)**3
            if contraction>=1:continue
            allowance=S*(1-contraction)/N-E
            if allowance>best[0]:best=(allowance,S,contraction)
        values.append((j,base,*best))
    base=min(v[1] for v in values);radius=min(v[2] for v in values)
    scale=10**12;safe=F((radius*scale).numerator//(radius*scale).denominator,scale)
    assert safe>0 and safe<=radius
    rows=[[j,str(b),str(a),str(s),str(q)] for j,b,a,s,q in values]
    result=dict(slabs=len(values),shared_target_radius=str(safe),shared_float=float(safe),
        original_radius_only_lower=float(down(base)),max_enlarged_affine_ball=float(up(max(r[3] for r in values))),
        max_enlarged_contraction=float(up(max(r[4] for r in values))),limiting_segment=min(values,key=lambda v:v[2])[0])
    (w/'shared-two-period-target-domain.json').write_text(json.dumps([result,rows]))
    print('exact shared Euclidean target disk for both marked harmonic periods',result,flush=True)
    return safe


if __name__=='__main__':target_disk()
