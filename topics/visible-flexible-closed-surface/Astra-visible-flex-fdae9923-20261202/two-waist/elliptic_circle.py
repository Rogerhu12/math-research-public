"""Outward high-precision check of a specific fixed-metric elliptic latitude.

The reference and tested coefficient vectors are exact dyadic numbers.  The
ideal analytic cylindrical curve is enclosed, rather than identified with
its numerical Bessel truncation.  Only the one stated latitude is certified.
"""
import argparse
from fractions import Fraction as F
from math import factorial, comb
import hashlib
import numpy as np
from mpmath import iv

iv.dps=55
def I(x):
    x=F(x)
    return iv.mpf(x.numerator)/x.denominator
def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def scale(a,x):return [v*x for v in a]
def derivative(a):return [i*a[i] for i in range(1,len(a))] or [F(0)]
def at(a,x):
    z=F(0)
    for v in reversed(a):z=z*x+v
    return z
def primitive_power(n,y):
    return sum(F(comb(n,k)*3**(n-k)*(-2)**k,2*n+k+1)*y**(2*n+k+1) for k in range(n+1))
def meridian(y):
    p,L,H=I(F(7,10)),I(F(19,10)),I(F(11,100))
    sinint=iv.mpf(0);cosint=iv.mpf(0)
    for k in range(36):
        sinint+=(-1)**k*iv.pi**(2*k+1)*I(primitive_power(2*k+1,y))/factorial(2*k+1)
        cosint+=(-1)**k*iv.pi**(2*k)*I(primitive_power(2*k,y))/factorial(2*k)
    # The alternating pointwise Taylor remainders on [0,pi] are < 1e-60.
    err=iv.mpf(['-1e-60','1e-60']);sinint+=err;cosint+=err
    phi=iv.pi*I(y*y*(3-2*y));rate=6*iv.pi*I(y*(1-y))
    return [[p+L*sinint,L*iv.sin(phi),L*iv.cos(phi)*rate],
            [I(0),I(0),I(0)],
            [H+L*cosint,L*iv.cos(phi),-L*iv.sin(phi)*rate]]
def table(path,y):
    z=np.load(path);keys,coef=z['keys'],z['coeff']
    degree=int(keys[:,0].max());P=[[F(1)],[-1,2]]
    for j in range(2,degree+1):P.append(scale(add(scale(mul([-1,2],P[-1]),2*j-1),scale(P[-2],1-j)),F(1,j)))
    out=[[[I(0) for d in range(3)] for m in range(15)] for c in range(3)]
    for (j,m,c),v in zip(keys,coef):
        f=scale(mul([0,0,0,64,-192,192,-64],P[j]),F(float(v)))
        for d in range(3):out[c][m][d]+=I(at(f,y));f=derivative(f)
    q=[F(1),0,0,-10,15,-6];qd=[]
    for d in range(3):qd.append(I(at(q,y)));q=derivative(q)
    b=F(23,100);p=F(7,10)
    for k in range(-14,15):
        n=abs(k)
        J=sum((-1)**j*(b/2)**(2*j+n)/F(factorial(j)*factorial(n+j)) for j in range(22))
        if k<0 and n%2:J=-J
        a=I(p*J/F(1+2*k))
        for d in range(3):
            out[0][abs(k)][d]+=a*qd[d]
            if k:out[1][abs(k)][d]+=a*qd[d]*(1 if k>0 else -1)
    for d in range(3):out[0][0][d]-=I(p)*qd[d]
    base=meridian(y)
    for c in range(3):
        for d in range(3):out[c][0][d]+=base[c][d]
    return out,hashlib.sha256(coef.astype('<f8').tobytes()).hexdigest()
def mean_metric(t):
    E=I(0);G=I(0);Ep=I(0);Gp=I(0);Gpp=I(0)
    for m in range(15):
        fac=I(1) if m==0 else I(F(1,2))
        for c in (0,2) if m==0 else (0,1,2):
            E+=fac*t[c][m][1]**2;Ep+=2*fac*t[c][m][1]*t[c][m][2]
        waves=[[-2*m*t[0][m][d]-t[1][m][d] for d in range(3)],
               [t[0][m][d]+2*m*t[1][m][d] for d in range(3)],
               [-2*m*t[2][m][d] for d in range(3)]]
        for c in (1,) if m==0 else (0,1,2):
            a,b,c2=waves[c];G+=fac*a*a;Gp+=2*fac*a*b;Gpp+=2*fac*(b*b+a*c2)
    # Omitted |k|>=15 Bessel terms give <1e-20 in each required
    # component through yy,u,yyu.  The absolute Fourier jet sums below
    # are <100, so each displayed quadratic mean changes by <1e-15.
    for d in range(3):
        for c in range(3):assert sum(abs(t[c][m][d])*(1+2*m) for m in range(15))<100
    err=iv.mpf(['-1e-15','1e-15'])
    return [x+err for x in (E,G,Ep,Gp,Gpp)]
def second(t,opposite):
    jets=[]
    for d in range(3):
        a=sum(t[0][m][d]*((-1)**m if opposite else 1) for m in range(15))
        z=sum(t[2][m][d]*((-1)**m if opposite else 1) for m in range(15))
        w=sum((t[0][m][d]+2*m*t[1][m][d])*((-1)**m if opposite else 1) for m in range(15))
        jets.append([x+iv.mpf(['-1e-20','1e-20']) for x in (a,z,w)])
    ap,zp,_=jets[1];app,zpp,_=jets[2];wt=jets[0][2]
    assert wt>0
    return (ap*zpp-zp*app)/iv.sqrt(ap*ap+zp*zp)
def main(a):
    y=F(93,100);ref,rh=table(a.reference,y);field,fh=table(a.field,y)
    E,G,Ep,Gp,Gpp=mean_metric(ref)
    K=-Gpp/(2*E*G)+Gp*Gp/(4*E*G*G)+Ep*Gp/(4*E*E*G)
    A=second(field,False);B=second(field,True)
    print('reference',rh,'field',fh,flush=True)
    print('y=93/100','K_g',K,'II_yy(u=0)',A,'II_yy(u=pi/2)',B,flush=True)
    print('certified_coarse_tests',bool(K>I(F(4,100))),bool(A<I(-2)),bool(B>I(F(108,100))),flush=True)
    assert K>I(F(4,100)) and A<I(-2) and B>I(F(108,100))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--reference',required=True);p.add_argument('--field',required=True);main(p.parse_args())
