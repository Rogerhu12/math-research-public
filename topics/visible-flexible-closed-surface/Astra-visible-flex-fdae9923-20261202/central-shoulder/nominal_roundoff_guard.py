"""Check all five nominal post-integration Cartesian arrays by outward interval arithmetic."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
from mpmath import iv
from matched_frame_interval import frame_samples,integer


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    args=p.parse_args();sys.path.insert(0,str(args.source))
    from finite_window_tube_interval import I,lo,hi,dyad,pack,plus,scale,dot,cross
    old=Path(__file__).with_name("central_jet_comparison.py")
    assert sha256(old.read_bytes()).hexdigest()=="3e231cb8bd5777385f45f862ea13974ba83b01e6cd9c68b03beeddc438844a10"
    N=8192
    _,frames,pos,M,terminal,average=frame_samples(integer(F(".08452645")),N)
    axis=np.array([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]])/np.sqrt(3)
    T0=np.array([1.,0.,0.])
    align=np.stack((np.cross(T0,axis),T0,axis))
    T,Nf,Bf=[frames[:,:,k]@align.T for k in range(3)]
    z=pos@align.T;end=align@terminal
    offset=(end[0]+1j*end[1])/(-1.5+1j*np.sqrt(3)/2)
    z[:,0]+=offset.real;z[:,1]+=offset.imag;z[:,2]-=axis@average
    inn=np.arange(N)*2*np.pi/(3*N)
    rn,pn,B=.358080077628,1.0000284840576,.08452645
    c=-.0015*(1+.1*np.cos(3*inn));kg=-pn/rn;kappa=np.hypot(kg,c)
    e=(kg*Nf+c[:,None]*Bf)/kappa[:,None]
    n=np.cross(e,T)
    b=-(B-.00045*pn/(pn*pn+(rn*c)**2))*np.sin(3*inn)
    floating=[z,T,(rn*rn*kappa)[:,None]*Nf,e,pn*T+(rn*b)[:,None]*n]
    # Integers are divided by 2**80, or by 2**80 times 2*65536 for
    # their mean. The integer-to-binary64 entry conversion has absolute
    # error below 3e-16 on the explicitly verified magnitude range.
    def box(x):
        assert np.max(abs(x))<1.1
        return I(lo(x-3e-16),hi(x+3e-16))
    iv.dps=38;sq3=pack([iv.sqrt(3)])[0]
    Mm=box(M)
    az=tuple(x/sq3 for x in (Mm[2,1]-Mm[1,2],Mm[0,2]-Mm[2,0],Mm[1,0]-Mm[0,1]))
    ux=(I(1.),I(0.),I(0.));H=(cross(ux,az),ux,az)
    def rotate(vec):
        return tuple(dot(row,vec) for row in H)
    def entries(v):
        return tuple(box(v[...,i]) for i in range(3))
    It,In,Ib=[rotate(entries(frames[:,:,j])) for j in range(3)]
    X=rotate(entries(pos))
    terminal=rotate(entries(terminal));avg=dot(az,entries(average))
    two=dyad(F(2));three=dyad(F(3));m=dyad(F(-3,2))
    offx=(m*terminal[0]+sq3*terminal[1]/two)/three
    offy=(m*terminal[1]-sq3*terminal[0]/two)/three
    X=(X[0]+offx,X[1]+offy,X[2]-avg)
    Co=pack([iv.cos(2*iv.pi*j/N) for j in range(N)])
    Si=pack([iv.sin(2*iv.pi*j/N) for j in range(N)])
    r,p,B=map(lambda s:dyad(F(s)),(".358080077628","1.0000284840576",".08452645"))
    c=-dyad(F(".0015"))*(1+dyad(F(".1"))*Co);kg=-p/r
    K=(kg.sq()+c.sq()).sqrt()
    e=scale(plus(scale(In,kg),scale(Ib,c)),I(1)/K)
    n=cross(e,It)
    b=-(B-dyad(F(".00045"))*p/(p.sq()+(r*c).sq()))*Si
    exact=(X,It,scale(In,r*r*K),e,plus(scale(It,p),scale(n,r*b)))
    maxima=[]
    for value,interval in zip(floating,exact):
        errors=[I(value[:,j])-interval[j] for j in range(3)]
        maxima.append(max(float(np.maximum(abs(q.a),abs(q.b)).max()) for q in errors))
    print("outward post-integer entry discrepancies, all five arrays and 8192 nodes",maxima,flush=True)
    assert max(maxima)<1e-13


if __name__=="__main__":
    main()
