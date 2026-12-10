"""Exact rational gates for the material V_A joint Jost form and its ordered turn-on."""
from fractions import Fraction as F
from math import isqrt
import json

Q=1<<180
def q(x):return F(str(x))
def rootlo(x):return F(isqrt(x.numerator*Q*Q//x.denominator),Q)
def rootup(x):return rootlo(x)+F(1,Q)
def expup(x):
    assert 0<=x<1
    return sum(x**k/factorial(k) for k in range(13))+x**13/factorial(13)/(1-x/14)
def factorial(n):
    a=1
    for i in range(2,n+1):a*=i
    return a
def sine_lo(x):return x-x**3/6+x**5/120-x**7/5040
def sine_up(x):return x-x**3/6+x**5/120

pi0=q('3.1415926535897932384626433832795028841971')
pi1=pi0+q('1e-40')
s0=(1114-3*rootup(F(3)))*pi0/(3*1693)
s1=(1114-3*rootlo(F(3)))*pi1/(3*1693)
core=2/(q('7.526')*q('1.216867')**2)
gauss=q('.0000501560')
mean=q('.00000589721')
assert F(2,3)*(F(321,6000)-F(321,6000)**3/6)>q('.035')
# atan(1/3)> .321 by its alternating series through -x^7/7.
t=F(1,3)
assert t-t**3/3+t**5/5-t**7/7>q('.321')
mean0=core*s0/3*q('.035')**2
def first(L,den):
    # theta in [pi/den,pi-pi/den], measured free columns on that entire slab.
    h0=s0*(1-F(2,den));h1=s1*(1-F(2,den))
    c=F(1,3*L)
    if L==1:c=max(sine_up(3*h1)/3,F(1,6))
    delta=rootlo(h0-c)-rootup(2*h1)*q('.157')/((1+3*L/q('4.59'))*sine_lo(pi0/den))
    assert delta>0
    return core*delta**2
lo1=first(1,4);lo355=first(355,12);lo65536=first(65536,64)
assert lo1>q('.00294') and lo355>q('.101649') and lo65536>q('.119212')
c0=q('.00004420')
assert mean0-mean>c0 and lo1-gauss>c0
assert (mean0-mean-c0)*(lo1-gauss-c0)>mean*gauss
assert q('2.273284e-6')*q('1.977')/q('.7369748')*4*q('1.433928')**2<gauss
assert q('2.273284e-6')*2*F(41,36)**2<mean
B=q('25.331')
assert q('1.486825')*q('1.977')/q('.7369748')*4*q('1.260')**2<B
assert 17536+B+gauss<17562
out=[]; ordered_rationals={}
for L in (24576,27500,32768,40000,65536,131072,524288,2097152):
    d=first(L,64 if L>=65536 else 24);eta=F(17562,6*L)
    half=expup(eta/2)
    observed=rootlo(d)-rootup(B)*(half-1)
    cross=(B+gauss)/(6*L)*expup(2*eta)
    # The margin at the frozen midpoint is charged back to original input.
    m=(observed**2-gauss*half**2)/half**2
    assert observed>0 and m>0 and cross<1
    whole=m/(1+cross/2)**2
    ordered_rationals[L]=whole
    out.append((L,float(whole),float(cross)))
# Exact one-root low leg, using log L < ceil(log2 L)*.694.
def exp_negative(x):
    # (1-x/(2^u))^(2^u) is not an upper bound. Invert exp's lower Taylor sum.
    h=1
    while x/h>F(1,4):h*=2
    base=sum((x/h)**k/factorial(k) for k in range(10))
    # Round the reciprocal upwards at Q180 before positive dyadic exponentiation.
    a=(-(-Q*base.denominator//base.numerator))
    while h>1:
        a=-(-a*a//Q);h//=2
    return F(a,Q)
def low_leg(J,L):
    logup=(L-1).bit_length()*q('.694')
    dif=q('.000135')*J-q('.00056')*(L-1)
    assert dif>0
    return (10**19*(100*(1+J)+4000000*rootup(F(1+J)))
            *exp_negative(dif)*q('1.24')*rootup(2/q('.63')+F(2,3)*(1+logup))/7)
full=[]
for J,L in [(700000,32768),(900000,65536),(1048576,65536),(2097152,131072)]:
    b=low_leg(J,L);gf=expup(F(17536,6*L))
    err=(1+gf*F(34000,6*L))*b/rootlo(q('.63'))
    # The ordered all-lambda Cayley lower previously derived is at most its instantaneous logarithmic-variation lower; using it here only weakens the claim.
    prev=ordered_rationals[L]
    fee=33*err*(2*gf+err)
    assert prev>fee
    full.append((J,L,float(b),float(fee),float(prev-fee)))
print(json.dumps(dict(full=full,meanNonmean=float(c0),first355=float(lo355-gauss),first65536=float(lo65536-gauss),ordered=out)))

