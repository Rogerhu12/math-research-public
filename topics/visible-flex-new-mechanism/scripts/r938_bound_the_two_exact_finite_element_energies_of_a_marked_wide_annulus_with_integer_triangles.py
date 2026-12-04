"""Directed two-trial Dirichlet energies on the explicit triangulated annulus with its two original marked circles."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np

def pack(nodes,h,angle_periodic,world_bits=36,value_bits=32):
    """Return exact spatial integer vertices and two exact scalar trials on each triangle."""
    nx,n=nodes.shape[:2];S=1<<value_bits;space=1<<world_bits
    if nx<2 or n<3 or nodes.shape!=(nx,n,3):raise ValueError('annular tensor mesh required')
    if not all(np.isfinite(a).all() for a in (nodes,h,angle_periodic)):raise ValueError('nonfinite trial')
    if np.max(abs(nodes))*space>=2**52 or max(np.max(abs(h)),np.max(abs(angle_periodic)))*n*S>=2**51:
        raise ArithmeticError('integer table range exceeded')
    P=np.rint(nodes*space).astype(np.int64)
    H=n*np.rint(h*S).astype(np.int64)
    A=n*np.rint(angle_periodic*S).astype(np.int64)+np.arange(n,dtype=np.int64)[None,:]*S
    for side,target in ((0,0),(-1,n*S)):
        rawsum=sum(int(k) for k in H[side])
        if rawsum%n:raise ArithmeticError('boundary correction lost its integer denominator')
        H[side]+=target-rawsum//n
    if sum(map(int,H[-1]-H[0]))!=n*n*S:raise ArithmeticError('the angular boundary mean changed')
    return P,H,A,n*S

def bounds(P,H,A,V,parity,energy_bits=53):
    nx,n=H.shape;E=1<<energy_bits
    totals=[0,0];minroot=None;support=0;maxsq=0;boundary=0
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    def pt(i,j):
        return tuple(map(int,P[i,j%n])),int(H[i,j%n]),int(A[i,j%n])+(j//n)*V
    def tri(a,b,c):
        nonlocal minroot,support,maxsq
        p,h1,a1=a;q,h2,a2=b;r,h3,a3=c
        u=tuple(i-j for i,j in zip(q,p));v=tuple(i-j for i,j in zip(r,p))
        g=dot(u,u);b0=dot(u,v);f=dot(v,v);det=g*f-b0*b0;st=isqrt(det)
        if not st:raise ArithmeticError('degenerate spatial triangle')
        minroot=st if minroot is None else min(st,minroot);support+=1
        maxsq=max(maxsq,g,f,g+f-2*b0)
        den=2*V*V*st
        for k,(d1,d2) in enumerate(((h2-h1,h3-h1),(a2-a1,a3-a1))):
            num=f*d1*d1-2*b0*d1*d2+g*d2*d2
            if num<0:raise ArithmeticError('negative Dirichlet numerator')
            totals[k]+=(E*num+den-1)//den
    for i in range(nx-1):
        for j in range(n):
            lo=pt(i,j);right=pt(i,j+1);up=pt(i+1,j);ur=pt(i+1,j+1)
            flip=(i+j+parity)%2 if parity>=0 else -parity-1
            if flip:tri(lo,up,right);tri(right,up,ur)
            else:tri(lo,up,ur);tri(lo,ur,right)
    for i,sg in ((0,-1),(-1,1)):
        for j in range(n):
            _,h0,a0=pt(i,j);_,h1,a1=pt(i,j+1)
            boundary+=sg*(h0+h1)*(a1-a0)
    pairing=Q(boundary,2*V*V)
    e=[Q(v,E) for v in totals];gap=1-e[0]*e[1]
    # The trial angle has period ONE, so the threshold is one. All square roots below are rounded DOWN.
    sc=1<<45;lo=Q(isqrt((max(gap,Q(0))*sc*sc).__floor__()),sc)
    target=(1+lo)/(1-lo)
    kval=Q(isqrt((target*sc*sc).__floor__()),sc)
    return dict(faces=support,minimum_double_area_integer_lower=str(minroot),maximum_squared_edge_integer=str(maxsq),
        energy_upper=[str(s) for s in e],pairing=str(pairing),gap_lower=str(gap),strict=gap>0,
        spectral_error_lower=str(lo),spectral_error_decimal=float(lo),qc_lower=str(kval),qc_decimal=float(kval))
