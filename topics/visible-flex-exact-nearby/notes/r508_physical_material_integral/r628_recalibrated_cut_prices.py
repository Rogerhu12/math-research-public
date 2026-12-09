"""Reprice the R497 base conormal and its two independent physical columns at the actual cut values."""
import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

from material_terminal_common_meridian_traces import DOWN, traces
from r596_full_physical_trial_load import HASH, NAMES
from r596_joined_physical_load import COEFF, CUT_MEAN, SIDES, SPAN

F = Fraction
Q = 2**128
ORD = np.arange(355)
MASS = np.where(ORD, .5, 1.)
FREQ = np.sqrt(1 + 9*ORD**2)
UP = 1.00000002


def one(root, name):
    paths = list(root.rglob(name))
    if len(paths) != 1:
        raise ValueError((name, paths))
    return paths[0]


def digest(path):
    with path.open("rb") as src:
        return hashlib.file_digest(src,"sha256").hexdigest()


def up(x):
    return np.asarray(x, dtype=float)*UP + 1e-100


def exact(x):
    return F(float(x))


def restricted():
    # The original three coefficients are on the binary64 original span.
    # Blossom pairs (a,a), (a,b), (b,b) restrict all points in the wider
    # decimal enclosure of the selected control. Use exact dyadic controls.
    a = (1-F("1.699864e-7")/exact(SPAN))/2
    b = 1-a
    return [[(1-p)*(1-q),p+q-2*p*q,p*q] for p,q in ((a,a),(a,b),(b,b))]


def compute(root,out):
    mask=one(root,"retained-cell-squares.npz")
    cert=json.loads(one(root,"retained-cell-squares.json").read_text())
    if digest(mask)!=cert["arraySHA256"]:
        raise ValueError("actual element weights")
    with np.load(mask) as m:
        nodes=m["nodes"]; weights=m["principal"]
    edge=one(root,"joined-physical-cuts.npy")
    report=json.loads(one(root,"joined-physical-load.json").read_text())
    if report["cut"]!=digest(edge) or report["weights"]!=COEFF.tolist() or report["span"]!=SPAN:
        raise ValueError("original free polar target")
    encoded=np.load(edge)
    if encoded.shape!=(2,355,3):
        raise ValueError("original signed cap axes")
    heights=np.zeros((2,47,5)); eta=[]
    for k,(name,h) in enumerate(zip(NAMES,HASH)):
        p=one(root,name+".bin")
        if digest(p)!=h:
            raise ValueError("original "+name)
        x=np.fromfile(p,"<f8")
        yy=x[:-2].reshape(-1,47)
        heights[:,:,k]=yy[[0,-1]]
        eta.append(exact(x[-2])/16)
    r=restricted()
    ctrl=[[sum(exact(v)*c for v,c in zip(row,w)) for row in COEFF] for w in r]
    corr=np.zeros((2,355,3)); rounding=np.zeros_like(corr); central=np.zeros_like(corr)
    trial=np.zeros((2,47,3)); peta=np.zeros(3)
    raw=[]; resolved=[]
    for e in range(2):
        row=json.loads(one(root,f"calibrated-cap-{e}.json").read_text())
        if row["side"]!=e:
            raise ValueError("opposite physical end")
        z=row["best"]; pairs=z["centers"]; fees=[int(z[k]) for k in ("meanFee","oscFee","primFee")]
        if len(pairs)!=355 or min(fees)<0:
            raise ValueError("full fixed-data conormal output")
        raw.append([float(F(x,Q)) for x in fees]); resolved.append("convolution" in z)
        for b in range(3):
            aeta=sum(c*t for c,t in zip(ctrl[b],eta))
            peta[b]=float(abs(aeta))
            for j,(aa,bb) in enumerate(pairs):
                lo,hi=F(int(aa),Q),F(int(bb),Q)
                if lo>hi:
                    raise ValueError("reversed fixed-point interval")
                val=(lo+hi)/2
                original=sum(exact(v)*c for v,c in zip(encoded[e,j],r[b]))
                if j<47:
                    h=sum(exact(v)*c for v,c in zip(heights[e,j],ctrl[b]))
                    trial[e,j,b]=float(abs(h))
                    val+=h*(exact(SIDES[e])*3*j*exact(MASS[j]) if j else exact(CUT_MEAN[e]))
                if e==1 and j==0:
                    val-=exact(1.1896288443220617)*exact(.00000904277924989749)*aeta
                increment=val-original
                corr[e,j,b]=float(increment)
                rounding[e,j,b]=float(abs(exact(corr[e,j,b])-increment)+(hi-lo)/2)
                central[e,j,b]=float(abs(increment))
    out.mkdir(exist_ok=True,parents=True)
    prices=[]
    for rho in (4.79154174e-10,2.43e-10):
        cut=traces(np.diff(nodes),(weights/34+rho)*DOWN)
        cost=[]; rigid=[];base=[];linear=[]; total=np.zeros(3); modeltotal=np.zeros(3)
        for e,(op,m0) in enumerate(((.000088312,8.147e-8),(.000016163,1.235e-9))):
            t=cut[e]
            if resolved[e]:
                # The full output may have a mean. Only the prescribed input
                # here is perpendicular to constants and decays at rate three.
                a,H,w,saving=((".225",".998",".01831",".000027400"),
                              (".143",".63449",".00973",".000003110"))[e]
                gain=F(a)*2*F(H)*F(w)**2/F("2.12")*(F(".5")-F(".563")/F("4.99"))
                if F(".563")**4*10<=1 or F("4.99")>=3+2*F(".9997") or gain<=F(saving):
                    raise ArithmeticError("nonconstant Poisson potential improvement")
                op=float(F((".000088312",".000016163")[e])-F(saving))
            # The interval radius on each calculated center is independent.
            # The R484 differential error has ONE shared oscillator Wiener budget.
            kk=t/np.sqrt(MASS*FREQ)
            rr=np.sqrt(np.sum((kk[:,None]*up(rounding[e]))**2,axis=0))*UP
            cc=np.sqrt(np.sum((kk[:,None]*up(central[e]))**2,axis=0))*UP
            mean=np.nextafter(raw[e][0],np.inf)*t[0]
            # The physical cosine coefficient (nonzero order) is twice its weak moment.
            osc=np.nextafter(raw[e][1],np.inf)*np.max(kk[1:]/(2*1.01**ORD[1:]))*UP
            prime=np.nextafter(raw[e][2],np.inf)*max(t)*UP
            height=up(trial[e])
            dtn=op*np.sqrt(np.sum((MASS[1:47]*FREQ[1:47])[:,None]*height[1:]**2,axis=0))+m0*height[0]
            eta_cost=1.71713e-8*up(peta) if e else np.zeros(3)
            model=1.000008*(rr+np.hypot(mean,osc)+prime+max(t)*(dtn+eta_cost+1e-25))*UP
            base.append(dict(mean=float(mean),osc=float(osc),primitive=float(prime)))
            cost.append(cc.tolist());rigid.append(rr.tolist());linear.append((max(t)*(dtn+eta_cost)).tolist())
            total+=cc+model;modeltotal+=model
        prices.append(dict(reserve=rho,center=cost,dyadicError=rigid,baseError=base,linearTrueColumn=linear,
                           complete=up(total).tolist(),withSignedIncrement=up(modeltotal).tolist()))
    np.savez_compressed(out/"free-polar-increment.npz",center=corr,radius=up(rounding))
    summary=dict(physicalRows=prices,freeCutsSHA256=digest(edge),originalWeights=cert["arraySHA256"],
                 actualIncrement=digest(out/"free-polar-increment.npz"),fixedOriginalBoundary=True)
    (out/"free-polar-increment.json").write_text(json.dumps(summary)+"\n")
    print("R628_RECALIBRATED_ACTUAL_POLAR_SOURCE",json.dumps(summary),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args()
    compute(a.root,a.out)
