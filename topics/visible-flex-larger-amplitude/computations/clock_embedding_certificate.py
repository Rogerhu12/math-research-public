"""Certify immersion image embedding by projection around a fixed core circle."""
import argparse
from collections import defaultdict
from fractions import Fraction
import hashlib
import math
from pathlib import Path

import numpy as np
from clock_full_gram_bound import roots_and_reversal,radial_transform,upward

B=1<<112


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def neg(a):
    return -a[1],-a[0]


def mul(a,b):
    v=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(v)//B,upward(max(v),B)


def absmax(a):
    return max(abs(a[0]),abs(a[1]))


def part_spectra(state):
    x,modes=state["x"],state["modes"]
    d=int(modes[:,1].max())
    D=max(float(v).as_integer_ratio()[1] for v in x)
    def one():
        return [[0]*(2*d+1) for _ in range(2)]
    fields=[[defaultdict(one) for c in range(3)] for i in range(3)]
    for value,row in zip(x,modes):
        if not value:
            continue
        c,n,j,k=map(int,row)
        a,b=float(value).as_integer_ratio()
        v=a*(D//b)
        odd=bool(j%2) if c<2 else not bool(j%2)
        for e in (-1,1):
            for h in (-1,1):
                w=(h*2*j,h*k);p=e*n+d;phase=(-e*int(odd)-h*int(c==1))%4
                iv=(phase+1)%4
                val=v*(1 if phase<2 else -1)
                turned=v*(1 if iv<2 else -1)
                fields[0][c][w][phase%2][p]+=val
                fields[1][c][w][iv%2][p]+=e*n*turned
                fields[2][c][w][iv%2][p]+=w[0]*turned
                if c<2:
                    fields[2][1-c][w][phase%2][p]+=(1 if c==0 else -1)*val
    return fields,4*D,d


def radial_bands(spectra,D,d,N,root):
    roots,rev,err=root
    bands=[]
    for row in spectra:
        values=[]
        for comp in row:
            center=[0]*N
            increase=[0]*N
            for wave,(re,im) in comp.items():
                if not any(re) and not any(im):
                    continue
                xs,ys,delta=radial_transform(re,im,d,D,B,roots,rev,err)
                if wave==(0,0):
                    for j,(x,y) in enumerate(zip(xs,ys)):
                        center[j]+=x
                        increase[j]+=delta
                else:
                    for j,(x,y) in enumerate(zip(xs,ys)):
                        increase[j]+=math.isqrt(x*x+y*y)+1+delta
            values.append([(v-r,v+r) for v,r in zip(center,increase)])
        bands.append(values)
    return bands


def whole(world,N,core):
    fields,D,d=part_spectra(world)
    if N<=2*d or core<=0:
        raise ValueError("radial grid must exceed twice the degree and core must be positive")
    root=roots_and_reversal(N,B)
    grid=radial_bands(fields,D,d,N,root)
    cc=core.numerator*B//core.denominator,upward(core.numerator*B,core.denominator)
    lowest=None; minr=None; gooddegree=0
    for j in range(N):
        (R,T,Z),(Rs,Ts,Zs),(Rq,Tq,Zq)=[[v[j] for v in row] for row in grid]
        if R[0]<=0:raise ArithmeticError("radial cylindrical component is not positive")
        Nr=add(mul(Zs,Tq),neg(mul(Ts,Zq)))
        Nt=add(mul(Rs,Zq),neg(mul(Zs,Rq)))
        Nz=add(mul(Ts,Rq),neg(mul(Rs,Tq)))
        H=add(add(mul(add(R,neg(cc)),Nr),mul(T,Nt)),mul(Z,Nz))
        # Unit directions obey |(R,T)/hypot(R,T)-(1,0)| <= |T|/R.
        corr=upward(cc[1]*absmax(T)*(absmax(Nr)+absmax(Nt)),R[0]*B)
        lower=H[0]-corr
        if lowest is None or lower<lowest[0]:
            lowest=(lower,j)
        minr=R[0] if minr is None else min(minr,R[0])
        # The entire radial cell shares one nonzero coordinate sign with
        # (cos s,sin s), obtaining the angular degree without a point test.
        r_upper=math.isqrt(absmax(R)**2+absmax(T)**2)+1
        outer=(j<N//4 or j>3*N//4) and R[0]>cc[1]
        inner=(N//4<j<3*N//4) and r_upper<cc[0]
        top=(0<j<N//2) and Z[0]>0
        bot=(N//2<j<N) and Z[1]<0
        if outer or inner or top or bot:gooddegree+=1
    print("strict lower unnormalized toroidal support",lowest[0],"/",B,
          "approx",lowest[0]/B,"meridian cell",lowest[1])
    print("strict radial lower",minr,"/",B,"degree cells",gooddegree,"of",N)
    if lowest[0]<=0 or gooddegree!=N:
        raise ArithmeticError("one of support/torus degree tests is unproved")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("state",type=Path)
    p.add_argument("--radial",type=int,default=4096)
    p.add_argument("--core",type=Fraction,default=Fraction(129,200))
    a=p.parse_args()
    print("world sha256",hashlib.sha256(a.state.read_bytes()).hexdigest(),flush=True)
    with np.load(a.state,allow_pickle=False) as f:
        whole(f,a.radial,a.core)
