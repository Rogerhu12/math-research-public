"""Explicit all-phase nonlinear remainders of the packet's leading marked Gram harmonic."""
import importlib.util
from fractions import Fraction as Q
from pathlib import Path

path=Path(__file__).with_name('3f95_strong_packet_two_phase_point.py')
sp=importlib.util.spec_from_file_location('point',path);P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
I=P.I
def rat(x):return I(Q(x))
def hi(x):return Q(x.h,P.D)


def bounds():
    MM,QQ=P.moments(12)
    m=list(map(hi,MM));q=list(map(hi,QQ));qlo=Q(QQ[0].l,P.D)
    t=Q(83,2000);c=1-t*t/2;w=Q(1,100)
    ref=t*t*m[2]/(4*qlo)
    dd0=t*t*q[2]/(4*qlo);dd1=2*dd0;dd2=dd1
    nr=[Q(3,8)*t**4*m[4]/(j*qlo) for j in (24,6,2)]
    rb=[(nr[0]+ref*dd0)/c]
    rb.append((nr[1]+ref*(2*dd0+dd1)+rb[0]*dd1)/c)
    rb.append((nr[2]+ref*(2*dd0+4*dd1+dd2)+2*rb[1]*dd1+rb[0]*dd2)/c)
    b,b1,b2=ref+rb[0],2*ref+rb[1],2*ref+rb[2]
    y1m=b1*q[0]+t*t*(m[2]+b*q[2])/2
    y2m=b2*q[0]+t*t*(2*b1*q[2]+m[2]+b*q[2])/2
    y1=3*w*y1m;y2=3*w*y2m
    rY1=3*w*(rb[1]*q[0]+(ref+b)*t*t*q[2]/2+t**4*m[4]/16)
    rY2=3*w*(rb[2]*q[0]+(ref+2*b1+b)*t*t*q[2]/2+Q(3,16)*t**4*m[4])
    A=t*w*m[1]
    mz=t*Q(2,3)*(m[1]+b*q[1]);mz1=mz+t*b1*Q(2,3)*q[1]
    rZ1=3*w*((b1+b)*t*Q(2,3)*q[1]+t**3*m[3]/4)
    z2=3*w*((b2+2*b1)*t*Q(2,3)*q[1]+t**3*(m[3]+b*q[3])/2)
    z1=A+rZ1
    my=b*q[0]+t*t*m[2]/4
    rz=b*t*Q(2,3)*q[1]+t**3*m[3]/12
    rz1=(b1+b)*t*Q(2,3)*q[1]+t**3*m[3]/4
    ru=3*w*(rY1+y1*my+rZ1*mz+A*rz)
    rua=3*w*(rY2+y2*my+y1*y1m+z2*mz+rZ1*mz1+A*rz1)
    U=3*w*(y1*(1+b*q[0])+z1*mz)
    Ua=3*w*(y2*(1+b*q[0])+z2*mz+y1*y1m+z1*mz1)
    A1,A2=Q(8),Q(62)
    dx=A2*U+A1**2*Ua
    dy=A1*(1+b)*(y1+t*z1)
    re=2*(A2*ru+A1*A1*rua)+dx**2+A1**2*(y1*y1+2*A*rZ1+rZ1**2)
    # Phases agree in the cos expansion through degree four in both integrals.
    osc_b=2*t**6*(m[6]+b*q[6])/(720*qlo*c)
    rg=2*(1+b)*osc_b+dy**2
    rf=2*dx*dy
    # A lower eigenvalue of the actual (and hence averaged) Gram from Gershgorin.
    lo=min((1-dx)**2,1)-dx*dy
    return {k:v for k,v in locals().items() if isinstance(v,Q)}


if __name__=='__main__':
    c=bounds();print({k:float(c[k]) for k in ('ref','ru','rua','dx','dy','re','rf','rg','lo')})
