"""Directed upper support of each O(3) component from its four-dimensional quaternion matrix."""
from fractions import Fraction
from flint import arb
import numpy as np


def quadratic(X,Y,record):
    ids=record['labels']
    def weight(v):
        f=Fraction(float(v))
        return arb(f.numerator)/f.denominator
    w=np.array([weight(v) for v in record['weights']],object);w=w/sum(w)
    x=np.array(X,object)[ids];y=np.array(Y,object)[ids];x=x-w@x;y=y-w@y
    A=sum(w[i]*sum(a*a for a in p) for i,p in enumerate(x)).lower()
    B=sum(w[i]*sum(a*a for a in p) for i,p in enumerate(y)).lower()
    D=(x.T@(w[:,None]*y))*int(record['sign']); tr=sum(D[i,i] for i in range(3))
    a=[D[1,2]-D[2,1],D[2,0]-D[0,2],D[0,1]-D[1,0]]
    Q=np.zeros((4,4),object);Q[0,0]=tr;Q[0,1:]=a;Q[1:,0]=a
    for i in range(3):
        for j in range(3):Q[i+1,j+1]=D[i,j]+D[j,i]-(tr if i==j else 0)
    cap=max((Q[i,i]+sum(abs(Q[i,j]) for j in range(4) if i!=j)).upper() for i in range(4))
    if not all(q.is_finite() for q in Q.flat) or not cap.is_finite():
        raise ArithmeticError('nonfinite directed landmark covariance')
    def positive(level):
        L=np.array([[(level if i==j else 0)-Q[i,j] for j in range(4)] for i in range(4)],object)
        for k in range(4):
            pivot=L[k,k]
            if not pivot>0:return False
            for i in range(k+1,4):
                for j in range(i,4):L[j,i]=L[i,j]=L[i,j]-L[k,i]*L[k,j]/pivot
        return True
    lo=max(Q[i,i].lower() for i in range(4));hi=cap
    for _ in range(120):
        mid=(lo+hi)/2
        if positive(mid):hi=mid.upper()
        else:lo=mid.lower()
    return A,B,hi.upper()
