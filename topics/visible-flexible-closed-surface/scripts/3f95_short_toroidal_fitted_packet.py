#!/usr/bin/env python3
"""Extract a genuine fitted toroidal spline and its immutable target into directed Bernstein coefficients."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent


def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for c in iter(lambda:f.read(1<<20),b""):h.update(c)
    return h.hexdigest()


def invert(matrix):
    n=len(matrix);a=[list(v)+[Q(j==i) for j in range(n)] for i,v in enumerate(matrix)]
    for i in range(n):
        j=next(j for j in range(i,n) if a[j][i])
        a[i],a[j]=a[j],a[i]
        scale=a[i][i];a[i]=[c/scale for c in a[i]]
        for j in range(n):
            if j!=i:
                q=a[j][i];a[j]=[v-q*w for v,w in zip(a[j],a[i])]
    return [row[n:] for row in a]


def basis(u,knots,span):
    b=[Q(1)]
    for k in range(1,6):
        nxt=[];saved=Q(0)
        for j,v in enumerate(b):
            lo=knots[span+j+1-k];hi=knots[span+j+1]
            den=hi-lo
            if den<=0:raise ArithmeticError("Degenerate positive span in exact de Boor recurrence")
            z=v/den
            nxt.append(saved+(hi-u)*z);saved=(u-lo)*z
        b=nxt+[saved]
    return b


def float_box(v):
    f=float(v);err=Q(f)-v
    return [math.nextafter(f,-math.inf) if err>0 else f,math.nextafter(f,math.inf) if err<0 else f]


def packet(x,space,shape):
    n,m=space
    if x.size!=(n-1)*(3*m+2):raise ValueError("Mismatched real spline space")
    C=np.pad(x.reshape(n-1,3*m+2),((3,3),(0,0)))
    mesh=np.linspace(0.,1.,n+1)
    knots=[Q(float(k)) for k in np.r_[np.zeros(5),mesh,np.ones(5)]]
    grid=[Q(i,5) for i in range(6)]
    inv=invert([[math.comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in grid])
    rows=[]
    for i in range(n):
        lo,hi=knots[i+5:i+7]
        v=[basis(lo+u*(hi-lo),knots,i+5) for u in grid]
        weights=[[sum(w*z[k] for w,z in zip(row,v)) for k in range(6)] for row in inv]
        if any(min(w)<0 or sum(w)!=1 for w in weights):
            raise ArithmeticError("Actual extraction failed convex partition of unity")
        # The exact subspan Bernstein coefficients are convex combinations of
        # six literal dyadic Cartesian/signed-harmonic controls. Keep both
        # directed float endpoints through the independent Node consumer.
        control=[[Q(float(c)) for c in row] for row in C[i:i+6]]
        rows.append([[float_box(sum(a*b for a,b in zip(w,col))) for col in zip(*control)]
                     for w in weights])
    return dict(space=space,mesh=mesh.tolist(),shape=shape,bernstein=rows)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base-work",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--spectral-work",type=Path)
    o=p.parse_args()
    summary=json.loads((o.base_work/"physical-toroidal-solve.json").read_text())
    parent=o.base_work/"complete-frozen-metric.npz"
    if sha(parent)!=summary["metric_archive"]:raise ValueError("Different actual metric NPZ")
    with np.load(parent,allow_pickle=False) as z:
        target=str(z["metric_id"]);info=json.loads(str(z["definition"]))
        ref=z["x"].copy();space0=tuple(map(int,z["space"]));shape0=z["shape"].tolist()
    if target!=summary["metric_id"] or hashlib.sha256(json.dumps(info,sort_keys=True,separators=(",",":")).encode()).hexdigest()!=target:
        raise ValueError("Actual archived parent mathematical definition changed")
    if list(space0)!=info["reference_space"] or list(shape0)!=info["reference_shape"]:
        raise ValueError("Frozen receiver shape or basis differs from its literal reference packet")
    pfile=o.base_work/"fixed-24"/("step-%03d.npz"%summary["steps"][0])
    psha=summary["parents"][0];pcoef=summary["coefficients"][0]
    current=o.base_work/"fixed-48"/("step-%03d.npz"%summary["steps"][1])
    wanted=summary["parents"][1];coefficient=summary["coefficients"][1]
    if o.spectral_work:
        advanced=json.loads((o.spectral_work/"actual-torus-spectral-96.json").read_text())
        if advanced["target"]!=target or not advanced["all_five_geometry_and_decrease"]:
            raise ValueError("The 96 field did not pass its original five observations")
        pfile,psha,pcoef=current,wanted,coefficient
        wanted,coefficient=advanced["child"],advanced["child_coefficient"]
        found=[f for f in (o.spectral_work/"spectral-96").glob("step-*.npz") if sha(f)==wanted]
        if len(found)!=1:raise ValueError("Cannot identify the accepted actual 96 fitted field")
        current=found[0]
    if sha(current)!=wanted:raise ValueError("Different actual physical field")
    with np.load(current,allow_pickle=False) as z:
        if str(z["target_sha"])!=target:raise ValueError("Different native metric on the actual fitted annulus")
        x=z["x"].copy();space=tuple(map(int,z["space"]));shape=z["shape"].tolist()
    arrsha=lambda a:hashlib.sha256(np.ascontiguousarray(a,dtype="<f8").tobytes()).hexdigest()
    if arrsha(x)!=coefficient or arrsha(ref)!=info["reference_coefficients"]:
        raise ValueError("Physical coefficient SHA-256 differs from the accepted arrays")
    if sha(pfile)!=psha:raise ValueError("Distinct original physical comparison parent")
    with np.load(pfile,allow_pickle=False) as z:
        if str(z["target_sha"])!=target:raise ValueError("Physical parent uses another frozen metric")
        par=z["x"].copy();pspace=tuple(map(int,z["space"]));pshape=z["shape"].tolist()
    if arrsha(par)!=pcoef:raise ValueError("Parent spline coefficient identity differs")
    rec=dict(schema="real-torus-fit-and-frozen-reference-bernstein-v1",target=target,kind=summary["kind"],
             donor=summary["donor"],reference_archive=sha(parent),fitted_archive=wanted,fitted_coefficient=coefficient,
             reference_coefficient=arrsha(ref),source=sha(Path(__file__)),phys=info,
             reference=packet(ref,space0,shape0),actual=packet(x,space,shape),
             parent=packet(par,pspace,pshape),parent_archive=psha,parent_coefficient=pcoef)
    o.out.parent.mkdir(parents=True,exist_ok=True)
    with o.out.open("x") as f:json.dump(rec,f,separators=(",",":"),allow_nan=False)
    print(json.dumps(dict(stage="exact_fitted_toroidal_Bernstein_controls",target=target,field=wanted,
          coefficient=coefficient,reference=arrsha(ref),sha=sha(o.out),bytes=o.out.stat().st_size,
          spaces=[space0,space],shape=[shape0,shape])),flush=True)


if __name__=="__main__":main()
