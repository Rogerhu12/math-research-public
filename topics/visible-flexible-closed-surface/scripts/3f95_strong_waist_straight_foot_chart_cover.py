"""Exact global material longitude for the R449/Frenet collar continuation."""
from fractions import Fraction as Q
from math import isqrt
import json


def downsqrt(x):
    if x<0:
        raise ValueError('negative discriminant')
    unit=10**15
    return Q(isqrt(unit**2*x.numerator//x.denominator),unit)


def gate(t):
    return 1-t**3*(10-15*t+6*t*t)


def prove():
    R=Q(51,50)
    width=Q(3,50)
    panels=600
    # The physical radius is r=1+3*y/4+y^6/5 with y=-v*sqrt(2-v²).
    # On the nonconstant transition r<=1, r>=1−1.061v, gate'<=0.
    assert (Q(1061,1000)/Q(3,4))**2>2
    rho_lower=R
    for i in range(panels):
        lo=Q(i,panels);hi=Q(i+1,panels)
        rho_lower=min(rho_lower,R-(R-1+Q(1061,1000)*hi*width)*gate(lo))
    # At radius 1 R449 bounds d1²=R²−(1+beta²)(R²−1) and J1=R+s1*C.
    # beta and C=1+beta²−beta' only depend on angle and time.
    d1sq=Q(5089684,10**7)
    j1=Q(6707418,10**7)
    b2=(R**2-d1sq)/(R**2-1)
    d=downsqrt(R**2-b2*(R**2-rho_lower**2))
    # s/s1=(R²−rho²)/(R²−1)*(R+d1)/(R+d).
    # If C>=0 use the upper ratio; if C<=0 then J>=R already.
    ratio=(R**2-rho_lower**2)/(R**2-1)*(2*R)/(R+d)
    J=R-(R-j1)*ratio
    phi=J/R
    assert rho_lower>Q(987,1000) and d>0 and J>0
    # For z=(R+s,-beta*s), |z|=rho. The real part R+s is positive,
    # so phi(theta)−theta is a globally periodic single-valued argument.
    assert R-(R**2-rho_lower**2)/(R+d)>0
    unit=10**12
    return dict(stage='R449-material-angle-full-domain',region='0<=v<=.06; beyond .06 identity',
                window_panels=panels,shoot='all R449 phases',
                lower_times_1e12={name:int(q*unit) for name,q in
                [('rho',rho_lower),('root',d),('J',J),('angle_derivative',phi)]})


if __name__=='__main__':
    print(json.dumps(prove()))
