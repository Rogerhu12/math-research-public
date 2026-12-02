"""Uniform interval coefficient jets for the localized release and rim cutoff."""
import numpy as np
from fractions import Fraction as F
from finite_window_tube_interval import I,dyad

def weight(y,a,b):
    w=b-a;t=(y-dyad(a))/dyad(w)
    t=I(np.clip(t.a,0.,1.),np.clip(t.b,0.,1.));v=1-t
    return [v*v*v*(1+3*t+6*t.sq()),-30*t.sq()*v.sq()/dyad(w),-60*t*v*(1-2*t)/dyad(w*w)]
def factors(Y,spec):
    pos=spec.startswith('n:');parts=spec.split('#')[0].removeprefix('n:').split('@')
    a,b,w=map(F,parts[0].split('/'));q=weight(Y,a,b)
    if len(parts)>1:
        g,h,i,j=map(F,parts[1].split('/'));A=weight(Y,g,h);B=weight(Y,i,j);A=[1-A[0],-A[1],-A[2]]
        mid=[A[0]*B[0],A[1]*B[0]+A[0]*B[1],A[2]*B[0]+2*A[1]*B[1]+A[0]*B[2]]
        q=[p-m for p,m in zip(q,mid)]
    mask=[1-q[0],-q[1],-q[2]]
    S=weight(1-Y,F(0),w);S[1]=-S[1]
    z=Y-1
    f=[z*z*z*S[0]/6,(3*z*z*S[0]+z*z*z*S[1])/6,
       (6*z*S[0]+6*z*z*S[1]+z*z*z*S[2])/6]
    cap=None
    if '#' in spec:
        yc,hw,cur=map(F,spec.split('#')[1].split('/'))
        qt=(Y-dyad(yc))/dyad(hw);qt=I(np.clip(qt.a,-1.,1.),np.clip(qt.b,-1.,1.))
        one=1-qt.sq()
        cap=[dyad(cur*hw*hw/6)*one*one*one,-dyad(cur*hw)*qt*one*one,-dyad(cur)*one*(1-5*qt.sq())]
    return pos,mask,f,cap
