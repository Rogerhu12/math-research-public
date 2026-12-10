"""Lift the two measured closed meridian waves through the five original borders."""
import argparse
import json
from itertools import product
from pathlib import Path
from fractions import Fraction as Q

import numpy as np

from r623_parameter_and_field_skew import dot,sqrt_upper,upper
from r633_closed_active_diagnostic import box,finite_ray,read_sources
from r633_matched_plateau_components import SUMSHA,check

RHO="4.79154e-10"
HIGH=(Q("2.269"),Q("1.081"))
RAW=[[Q(33,64),Q(1)],[Q(1),-Q(5,8)]]
PHASE_MIN=Q(".0054792144706")
FULL4_INVERSE=Q("6.430679e8")
P_NORM=Q(".034803794")
Q_NORM=Q("3459543.211")
D=np.longdouble


def qnorm(v):
    return sqrt_upper(sum(x*x for x in v))


def fbound(x):
    return Q(float(D(x)*D("1.00002")+D("1e-70")))


def find(base,name,sha):
    items=list(base.rglob(name))
    if len(items)!=1:raise ValueError((name,len(items)))
    return check(items[0],sha)


def bound_columns(rows):
    # Given ||A v_i|| <= rows_i in a Hilbert output space, V's columns
    # are raw rays, with the Euclidean F/R coordinate norm on the input.
    a,b=RAW[0];c,d=RAW[1];det=a*d-b*c
    inv=[[d/det,-c/det],[-b/det,a/det]]
    return qnorm([sum(abs(inv[i][j])*rows[i] for i in range(2)) for j in range(2)])


def run(base,read,src,out):
    sha="fadc74317c79c60283978982e84bdfb1923baab5de59a4bf281c678b1a98fa09"
    A,U,raw,closed,phase,dual=read_sources(read,"corrected-bare-force-and-material-reactions.json",sha)
    prior=json.loads(find(base,"two-turn-complete-material-responses.json","7fe4248c074cee72be019bd3886733b1bfdf69076dfb4e9aab17261d192892df").read_bytes())
    actual=json.loads(src.read_bytes())
    yy=Q(actual["extended"]["highOriginalNorm"])
    rho=Q("4.79154174e-10")
    results=[];before=[];after=[];fields=[];params=[]
    with np.load(find(base,"complete-material-stress-sums.npz",SUMSHA)) as z:
        for i,ray in enumerate((4,9)):
            key=f"{RHO}:2.1e-06:{ray}:0.9:0.065"
            v=RAW[i];hh=dot(list(map(abs,v)),list(HIGH))
            pair=closed["rows"][key]["best"]
            d,ports,_=finite_ray(A,U,raw,pair,phase,dual,i,key,None)
            eta,kap,_,_=zip(*d["shape"][0])
            def param(obs,j):
                return max(map(abs,obs))+2*sqrt_upper(d["shape"][2]*max(u[j][j] for u in U))
            pp=[param(eta,0),param(kap,1)]
            normE=d["shape"][2];transE=d["transposeSquare"]
            signed=[box(*x) for x in zip(pair["originalBorders"]["pi"]["center"],pair["originalBorders"]["pi"]["radius"])]
            g0=max(sqrt_upper(sum(dot(a[j][:2],p)**2 for j in (2,3))) for a in A for p in product(*signed))
            gg=max(max(a[j][j]+abs(a[2][3]) for j in (2,3)) for a in A)
            mut=2*(g0+sqrt_upper(gg*transE))
            oldy=[dot(list(map(Q,r[2:])),v) for r in raw["parameterCoordinates"]]
            # Each unencoded H1 Riesz observation on either side has scalar
            # comparison charge no larger than L². Reuse the smaller actual,
            # independently measured, uniform L only on its own ninth ray.
            L=sqrt_upper(1/rho+Q(306)*Q("1.533")**2/Q(".0998"))*Q("1.000001") if i==0 else Q("41973.42")
            trial=[]
            for k in (0,1):
                e=np.concatenate([z[key+"_"+side+f"_{k}_energy"].astype(D) for side in ("south","north")])
                for mult,t in zip(pair["scales"],prior["rows"][key]["cells"],strict=True):
                    e[t["cell"]]+=abs(D(mult))*np.asarray(t["energy"],dtype=D)*D("1.00001")
                trial.append(fbound(np.sqrt(np.sum(e*e,dtype=D))))
            error=[L*sqrt_upper(2*normE),L*sqrt_upper(2*transE)]
            difference=qnorm([trial[0]+error[0],*pp])
            normal=qnorm([hh+trial[0]+error[0],*pp])
            trans=qnorm([hh+trial[1]+error[1],qnorm(oldy)+mut])
            phi=max(map(abs,ports[1]));cabs=max(map(abs,ports[0]))
            fullnormal=normal+sqrt_upper(1+P_NORM*P_NORM)*phi/PHASE_MIN
            fulltrans=trans+sqrt_upper(1+Q_NORM*Q_NORM)*cabs/PHASE_MIN
            before.append(fullnormal);after.append(fulltrans);fields.append(difference);params.append(pp)
            results.append(dict(ray=ray,trialDifference=list(map(upper,trial)),residual=list(map(upper,error)),
                parameters=list(map(upper,pp)),gaugeMultiplier=upper(qnorm(oldy)+mut),wave=upper(hh),
                fourPortColumn=upper(normal),fourPortTranspose=upper(trans),
                fivePortColumn=upper(fullnormal),fivePortTranspose=upper(fulltrans)))
    normal,trans=map(bound_columns,(before,after))
    # This norm uses the flat Hilbert product of the full meridian variables,
    # ordinary amplitudes F/R and original unscaled phase input.
    full=FULL4_INVERSE+sqrt_upper(1+normal**2)*Q(22667)*sqrt_upper(1+trans**2)
    fieldgain=bound_columns(fields)
    dg=Q(actual["extended"]["deltaXi"])+Q("1.503783e-9")
    p_eta=(Q("8.860493e-6")+Q("11.367164")*Q("3.358096e-11")+Q("64.282028")*Q("1.002192e-11")
           +Q("2.002378")*Q("2.983159e-6")*Q(".707106782")+Q(".538602")*Q("3.075e-18"))
    p_k=(Q("5.634054e-11")+Q("1.577547")*Q("3.358096e-11")+Q("1.578631")*Q("1.002192e-11")
         +Q(".02596661")*Q("2.983159e-6")*Q(".707106782")+Q(".001303690")*Q("3.075e-18"))
    pc=[bound_columns([p[j] for p in params]) for j in (0,1)]
    act=[Q("7.158933e-10")+yy*fieldgain+dg*(P_NORM+Q(".0036")),
         Q(16)*Q("6.177084e-15")+yy*pc[0]+dg*p_eta,
         Q("1.155323e-15")+yy*pc[1]+dg*p_k]
    ans=dict(rays=results,normalGain=upper(normal),transposeGain=upper(trans),selectedInverseNorm=upper(full),
             originalHeldMaterialProduct=upper(act[0]),originalPhysicalEta=upper(act[1]/16),
             originalPhysicalKappa=upper(act[2]),physicalHighNorm=upper(yy),differenceGain=upper(fieldgain))
    out.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+"\n")
    print("FULL_CLOSED_MERIDIAN_LIFT",out.read_text(),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("base","read","src","out"):p.add_argument(name,type=Path)
    run(**vars(p.parse_args()))
