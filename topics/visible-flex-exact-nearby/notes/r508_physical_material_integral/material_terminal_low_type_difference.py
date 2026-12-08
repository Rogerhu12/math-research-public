"""Exact-rational real bounds on the R596 type-fixed correction for the 47-mode remainder."""
from fractions import Fraction as F
from math import isqrt
import json


def f(x):return F(str(x))


def upper_sqrt(x):
    den=10**24
    return F(isqrt(x.numerator*den**2//x.denominator)+1,den)


def estimate():
    wi,w,u,c,X,M,P,A=map(f,("1.112","1.726","4.42",".2431","8.356","2.815","1.565","1.326"))
    cp,cutprime,r=map(f,("327.631","8.1",".07158"))
    g,gp,gpp=map(f,("1.235","22.87","2499.093"))
    gpp*=w*w
    angle_inv=6/(r*c)
    inv=1/c
    h=wi**2*inv
    ht=wi**2*((cutprime+2*u)*inv+cp*inv**2)
    ha=wi**2*angle_inv
    grad=upper_sqrt(ht**2+ha**2)
    pt=w**2*(1+X)+u*w*P
    pa=w**2*M+u*w*A
    metric=2*g*(1+inv)+h*w*P*gp
    mt=2*(cutprime*g+gp)*(1+inv)+2*g*cp*inv**2+(ht*w*P+h*pt)*gp+h*w*P*gpp
    ma=2*g*angle_inv+(ha*w*P+h*pa)*gp
    dmetric=upper_sqrt(mt**2+ma**2)
    # All real radial spaces have length >10 and angular normalized measure.
    # coth(length*sqrt(1+n^2))<1.000001, including all nonzero harmonics.
    def ev(m):return upper_sqrt(f("3.000003")*m*(m+1))
    E=ev(46);L=upper_sqrt(f("2.82"))
    true_raw=f("2.639950e-12");kw=f("3.307167e-12")*f("12.1")
    Y=f("3.265e-12")
    out=[]
    for name,V,vmax,vt,va in (("unit material test",f(1),None,None,ev(354)),
            ("full q1",f("8.03884"),f(".400721"),f("67.56423"),f("241.39436")),
            ("full q3",f("7.83538"),f(".428808"),f("65.29418"),f("238.94705"))):
        pv=min(E*V,va)
        dz=1062*E*V
        if vt is not None:dz=min(dz,1062*upper_sqrt(vt**2+va**2))
        der=dz+138*va
        vL=V if vmax is None else min(V,vmax*L)
        field= (true_raw*(h*(pv+der)+grad*pv)+kw*h*V)
        metric_row=true_raw*(metric*V+dmetric*vL)+kw*metric*L*vL
        total=Y*upper_sqrt(field**2+(metric_row/16)**2)
        out.append(dict(test=name,fieldPerH1=float(field)*(1+1e-13),
            metricPerEta=float(metric_row)*(1+1e-13),complete=float(total)*(1+1e-13),
            normalized=float(total/(V if vmax is None else f("8.03883") if name=="full q1" else f("7.83537")))*(1+1e-13)))
    result=dict(multipliers=[float(x)*(1+1e-13) for x in (h,ht,ha,metric,mt,ma)],rows=out)
    print(json.dumps(result))


if __name__=="__main__":estimate()
