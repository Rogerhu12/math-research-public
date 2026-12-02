"""Directed Simpson bounds on the exact meridian integral at specified rational y."""
from fractions import Fraction as F
from math import comb
from mpmath import iv
from finite_window_tube_interval import I,lo,hi,pack,dyad
import numpy as np

def fourth_derivative_bound():
    # sin^3 v=(3 sin v-sin 3v)/4, sin^3 v cos v=sin 2v/4-sin 4v/8.
    pi=F(22,7);poly=[0,F(3,2)*pi,6*pi,12*pi,0,0]
    M=[0]
    for j in range(1,6):
        cap=poly[j]+F(4,5)*(3*(2*pi)**j+(6*pi)**j)/4+F(65,1000)*((4*pi)**j/4+(8*pi)**j/8)
        M.append(cap)
    _,a,b,c,d,e=M
    # For g(v)=sqrt(v^2+1/4), the first four derivative absolute bounds
    # 1,2,12,160 follow by direct differentiation and g>=1/2, |v|<=g.
    ell=[F(3,5)+(a+F(1,2))/10,b/10,(2*b*b+c)/10,
         (12*b**3+6*b*c+d)/10,
         (160*b**4+72*b*b*c+6*c*c+8*b*d+e)/10]
    sin=[1,a,a*a+b,a**3+3*a*b+c,a**4+6*a*a*b+3*b*b+4*a*c+d]
    return sum(comb(4,j)*ell[j]*sin[4-j] for j in range(5))
def integral(y,panels_per_half=4096):
    iv.dps=35;M=iv.mpf
    q=F(y);acc=[M(17)/100,M(61)/1000]
    L=fourth_derivative_bound();assert L<10**10
    for a,b,left in [(F(0),min(q,F(1,2)),True),(F(1,2),q,False)]:
        if b<=a:continue
        h=(b-a)/panels_per_half
        A=M(a.numerator)/a.denominator;H=M(h.numerator)/h.denominator
        fc=M('-.5014824793677607') if left else M('.7931279734076653')
        k=M('.06410821791077513') if left else M(0)
        def f(x):
            v=2*iv.pi*x if left else iv.pi*(2*x-1)
            si,co=iv.sin(v),iv.cos(v)
            phi=iv.pi*x*x*(3-2*x)+fc*si**3+k*si**3*co
            vp=6*iv.pi*x*(1-x)+6*iv.pi*fc*si**2*co+2*iv.pi*k*(3*si**2*co**2-si**4)
            ell=1+(iv.sqrt(vp**2+M(1)/4)-4)/10
            return ell*iv.sin(phi),ell*iv.cos(phi)
        s0=f(A);s=[M(0),M(0)]
        for j in range(panels_per_half):
            v1=f(A+H*(M(j)+M(1)/2));v2=f(A+H*(j+1))
            for c in (0,1):s[c]+=s0[c]+4*v1[c]+v2[c]
            s0=v2
        eps=M(L.numerator)/L.denominator*H**5*panels_per_half/2880
        for c in (0,1):acc[c]+=H*s[c]/6+M([-1,1])*eps
    return acc
if __name__=='__main__':
    print('uniform fourth derivative upper',float(fourth_derivative_bound()),flush=True)
    for y in ['.821','1']:
        ans=integral(y);print(y,*ans,flush=True)
