"""Directed full-circle determinant bound for both actual R9011 waist curves."""
import argparse
from pathlib import Path
import numpy as np
from mpmath import iv
from accurate_shell import AccurateShell
iv.dps=35
Q=iv.mpf
def run(a):
    shell=AccurateShell(a.source,a.parent);F=shell.field.original.F;c,d,k,g=[Q(float(getattr(F,n))) for n in ('c','d','k','g')]
    N=256;v=[]
    for i in range(2*N+1):
        y=Q(i)/(2*N);side=i>N;th=iv.pi*(2*y-1) if side else 2*iv.pi*y;co=d if side else c;ko=0 if side else k
        s,t=iv.sin(th),iv.cos(th);p=iv.pi*y*y*(3-2*y)+co*s**3+ko*s**3*t
        p1=6*iv.pi*y*(1-y)+6*iv.pi*co*s*s*t+2*iv.pi*ko*(3*s*s*t*t-s**4)
        ell=1+g*(iv.sqrt(p1*p1+Q('.25'))-4);v.append(ell*iv.sin(p))
    err=Q('3.51e9')/(2880*N**4);R=Q(float(F.p))+sum(v[2*j]+4*v[2*j+1]+v[2*j+2] for j in range(N))/(6*N)+Q([-1,1])*err
    assert R>Q('.497') and R<Q('.499')
    p=Q(float(F.p));inner=p*p*(1-Q('1.000000001e-5')*(1+2*Q(4)/iv.exp(1))/(iv.pi/9))
    assert inner>Q('.02889')
    A,B,_,aa,bb,_=[Q(float(z)) for z in shell.field.original.sp.c[-1]]
    q=Q([min(.00045,9/20000),max(.00045,9/20000)])+Q([-1,1])*Q('1e-19')
    z=[R,q*(A+B)/2,q*(A-B)/2,q*q*(aa+bb)/2,q*q*(aa-bb)/2]
    M=384;minimum=Q(999);I=iv.mpc(0,1)
    for j in range(M):
        u=2*iv.pi*Q([j,j+1])/(3*M)
        C1=iv.mpc(0);C2=iv.mpc(0)
        for m,r in zip((0,3,-3,6,-6),z):
            phase=iv.exp(I*m*u);C1+=I*(1+m)*r*phase;C2-=(1+m)**2*r*phase
        det=C1.real*C2.imag-C1.imag*C2.real
        if det.a<minimum:minimum=det.a
    print('computed radius enclosure',float(R.a),float(R.b),'inner determinant lower',float(inner.a),
          'outer determinant interval lower',float(minimum.a),flush=True)
    assert minimum>Q('.13')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True);run(p.parse_args())
