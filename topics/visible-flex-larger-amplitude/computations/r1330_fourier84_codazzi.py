"""R1330 Fourier84 word. Check the prescribed radial target's exact Codazzi budget."""
import argparse
import hashlib
import json
from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import numpy as np

from r1330_radial_codazzi_budget import add, minus, mul, poly, profile_data, ratio, scalar

PAYLOAD = "fcd10e4ba9b5a833e5be0ecb7550d67eab7116ddbb3c4a84d7362f0c9800ade1"


def hull(x):
    return min(a for a,b in x), max(b for a,b in x)


def magnitude(b):
    return max(abs(b[0]), abs(b[1]))


def sqrt_box(b):
    assert b[0] > 0
    scale=10**24
    def lower(x):
        return isqrt(x.numerator*scale**2//x.denominator)
    return F(lower(b[0]),scale), F(lower(b[1])+1,scale)


def knots():
    # Same binary64 np.interp/linspace rule as r1330_fourier_gauge.knots(25).
    m=[0,.001,.003,.006,.011,.018,.027,.038,.051,.066,.084,.105,.13,.156,
       .185,.217,.253,.293,.338,.389,.445,.507,.572,.64,.71,.78,.85,.90,
       .942,.963,.978,.992,.998]
    b=np.interp(np.linspace(0,1,25),np.linspace(0,1,len(m)),m)
    return list(map(F.from_float,map(float,np.r_[np.zeros(3),b,np.full(3,.998)])))


def read_g(path):
    with np.load(path,allow_pickle=False) as data:
        digest=hashlib.sha256()
        for name in ("p","ac","bc","modes"):
            dtype="<i8" if name=="modes" else "<f8"
            digest.update(name.encode()+b"\0")
            digest.update(np.ascontiguousarray(data[name].astype(dtype)).tobytes())
        assert digest.hexdigest()==PAYLOAD
        p=data["p"]
        o=json.loads(str(data["options"]))
        assert len(p)==380 and len(data["modes"])==84 and o["bands"]==2
        seg=p[-44:].reshape(2,22)
    k=knots()
    fields=[]
    for row in seg:
        c=[scalar(0)]*2
        for u in row:
            # Enclose both the rounded stored Map.goal product and its real-product version.
            x=F.from_float(float(u))*F.from_float(.0038)
            y=F.from_float(float(np.float64(.0038)*u))
            c.append((min(x,y),max(x,y)))
        c.extend([scalar(0)]*3)
        j=[(k,c,3)]
        for _ in range(2):
            k0,c0,d=j[-1]
            dc=[mul(scalar(F(d)/(k0[i+d+1]-k0[i+1])),minus(c0[i+1],c0[i]))
                for i in range(len(c0)-1)]
            j.append((k0[1:-1],dc,d-1))
        fields.append(j)
    return fields


def eval_spline(obj,x):
    k,c,d=obj
    i=min(len(c)-1,bisect_right(k,x)-1)
    assert d<=i and k[i]<=x<=k[i+1]
    w=c[i-d:i+1]
    for a in range(1,d+1):
        for j in range(d,a-1,-1):
            h=i-d+j
            t=(x-k[h])/(k[h+d-a+1]-k[h])
            assert 0<=t<=1
            w[j]=add(mul(scalar(1-t),w[j-1]),mul(scalar(t),w[j]))
    return w[d]


def base_jets(spans,v):
    out=[]
    for l,r,w,R,A in spans:
        if l[0]<=v<=r[1]:
            z0=ratio(minus(scalar(v),l),w)
            z=max(F(0),z0[0]), min(F(1),z0[1])
            assert z[0]<=z[1]
            out.append([poly(R,z,0),ratio(poly(R,z,1),w),
                        ratio(poly(R,z,2),mul(w,w)),poly(A,z,0),ratio(poly(A,z,1),w)])
    assert out
    return list(map(hull,zip(*out)))


def curvature(spans,fields,v):
    R,Rv,Rvv,A,Av=base_jets(spans,v)
    (e,ev,_),(g,gv,gvv)=[[eval_spline(obj,v) for obj in j] for j in fields]
    e,g=add(scalar(1),e),add(scalar(1),g)
    rv=ratio(Rv,R);b=ratio(gv,g);c=ratio(ev,e)
    # r=R sqrt(g), sigma_v=A sqrt(e). Use K=-[r_vv/r-(r_v/r)(sigma_vv/sigma_v)]/sigma_v^2.
    mass=add(add(ratio(Rvv,R),mul(rv,b)),mul(scalar(F(1,2)),ratio(gvv,g)))
    mass=minus(mass,mul(scalar(F(1,4)),mul(b,b)))
    mass=minus(mass,mul(add(rv,mul(scalar(F(1,2)),b)),
                         add(ratio(Av,A),mul(scalar(F(1,2)),c))))
    K=ratio(minus(scalar(0),mass),mul(mul(A,A),e))
    return mul(R,sqrt_box(g)),K


def tv(spans,fields,v):
    dr=F(0); rmax=F(0)
    for l,r,w,R,A in spans:
        if l[0]<v and r[1]>0:
            variation=sum(map(magnitude,R[1:]))
            dr+=variation;rmax=max(rmax,magnitude(R[0])+variation)
    k,c,d=fields[1][0]
    # B-spline partition of unity. Clip the control hull to all spans meeting [0,v].
    g=add(scalar(1),hull([x for i,x in enumerate(c) if k[i]<v and k[i+d+1]>0]))
    G=sqrt_box(g)
    k,c,d=fields[1][1]
    breaks=sorted({F(0),v}|{x for x in k if 0<x<v})
    dg=F(0)
    for a,b in zip(breaks,breaks[1:]):
        dg+=(b-a)*max(magnitude(x) for i,x in enumerate(c) if k[i]<b and k[i+d+1]>a)
    return G[1]*dr+rmax*dg/(2*G[0])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("material",type=Path);ap.add_argument("state",type=Path)
    ap.add_argument("--require-obstruction",action="store_true")
    args=ap.parse_args()
    S=profile_data(args.material);g=read_g(args.state)
    r0,_=curvature(S,g,F(0))
    # Convex waist length 2*pi*r0 <= pi*D, hence C <= 5/r0.
    C=5/r0[0]
    stations=sorted({F(1,40)}|{F(j,2000) for j in range(1,201)})
    best=None
    for v in stations:
        r,K=curvature(S,g,v);T=tv(S,g,v)
        gap=r[0]*max(F(0),K[0])-C*(1+C*T)
        row=(gap,v,r,K,T)
        if v==F(1,40): primary=row
        if best is None or row[0]>best[0]:best=row
    print("84-state",hashlib.sha256(args.state.read_bytes()).hexdigest(),"payload",PAYLOAD)
    print("r0",list(map(float,r0)),"universal C upper",float(C))
    for label,(gap,v,r,K,T) in [("1/40",primary),("largest certified gap among tested circles",best)]:
        print(label,"v",str(v),"r",list(map(float,r)),"K",list(map(float,K)),
              "TV upper",float(T),"rK-C(1+C TV) lower",float(gap),"strict obstruction",gap>0)
    if args.require_obstruction: assert best[0]>0


if __name__=="__main__":
    main()
