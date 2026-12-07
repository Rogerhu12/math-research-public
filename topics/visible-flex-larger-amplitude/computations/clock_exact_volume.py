"""Exact signed volume spectrum of a finite cylindrical clock world."""
import argparse
from collections import defaultdict
from fractions import Fraction
import hashlib
import math
from pathlib import Path

import numpy as np

from clock_physical_metric_error import gaussian_product


def volume_spectrum(data):
    modes=data["modes"];x=data["x"]
    nmax=int(modes[:,1].max())
    D=max(float(v).as_integer_ratio()[1] for v in x)
    def field():
        return [[[0]*(2*nmax+1) for _ in range(2)] for _ in range(3)]
    atoms=defaultdict(field)
    for value,row in zip(x,modes):
        if not value:
            continue
        c,n,j,k=map(int,row)
        sin_s=bool(j%2) if c<2 else not bool(j%2)
        a,b=float(value).as_integer_ratio()
        v=a*(D//b)
        for e in (-1,1):
            for h in (-1,1):
                phase=(-e*int(sin_s)-h*int(c==1))%4
                atoms[h*2*j,h*k][c][phase%2][e*n+nmax]+=v*(1 if phase<2 else -1)
    def deriv(pair,f):
        return [[-a*b for a,b in zip(pair[1],f)],
                [a*b for a,b in zip(pair[0],f)]]
    def add(a,b):
        return [[x+y for x,y in zip(z,w)] for z,w in zip(a,b)]
    radial=range(-nmax,nmax+1)
    spec=defaultdict(lambda:[0,0])
    for (m,k),left in atoms.items():
        rs=deriv(left[0],radial);ts=deriv(left[1],radial)
        for (h,l),right in atoms.items():
            zs=[(j,z[2]) for (g,j),z in atoms.items() if g==-m-h and any(map(any,z[2]))]
            if not zs:
                continue
            phase=[h]*(2*nmax+1)
            B=add(right[0],deriv(right[1],phase))
            C=add(right[1],deriv(right[0],[-h]*len(phase)))
            # Integral of z dX wedge dY equals the signed enclosed volume.
            v=add(gaussian_product(rs,B),gaussian_product(ts,C))
            for j,(re,im) in zs:
                out=spec[k+l+j]
                for n,(a,b) in enumerate(zip(re,im),start=-nmax):
                    c,d=v[0][2*nmax-n],v[1][2*nmax-n]
                    out[0]+=a*c-b*d
                    out[1]+=a*d+b*c
    den=(4*D)**3
    result={k:(Fraction(r,den),Fraction(i,den)) for k,(r,i) in spec.items()}
    for k,(r,i) in result.items():
        if result.get(-k,(0,0))!=(r,-i):
            raise ArithmeticError("signed-volume spectrum failed exact reality")
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("state",type=Path)
    args=p.parse_args()
    with np.load(args.state,allow_pickle=False) as data:
        v=volume_spectrum(data)
    print("world sha256",hashlib.sha256(args.state.read_bytes()).hexdigest())
    for k,(a,b) in sorted(v.items()):
        if k>=0 and (a or b):
            print("time",k,"normalized by 4pi^2",a,b,"volume coefficients approx",
                  float(a)*4*math.pi**2,float(b)*4*math.pi**2)
    zero=sum(a for a,b in v.values())
    pi=sum((-1 if k%2 else 1)*a for k,(a,b) in v.items())
    print("signed flux divided by 4pi^2 changes from u=0 to u=pi by",pi-zero)
    print("approx phase endpoint fluxes",float(zero)*4*math.pi**2,float(pi)*4*math.pi**2)
    if abs(zero)==abs(pi):
        raise ArithmeticError("these phases do not distinguish unsigned volume")

if __name__=="__main__":
    main()
