#!/usr/bin/env python3
"""Rational all-angle tests for the actual q20 cut heights and fixed-prefix first jet."""
import argparse
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path

from resume import SCRIPTS, digest, read, verified


def sqrt_box(x):
    scale=2**100
    z=isqrt(x.numerator*scale**2//x.denominator)
    return F(z,scale),F(z+1,scale)


def run(archive):
    _,height=verified(archive)
    data=read(archive/"q20-H.json")
    geometry=SCRIPTS.parent/"notes/2026-11-29-f9f458c8-q20-actual-meridian-distance.json"
    cut=read(geometry)["cut"]
    mean_zs=F(cut["shared_mean_z_s_ss"][1]["exact"])
    freqs=data["modes"]
    r=F(data["cut"]["radius"])
    w=F(data["cut"]["backgroundSlope"])
    E=1+w*w
    Elo=min(E,F(data["cut"]["E"]))
    Ehi=max(E,F(data["cut"]["E"]))
    sl,su=sqrt_box(Elo)[0],sqrt_box(Ehi)[1]
    slopes=list(map(F,data["Hs"]))
    traces={key:list(map(F,v)) for key,v in
            [("worker",height),("unremeshed_signed_prefix",[-v for v in data["H"]])]}
    rows={}
    for key,h in traces.items():
        p=sum(m*abs(x) for m,x in zip(freqs,h))/(r*w)
        pt=sum(m*m*abs(x) for m,x in zip(freqs,h))/(r*w)
        u=su*(mean_zs+sum(map(abs,slopes)))
        S=1-(w*p)**2
        Adev=sum(max(abs(z*s-e*m*m*x/r) for z in (sl,su) for e in (Elo,Ehi))
                 for m,x,s in zip(freqs,h,slopes))/w
        Afixed=sl*mean_zs/w-Adev
        Dfixed=Elo*S-u*u
        assert Afixed>F(".87934") and Dfixed>F(".99237") and S>F(".99964")
        ell=F(".3");K=ell+pt
        T=2*K+K*K+Ehi*p*p
        abs_u=w*w*T
        D=1-abs_u
        A=1-ell-w*w*pt
        assert D>F(".983") and A>F(".696") and p<F(".236") and pt<F(".579")
        sdlo=sqrt_box(D)[0];sdhi=sqrt_box(1+abs_u)[1]
        fc=abs_u*(2+sdhi)/(2*sdlo*(1+sdlo)**2)
        gc=w*w*(p*p+T/(1+sdlo))/(S*sdlo)
        rem=T*fc+(1+K)*pt*gc
        minus=-ell+ell*ell/2+Ehi*p*p/2+rem
        plus=ell+ell*ell/2-pt*pt/2-rem
        assert rem<F(".03") and minus<0<plus
        rows[key]={"P_max":float(p),"Pt_max":float(pt),"S_min":float(S),
                   "free_L0":{"A_min":float(A),"D_min":float(D),"remainder_abs_max":float(rem),
                              "minus_point_mean_upper":float(minus),"plus_point_mean_lower":float(plus)},
                   "fixed_prefix_jet":{"A_min":float(Afixed),"D_min":float(Dfixed),
                                       "nonmean_A_l1_upper":float(Adev),"ur_abs_upper":float(u)}}
    return {"scope":"Exact rational inequalities, displays rounded; cut only. No nonlinear tail or join is inferred.",
            "archive_run":46289401719,"archive_artifact":15328869956,"prefix_sha256":data["checkpoint_sha256"],
            "independent_trace_sha256":digest(archive/"q20-H.json"),
            "worker_summary_sha256":digest(archive/"q20-actual-coupled/summary.json"),
            "R127_cut_receipt_sha256":digest(geometry),"mean_z_s":str(mean_zs),"rows":rows}


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--archive",type=Path,required=True)
    a=ap.parse_args()
    print(json.dumps(run(a.archive.resolve()),indent=2))
