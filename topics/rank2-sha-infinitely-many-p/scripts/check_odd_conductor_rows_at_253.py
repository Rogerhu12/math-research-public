"""Certify the central value and first derivative of the twists +253 and -253 of 49a.
Run with python3. All intervals after enumeration use integer arithmetic.
"""
from math import isqrt
from fractions import Fraction as Q

B = 10**28
PI_LO = Q(314159265358979323846264338327950288, 10**35)
PI_HI = PI_LO + Q(1, 10**35)

def floor(q):
    return q.numerator // q.denominator

def ceil(q):
    return -floor(-q)

def integral_bounds(q):
    return floor(B*q), ceil(B*q)

def prod(x,y):
    return x[0]*y[0]//B, (x[1]*y[1]+B-1)//B

def exp_neg(x):
    # Accept x>=0 exactly. Divide to [0,1], use alternating rational bounds,
    # then outward-round each repeated squaring.
    k=0
    while x>1:
        x/=2
        k+=1
    t=Q(1)
    s=t
    for j in range(1,33):
        t *= -x/j
        s += t
    l,h= floor(B*(s+t*(-x)/33)), ceil(B*s)
    for _ in range(k):
        l,h=prod((l,h),(l,h))
    return l,h

def exp_range(x0,x1):
    return exp_neg(x1)[0],exp_neg(x0)[1]

def qlog():
    t=Q(1,16)
    s=Q()
    for j in range(1,24):
        s+=(-1)**(j+1)*t**j/j
    return integral_bounds(s-t**24/24)[0], integral_bounds(s)[1]

def leg(x,p):
    if x%p==0:return 0
    v=pow(x%p,(p-1)//2,p)
    return 1 if v==1 else -1

def multiplier(n,minus):
    t=leg(n,11)*leg(n,23)
    if minus:
        if n%2==0:return 0
        t*=1 if n%4==1 else -1
    return t

def original_coeffs(limit):
    # +/- generators are counted twice; taking real part yields division by 4.
    a=[0]*(limit+1)
    h=2*isqrt(limit)+3
    for x in range(-h,h+1):
        for y in range(-h,h+1):
            n=x*x+x*y+2*y*y
            if 0<n<=limit:
                a[n]+=(2*x+y)*leg(x+4*y,7)
    assert all(v%4==0 for v in a)
    return [v//4 for v in a]

def weighted_sums(a,r):
    # Bounds of sum (a_n/n) r^n, and upper bound of its absolute majorant.
    lo=hi=mag=0
    v=(B,B)
    for n in range(1,len(a)):
        v=prod(v,r)
        c=a[n]
        if c<0: xl,xh=c*v[1],c*v[0]
        else: xl,xh=c*v[0],c*v[1]
        lo+=xl//n
        hi+=-((-xh)//n)
        mag+=-((-abs(c)*v[1])//n)
    return lo,hi,mag

def output(v):
    return (1000*v[0]//B,-((-1000*v[1])//B))

a0=original_coeffs(18000)
for minus,disc,limit in ((False,253,5000),(True,1012,18000)):
    a=[a0[n]*multiplier(n,minus) for n in range(limit+1)]
    c0,c1=2*PI_LO/(7*disc),2*PI_HI/(7*disc)
    r=exp_range(c0,c1)
    # |a_n|<=d(n)sqrt(n)<=2n; the exponential makes the omitted sum small.
    tail=ceil(Q(4*exp_neg(c0*(limit+1))[1]*B,B-r[1]))
    if not minus:
        lo,hi,_=weighted_sums(a,r)
        ans=2*lo-tail,2*hi+tail
        assert ans[0]>0
        print("1000 times L(+253,1) lies in",output(ans))
        continue
    J=185
    ratio=Q(17,16)
    sums=[0,0]
    for j in range(J):
        lo,hi,mag=weighted_sums(a,exp_range(c0*ratio**j,c1*ratio**j))
        sums[0]+=lo
        sums[1]+=hi
        if j==0: mag0=mag
    assert sums[0]>0
    log0,log1=qlog()
    lo=2*(sums[0]*log0//B)
    hi=2*((sums[1]*log1+B-1)//B)
    # On each geometric interval integral exp(-xt)dt/t differs from its
    # left endpoint sum by <=log(ratio)*(exp(-x)-exp(-x*ratio^J)).
    err=2*((mag0*log1+B-1)//B)
    A=c0*ratio**J
    assert A>60 and c0*(limit+1)>1
    eA=exp_neg(A)[1]
    far=ceil(Q(4*B*eA,B-eA)/A)
    ans=lo-err-far-tail,hi+err+far+tail
    assert ans[0]>0
    print("1000 times L'(-253,1) lies in",output(ans))
