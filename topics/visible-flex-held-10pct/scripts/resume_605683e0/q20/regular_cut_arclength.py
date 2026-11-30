"""Exact Fourier moments and rigorous arclength of a physical material cut on the protected tensor."""
import argparse
from fractions import Fraction as F
import json
from math import lcm
from pathlib import Path

import numpy as np
from regular_cap_darboux import digest,write
from regular_cap_factory import RegularDiskMetric
from regular_tensor_cap import target


def multiply(a,b):
    out={}
    for k,v in a.items():
        for j,u in b.items():
            t=k+j
            out[t]=out.get(t,0)+v*u
    return {k:v for k,v in out.items() if v}


def interval(l,h):
    return [float(np.nextafter(float(l),-np.inf)),float(np.nextafter(float(h),np.inf))]


def measure(tensor,m):
    coeff,_,_=target(tensor,radius=m.radius)
    with np.load(tensor) as z:
        if abs(float(z["radius_jets"][0,0,-1])-m.radius)>2e-12:
            raise ValueError("Wrong physical cut radius")
    r=F(m.radius);terms=[{}, {}, {}]
    for (axis,k),(v,_,_) in coeff.items():
        if k and v:
            c=k*v/(2*r)
            terms[axis][k]=c
            terms[axis][-k]=c if axis==1 else -c
    # For a cosine component its differentiated Fourier coefficients have a common factor i.
    den=lcm(*(v.denominator for row in terms for v in row.values()));Y={}
    for ax,row in enumerate(terms):
        z={k:int(v*den) for k,v in row.items()};sign=1 if ax==1 else -1
        for k,v in multiply(z,z).items():
            Y[k]=Y.get(k,0)+sign*v
    den=den**2;Y[0]=Y.get(0,0)-den;Y={k:v for k,v in Y.items() if v}
    if any(Y.get(-k)!=v for k,v in Y.items()):raise ValueError("Squared angular speed has lost the real symmetry")
    d=F(sum(map(abs,Y.values())),den)
    if d>=1:raise ValueError("Arclength Taylor series does not cover the complete cut")
    Y2=multiply(Y,Y)
    mu=[F(Y.get(0,0),den),F(Y2.get(0,0),den**2),
        F(sum(v*Y.get(-k,0) for k,v in Y2.items()),den**3),
        F(sum(v*Y2.get(-k,0) for k,v in Y2.items()),den**4)]
    delta=sum(a*v for a,v in zip((F(1,2),F(-1,8),F(1,16),F(-5,128)),mu))
    remainder=F(7,256)*d**5/(1-d)
    l=delta-remainder;h=delta+remainder
    if 1+l<=0:raise ValueError("Curve speed integral is nonpositive")
    return dict(tensor_sha256=digest(tensor),metric_sha256=m.sha256,material_radius=m.radius,
        nonzero_squared_speed_modes=len(Y),maximum_squared_speed_frequency=max((abs(k) for k in Y),default=0),
        absolute_angular_metric_wiener_upper=interval(d,d)[1],exact_zero_moments=[interval(v,v) for v in mu],
        arclength_ratio_minus_one=interval(l,h),uniform_arclength_boundary_metric=interval((1+l)**2-1,(1+h)**2-1),
        taylor_remainder_upper=interval(remainder,remainder)[1],
        scope="Complete cut length at the actual material radius. A new arclength coordinate changes the shoulder metric, mixed entries, and disk boundary data.")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("config","tensor","out"):p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args();m=RegularDiskMetric.read(a.config,digest(a.config));ret=measure(a.tensor,m)
    write(a.out,ret);print(json.dumps(ret),flush=True)


if __name__=="__main__":main()
