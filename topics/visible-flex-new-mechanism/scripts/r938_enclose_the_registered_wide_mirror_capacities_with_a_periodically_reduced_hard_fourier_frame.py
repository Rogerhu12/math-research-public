"""Use the exact finite cyclic group of each angular read to enclose actual Fourier rim frames."""
from fractions import Fraction as Q
import json
import numpy as np
from flint import arb
import r938_bound_the_lengths_of_both_wide_convex_mirrors_by_all_their_fixed_center_supports as previous


def lower(co,j,n):
    keep=np.flatnonzero(np.any(co[:2]!=0,axis=(0,2)))
    angle=2*arb.pi()/n
    roots=[((k*angle).cos(),(k*angle).sin()) for k in range(n)]
    X=[arb(0) for _ in range(3)];T=[arb(0) for _ in range(3)];U=[arb(0) for _ in range(3)]
    for index in keep:
        k=int(index);a,b=roots[(k*j)%n]
        for m in range(3):
            z=co[0,k,m];A=previous.ar(z.real);B=previous.ar(z.imag)
            X[m]+=a*A-b*B;U[m]-=k*(b*A+a*B)
            z=co[1,k,m];T[m]+=a*previous.ar(z.real)-b*previous.ar(z.imag)
    v=previous.P.cross(U,T);w=previous.dnorm(v)
    if not w>0:raise ArithmeticError(f'Unresolved actual lower frame at {j}/{n}, norm {w}')
    return X,[q/w for q in v]


def run(co,pose,h,opt):
    saved=previous.lower
    try:
        previous.lower=lower
        return previous.run(co,pose,h,opt)
    finally:
        previous.lower=saved
