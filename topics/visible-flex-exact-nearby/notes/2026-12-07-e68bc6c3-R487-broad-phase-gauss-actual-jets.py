"""Absolute weak price for adding the northern shape to a joint R501 field step.
The input e bounds the scalar value, both unit gradients and all three
unit Hessian components relative to the locked metric on the shape support.
All radial-amplitude prices are for the actual two R528 particular steps.
"""
from fractions import Fraction as F
import json
q=lambda x:F(str(x))
def rounded(x):
    n=(x.numerator*10**27+x.denominator-1)//x.denominator
    return f'{n//10**27}.{n%10**27:027d}'
def joint(m,scalar):
    e=q(scalar);assert 0<=e<=q('.00002')
    h=F(1,256);ell=F(7,32);eps=F(1,1024)
    xi=q('7.525166e-6' if m==3 else '8.678192e-6');eta=q('1.941667e-9' if m==3 else '2.115303e-9')
    old=eta*q('1.234');oldp=eta*q('13.261');oldk=eta*q('1833.044332')
    sg=q('2.000001')*old
    v=q('1.597087');w=q('1.722');wlow=q('1.59065');w2=q('2.966')
    P=q('1.318');A=q('.147');C=q('1.086717');X=q('.058684');XC=C+X;M=q('.217525')
    cl=q('.3882');wl=q('.6315');T=q('1.759');W=q('1.954941');K=q('2.477');k=w2*K;f=q('2.34e-9')
    dt=sg*T+(1+sg)*(2*(P+A)*e+2*e*e);dw=2*e+dt
    dc=sg*(C+1)+(1+sg)*(e+(P+e)*oldp)
    dx=sg*(X+1)+(1+sg)*(e+(P+e)*oldp)
    dm=sg*M+(1+sg)*(e+(A+e)*oldp)
    dp=sg*P/wlow+(1+sg)*e/wlow
    dk=w2*oldk;dK=K*sg+(1+sg)*oldk
    dF=C*dx+X*dc+2*M*dm+dc*dx+dm*dm+K*dw+(W+dw)*dK
    Fmax=f+dF;Ymax=w2*(1+sg)*Fmax;Yb=w2*f
    dy=w2*(sg*f+(1+sg)*dF)
    dD1=w2*(sg*(f+XC+1)+(1+sg)*(dF+dx+dc))+2*(dk*v+(k+dk)*e)
    dD2=w*(e*(XC+dx+dc)+P*(dx+dc)+2*e*(M+dm)+2*A*dm)
    assert dc/cl<q('.001') and dw/wl<q('.001')
    CL=cl-dc;WL=wl-dw;pot=P/wlow;Pmax=(pot+dp)/CL
    dpoc=dp/CL+pot*dc/(CL*cl)
    Jmax=2*(1+1/CL)+3*(T+dt)/WL
    dj=2*dc/(cl*CL)+3*(dt/WL+T*dw/(WL*wl))
    da=q('2.01')*(dc/cl+q('1.5')*dw/wl)
    anew=2+da
    ff=q('1.27')*(dc/cl+q('.5')*dw/wl)
    d1=q(30);d2=q('2.506')
    slope=da*(d2+Yb*pot/cl)+anew*(dD2+dy*Pmax+Yb*dpoc)
    value=da*(2*(w2+d1)+Yb*(2*(1+1/cl)+3*T/wl))+anew*(2*(w2*sg+dD1)+dy*Jmax+Yb*dj)
    z=xi*h*h*ell*ell;zp=xi*h*ell;zpp=xi
    I2=xi*h*4*ell;I1=xi*h*h*2*ell*ell;I0=xi*h*h*h*2*ell**3
    length=h*(4*ell+eps);s=q('2.000001')*z;sr=q('2.000001')*z*z
    nx=s*(T+dt)/WL;ny=s*(1+1/CL)+(1+s)*Pmax*zp
    ex=sr*(T+dt)/WL;ey=sr*(1+1/CL)+s*Pmax*zp
    assert nx<q('1e-9') and ny<q('1e-7')
    l1=q('1.000001')*ny+q('1.500001')*nx
    l2=ey+q('1.5')*ex+q('1.00001')*ny*ny+q('1.50001')*nx*ny+q('1.876')*nx*nx
    ylinear=2*(d1+dD1+w2*(1+sg))*z+(d2+dD2)*zp+(W+dw)*zpp
    yrem=(d1+dD1+w2*(1+sg))*sr+(d2+dD2)*s*zp+(T+dt)*(1+s)*zp*zp+(T+dt)*s*zpp
    pure=anew*((1+l1)*yrem+l1*ylinear+Ymax*l2)*length
    raw=ff*I2+slope*I1+value*I0
    # The frozen R501 circle flow only sees the scalar z. Negative-band chi=1.
    shift=e/(wlow*cl);multiple=q('1.0001')*shift
    # Angular derivative of the leading normalized coefficient is bounded
    # directly by f*(|p M|+|a C|). Lower two use the entire y-strip .045.
    pp=q('2.095727');aa=q('.232397');px=q('1.856629');ax=q('2.875988')
    cx=q('3.417092');xx=q('.841979');mx=q('2.339742')
    der2=2*(pp*M+aa*C);wth=der2;fth=3*wth/wl
    d2th=px*XC+pp*(xx+cx)+2*ax*M+2*aa*mx
    yth=w2*q('4.8e-6')
    d1th=w2*(q('4.8e-6')+xx+cx)+2*k*aa
    pth=(px/cl+pp*cx/(cl*cl))/(wlow*wlow)
    jth=2*cx/(cl*cl)+3*((2*aa+wth)/wl+T*wth/(wl*wl))
    jm=2*(1+1/cl)+3*T/wl
    der1=fth*(d2+Yb*pot/cl)+2*(d2th+yth*pot/cl+Yb*pth)
    der0=fth*(2*(w2+d1)+Yb*jm)+2*(2*d1th+yth*jm+Yb*jth)
    lev2=q('1.26');lev1=2*(d2+Yb*pot/cl);lev0=2*(2*(w2+d1)+Yb*jm)
    pulled=shift*(der2*I2+der1*I1+der0*I0)
    weighted=multiple*(lev2*I2+lev1*I1+lev0*I0)
    total=q('1.000000001')*((1+multiple)*(pure+raw+pulled)+weighted)
    return {k:rounded(vv) for k,vv in dict(scalar=e,eta=eta,xi=xi,D0variation=ff,D1variation=slope,D2variation=value,shapeOnly=pure,coefficient=raw,flow=pulled,weight=weighted,wholeWeak=total).items()}
if __name__=='__main__':print(json.dumps({str(m):joint(m,e) for m,e in [(3,'.000007205'),(7,'.00001451')]},indent=2))
