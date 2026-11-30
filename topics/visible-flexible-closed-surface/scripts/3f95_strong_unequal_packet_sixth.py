"""Coefficientwise nonnegative Taylor majorant at order six of the whole unequal inlay."""
import json
import importlib.util
import subprocess
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('native',HERE/'3f95_strong_unequal_packet_geometry.py')
N=importlib.util.module_from_spec(spec);spec.loader.exec_module(N)
DEG=6

class Series:
    def __init__(self,value=0):
        if isinstance(value,Series):self.c=value.c
        elif isinstance(value,list):self.c=[Q(x) for x in value]
        else:self.c=[Q(value)]+[Q(0)]*DEG
    def __add__(self,other):
        v=Series(other);return Series([a+b for a,b in zip(self.c,v.c)])
    __radd__=__add__
    def __mul__(self,other):
        v=Series(other);return Series([sum(self.c[i]*v.c[k-i] for i in range(k+1)) for k in range(DEG+1)])
    __rmul__=__mul__
    def square(self):return self*self

def majorant():
    t=N.T
    m0,q0=N.P.moments(6)
    m=[Q(x.h,N.P.D) for x in m0];q=[Q(x.h,N.P.D) for x in q0]
    base=Q(q0[0].l,N.P.D)
    cosh=Series([t**k/factorial(k) if k%2==0 else 0 for k in range(DEG+1)])
    sinh=Series([t**k/factorial(k) if k%2 else 0 for k in range(DEG+1)])
    cm=Series([0]+cosh.c[1:]);z=Series([0,t,0,0,0,0,0])
    # Absolute power-series denominator loss has no constant coefficient.
    loss=cm*(q[2]/(2*base))
    inv=(1+loss+loss.square()+loss.square()*loss)*(1/base)
    b=cm*(m[2]/2)*inv
    mm=m[2]+b*q[2]
    ba=z*sinh*mm*inv*Q(1,2)
    baa=(z.square()*cosh*mm*Q(1,2)+ba*z*sinh*q[2])*inv
    width=4*N.W;avg=Q(71,100)
    y1=width*(ba*q[0]*cosh+mm*z*sinh*Q(1,2))
    z1=width*avg*(ba*q[1]*sinh+z*(m[1]+b*q[1])*cosh)
    y2=width*(baa*q[0]*cosh+ba*q[2]*z*sinh+mm*z.square()*cosh*Q(1,2))
    z2=width*(baa*q[1]*sinh*avg+2*ba*q[1]*z*cosh*avg+mm*z.square()*sinh*Q(1,2))
    h=1+b
    U=width*h*(cosh*y1+sinh*z1)
    Ua=width*h*(cosh*y2+sinh*z2)+y1.square()+z1.square()
    p=Q('5.39')
    dx=169*U+p*p*Ua
    dy=p*h*(cosh*y1+sinh*z1)
    rr=[2*dx+dx.square()+p*p*(y1.square()+z1.square()),dx*dy,2*b+b.square()+dy.square()]
    if any(x<0 for a in rr for x in a.c) or any(a.c[k] for a in rr for k in (1,3,5)):raise ArithmeticError('positive even majorants')
    return [2*a.c[6] for a in rr]

def reduced():
    old=json.loads(subprocess.check_output(['node',str(HERE/'3f95_strong_unequal_packet_fourth.cjs')],text=True))
    d=Q(old['scale']);out=majorant()
    rat=[Q(t)/(d*24**2)+v for t,v in zip(old['tail'],out)]
    up=lambda x: -(x.numerator//-x.denominator)
    return dict(old,tail=[str(up(x*d)) for x in rat],sixth=[float(x) for x in out],remainder_eight=[float(Q(z)/(d*24**2)) for z in old['tail']],
                total=[float((Q(a)+up(x*d))/d) for a,x in zip(old['quartic'],rat)])
if __name__=='__main__':print(json.dumps(reduced()))
