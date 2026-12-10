"""Read the new low field on both true polar disks of the original meridian."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r623_parameter_and_field_skew import sqrt_upper, upper
from r633_original_source_on_closed_meridians import CORRECTED, RAYS, WEIGHT, unique
from r633_original_closed_low_flux_profile import EXTRA, ORIGINAL, POLY, read, rational_upper, support
from r633_original_source_angular_contours import observer

D=np.longdouble
UP=D("1.000012")
TINY=D("1e-74")


def cap_constants():
    # R478's full history and R484's true cut coordinates.
    radial_length=Q(".01834")
    curvature=Q("1.02");dlo=Q("2.087");dhi=Q("2.124")
    grad=Q(".147");speed=Q(".9997");port=Q(".000712")
    dA=[1/Q(".989153")+Q(".003000411")*Q(".000426")/Q(".99919716"),
        Q(".003000411")/Q(".99919716")]
    # S/w=(rho/w)(b^2+c)/(1+a). Include the mixed entry in its row sum.
    r=Q(".007")
    factor=Q("1.000025")*max((Q("1.000022")+r*r)/(1-r)**2,1+2*r/(1-r),1)*2/(1-Q(".091"))
    gain=1-curvature/dlo*(radial_length**2+grad*radial_length)
    if factor>=Q("2.24") or gain<=0:raise ValueError("polar tangent contraction lost")
    cut=[port/6,Q("2.12")**2]
    K=[(curvature/dlo*cut[j]+dhi*factor*dA[j])/gain for j in range(2)]
    # Covariant Hessian, the trace itself, and the first tangential slots.
    # Threefold rotational invariance forces the polar gradient to vanish.
    coeff=[max(K[j]/speed,cut[j]+radial_length**2*K[j]) for j in range(2)]
    scale=2*(Q("3.3")+coeff[0]*Q(".00296745")+coeff[1]*Q(".500803"))
    return coeff,scale


def endpoint_values(root,name,number):
    found=[x for x in root.rglob("part.json") if hashlib.sha256(x.read_bytes()).hexdigest()==number]
    if len(found)!=1:raise ValueError("one original recovered half required")
    rec=json.loads(found[0].read_bytes())
    if rec["side"]!=name or rec["kind"]!=["normal","normal","transpose","transpose"]:
        raise ValueError("different physical end")
    src=found[0].parent/"values.npy"
    if hashlib.sha256(src.read_bytes()).hexdigest()!=rec["files"]["values.npy"]:
        raise ValueError("changed recovered nodal coefficients")
    with src.open("rb") as f: z=np.load(f,allow_pickle=False)
    a=z[0 if name=="south" else -1,:,:2]
    if a.shape!=(355,2) or not np.isfinite(a).all():raise ValueError("incomplete physical trace")
    return a.astype(D)


def norm_combinations(magnitudes,gram,ord_n,shift,reserve):
    sigma,gauge=magnitudes
    return (sigma*np.sqrt(D("4.79154174e-10")/D(reserve))*gram+
            gauge*np.minimum(D("2.533")*D("4094536292")*ord_n,gram/np.sqrt(D(shift))))*UP+TINY


def wiener(norms,n,divisor):
    w=np.stack([D(".5")*n**(2*d)*np.cosh(2*n*b) for b in (0,.0009,.00225,.005) for d in (0,1,2)])
    # The true u is outward u>.9997 on either cap. The modulus of the
    # R484 coefficient (u^2-n^2)/(1+u/n) is exactly n(n-u).
    target=n*(n-D(".9997"))/divisor
    P=w/np.ravel(norms)[:,None]**2
    best=D(np.inf)
    for j in range(12):
        for k in range(j+1):
            for q in range(17):
                ww=(q*P[k]+(16-q)*P[j])/16
                best=min(best,np.sqrt(np.sum(target**2/ww,dtype=D))*UP+TINY)
    return best


def run(root,out):
    orig=read(root,"original-source-on-both-closed-meridians.json",ORIGINAL)
    poly=read(root,"spectrally-weighted-closed-meridian-source.json",POLY)
    see=observer([tuple(map(Q,v)) for v in poly["rationalVertices"]],orig)
    profile=read(root,"closed-meridian-low-response-on-the-material.json",
                 "5c29be3228a825a28884fc2b5a26bad5550986509e5323080cb7c565f12d0eae")
    raw=read(root,"corrected-bare-force-and-material-reactions.json",CORRECTED)
    cuts=read(root,"natural-cut-radii.json","a0af5dc123684a4f597c60aafb6112b6fa283a09d845971bc59fe67f21cce6b5")
    with np.load(unique(root,"calibrated-normal-nodal-majorants.npz","a4a24a0523378c43db3d6cfa94173d77cec72cd3bef9f04d3af368854017bb20")) as f:
        pcal=f["normal"][[0,-1]].astype(D)
    with np.load(unique(root,"installed-weights.npz",WEIGHT)) as f:
        principal=f["principal"].astype(D)
    sx=Q(poly["extended"]["deltaXi"])
    gamma=[];gauge=[];ratios=[]
    with np.load(unique(root,"extra-physical-principal-weights.npz",EXTRA)) as f:
        for j,ray in enumerate((4,9)):
            key=f"4.79154e-10:2.1e-06:{ray}:0.9:0.065"
            w=principal/(2*(1+1/D(".90")))+D("4.79154174e-10")
            w[:,:2]+=f["extra"][f["key"].tolist().index(key)].astype(D)/4
            base=(principal/34+D("4.79154174e-10"))*(1-D("2e-9"))
            ratio=rational_upper(np.max(w/base))
            r=raw["rows"][key]["best"]
            n,z=map(Q,r["ordinaryAndDerivative"][0])
            gamma.append(sqrt_upper(ratio*n*n+Q(306)/Q(".0998")*z*z))
            g=r["originalBorders"]["gamma"]
            gauge.append(sqrt_upper(sum((abs(Q(c))+Q(rad))**2 for c,rad in zip(g["center"],g["radius"],strict=True))))
            ratios.append(upper(ratio))
    gs=Q("6.559012e-14")+support(see,gamma)+sx*Q("3.479143e-6")
    gc=Q("2.241e-20")+support(see,gauge)+sx*Q("3.075e-18")
    rates=[D(upper(a))*UP+TINY for a in (gs,gc)]
    names=("south","north")
    parts=("f980e3f4fef7f06537a0b64cdfebecfc2b7be4c8be8eed901c13ef09385a5702",
           "fd73bbb4500a914e42b3602a15df898da0661adb5c6f28e7fba5036f4e9b8201")
    nn=3*np.arange(355,dtype=D)
    ord_n=np.sqrt(np.array([[(nn**(2*d)*np.cosh(2*nn*b)/np.sqrt(1+nn*nn)).max()
                             for d in range(3)] for b in (0,.0009,.00225,.005)]))*UP+TINY
    coeff,sc=cap_constants();ans=[]
    for j,name in enumerate(names):
        cut=cuts[j];G=np.asarray(cut["gram"],dtype=D)
        if G.shape!=(4,3) or np.min(G)<=0:raise ValueError("invalid boundary covariance")
        d=(D(".000698"),D(".0001255"))[j]
        Urow=nn*(nn-D(".9997"))/d;Urow[0]=0
        X=endpoint_values(root,name,parts[j])
        # Fitted Z and held d1 A3 have zero trace here. The two original
        # normal meridian fields need no radial bubble reconstruction at the cuts.
        Xray=[abs(X@np.asarray(v,dtype=D))+D("3e-17")*(abs(X)@np.asarray([abs(x) for x in v],dtype=D))+TINY for v in RAYS]
        xObs=[support(see,[rational_upper(Urow@v) for v in Xray]),support(see,[rational_upper(v[0])/Q("2.09")**2 for v in Xray])]
        pObs=[rational_upper(Urow@pcal[j]),rational_upper(pcal[j,0])/Q("2.09")**2]
        # R620 x5 cut bounds, valid also for the later compact zero-trace
        # source comparison increments d and e_U. The extra frozen component
        # lives in kappa, and the lifted compact pulse vanishes on the caps.
        x5=[Q("6.67505e-21"),Q("1.829266e-26"),Q("5.498069e-26")] if j==0 else [Q("6.67504e-21"),Q("5.707771e-28"),Q("1.721682e-27")]
        base=[(x5[2]+Q("1.003")*x5[1])/Q(float(d))*(1+Q("1e-10")),x5[0]/Q("2.09")**2]
        err=norm_combinations(rates,G,ord_n,cut["sigma"],cut["rho"])
        errors=[rational_upper(wiener(err,nn[1:],d)),rational_upper(err[0,0])/Q("2.09")**2]
        height=[base[k]+sx*pObs[k]+xObs[k]+errors[k] for k in range(2)]
        # Full original northern eta includes the old and differential rows.
        # xi is compact and gives no polar scale. The original southern scale is fixed.
        g=(Q("6.177084e-15")+Q(profile["etaChange"]))*Q("1.236")*j
        full=sum(a*b for a,b in zip(coeff,height))+sc*g
        ans.append(dict(end=name,traceTrial=list(map(upper,xObs)),pulseTrial=list(map(upper,pObs)),
                        traceResidual=list(map(upper,errors)),U=upper(height[0]),mean=upper(height[1]),homothety=upper(g),
                        allEight=upper(full)))
    report=dict(rayToCommonWeightRatio=ratios,fieldRadius=upper(gs),gaugeRadius=upper(gc),eightMultipliers=list(map(upper,coeff)),
                scaleMultiplier=upper(sc),physicalCaps=ans)
    out.mkdir(exist_ok=True,parents=True);dest=out/"two-actual-regular-cap-responses.json"
    dest.write_text(json.dumps(report,sort_keys=True)+"\n");print("ACTUAL_TWO_REGULAR_CAP_RESPONSES",dest.read_text(),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.root,a.out)
