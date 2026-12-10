"""Price the entire selected low field on the shared element, including the original source."""
import argparse
import gzip
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r633_positive_kernel_radial_moments import GRID, N, UP, embedded, kernels, read, sqrt_up, upper, value
from r607_south_physical_dtn import CollarBank

# Artifact member and the exact six original moment measurements.
MEASUREMENT = "1267eb23ea104ac8cdc208ae9b55c411530e7afe2fe73f32ae953bc7dd72f17e"
GEOMETRY = "fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec"
XI = Q("1.879753e-8")
ETA = Q("6.844603e-14")
KAPPA = Q("1.209014e-14")
BASE = Q("4.395e-17")
PULSE = Q("1.237e-5")
ALL = sqrt_up(709)


def verified(root, name, digest):
    raw=read(root,name).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=digest:
        raise ValueError(name)
    return raw


def lebesgue():
    # Exact L1 norm = 1/M +(2/pi) sum tan(pi*j/M)/j.
    # Convexity on [0,pi/4] and cot(x)<1/x give these rational upper bounds.
    pi=Q("3.14")
    m=709
    return Q(1,m)+sum(8/(pi*m) if 4*j<=m else 4*m/(pi*pi*j*(m-2*j)) for j in range(1,355))


def conditioned(root, left, right, amin, delta):
    bank=CollarBank(root/"16212781065",float(left),float(right))
    worst=Q()
    for i in range(len(bank.rows)):
        # Each real Fourier coefficient of order k>=1 occurs at both signs.
        a=np.sum(np.abs(bank.coeff(i)[0].astype(np.longdouble)),axis=0)
        if len(a)<709 or np.any(a[709:]!=0):raise ValueError("incomplete physical symbol")
        a=a[:709]
        # Sum all numerator coefficients whose output frequency leaves P.
        # For a fixed input j>=0 the positive and negative tails start at 355-j,355+j.
        tail=np.concatenate((np.cumsum(a[::-1],dtype=np.longdouble)[::-1],[0]))
        row=np.asarray([tail[355-j]+(tail[355+j] if 355+j<len(tail) else 0) for j in range(355)])
        val=np.sqrt(row[0]**2+2*np.sum(row[1:]**2,dtype=np.longdouble))
        worst=max(worst,Q(float(val))*UP+Q(1,10**100))
    if amin<=delta:
        raise ValueError("radial symbol loses invertibility")
    kernel=(lebesgue()+(worst+ALL*delta)/amin)/(amin-delta)
    return min(ALL/amin,kernel),worst


def run(root):
    m=json.loads(verified(root,"critical-six-radial-moments.json",MEASUREMENT))
    geo=json.loads(gzip.decompress(verified(root,"full-material-coefficient-budgets.json.gz",GEOMETRY)))
    i=int(m["cell"]); a,b=map(Q,m["nodes"]); h=b-a
    if i!=2032 or list(map(Q,geo["nodes"][i:i+2]))!=[a,b]:
        raise ValueError("incorrect material cell")
    row=geo["rows"][i];g,base=row["G"],row["B"]
    if g["shell"] or not g["active"]:
        raise ValueError("original held shell must vanish")
    with np.load(read(root,"closed-material-low-flux-profile.npz")) as f:
        if tuple(map(Q,map(float,f["nodes"][i:i+2])))!=(a,b) or float(f["nodes"][-1]-f["nodes"][0])<=1:
            raise ValueError("original physical mesh mismatch")
        high=[Q(float(x))*UP for x in f["closedHigh"][i]]
    def hi(x):return Q(x)*UP
    J,K,E,D,A,iw,u,w=[hi(g[k]) for k in ("J","K","E","D0","Amax","iw","u","w")]
    W,amin=[Q(g[k])/UP for k in ("W","amin")]
    delta=hi(m["trueMinusReference"][0])
    inv,tail=conditioned(root,a,b,amin,delta)
    peak=hi(row["F"][1]); area=hi(row["F"][0])
    if area<0 or peak<0:
        raise ValueError("invalid Gauss density")
    gam=ETA*hi(g["g"]); gp=ETA*Q("24.2"); gpp=ETA*2502*w*w
    X=hi(base["X"])+Q(".010301"); M=hi(base["M"])+Q(".00001801"); C=hi(base["C"])+Q(".00001001")
    jl=J*(2*K+3*peak/W);xc=int(g["chi"])*J*peak/Q(".242")
    ft=gpp*sqrt_up(1/W)+gp*J*w*(Q("1.54")*X+Q(".72")*M)
    ordinary=gp*J*w*(Q("1.54")*C+Q(".72")*M)+2*gam*w*w*J*(X+C+2*K*Q("2.23"))
    met=gam*(1+6*Q("2.23")/W)+int(g["chi"])*(2*gam*(1+1/Q(".242"))+gp*iw*Q("1.54")/Q(".242"))
    ordinary+=w*w*J*met*peak+KAPPA*min(66,2*hi(base["w"])**2*hi(base["J"]))
    hscalar=A*high[3]+2*E*high[4]+D*high[5]+jl*(Q("1.54")*high[1]+Q(".72")*high[2]+high[0])
    # Only the pointwise three Hessians and the zeroth order field use the infinity kernel.
    high_compact=w*w*N*xc*iw*high[2]
    reg=w*w*hscalar
    whole_f=w*w*J
    cal=BASE+XI*PULSE
    extra=BASE+(XI-Q("1.729374e-8"))*PULSE
    v0,v1,v2=[hi(x)+2*extra*N**d for d,x in enumerate(m["angularValue"])]
    obs=[[hi(x) for x in vals] for vals in m["momentL2"]]
    common=jl*(Q(".72")*iw*v1+v0)+iw**2*(ft+ordinary+high_compact+N*xc*v1)
    s0=(2*E*iw**2*u*v1+D*iw**2*v2+common+iw**2*reg)/amin
    s1=(D*iw**2*u+jl*Q("1.54")*iw)/amin;s2=2*E*iw**2/amin
    c0=w*w*s1+u;c1=w*w*s2;cf=w*w*iw**2*whole_f/amin;x0=w*w*s0
    shapes=[]
    for moments,norm,k in kernels():
        avg=[(obs[0][d]+2*sum(moments[j]*obs[j][d] for j in range(1,6)))/h+norm*sqrt_up(1/h)*cal*N**d for d in range(3)]
        shapes.append((avg,[value(k,Q(t,GRID)) for t in range(GRID+1)]))
    bins=[];limits=[]
    for t in range(GRID):
        opts=[]
        for av,dis in shapes:
            B=h*max(dis[t:t+2])
            if B<0: raise ArithmeticError("negative displacement")
            source=cf*min(area,B*peak)
            opts.append(([av[d]+N**d*source for d in range(3)],B))
        bins.append(opts)
        caps=[]
        for aa,uu in opts:
            for bb,vv in opts:
                r=c0*uu+c1*N*vv
                if r<1: caps.append((x0+c0*aa[0]+c1*bb[1])/(1-r))
        if not caps: raise ArithmeticError("no positive absorption")
        limits.append(min(caps))
    x=max(limits)
    dt=[max(min(av[d]+B*N**d*x for av,B in opts) for opts in bins) for d in range(3)]
    u0=embedded(v0,v1);u1=embedded(v1,v2);ut=embedded(dt[0],dt[1]);ua=embedded(dt[1],dt[2])
    st=iw**2*(dt[1]+u*v1);tt=iw**2*(v2+u*dt[0])
    ss=(ALL/amin)*(2*E*st+D*tt+common+jl*Q("1.54")*iw*dt[0])+inv*iw**2*(reg+whole_f*peak)
    vec=[u0,iw*ut,iw*u1,ss,min(ALL*st,iw**2*(ua+u*u1)),min(ALL*tt,iw**2*(ALL*v2+u*ut)),iw**2*ut,iw**2*u1]
    change=json.loads(read(root,"critical-averaged-material-jets.json").read_bytes())
    if change["source"]!=MEASUREMENT or change["cell"]!=2032: raise ValueError("wrong independent bound")
    total=[v+k for v,k in zip(vec,high,strict=True)]
    best=[min(z,hi(t)) for z,t in zip(total,change["combined"],strict=True)]
    return dict(cell=i,source=MEASUREMENT, finiteDirichletL1=upper(lebesgue()), inverseInfinity=upper(inv),
                fullBandSpillL2ToWiener=upper(tail), trueOrdinaryAndProjected=[upper(ordinary),upper(high_compact)],
                highPhysicalSource=upper(reg), gaussPeak=upper(whole_f*peak), gaussArea=upper(whole_f*area),
                low=list(map(upper,vec)), high=list(map(upper,high)), allPhysical=list(map(upper,total)),
                final=list(map(upper,best)), passed=max(best)<Q(".001"))


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path);p.add_argument("output",type=Path)
    o=p.parse_args();ans=run(o.folder);o.output.mkdir(exist_ok=True,parents=True)
    path=o.output/"complete-original-critical-radial-source.json";path.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+"\n")
    print("COMPLETE_ORIGINAL_CRITICAL_RADIAL_SOURCE",path.read_text(),flush=True)
