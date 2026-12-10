"""Bound the radial Hessian from six direct moments by positive polynomial averages."""
import argparse
import gzip
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np


UP = F("1.000001")
N = 1062
GRID = 64


def add(a, b):
    k = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(k)]


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def scale(a, c):
    return [c*x for x in a]


def integral(a):
    return sum(x / (i+1) for i, x in enumerate(a))


def value(a, t):
    result = F()
    for x in reversed(a):
        result = result*t + x
    return result


def sqrt_up(x):
    x = F(x)
    if x < 0:
        raise ValueError("negative square")
    d = 10**48
    return F(math.isqrt((x.numerator*d*d)//x.denominator) + 1, d)


def kernels():
    one = [F(1)]
    t = [F(), F(1)]
    tm = [F(1), F(-1)]
    arg = [F(-1), F(2)]
    leg = [one, arg]
    for k in range(1, 5):
        leg.append(scale(add(scale(mul(arg, leg[-1]), 2*k+1), scale(leg[-2], -k)), F(1,k+1)))
    def power(v, n):
        p = one
        for _ in range(n):
            p = mul(p,v)
        return p
    positive = [mul(power(t,j),power(tm,5-j)) for j in range(6)]
    for q in range(9):
        x = F(q,8)
        p = one
        for k in (1,2):
            p = add(p,scale(leg[k],(2*k+1)*value(leg[k],x)))
        sq = mul(p,p)
        positive.extend([sq, mul(t,sq), mul(tm,sq)])
    out = []
    for p in positive:
        p = scale(p,1/integral(p))
        if len(p)>6 or integral(p)!=1:
            raise ArithmeticError("kernel not normalized in P5")
        # integral K(s)|s-t| = mean(s)-t+2 integral_0^t (t-s)K(s) ds.
        dist = add([integral(mul(p,t)),F(-1)],[F(),F()]+[2*c/((i+1)*(i+2)) for i,c in enumerate(p)])
        out.append(([abs(integral(mul(p,k))) for k in leg],sqrt_up(integral(mul(p,p))),dist))
    return out


def read(root, name):
    files = list(root.rglob(name))
    if len(files)!=1:
        raise ValueError((name,len(files)))
    return files[0]


def upper(x):
    return float(x*F("1.0000000001") + F(1,10**160))


def embedded(a,b):
    factors = [F()] + [F(2)**i for i in range(-24,3,2)]
    return min(sqrt_up((a*a+r*b*b)*(1+sum(F(2)/(1+r*(3*j)**2) for j in range(1,355)))) for r in factors)


def run(root):
    jp=read(root,"critical-six-radial-moments.json")
    raw=jp.read_bytes()
    result=json.loads(raw)
    cell=int(result["cell"])
    rows=json.loads(gzip.decompress(read(root,"full-material-coefficient-budgets.json.gz").read_bytes()))["rows"]
    row=rows[cell]
    g,b=row["G"],row["B"]
    left,right=map(F,result["nodes"])
    h=right-left
    with np.load(read(root,"closed-material-low-flux-profile.npz")) as profile:
        if tuple(map(F,map(float,profile["nodes"][cell:cell+2])))!=(left,right):
            raise ValueError("physical cell mismatch")
        fv=F(float(profile["absoluteValueSource"][cell]))*UP
        addback=[(F(float(x))+F(float(y)))*UP for x,y in zip(profile["heldOriginal"][cell], profile["closedHigh"][cell],strict=True)]
    J,K,E,D,iw,u,w = [F(g[k])*UP for k in ("J","K","E","D0","iw","u","w")]
    W,amin = [F(g[k])/UP for k in ("W","amin")]
    XI=F("1.729374e-8"); eta=F("6.226893e-14")
    gp=eta*F("24.2")*g["active"]+XI*F(7,2048)*g["shell"]
    gpp=eta*2502*w*w*g["active"]+XI*g["shell"]
    ft=gpp*sqrt_up(1/W)+gp*J*w*(F("1.54")*(F(b["X"])*UP+F(".010301"))+F(".72")*(F(b["M"])*UP+F(".00001801")))
    peak=F(row["F"][1])*UP
    xc=F(g["chi"])*J*peak/F(".242")
    jl=J*(2*K+3*peak/W)
    v0,v1,v2=[F(x)*UP for x in result["angularValue"]]
    # ss <= s0 + s1 max|u_tau|_2 + s2 max|u_tautheta|_2, pointwise in tau.
    s0=(2*E*iw**2*u*v1 + D*iw**2*v2 + jl*(F(".72")*iw*v1+v0) + iw**2*(ft+fv+N*xc*v1))/amin
    s1=(D*iw**2*u+jl*F("1.54")*iw)/amin
    s2=2*E*iw**2/amin
    x0,c0,c1=w*w*s0,w*w*s1+u,w*w*s2
    obs=[[F(x)*UP for x in arr] for arr in result["momentL2"]]
    if len(obs)!=6 or any(len(a)!=3 for a in obs):
        raise ValueError("six angular moment rows required")
    trial=XI*F("1.237e-5")*UP*sqrt_up(1/h)
    candidates=[]
    for integ,norm,dist in kernels():
        avg=[(obs[0][d]+2*sum(integ[k]*obs[k][d] for k in range(1,6)))/h+norm*trial*N**d for d in range(3)]
        candidates.append((avg,[value(dist,F(j,GRID)) for j in range(GRID+1)]))
    cells=[]
    local=[]
    for j in range(GRID):
        items=[(avg,h*max(kdist[j:j+2])) for avg,kdist in candidates]
        if any(z<0 for _,z in items):
            raise ValueError("negative displacement integral")
        cells.append(items)
        # Fixed-point upper at the point attaining the global essential maximum.
        # Each valid candidate pair provides an independent scalar inequality.
        pairs=[]
        for a,z in items:
            for b,y in items:
                ratio=c0*z+c1*N*y
                if ratio < 1:
                    pairs.append(((x0+c0*a[0]+c1*b[1])/(1-ratio),ratio))
        if not pairs:
            return dict(cell=cell, source=hashlib.sha256(raw).hexdigest(), closed=False, failedInterval=j)
        local.append(min(pairs))
    x=max(a for a,_ in local)
    m=[max(min(a[d]+z*N**d*x for a,z in items) for items in cells) for d in range(3)]
    st=iw*iw*(m[1]+u*v1); tt=iw*iw*(v2+u*m[0])
    ss=s0+s1*m[0]+s2*m[1]
    emb=sqrt_up(709)
    u0=embedded(v0,v1); u1=embedded(v1,v2); ut=embedded(m[0],m[1]); uta=embedded(m[1],m[2])
    low=[u0,iw*ut,iw*u1,emb*ss,min(emb*st,iw*iw*(uta+u*u1)),
         min(emb*tt,iw*iw*(emb*v2+u*ut)),iw*iw*ut,iw*iw*u1]
    previous=[min(F(a)*UP,F(b)*UP) for a,b in zip(result["previous"],result["final"],strict=True)]
    return dict(cell=cell,source=hashlib.sha256(raw).hexdigest(),closed=True, kernelCount=len(candidates),
                subintervals=GRID,largestSelectedAbsorption=upper(max(b for _,b in local)),
                coordinateHessianL2=upper(x), radialAndAngularDerivatives=list(map(upper,m)),
                lowOnly=list(map(upper,low)),combined=[upper(y+min(z,t)) for y,z,t in zip(addback,low,previous,strict=True)])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    p.add_argument("output",type=Path)
    opts=p.parse_args()
    ans=run(opts.folder)
    path=opts.output/"critical-averaged-material-jets.json"
    opts.output.mkdir(exist_ok=True,parents=True)
    path.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+"\n")
    print("TRUE_P5_JET_AVERAGES",path.read_text(),flush=True)
