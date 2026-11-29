#!/usr/bin/env python3
"""Bound the exact native-interior PVA jet and its physical inlet lift from the literal original mesh."""
import argparse
import hashlib
import importlib.util
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
HERMITE=((1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)),
         (0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,Q(1,2),-1,Q(1,2)))


def module(name):
    s=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m


def derivative(coeff,a):
    while a:
        coeff=[j*coeff[j] for j in range(1,len(coeff))]
        a-=1
    return coeff


def evaluate(coeff,t):
    value=Q(0)
    for c in reversed(coeff):value=value*t+c
    return value


def bernstein_abs(coeff):
    n=len(coeff)-1
    return max(abs(sum(Q(math.comb(i,j),math.comb(n,j))*coeff[j] for j in range(i+1))) for i in range(n+1))


def upper(x):
    y=float(x)
    return y if Q(y)>=x else math.nextafter(y,math.inf)


def exact_native(source,port,cut,length,fraction=1.,decay=.6,threshold=12):
    """The six returned global bounds cover only the native coefficient rounding.

    The mathematical bridge always uses the exact original Hermite cut. Its
    physical left lift agrees with the retained donor through order two.
    The binary numerical observer approximates this semantic field.
    """
    j=port.incoming_native_span
    lo,hi=map(lambda v:Q(float(v)),source.mesh[j:j+2])
    s=Q(float(cut));h=hi-lo;unit=(s-lo)/h
    W=Q(float(length))*Q(float(fraction));rate=Q(float(decay))
    if not (0<=unit<=1 and W>0 and rate>=0 and isinstance(threshold,int) and threshold>=0):
        raise ValueError("Invalid native cut or propagation window")
    src=np.asarray(source.rows[j:j+2]).reshape(6,3,-1)
    wt=[[evaluate(derivative(HERMITE[i],a),unit)*h**(i%3-a) for i in range(6)] for a in range(3)]
    norm=[[bernstein_abs(derivative(HERMITE[i],a))*W**(i-a) for i in range(3)] for a in range(3)]
    endpoint={(a,b):Q(0) for a in range(3) for b in range(3-a)}
    global_jets=dict(endpoint)
    errors=[Q(0)]*3
    for ch,(axis,m) in enumerate(port.raw.modes):
        cols=[Q(float(c)) for c in src[:,axis,m//3]]
        delta=[]
        for a in range(3):
            exact=sum(w*c for w,c in zip(wt[a],cols))
            baseline=(s if a==0 else 1 if a==1 else 0) if axis==2 and not m else 0
            rounded=Q(float(port.raw.left_coef[a,ch]))
            diff=abs(rounded-(exact+baseline))
            if m>threshold and rounded!=Q(float(port.actual[a,axis,m//3])):
                raise ArithmeticError("The compensated high mode and the incoming table differ")
            delta.append(diff)
            errors[a]=max(errors[a],diff)
        d=rate*max(0,m-threshold)
        comp=(delta[0],delta[1]+d*delta[0],delta[2]+2*d*delta[1]+d*d*delta[0])
        for a,b in endpoint:
            # Cartesian angular derivatives of R cos(mu) e_r and
            # T sin(mu) e_theta have norm at most (m+1)^b. This follows
            # by Leibniz and unit derivatives of the rotating basis.
            omega=(m+1 if axis<2 else m)**b
            endpoint[a,b]+=omega*delta[a]
            bound=sum(math.comb(a,k)*d**(a-k)*sum(z*c for z,c in zip(norm[k],comp)) for k in range(a+1))
            global_jets[a,b]+=omega*bound
    return dict(native_payload=source.original.payload_sha,native_manifest=source.original.manifest_sha,
                radial_span=int(j),knots=[float(lo).hex(),float(hi).hex()],cut=float(s).hex(),
                physical_length=float(length).hex(),fraction=float(fraction).hex(),decay=float(decay).hex(),
                threshold=threshold,channels=len(port.raw.modes),maximum_single_coefficient=[upper(x) for x in errors],
                exact_cut_minus_stored_endpoint={f"{a},{b}":upper(v) for (a,b),v in endpoint.items()},
                full_compensated_lift_difference={f"{a},{b}":upper(v) for (a,b),v in global_jets.items()},
                exact_weights=[[[str(w.numerator),str(w.denominator)] for w in row] for row in wt],
                scope="exact native interpolation versus the literal binary coefficient table only")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest",required=True,type=Path)
    p.add_argument("--data",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--cut",default=.7292,type=float)
    p.add_argument("--length",default=1.4679531693636219,type=float)
    p.add_argument("--fraction",default=.44,type=float)
    p.add_argument("--decay",default=.6,type=float)
    p.add_argument("--threshold",default=12,type=int)
    o=p.parse_args()
    inc=module("3f95_short_arc_incoming_cut")
    source=inc.IncomingCuts(o.manifest,o.data)
    port=source.at(o.cut,0)
    result=exact_native(source,port,o.cut,o.length,o.fraction,o.decay,o.threshold)
    result["source_sha"]=inc.core.arc.hashfile(Path(__file__))
    o.out.parent.mkdir(parents=True,exist_ok=True)
    with o.out.open("x") as f:json.dump(result,f,allow_nan=False,indent=2);f.write("\n")
    print(json.dumps(dict(stage="exact_native_PVA_cut_and_compensated_window",
          receipt=inc.core.arc.hashfile(o.out),**{k:v for k,v in result.items() if k!="exact_weights"})),flush=True)


if __name__=="__main__":main()
