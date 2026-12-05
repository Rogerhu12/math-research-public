"""Rational weighted Procrustes lower certificates on the stored binary64 coordinates."""
from fractions import Fraction as F
import numpy as np


def dot(x,y):return sum(a*b for a,b in zip(x,y))
def det(a):
    return (a[0,0]*(a[1,1]*a[2,2]-a[1,2]*a[2,1])-a[0,1]*(a[1,0]*a[2,2]-a[1,2]*a[2,0])+
            a[0,2]*(a[1,0]*a[2,1]-a[1,1]*a[2,0]))


def inv(a):
    d=det(a)
    return np.array([[(a[(j+1)%3,(i+1)%3]*a[(j+2)%3,(i+2)%3]-
                       a[(j+1)%3,(i+2)%3]*a[(j+2)%3,(i+1)%3])/d for j in range(3)] for i in range(3)],dtype=object)


def pos(a):
    return a[0,0]>0 and a[0,0]*a[1,1]>a[0,1]**2 and det(a)>0


def certify(X,Y,data):
    bounds=[]
    for row in data['parities']:
        y=np.asarray(row['weights'])*2**31
        qi=np.floor(y).astype('int64')
        n=2**31-int(qi.sum());order=np.argsort(y-qi)[::-1];qi[order[:n]]+=1
        assert int(qi.sum())==2**31 and np.min(qi)>=0
        pts=np.asarray(row['sites'])[qi>0]
        p=np.array([F(int(v),2**31) for v in qi[qi>0]],dtype=object)
        a=np.vectorize(F.from_float,otypes=['O'])(X[pts])
        b=np.vectorize(F.from_float,otypes=['O'])(Y[pts])
        a=a-p@a;b=b-p@b
        variance=p@(np.sum(a*a,axis=1)+np.sum(b*b,axis=1))
        C=(p[:,None]*b).T@a
        u,s,Vh=np.linalg.svd(np.asarray(C,dtype=float))
        D=2**39;hg=(Vh.T*np.maximum(s,1e-6))@Vh
        h=np.array([[F(int(round(x*D)),D) for x in R] for R in hg],dtype=object);h=(h+h.T)/2
        assert pos(h)
        upper=(np.trace(h)+np.trace(C@inv(h)@C.T))/2
        lo=variance-2*upper
        if int(row['parity'])*det(C)<0:
            sm=F(int(max(0,s[-1]*(1-1e-8))*D),D);hp=C.T@C
            while sm>0 and not pos(hp-sm*sm*np.eye(3,dtype=int)):sm/=2
            lo+=4*sm
        n2=2**38
        bound=max(0,int(np.sqrt(max(0,float(lo)))*n2)-1)
        while F(bound,n2)**2>lo and bound>0:bound-=1
        bounds.append(dict(parity=row['parity'],numerator=bound,denominator=n2,lower=bound/n2,
                           weighted_sites=pts.tolist(),numerators=qi[qi>0].tolist(),weight_denominator=2**31))
    return dict(lower=min(q['lower'] for q in bounds),branches=bounds)
