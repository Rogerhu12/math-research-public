"""Exact rational diameter envelope for the indicated closed shell coefficient vector."""
import argparse
import hashlib
from fractions import Fraction as F
import numpy as np


def main(path, n):
    src=np.load(path)
    keys=src['keys']
    coef=src['coeff']
    print('coefficient_sha256',hashlib.sha256(coef.astype('<f8').tobytes()).hexdigest())
    p,b,h,l=F(7,10),F(23,100),F(11,100),F(19,10)
    degree,mode=map(int,keys[:,:2].max(axis=0))
    rows=[(int(j),int(m),int(c),F(float(a))) for (j,m,c),a in zip(keys,coef)]
    slope=[[F(0) for _ in range(mode+1)] for _ in range(3)]
    for j,m,c,a in rows:
        slope[c][m]+=abs(a)*(12+2*j*j)
    bound2=0
    worst=None
    for i in range(n):
        left,right=F(i,n),F(i+1,n)
        y=(left+right)/2
        z=2*y-1
        P=[F(1),z]
        for j in range(2,degree+1):
            P.append(((2*j-1)*z*P[-1]-(j-1)*P[-2])/j)
        w=64*(y*(1-y))**3
        waves=[[F(0) for _ in range(mode+1)] for _ in range(3)]
        for j,m,c,a in rows: waves[c][m]+=a*w*P[j]
        A=[sum(abs(v)+d/(2*n) for v,d in zip(row,lip)) for row,lip in zip(waves,slope)]
        # sin(phi)<=phi on [0,1/2] and sin(phi(1-y))=sin(phi(y)).
        pi=F(22,7)
        first=pi*(F(1,2)**3-F(1,2)**4/2)
        if right<=F(1,2): r=p+l*pi*(right**3-right**4/2)
        else: r=p+l*min(2*first,first+right-F(1,2))
        zu=h+l*min(right,1-left)
        # q descends from 1 to 0. Both rotating Cartesian discrepancies
        # of the exact planar curve are bounded by p*b.
        q=1-10*left**3+15*left**4-6*left**5
        norm2=(r+A[0]+q*p*b)**2+(A[1]+q*p*b)**2+(zu+A[2])**2
        if norm2>bound2: bound2=norm2; worst=i
    # On the two cylinders use these independent exact bounds.
    rmax=p+l*2*F(22,7)*F(3,32)
    bound2=max(bound2,rmax*rmax+h*h,(p+p*b)**2+h*h)
    milli=0
    # Exact upward comparison of D**2, including the dyadic coefficients.
    while F(milli,1000)**2<4*bound2: milli+=1
    print('cells',n,'worst_shell_cell',worst,'D_upper_milli',milli)
    lower=4*p*b/3-16*p*b**3/105
    ratio=lower/F(milli,1000)
    print('material_ratio_lower_millionths',(ratio*10**6).__floor__())


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('path')
    arg.add_argument('--cells',type=int,default=512)
    a=arg.parse_args()
    main(a.path,a.cells)
