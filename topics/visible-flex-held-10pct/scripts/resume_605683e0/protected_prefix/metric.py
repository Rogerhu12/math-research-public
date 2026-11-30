"""Continuous Fourier/Hermite metric against a fixed auxiliary radial quintic.

The full material remainder and its exact unit-speed core are retained.
This algebraic certificate explicitly separates the auxiliary radius
from the original analytic two-turn metric. A physical-profile transfer
bound must be supplied separately before claiming the original target g.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json
import math
import sys
import time

import numpy as np

SCRIPTS=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(SCRIPTS))
sys.path.insert(0,str(SCRIPTS/"resume_closed"))
sys.path.insert(0,str(SCRIPTS/"resume_605683e0/regular_prefix"))
from geometry_f9f458c8_q20_metric_algebra import (
    CenterFirstJet, affine, frac, iv_column, numerators, restrict_power)
from interval_prefix_metric import quintic_powers, polynomial_l1_range, psub, zero_pair, pderivative
from angular_chart import weighted_numerators


def upper(x):
    f=float(x)
    return math.nextafter(f,math.inf) if frac(f)<x else f


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--material",type=Path,required=True)
    p.add_argument("--expected-sha",required=True)
    p.add_argument("--max-depth",type=int,default=8)
    args=p.parse_args()
    started=time.monotonic()
    with np.load(args.data,allow_pickle=False) as z:
        data={k:z[k] for k in z.files}
    knots=data["knots"]
    assert np.all(np.diff(knots)>0)
    assert data["jets"].shape[2]==len(knots)
    assert data["radius_jets"].shape==(3,1,len(knots))
    end,warp=map(frac,(data["physical_end"],data["chart_warp"]));width=Q(0)
    digest=hashlib.sha256(args.data.read_bytes()).hexdigest()
    if digest!=args.expected_sha:raise ValueError("Different protected tensor")
    material=json.loads(args.material.read_text())
    if "data_sha256" in material and material["data_sha256"]!=digest:raise ValueError("Different material enclosure")
    rzero=frac(material["position_from_exact_central_symmetry_upper"])
    rfirst=frac(material["first_angular_derivative_upper"])
    assert abs(warp)<1 and abs(float(knots[-1])-float(end))<=8*np.spacing(max(1.,abs(float(end)))) and data["chart_Epp"]==0
    maximum=Q(0);raw_max=Q(0);lift_max=Q(0);worst=None
    failed=0;leaves=0;threshold=Q(999,10**9);first=[]
    weighted_spans=[];chart_degree=96
    for i in range(len(knots)-1):
        left,right=map(frac,knots[i:i+2]);h=right-left
        c0=tuple(x[:,:,0] for x in quintic_powers(knots[i:i+2],data["jets"][:,:,i:i+2]))
        r0=tuple(x[:,:,0] for x in quintic_powers(knots[i:i+2],data["radius_jets"][:,:,i:i+2]))
        alpha0=tuple(x[:,:,0] for x in quintic_powers(knots[i:i+2],data["alpha_jets"][:,:,i:i+2]))
        cuts=sorted(set([left,right]+[t for t in (3*end/4,end,width) if left<t<right]))
        for lo,hi in zip(cuts,cuts[1:]):
            length=hi-lo
            c=restrict_power(c0,(lo-left)/h,length/h)
            radius=restrict_power(r0,(lo-left)/h,length/h)
            at0=zero_pair((1,1))
            rleft=frac(data["radius_jets"][0,0,i])
            at0[0][0,0]=at0[1][0,0]=float(rleft)
            rmin=rleft-frac(polynomial_l1_range(psub(r0,at0)))
            assert rmin>0
            phase=[Q(0)] if lo>=end else ([warp] if hi<=3*end/4 else [
                warp*v for v in affine([1,0,0,-10,15,-6],4*lo/end-3,4*length/end)])
            A,B,C,dp=numerators(c,iv_column(phase),radius,length,data["odd"],data["even"])
            rho=1-frac(polynomial_l1_range(iv_column(phase)))
            assert rho>0
            es=frac(polynomial_l1_range(dp))/2
            alpha=restrict_power(alpha0,(lo-left)/h,length/h)
            alphap=pderivative(alpha,length)
            A0=frac(polynomial_l1_range(alpha));A1=frac(polynomial_l1_range(alphap))
            lift=A1*rzero+A0*(es/rho+1/(rho*rmin))*rfirst
            pending=[(Q(0),Q(1),0)]
            weighted=None;chart_tail=None
            while pending:
                a,b,depth=pending.pop()
                u,v,w=(frac(polynomial_l1_range(x,a,b)) for x in (A,B,C))
                unnormalized=max(u+v/rmin,w/rmin**2+v/rmin)
                raw=unnormalized/rho**2
                if raw>=threshold and len(phase)==1:
                    if weighted is None:
                        weighted,chart_tail=weighted_numerators(A,B,C,phase[0],chart_degree)
                        weighted_spans.append(dict(span=i,phase=float(phase[0]),degree=chart_degree,
                                                   remainder_upper=upper(chart_tail)))
                    U,V,W=(frac(polynomial_l1_range(x,a,b)) for x in weighted)
                    with_chart=max(U+V/rmin,W/rmin**2+V/rmin)+unnormalized*chart_tail
                    raw=min(raw,with_chart)
                total=raw+2*(1+raw)*lift+lift**2
                if total>=threshold and depth<args.max_depth:
                    mid=(a+b)/2;pending.extend([(a,mid,depth+1),(mid,b,depth+1)])
                    continue
                leaves+=1;raw_max=max(raw_max,raw);lift_max=max(lift_max,lift)
                if total>maximum:
                    maximum=total;worst=dict(span=i,radial=[float(lo+length*a),float(lo+length*b)],
                                            raw=upper(raw),center=upper(lift))
                if total>=threshold:
                    failed+=1
                    if len(first)<12:first.append(dict(span=i,upper=upper(total)))
        if i%100==0:
            print(json.dumps(dict(event="regular_auxiliary_metric",done=i+1,total=len(knots)-1,
                                  upper=upper(maximum),failed=failed,seconds=time.monotonic()-started)),flush=True)
    out=dict(scope=__doc__,physical_metric_transfer_paid=False,
             auxiliary_full_metric_upper=upper(maximum),
             exact_upper=[str(maximum.numerator),str(maximum.denominator)],
             material=material,full_material_differential_upper=upper(lift_max),raw_upper=upper(raw_max),data_sha256=digest,
             threshold=float(threshold),auxiliary_below_threshold=failed==0,failed_leaves=failed,
             leaves=leaves,worst=worst,first_failures=first,
             exact_inverse_chart_degree=chart_degree,weighted_spans=weighted_spans,
             seconds=time.monotonic()-started)
    args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(json.dumps(out),flush=True)


if __name__=="__main__":
    main()
