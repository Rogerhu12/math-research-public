"""Uniform temporal interpolation bound for the actual nonlinear equator through two material angular derivatives."""
import argparse
from fractions import Fraction as Q
from math import comb,pi
from pathlib import Path
import hashlib
import json
import numpy as np


def split(a):
    rows=[a]
    while len(rows[-1])>1:
        r=rows[-1];rows.append([(v+w)/2 for v,w in zip(r,r[1:])])
    return [r[0] for r in rows],[r[-1] for r in reversed(rows)]


def cheb_control(freq,co):
    n=int(max(freq));T0=[Q(1)];T1=[Q(-1),Q(2)]
    p=[Q(1)]+[Q(0)]*n
    coefficients=dict(zip(map(int,freq),co))
    for k in range(1,n+1):
        for j,v in enumerate(T1):p[j]+=coefficients.get(k,0)*v
        # T_{k+1}(2t-1)=2(2t-1) T_k(2t-1)-T_{k-1}(2t-1).
        nxt=[Q(0)]*(len(T1)+1)
        for j,v in enumerate(T1):nxt[j]-=2*v;nxt[j+1]+=4*v
        for j,v in enumerate(T0):nxt[j]-=v
        T0,T1=T1,nxt
    return [sum(p[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]


def hull(fr,co):
    a=cheb_control(fr,co)
    for _ in range(7):
        if _==0:blocks=[a]
        blocks=[child for b in blocks for child in split(b)]
    return min(map(min,blocks)),max(map(max,blocks))


def upward(q):
    x=float(q)
    while Q(x)<q:x=float(np.nextafter(x,np.inf))
    return x


def main():
    p=argparse.ArgumentParser();p.add_argument("--shoulder",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    with a.shoulder.open("rb") as f:sha=hashlib.file_digest(f,"sha256").hexdigest()
    assert sha=="c434b3847df3e85efb1a36351c296c80722e58f62e8da78f21e72754f36dce83"
    with np.load(a.shoulder) as z:
        fr=list(map(int,z["core_frequencies"]));c=list(map(Q,z["core_coefficients"]))
    rho=[(1-k*k)*v for k,v in zip(fr,c)]
    r,R=hull(fr,rho);hl,hu=hull(fr,c);assert r>0
    er=max(abs(1-1/r),abs(1-1/R))
    hp=sum(k*abs(v) for k,v in zip(fr,c))
    rp=sum(k*abs(v) for k,v in zip(fr,rho))
    rpp=sum(k*k*abs(v) for k,v in zip(fr,rho))
    # Gamma'(u)=tau, Gamma''=-n/rho in the actual arclength coordinate.
    # F_{alpha alpha}=Rot_alpha ((2-h-1/rho)n - h' tau).
    g0=max(abs(2-hu-1/r),abs(2-hl-1/R))+hp
    # F_{u alpha alpha}=Rot_alpha(P*n+Q*tau), P=rho'/rho^3, Q=-(1-1/rho)^2.
    P=rp/r**3;B=er**2;g1=P+B
    Pd=rpp/r**3+3*rp**2/r**4;Bd=2*er*rp/r**2
    g2=(Pd+B+P+Bd)/r
    bounds=[g0,g1,g2]
    report=dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),shoulder=sha,frequency_max=max(fr),
        rho_lower=str(r),rho_upper=str(R),radius_of_curvature_interval=[-upward(-r),upward(R)],alpha_second_derivative_upper=[upward(x) for x in bounds],
        time_interpolation_bounds={str(n):[upward(x*(Q(355,113)/2)**2/(8*n*n)) for x in bounds] for n in (16,32,64)},
        scope="Uniform for all times and all equatorial material angles, for F, partial_u F and partial_uu F in the model coordinates. Other charts use the separate complete family definition and the numeric midpoint study.")
    a.out.write_text(json.dumps(report,indent=2)+"\n")


if __name__=="__main__":
    main()
