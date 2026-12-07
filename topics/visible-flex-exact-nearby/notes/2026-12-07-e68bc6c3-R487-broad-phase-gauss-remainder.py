"""Closed rational prices for the finite northern metric increment at fixed scalar.
All constants are positive rational upper bounds used uniformly at the R516 lock.
The auxiliary frozen KW column does not depend on the new shell variable.
"""
from fractions import Fraction as F
import json
def q(n): return F(str(n))
def up(x):
    n=(x.numerator*10**30+x.denominator-1)//x.denominator
    return str(n//10**30)+'.'+str(n%10**30).zfill(30)
def price(xi):
    h=F(1,256);a=F(1,256);ell=F(7,32);eps=F(1,1024)
    z=xi*h*h*ell*ell;zp=xi*h*ell;zpp=xi
    sw=q('2.000001')*z;sr=q('2.000001')*z*z
    T=q('4.425'); Wl=q('.6315'); P=q('1.33'); C=q('.3882')
    x=sw*T/Wl;y=sw*(1+1/C)+(1+sw)*P*zp/C
    assert x<q('1e-9') and y<q('1e-7') and z<q('1e-10')
    xerr=sr*T/Wl;yerr=sr*(1+1/C)+sw*P*zp/C
    l1=q('1.000001')*y+q('1.500001')*x
    l2=yerr+q('1.5')*xerr+q('1.00001')*y*y+q('1.50001')*x*y+q('1.876')*x*x
    b1=2500;b2=3600;w2=q('2.966')
    yp=(2*b1+2*w2)*z+b2*zp+T*zpp
    yrem=(b1+w2)*sr+b2*sw*zp+T*(1+sw)*zp*zp+T*sw*zpp
    residual=2*((1+l1)*yrem+l1*yp+w2*q('2.34e-9')*l2)
    length=h*(4*ell+eps)
    return {k:up(v) for k,v in dict(parameter=xi,log=z,logSlope=zp,logSecond=zpp,WRelative=x,CRelative=y,relativePrefactor=l1,relativePrefactorNonlinear=l2,rawAreaNonlinear=yrem,normalizedPointwise=residual,normalizedWeak=q('1.000000001')*length*residual).items()}
if __name__=='__main__':
    print(json.dumps({str(m):price(q(v)) for m,v in [(3,'7.525166e-6'),(7,'8.678192e-6')]},indent=2))
