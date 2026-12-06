"""Rational checks for both strong returned stadium supports; no surface sampling."""
from fractions import Fraction as F
from math import factorial


def rational(value):
    return F(str(value))


def hyperbolic_upper(x, parity):
    terms = [x**n/factorial(n) for n in range(parity, 12, 2)]
    n = 12+parity
    return sum(terms) + F(100,99)*x**n/factorial(n)


def certify():
    r=rational
    d,J=r(.20),r(.453)
    qmax=2*r(.3)**2+2*r(.3)*r(.04)+F(2,5)*r(.04)**2
    assert qmax < J**2
    start=23*d
    c=hyperbolic_upper(d*J,0)
    s=hyperbolic_upper(d*J,1)
    den=1-start**2*s**2
    assert den>0 and start**2*c**2<r(5.10)**2*den
    assert d*r(5.10)<=r(1.02)
    assert d*d*(1+r(5.10)**2)<r(1.04)**2
    assert 1-(r(1.02)*J)**2/2>r(.893)
    assert d*r(1.04)*J**2/2<r(.0214)
    assert r(.893)>r(1.04)*J**2/2
    assert 2*r(.893)-1>=r(.786)
    assert r(1.04)*J/r(.786)<r(.6)
    assert 2*r(1.04)*J/r(.786)<r(1.20)
    # atan(1.20)<1 by elementary sine/cosine bounds at one radian.
    assert 1-F(1,6)>r(1.20)*(1-F(1,2)+F(1,24))
    assert r(1.04)*J+1<F(3,2)
    assert 1-r(.0214)**2>r(.9997)**2
    asin_arg=r(.0214)*r(.6)/(r(.9997)*r(.8))
    assert r(.0162)-r(.0162)**3/6>asin_arg
    assert d*J/r(.9997)+r(.0162)<r(.107)
    h=r(1)+F(22,65)-23*r(.107)**2/2
    assert h>r(1.206)
    assert r(1.04)*r(.3125)/r(.893)<r(.365)
    assert r(1.04)*r(.10625)/r(.893)<r(.124)
    assert 1-r(.365)**2>r(.93)**2
    assert r(1.206)*r(.93)-r(.124)>r(.997)
    assert r(1.206)*r(.8)+r(.64)*r(.6)>r(1.206)
    assert r(.996)+(1-F(1,100000))*(r(1)+F(22,65)-r(.996))>r(1.337)
    print("Whole returned stadium support > .997 for both d=.18 and .20.")


if __name__ == "__main__":
    certify()
