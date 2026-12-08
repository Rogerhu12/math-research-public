"""Verified spatial Gauss nodes, weights, and Bernstein evaluation factors."""
from fractions import Fraction as F
from math import comb
import numpy as np


def leg(n,x):
    a=F(1)
    if not n:return a
    b=x
    for k in range(2,n+1):a,b=b,((2*k-1)*x*b-(k-1)*a)/k
    return b


def mul(a,b):
    v=[x*y for x in a for y in b]
    return min(v),max(v)


def leg_interval(n,z):
    a=(F(1),F(1));b=z
    if n==0:return a
    for k in range(2,n+1):
        lo,hi=mul(z,b)
        c=(((2*k-1)*lo-(k-1)*a[1])/k,((2*k-1)*hi-(k-1)*a[0])/k)
        a,b=b,c
    return b


def upper(a):
    v=float(a)
    if F.from_float(v)<a:v=float(np.nextafter(v,np.inf))
    if F.from_float(v)<a:raise ArithmeticError('rounding upper endpoint')
    return v


def quadrature(n=19):
    approx=np.polynomial.legendre.leggauss(n)[0]
    roots=[];weights=[]
    for x in approx:
        if abs(x)<1e-13:
            lo=hi=F(0)
            if leg(n,lo)!=0:raise ArithmeticError('legendre exact center root')
        else:
            a=F.from_float(float(x));e=F(1,2**46);lo=a-e;hi=a+e
            f=leg(n,lo)
            if f*leg(n,hi)>=0:raise ArithmeticError('root bracket is not isolated')
            while hi-lo>F(1,2**103):
                h=(lo+hi)/2;fh=leg(n,h)
                if f*fh>=0:lo=h;f=fh
                else:hi=h
        if roots and lo<=2*roots[-1][1]-1:raise ArithmeticError('non-disjoint roots')
        px=leg_interval(n-1,(lo,hi));pmin=min(abs(v) for v in px)
        if px[0]*px[1]<=0:raise ArithmeticError('uncertain Gauss weight derivative')
        xmin=0 if lo*hi<=0 else min(abs(lo),abs(hi))
        weights.append(upper((1-xmin*xmin)/(n*n*pmin*pmin)))
        roots.append(((1+lo)/2,(1+hi)/2))
    if not all(0<a<=b<1 for a,b in roots):raise ArithmeticError('root escaped unit interval')
    factors={}
    for d in (4,5):
        B=[]
        for lo,hi in roots:
            row=[]
            for j in range(d+1):
                a=comb(d,j)*lo**j*(1-hi)**(d-j);b=comb(d,j)*hi**j*(1-lo)**(d-j)
                f=float((a+b)/2);v=F.from_float(f)
                if max(abs(v-a),abs(v-b))>F(1,2**51):raise ArithmeticError('uncertain factor')
                row.append(f)
            B.append(row)
        factors[d]=np.array(B)
    return roots,np.array(weights),factors
