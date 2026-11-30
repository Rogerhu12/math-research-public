"""Exact-rational six-label registration on a literal R395 Cartesian spline archive."""
import argparse
import hashlib
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


class Box:
    def __init__(self, lo, hi=None):
        self.l=Q(lo);self.h=self.l if hi is None else Q(hi)
        if self.h < self.l:raise ValueError('inverted interval')

    def __add__(self,b):
        if not isinstance(b,Box):b=Box(b)
        return Box(self.l+b.l,self.h+b.h)

    def __neg__(self):return Box(-self.h,-self.l)
    def __sub__(self,b):return self+(-b)
    def __mul__(self,b):
        if not isinstance(b,Box):b=Box(b)
        p=[s*t for s in (self.l,self.h) for t in (b.l,b.h)]
        return Box(min(p),max(p))
    __radd__=__add__
    __rmul__=__mul__


def sqrtbox(b):
    if b.l < 0:raise ValueError('square root of negative interval')
    den=10**24
    def flo(q):return math.isqrt((q.numerator*den**2)//q.denominator)
    return Box(Q(flo(b.l),den),Q(flo(b.h)+1,den))


def half_controls(c,n,mult):
    t=sorted([Q(0)]*5+[Q(i,n) for i in range(n+1)]+[Q(1)]*5+[Q(1,2)]*(mult-1))
    u=Q(1,2);i=max(k for k,v in enumerate(t) if v<=u)
    local=np.zeros((6,*c.shape[1:]),dtype=object)
    for j in range(6):
        row=i-5+j-3
        if 0<=row<len(c):
            local[j]=np.array([Q(float(z)) for z in c[row].ravel()],dtype=object).reshape(c.shape[1:])
    for r in range(1,6):
        for j in range(5,r-1,-1):
            p=i-5+j
            a=(u-t[p])/(t[p+6-r]-t[p])
            local[j]=(1-a)*local[j-1]+a*local[j]
    return local[5]


def variance(P):
    return sum((p-q)*(p-q)*Q(1,9) for a,b in itertools.combinations(P,2) for p,q in zip(a,b))


def det(A):
    if len(A)==1:return A[0][0]
    return sum(((-1)**j)*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]]) for j in range(len(A)))


def compute(raw=None):
    rad=Box('1.4816970305','1.4816970308')
    high=Box('1.5858100','1.5858113');lo=2*rad-high
    c=[Box(i)*Q(1,2) for i in (2,1,-1,-2,-1,1)]
    q=sqrtbox(Box(3))*Q(1,2);s=[Box(0),q,q,Box(0),-q,-q]
    sha='R395-zero';parity=True
    if raw is not None:
        with np.load(raw,allow_pickle=False) as f:
            v=f['c'];ks=f['ks'];n=int(f['spans']);m=len(ks)
            mul=int(f['equator_multiplicity']) if 'equator_multiplicity' in f else 1
            if (v.dtype!=np.float64 or not np.isfinite(v).all() or n%2 or mul not in (1,3)
                    or not np.array_equal(ks,np.arange(1,m+1)) or float(f['eps'])!=.0025
                    or not -.3883029695<=f['roots'][0]<=-.3883029692 or f['roots'][1]!=.2):
                raise ValueError('foreign waist packet')
            sha=hashlib.sha256(v.tobytes()).hexdigest()
            v=v.reshape(n+mul-2,1+2*m,3)
            ref=np.zeros_like(v);ref[:,0,2]=v[:,0,2]
            for k in ks:
                if k%3==0:ref[:,k,2]=v[:,k,2]
                else:
                    ref[:,k,0]=v[:,k,0];ref[:,m+k,1]=(1 if k%3==1 else -1)*v[:,k,0]
            parity=bool(np.array_equal(ref,v))
            co=half_controls(v,n,mul)
    def points(phase):
        P=[]
        for k in range(6):
            l=(k-phase)%6
            r=high if l%2==0 else lo
            xyz=[r*c[k],r*s[k],Box(0)]
            if raw is not None:
                trig=[Box(1)]+[c[(int(j)*l)%6] for j in ks]+[s[(int(j)*l)%6] for j in ks]
                x,y,z=[sum(t*v for t,v in zip(trig,co[:,j],strict=True)) for j in range(3)]
                xyz=[xyz[0]+c[phase]*x-s[phase]*y,xyz[1]+s[phase]*x+c[phase]*y,z]
            P.append(xyz)
        return P
    X,Y=points(0),points(1)
    lower=Q(0)
    for ids in itertools.combinations(range(6),3):
        a,b=[sqrtbox(variance([z[i] for i in ids])) for z in (X,Y)]
        lower=max(lower,a.l-b.h,b.l-a.h)
    # Symmetric Davenport eigenvalue upper via strict positive leading minors, including interval uncertainty.
    X,Y=[[[v-sum(z[i][j] for i in range(6))*Q(1,6) for j,v in enumerate(row)] for row in z] for z in (X,Y)]
    cov=[[sum(p[i]*r[j] for p,r in zip(X,Y))*Q(1,6) for j in range(3)] for i in range(3)]
    tr=sum(cov[i][i] for i in range(3))
    w=[cov[1][2]-cov[2][1],cov[2][0]-cov[0][2],cov[0][1]-cov[1][0]]
    K=[[tr,*w]]+[[w[i],*[cov[i][j]+cov[j][i]-(tr if i==j else Box(0)) for j in range(3)]] for i in range(3)]
    center=np.array([[float((v.l+v.h)/2) for v in row] for row in K])
    trial=Q(float(np.linalg.eigvalsh(center)[-1]))
    # A slightly enlarged numerical candidate suffices; the test uses solely exact endpoints.
    for exponent in range(-12,1):
        cap=trial+Q(10)**exponent
        mat=[[(Box(cap) if j==i else Box(0))-v for j,v in enumerate(row)] for i,row in enumerate(K)]
        if all(det([row[:i] for row in mat[:i]]).l>0 for i in range(1,5)):break
    else:raise ArithmeticError('quaternion upper not certified')
    norm=sum(v*v for pts in (X,Y) for row in pts for v in row)*Q(1,6)
    proper=min(Q(2),sqrtbox(Box(max(Q(0),norm.l-2*cap))).l)
    return dict(field=sha,archive=None if raw is None else hashlib.sha256(raw.read_bytes()).hexdigest(),
                exact_D3=parity,triangle_rms_lower=str(lower),orthogonal_lower=str(max(lower,proper)),
                decimal_lower_down=math.nextafter(float(max(lower,proper)),-math.inf))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field',type=Path,nargs='?')
    print(json.dumps(compute(p.parse_args().field)))
