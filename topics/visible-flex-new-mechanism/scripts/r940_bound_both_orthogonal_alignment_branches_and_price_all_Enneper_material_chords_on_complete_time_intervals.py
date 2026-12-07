"""Certify directional material motion and evaluate the analytic whole-time chord for every retained material pair."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx

ctx.prec=120
S=10**9


def branch(p,t,k,sg):
    a=p**3/3;h=p*p+a*a;c=(2*t).cos();b=(2*t).sin()
    total=2*h+p**4+(p**4-4*p*a)*c*k
    horiz=((h*c-2*p*a*k)**2+((p*p-a*a)*b)**2).sqrt()
    zz=p**4*sg*(c+k)
    v0=total+zz;v1=total-2*horiz-zz
    return v0,v1


def lower(q,t):
    p=arb(q.numerator)/q.denominator;tt=arb(t.numerator)/t.denominator
    sa=[];ka=[]
    for sg in (1,-1):
        vals=[branch(p,tt,arb(j)/64,sg) for j in range(-64,65)]
        scores=[min(float(a.lower()),float(b.lower())) for a,b in vals]
        i=max(range(len(vals)),key=lambda j:scores[j]);v0,v1=vals[i];k=i-64
        val=int(np.sqrt(max(0.,scores[i]))*S)-2
        if not (val>=0 and arb(val)**2/S**2<v0 and arb(val)**2/S**2<v1):raise ArithmeticError("material RMS rounding")
        sa.append(val);ka.append(k)
    return min(sa),ka,sa


def chord_envelopes(z,T):
    b=z[:,None]-z[None]
    alpha=np.abs(b)**2+np.abs(z[:,None]**3-z[None]**3)**2/9+np.abs(z[:,None]**2-z[None]**2)**2/2
    beta=-b**4/6
    tstar=np.mod(-np.angle(beta),2*np.pi)/4
    tmin=np.mod(np.pi-np.angle(beta),2*np.pi)/4
    initial=beta.real;last=(beta*np.exp(4j*T)).real
    top=np.where(tstar<=T,np.abs(beta),np.maximum(initial,last))
    arg=np.where(tstar<=T,tstar,np.where(last>initial,T,0.))
    low=np.where(tmin<=T,-np.abs(beta),np.minimum(initial,last))
    return np.sqrt(np.maximum(0,alpha+top)),arg,np.sqrt(np.maximum(0,alpha+low))


def price(data,D,tag,den=1000):
    q=F(str(float(data["q"])));tags=data["tags"];z=tags[:,0]*np.exp(1j*tags[:,1]);U=data["U"];n=len(z);sel=np.triu_indices(n,1)
    price=int(np.ceil(D*S))+25000
    out=Path("out");out.mkdir(exist_ok=True);records=[];best=None
    times=set([570,575,580,585,590,595,600,605,610,615,620,630,640,650,660,680,700])
    for j in sorted(times):
        e,ka,branches=lower(q,F(j,den));d,phase,small=chord_envelopes(z,j/den)
        gap=d*np.sqrt((1-1e-6)/(1+1e-6))-U
        pick=np.argmax(gap[sel]);i,h=[int(k[pick]) for k in sel]
        rec=dict(q=str(q),time=j/den,macro_lower=e/S,nominal_D_with_allowance=price/S,
                 minimizing_orientation_branch=branches,k_numerators_over_64=ka,price_cleared=10*e>3*price,
                 pair=[i,h],labels=tags[[i,h]].tolist(),initial_path=float(U[i,h]),far=float(d[i,h]),
                 true_worst_time=float(phase[i,h]),max_gap=float(gap[i,h]),n_gap_above_008=int(np.sum(gap[sel]>.008)))
        records.append(rec)
        if 10*e>3*price and best is None:best=(j,d,phase,small);print("EARLIEST_TESTED_QUALIFIED_ENDPOINT",tag,rec,flush=True)
        if j in (590,600,620,700):print("DIRECTED_MACRO_AND_FULL_MATERIAL_CHORDS",tag,j,e/S,branches,rec["max_gap"],rec["n_gap_above_008"],flush=True)
    if best is not None:
        j,d,phase,small=best
        np.savez_compressed(out/("exact-in-time-chord-formula-on-retained-labels-"+tag+".npz"),labels=tags,U=U,
                            far=d,far_time=phase,near=small,T=j/den)
    (out/("all-orthogonal-branch-and-time-results-"+tag+".json")).write_text(json.dumps(records,indent=2))
    return records


if __name__=="__main__":
    cfg=json.loads(Path("input.json").read_text());key=cfg["case"]
    z=np.load(next(Path("world").rglob("complete-world-zero-and-321-label-prices-"+key+".npz")))
    d=np.load(next(Path("skin").rglob("complete-two-signs-independent-hard-refinement.npz")))
    price(z,float(d["D"]),key)
