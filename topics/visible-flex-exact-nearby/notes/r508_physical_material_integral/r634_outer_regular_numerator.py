"""Only B_reg changes outside the central material region; the true H pole is kept."""
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path

import numpy as np

from r634_continuous_source import D, Ball, Scalar, Angular, field_rows, endpoints, pos, sha

ROOTS = (F("4.671418214845624"), F("6.230920331077978"))
ALLOWANCE = F("3e-12")
MU = (F("20.35"), F("2.1964"))


def sqrt_floor(x):
    unit = 10**40
    return F(math.isqrt((x.numerator*unit*unit)//x.denominator), unit)


def root_weight(left, right, qlower, side):
    a,b=F(float(left)),F(float(right))
    if side:
        a,b=-b,-a
    center=ROOTS[side]*(-1 if side else 1)
    low,high=center-ALLOWANCE,center+ALLOWANCE
    choices=[]
    if qlower>0:
        choices.append((b-a)/sqrt_floor(F(float(qlower))))
    if b-low<=F(".0008"):
        r=min(high,max(low,a))
        upper=max(F(),b-r); lower=max(F(),a-r)
        if lower:
            val=2*(b-a)/(sqrt_floor(upper)+sqrt_floor(lower))
        else:
            val=2*(sqrt_floor(upper)+F(1,10**40)) if upper else F()
        choices.append(val/sqrt_floor(MU[side]))
    if not choices:
        raise ArithmeticError("uncovered physical root weight")
    return np.nextafter(float(min(choices))*(1+1e-11)+1e-180,np.inf)


def bound(vbase,err,m):
    # Identical scalar homotopy and B_reg as the pinned central reader 20a8a6d2.
    # No division by q occurs in B_reg; this also covers closed root boxes.
    u,q,w=[D(Ball.endpoints(*m[k])) for k in ("u","q","w")]
    pulse=(.00342**2,.00342,1.,2*2048*5.91)
    def field(i,j,regular=True):
        base=vbase[j][min(i,2)].a[max(0,i-2)]
        held=1.699863e-7*pulse[i]*2.32*9**j if m["on" if i<=2 else "edge"] else 0.
        e=pos((err[:,i,j] if regular else np.zeros(len(err)))+held)[:,None]
        return D(base+Ball(0.,float(np.max(e))),e)
    v,p,a,pp,pa,aa,ppa,paa,aaa=[field(i,j) for i,j in (
        (0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(0,3))]
    top=field(3,0,False)
    ww=w*w; W=2*v-(p*p+a*a)/ww
    C=(aa+u*p)/ww-1;S=(pp-u*p)/ww-1;M=(pa-u*a)/ww
    def clip(x,l,h):
        spread=float(np.max(x.d))*(1+1e-11)+1e-12
        a,b=endpoints(x.v);lo=np.maximum(a,l-spread);hi=np.minimum(b,h+spread)
        if np.any(lo>hi):raise ArithmeticError("inconsistent true endpoint")
        return D(Ball.endpoints(lo,hi),x.d)
    W=clip(W,.6299,7.28);C=clip(C,-20.,-.3859)
    Q=-w*C/W.sqrt()
    if np.any(Q.v.c-Q.v.r<=0):raise ArithmeticError("nonpositive actual density")
    drift=-M/C
    sa=(ppa-u*pa)/ww;ma=(paa-u*aa)/ww;ca=(aaa+u*pa)/ww
    wa=-2*(p*M+a*C);waa=-2*(pa*M+p*ma+aa*C+a*ca)
    Wd=-2*(p*S+a*M)+drift*wa
    L=(-waa/W+wa*wa/(W*W)+ca*wa/(C*W))/(2*Q*Q)
    T=S-M*M/C;residual=C*T+q*W/ww
    g=2*p*T/W-u;H=u*S/C+p*residual/(C*W)
    sd=(top-q*p-u*pp)/ww-2*u*(S+1)+drift*sa
    md=sa-q*a/ww-2*u*M+drift*ma
    cd=ma+u*(S-C)+q*p/ww+drift*ca
    gd=2*((pp+drift*pa)*T+p*(sd+2*drift*md+drift*drift*cd)-p*T*Wd/W)/W-q
    volume=w*ww*(-2*q/(ww*W.sqrt())+3*residual/(W*W.sqrt()))/Q
    B=-gd/2-g*g/4-H*g/2+q*L+volume
    return pos(np.max(B.d,axis=1))


def run(core,model,out,part,count):
    expected={"r607-wave-clock.json":"c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599",
      "actual-r607-bivariate-jets.npz":"d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59",
      "meta.json":"ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b",
      "jets.bin":"55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5"}
    for n,s in expected.items():
        if sha(core/n)!=s:raise ValueError("different original "+n)
    if sha(model)!="d9b1daec519e9e53e74c58c1dcaa00877b0011a2469a04145b73ec7393895bf1":
        raise ValueError("different material partition")
    with np.load(model) as f:r,lo,hi=[f[k] for k in ("rows","actionLower","actionUpper")]
    metrics=sorted(json.loads((core/"r607-wave-clock.json").read_text()),key=lambda m:m["l"])
    cuts=np.asarray([m["r"] for m in metrics]);ix=np.searchsorted(cuts,r[:,0],"right")
    need=(lo<=1/16)|(hi>=5/8)
    if np.any(r[:,1]>cuts[ix]):raise ValueError("crossed original radial clock")
    selected=np.array_split(np.unique(ix[need]),count)[part]
    z=Scalar(core/"meta.json",core/"jets.bin");angles={n:Angular(z,n) for n in (64,128,256,512)}
    with np.load(core/"actual-r607-bivariate-jets.npz") as f:
        node,reg,short,sl,sr,lg,low=[f[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    records=[]
    for j in selected:
        ids=np.flatnonzero((ix==j)&need);m=metrics[j];A,B=r[ids,0],r[ids,1]
        if A.min()<m["l"] or m["l"]<z.times[m["i"]] or m["r"]>z.times[m["i"]+1]:
            raise ValueError("different original scalar chart")
        n=np.searchsorted(node,A,"right")-1;k=np.searchsorted(lg,A,"right")-1
        if np.any(B>node[n+1]) or np.any(B>lg[k+1]):raise ValueError("crossed original source seam")
        err=(reg[n]+low[k]+(A<sl[n])[:,None,None]*short[n,0]+(B>sr[n])[:,None,None]*short[n,1])*1.000001+1e-130
        for sectors in angles:
            try:fees=bound(field_rows(angles[sectors],m["i"],A.min(),B.max()),err,m)
            except (ArithmeticError,ValueError):
                if sectors==512:raise
                continue
            break
        weights=np.asarray([root_weight(a,b,m["q"][0],m["side"]) for a,b in zip(A,B,strict=True)])
        records.extend((int(i),j,m["side"],float(a),float(b),float(v),float(t)) for i,a,b,v,t in zip(ids,A,B,fees,weights,strict=True))
    out.mkdir(exist_ok=True,parents=True);values=np.asarray(records)
    p=out/f"outer-regular-numerator-{part:03d}.npz"
    np.savez_compressed(p,rows=values,model=sha(model),inputs=json.dumps(expected,sort_keys=True))
    sums=[float(pos(np.sum(values[values[:,2]==s,5]*values[values[:,2]==s,6])*(1+1e-8))) for s in (0,1)]
    print("OUTER_TRUE_POLE_REGULAR_NUMERATOR",part,count,len(values),sums,sha(p),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("core",type=Path);p.add_argument("model",type=Path)
    p.add_argument("output",type=Path);p.add_argument("part",type=int);p.add_argument("count",type=int)
    a=p.parse_args();run(a.core,a.model,a.output,a.part,a.count)
