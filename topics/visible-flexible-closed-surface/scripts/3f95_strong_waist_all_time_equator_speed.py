"""Certify the normalized length of the physically scaled equator for every time."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib import import_module
from math import comb
from pathlib import Path
import json
import numpy as np
from mpmath import iv

B=import_module('3f95_strong_waist_equator_scale_bounds')
A,L,W=B.A,B.L,B.W
iv.dps=36


def bezier_left_and_right(b):
    line=b.copy()
    left=[line[0]]
    right=[line[-1]]
    for _ in range(3):
        line=(line[:-1]+line[1:])/2
        left.append(line[0]);right.append(line[-1])
    return np.stack(left),np.stack(right[::-1])


def certify(exterior,files,n=192):
    if n%48 or n<96 or len(files)!=2:
        raise ValueError('joint angle-time mesh')
    A.compute(exterior,files)
    cs=[iv.cos(2*iv.pi*i/n) for i in range(n)]
    sn=[iv.sin(2*iv.pi*i/n) for i in range(n)]
    def deriv(coeff,shift):
        m=(len(coeff)-1)//2
        c,s=cs[shift],sn[shift]
        result=np.empty((n,3),dtype=object)
        for i in range(n):
            angle=(i+shift)%n
            z=[sum(k*(-sn[(k*angle)%n]*L.interval(coeff[k,j])
                        +cs[(k*angle)%n]*L.interval(coeff[m+k,j])) for k in range(1,m+1)) for j in range(3)]
            result[i]=(c*z[0]+s*z[1],-s*z[0]+c*z[1],z[2])
        return result
    with np.load(exterior,allow_pickle=False) as e:
        spans=int(e['spans']);m=len(e['ks']);mult=int(e['equator_multiplicity'])
        org=deriv(W.half_controls(e['c'].reshape(spans+mult-2,2*m+1,3),spans,mult),0)
    radius=iv.mpf(['1.4816970305','1.4816970308']); high=iv.mpf(['1.5858100','1.5858113'])
    b=(radius-high)/3;G=radius**2+32*b*b
    base=org.copy()
    for i in range(n):
        j=3*i%n;r=8*b*sn[j]
        base[i,0]+=r*cs[i]-radius*sn[i]
        base[i,1]+=r*sn[i]+radius*cs[i]
    controls=np.empty((8,4,n,3),dtype=object)
    controls[:]=base
    maxfreq=max(4,m)
    for f in files:
        with np.load(f,allow_pickle=False) as e:
            spans=int(e['spans']);m=int(e['modes']);maxfreq=max(maxfreq,m)
            c=e['c'].reshape(-1,spans-1,2*m+1,3);nt=len(c)
            if nt not in (5,9):raise ArithmeticError('time knot partition')
            values=np.stack([deriv(W.half_controls(a,spans,1),i*n//(6*(nt-1))) for i,a in enumerate(c)])
        matrix=B.cardinal(nt).reshape(nt-1,4,nt)
        if nt==5:
            matrix=np.stack([side for row in matrix for side in bezier_left_and_right(row)])
        matrix=np.vectorize(L.interval,otypes=[object])(matrix)
        controls+=(matrix@values.reshape(nt,-1)).reshape(8,4,n,3)
    degree=2*maxfreq
    loss=1-(degree*iv.pi/n)**2/2
    maxH=0.
    for block in controls:
        for ell in range(7):
            speed=0
            for i in range(max(0,ell-3),min(3,ell)+1):
                j=ell-i
                speed+=np.sum(block[i]*block[j],axis=1)*L.interval(Q(comb(3,i)*comb(3,j),comb(6,ell)))
            residual=np.array([abs(z/G-1) for z in speed])
            maxH=max(maxH,float((max(v.b for v in residual)/loss.a).b))
    H=iv.mpf(maxH)+iv.mpf('1e-13')
    if float(H.b)>=.05:
        raise ArithmeticError('insufficient complete time bound')
    p=(384-1)//degree
    circ=2*H**(p+1)/((1-H)*iv.sqrt(1-H))
    return dict(physical_parent=A.IDS[-1][2],scale_sha=sha256(Path(B.S.__file__).read_bytes()).hexdigest(),
        metric=A.G,angle_grid=n,angular_degree=degree,cubic_time_pieces=8,gram_bernstein_degree=6,
        normalized_speed_squared_residual=float(H.b)+1e-14,quadrature_nodes=384,sqrt_degree=p,
        whole_time_relative_circumference=float(circ.b)*(1+1e-14))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('exterior',type=Path);p.add_argument('files',type=Path,nargs=2)
    o=p.parse_args();print(json.dumps(certify(o.exterior,o.files)),flush=True)
