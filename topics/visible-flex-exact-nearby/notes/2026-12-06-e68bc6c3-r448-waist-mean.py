"""Rational enclosure of the R448 total-curvature target for R459."""
from fractions import Fraction as F
from math import comb, factorial, isqrt

def root_interval(x):
    scale = 10**22
    n = isqrt(x.numerator*scale**2//x.denominator)
    return F(n,scale),F(n+1,scale)

def moment(i,j):
    return F(factorial(2*i)*factorial(2*j),
             4**(i+j)*factorial(i)*factorial(j)*factorial(i+j))

mu=F(1,10)
A0,A1=root_interval(1-mu**2)
N=8

def estimate(gamma,turn):
    # D^2=d0-gamma^2*cos(4 theta)^2; gamma<0.
    d0,d1=mu**2-2*A0*gamma,mu**2-2*A1*gamma
    lo,hi=gamma**2/d1,gamma**2/d0
    c0,c1=4*mu/root_interval(d1)[1],4*mu/root_interval(d0)[0]
    L=U=F(0)
    for i in range(N+1):
        b=F(comb(2*i,i),4**i)
        for j in range(N+1 if turn else 1):
            a=moment(i,j)
            f0=A0*a+gamma*moment(i+1,j) if turn else a
            f1=A1*a+gamma*moment(i+1,j) if turn else a
            assert f0>0
            L+=lo**i*b*mu**(2*j)*f0
            U+=hi**i*b*mu**(2*j)*f1
    # On [0,1], every omitted binomial coefficient, numerator factor
    # and mixed moment is at most 1. Use the two geometric tails.
    remainder=(hi**(N+1)+mu**(2*N+2))/((1-hi)*(1-mu**2))
    return c0*L,c1*(U+remainder)

left,right=F('-0.07100456'),F('-0.07100454')
assert estimate(left,True)[1]<1<estimate(right,True)[0]
# Q itself increases pointwise with gamma throughout this bracket.
qlo=estimate(left,False)[0]
qhi=estimate(right,False)[1]
assert F('1.037089')<qlo<qhi<F('1.037091')
assert F('1.075554')<qlo**2<qhi**2<F('1.075557')
print('R448 gamma in (-.07100456,-.07100454); mean Q in (1.037089,1.037091); square in (1.075554,1.075557).')

