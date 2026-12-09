"""Common 355-dimensional Bernstein envelopes for the two true positive-wing actions.

The archived high and low trials, signed moment arrays and moving-root
representatives remain identical to those of the complete material-pair reader.
Only the induced norm of the simultaneous low test and the synthesis error change.
"""
import argparse
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import digest
from r623_complete_high_material_pair import MOTHER, RAYS, UP as PREVIOUS_UP, wing_mesh
from r623_native_reference_material_defects import only
from r623_north_material_turn_basis import VALUES, SLOPES

UP = 1.000002
TINY = 1.e-100
NATIVE = 403
SOURCE = {
    "north": "21e923d914369b57e53cd4b13e4bb6132e7c9214aa7ed2b38988737ee57d3b03",
    "south": "42d80a5b777189aa22fbd836cf7d44a82d7241b0d28b163fabd88202ba5750c1",
}
# P_j(2x-1) in the degree-four Bernstein basis. The exact rational formula
# elevates (-1)^(j-k)*binom(j,k), first given in its own degree j.
BERN = np.array([[float(sum(Fraction((-1)**(j-k)*math.comb(j,k)**2*
    math.comb(4-j,i-k),math.comb(4,i)) for k in range(max(0,i+j-4),min(i,j)+1)))
    for j in range(5)] for i in range(5)])


def operator_bounds(a, delta, weights):
    """A single physical Fourier matrix, all six independent K scalings."""
    x = abs(a)
    # Enclose |A_exact^T A_exact|. The coefficient conversion has
    # entrywise uncertainty delta; the 403-product floating dot has < 1e-12.
    y = x + delta
    gram = abs(a.T @ a)
    geom = delta.T @ y
    major = (gram + geom + geom.T + 2.e-12*(y.T @ y))*UP + TINY
    # Positive-vector Collatz quotients remain valid for every iteration.
    # The weight matrix is diagonal on the material launch index.
    w = weights.T
    v = np.ones_like(w)
    ceiling = np.full(w.shape[1],np.inf)
    for _ in range(5):
        z = w * (major @ (w*v))
        ceiling = np.minimum(ceiling,np.max(z/v,axis=0)*UP + TINY)
        v = z/np.maximum(np.max(z,axis=0),TINY) + 1.e-9
    # A common physical angle for each Fourier order, including mode zero.
    amplitude = np.full(NATIVE,math.sqrt(2.))
    amplitude[0] = 1.
    point = np.linalg.norm((amplitude @ y)[:,None]*w,axis=0)*UP + TINY
    return np.sqrt(ceiling)*UP + TINY, point


def envelope(y, h, weights):
    # Rows of each high-side matrix are orthonormal physical Fourier modes,
    # columns are the 355 independent literal material traces.
    freq = 3*np.arange(NATIVE)[:,None]
    base = np.concatenate((BERN @ SLOPES.T, BERN @ VALUES.T))
    a = (base @ y.reshape(5,-1)).reshape(10,NATIVE,355)
    # This upper mass handles cancellation in BERN@basis as well as
    # cancellation in the five-term field contraction.
    um = np.concatenate((abs(BERN) @ abs(SLOPES).T, abs(BERN) @ abs(VALUES).T))
    radii = (6.e-13 * (um @ abs(y).reshape(5,-1))).reshape(a.shape) + TINY
    maxima = np.zeros((3,6)); points = np.zeros((3,6))
    for slot in range(3):
        for i in range(5):
            index = i if slot==0 else 5+i
            scale = 1/h if slot==0 else (freq if slot==1 else 1.)
            largest, point = operator_bounds(a[index]*scale,radii[index]*scale,weights)
            maxima[slot] = np.maximum(maxima[slot],largest)
            points[slot] = np.maximum(points[slot],point)
    return maxima*UP+TINY, points*UP+TINY


def read_common(base,side):
    path=only(base/"previous",side+"-full-high-material-pair.npz",SOURCE[side])
    return np.load(path,allow_pickle=False)


def partition(base,side,section,out):
    ns=wing_mesh(side)
    left,right=52*section,52*(section+1)
    if len(ns)!=209 or not 0<=section<4:raise ValueError("invalid temporal partition")
    names=("remote","incident") if side=="north" else ("incident","remote")
    native=[];physical=[];weak=[]
    for kind in names:
        m=only(base/"moments",kind+"-positive-mixed-moments.npz")
        d=only(base/"moments",kind+"-actual-coefficient-radii.npz")
        metadata=json.loads(only(base/"moments",kind+"-positive-mixed-moments.json").read_text())
        cert=metadata["sha256"]
        if digest(m)!=cert:raise ValueError("changed signed moment")
        with np.load(d) as delta,np.load(m) as raw:
            if str(delta["modelSHA"])!=cert or not all(np.array_equal(ns,x["nodes"]) for x in (raw,delta)):
                raise ValueError("incompatible physical action")
            physical.append(delta["ordinary"]); weak.append(delta["weak"]);native.append(raw["errors"])
    rec=json.loads(only(base/"basis",side+"-material-turn-trials.json").read_text())
    if rec["mother"]["sha256"]!=MOTHER[side] or len(rec["bands"])!=23:raise ValueError("wrong low family")
    with read_common(base,side) as previous:weights=np.sqrt(previous["kernels"])
    samples=[]
    for block,row in enumerate(rec["bands"]):
        name=f"{side}-material-turn-trials-{block:02d}.npz"
        with np.load(only(base/"fields",name,row["sha256"])) as field:
            modes=field["modes"];launches=field["launches"]
            if not np.array_equal(launches,np.arange(16*block,min(355,16*block+16))):
                raise ValueError("incomplete original launch family")
            if not np.array_equal(modes,np.arange(modes[0],modes[-1]+1)) or not np.array_equal(ns,field["nodes"]):
                raise ValueError("incorrect row order or physical time")
            samples.append((slice(modes[0],modes[-1]+1),slice(launches[0],launches[-1]+1),
                            field["coefficients"][left:right].copy()))
    group=np.zeros((6,2,5)); peak=np.zeros((6,3))
    for e in range(left,right):
        y=np.zeros((5,NATIVE,355))
        for modes,launches,a in samples:y[:,modes,launches]=a[e-left]
        norm,sup=envelope(y,ns[e+1]-ns[e],weights)
        for j in range(2):
            rad=native[j][e] @ norm
            group[:,j,:3]+=rad.T
            group[:,j,3]+=physical[j][e] @ norm
            point=sup[[2,0,1]]
            group[:,j,4]+=np.sum(point*(weak[j][e] @ point),axis=0)
        if side=="north" and ns[e]<ns[0]+.001:peak=np.maximum(peak,norm.T)
    out.mkdir(parents=True,exist_ok=True)
    path=out/f"{side}-common-bernstein-{section}.npz"
    np.savez_compressed(path,first=left,end=right,group=group*UP+TINY,peak=peak*UP+TINY,
        previous=SOURCE[side],nodes=ns,bernstein=BERN)
    print("COMMON_BERNSTEIN_SECTION",side,section,digest(path),flush=True)


def collect(base,side,out):
    ns=wing_mesh(side);group=np.zeros((6,2,5));peak=np.zeros((6,3));sources=[]
    for sec in range(4):
        f=only(base/"parts",f"{side}-common-bernstein-{sec}.npz")
        with np.load(f) as data:
            if (int(data["first"]),int(data["end"]))!=(52*sec,52*(sec+1)) or str(data["previous"])!=SOURCE[side]:
                raise ValueError("gap, overlap or different signed center")
            if not np.array_equal(ns,data["nodes"]) or not np.array_equal(BERN,data["bernstein"]):
                raise ValueError("different Bernstein or material frame")
            group+=data["group"];peak=np.maximum(peak,data["peak"]);sources.append(digest(f))
    group=group*UP+TINY
    with read_common(base,side) as old:
        K=old["kernels"];blocks=old["rowCharges"];meas=old["trialFormWithoutPolarMean"]
        native=old["nativePositiveTau"];ref=old["originalEncoded"];mv=old["polarMeanVector"]
        highmean=old["trialCutMeans"];x=old["meanRecentered"];d=old["directCorrection"]
        centers=old["centerNorms"];oldray=old["rayError"]
    # Preserve both complete alternatives for the ordinary physical coefficient.
    # The continuous weak cutoff is applied to the entire relevant pairing.
    model=np.minimum(group[:,:,0],group[:,:,3]+1.22e-15*np.sqrt(group[:,:,4])*UP)*UP+TINY
    ar=2.e-13*(1+abs(meas)+abs(native)+abs(ref)+abs(mv[:,None])*np.maximum(1.,abs(highmean)))
    final=np.sqrt(K @ (ar*ar))*PREVIOUS_UP+TINY
    costs=np.zeros((6,2,2,2));rays=np.zeros((4,2,2));allparts=[]
    # FFT options first retain the published complete reflected L2 price.
    # Second charges 5e-12 (per common physical norm) in place of 2e-9
    # per independent Fourier output. An extra factor two pays reflected analysis.
    for k in range(6):
        row=[]
        for affine in (0,1):
            idx=[3,4,5]+([7] if affine else [])
            rest=blocks[:,k][:,:,idx].sum(axis=-1)
            row.append(np.linalg.norm(rest,axis=0)*UP+TINY)
            for option in (0,1):
                factor=.1 if option==0 else 2*5.e-12/(2e-9*math.sqrt(403))
                body=(model[k]+group[k,:,1]+factor*group[k,:,2])*UP+TINY
                costs[k,:,affine,option]=(body+np.linalg.norm(rest,axis=0)*UP+final[k])*UP+TINY
                if k<4:
                    w=abs(RAYS[k])
                    rays[k,affine,option]=min(oldray[k,affine],
                        float(body@w+np.linalg.norm(rest@w)*UP+final[k]@w)*UP+TINY)
        allparts.append(row)
    out.mkdir(parents=True,exist_ok=True);f=out/(side+"-whole-bernstein-mixed.npz")
    np.savez_compressed(f,group=group,model= model,rest=allparts,rowErrors=costs,rayError=rays,
        originalCenters=centers,meanRecentered=x,directCorrection=d,kernels=K,
        previous=SOURCE[side],sectionSHA=sources)
    doc=dict(side=side,sha256=digest(f),signedInput=SOURCE[side],sections=sources,
        coefficient=model.tolist(),highRounding=group[:,:,1].tolist(),
        synthesisReference=group[:,:,2].tolist(),other=np.asarray(allparts).tolist(),
        rayError=rays.tolist(),rowError=costs.tolist(),oldRay=oldray.tolist(),centers=centers.tolist())
    (out/(side+"-whole-bernstein-mixed.json")).write_text(json.dumps(doc,sort_keys=True))
    print("COMMON_BERNSTEIN_MIXED",json.dumps(doc,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("action",choices=("part","join"))
    p.add_argument("side",choices=("north","south"));p.add_argument("base",type=Path)
    p.add_argument("out",type=Path);p.add_argument("--section",type=int,default=-1)
    a=p.parse_args()
    if a.action=="part":partition(a.base,a.side,a.section,a.out)
    else:collect(a.base,a.side,a.out)
