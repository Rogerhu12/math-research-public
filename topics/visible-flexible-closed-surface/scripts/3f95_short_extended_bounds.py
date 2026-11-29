"""Directed scalar inequalities for the exact W040 constant-curvature continuation."""
import json
import math
from mpmath import iv


def compute():
    iv.dps=48
    I=iv.mpf
    a=I(4)/25;z=I(11)/50;d=z-a
    fa=1+10*a**4;va=40*a**3
    mu=iv.sqrt(120*a*a/fa)
    def at(s):
        b=s-a
        cs=(iv.exp(mu*b)+iv.exp(-mu*b))/2
        sn=(iv.exp(mu*b)-iv.exp(-mu*b))/2
        return fa*cs+va*sn/mu,fa*mu*sn+va*cs
    f,v=at(z);M0=I('1.82');r0=I('.1934960')
    M=f/iv.sqrt(1/M0**2-v*v)
    integral=iv.sqrt(120)*a*a/2+mu*d
    ratio=(M-r0)/(M+r0)
    NV=M0*v
    NT=iv.sin(ratio*integral)
    NN=iv.sqrt(1-NV**2-NT**2)
    dr=M0*(f-1)
    hp=(I('.36')+I('1.085')*(iv.pi/3-I('.536')))/2
    support0=I('1.10495830')-hp*(iv.pi/3-I('.536'))
    support=support0*NN-hp*NT-(I('.350001')+z)*NV-dr
    deficit=M0*M0*(a*va**2/7+d*(va*va+va*v+v*v)/3)/(1+iv.sqrt(1-NV*NV))
    asin=lambda x:iv.atan2(x,iv.sqrt(1-x*x))
    def chord_factor(b):
        q=I('5.169')*b/2
        return asin(q)/q
    cmax=I('.232')
    fullchord=cmax+2*dr
    disc=I('5.169')*fullchord/2
    slope1=chord_factor(fullchord)
    cap_pair=f*slope1*cmax+iv.sqrt(deficit**2+(2*dr*f*slope1)**2)
    k=I('8.65')
    lxy=I('.020164')
    drsmall=M0*(at(I('.17'))[0]-1)
    rho1=chord_factor(cmax+lxy+drsmall)
    mix1=I('1.12')*(rho1*cmax+iv.sqrt(deficit**2+(rho1*(lxy+drsmall))**2))
    xy=iv.sqrt(cmax**2-(I('.17')-deficit)**2)
    rho2=chord_factor(xy+lxy+dr)
    mix2=I('1.12')*(rho2*cmax+iv.sqrt(deficit**2+(rho2*(lxy+dr))**2))
    local=mu**2*M
    center=I('1.12')*chord_factor(cmax+2*lxy)*(cmax+2*lxy)
    checks=[center<I('.345'),I('.345')<iv.pi/k,M<I('2.411'),local<I('7.36'),dr<I('.040'),support>I('.1505'),deficit<I('.01'),
            fullchord/iv.sqrt(1-disc*disc)<iv.pi/I('5.169'),
            cap_pair<iv.pi/I('7.36'),mix1<iv.pi/k,mix2<iv.pi/k]
    assert all(checks)
    vals=dict(f=f,fp=v,wUpper=M,kappaUpper=local,normalTUpper=NT,normalZUpper=NV,
              supportLower=support,heightDeficit=deficit,horizontalOffset=dr,
              centralPairLength=center,capPairLength=cap_pair,nearMixedLength=mix1,farMixedLength=mix2)
    return {s:[math.nextafter(float(v.a),-math.inf),math.nextafter(float(v.b),math.inf)] for s,v in vals.items()}


if __name__=='__main__':print(json.dumps(compute(),indent=2))
