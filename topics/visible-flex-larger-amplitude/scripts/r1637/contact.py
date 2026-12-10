"""Directed root family, macroscopic material orbit and whole initial diameter on
the actual selected nonrigid closed torus. All turning and centering calculations use
the same exact binary coefficients, independent of the screening quadrature."""
import sys,math,json
import numpy as np
from flint import arb,ctx
import os,hashlib
from pathlib import Path
ctx.prec=128
vp=np.array([1.6352470111022877,0.914222060971791,-0.2320870607474939,-0.15341138918710653,0.9878768741037031,1.0405746525377746,0.0279666884158205,5.212008817013445,2.855208641428336,0.19998150013571186,0.34487165696918964,-0.0806102210681115,-0.034286973109827784,0.04939262481508607,6,0.005236458234369279,-0.5585982496875705,-0.03414464955079331,0.027617311787509837,0.012]);v=[arb(float(z)) for z in vp]
T,pt,b6,dp,aa,bb,cc,pp,off,jit,rad,gain,sw,turn,m,rq,rphase,camb,free2,d=v
M=int(vp[14]);PI=arb.pi();L=PI/2;ONE=arb(1);Z=arb(0)

q=arb(31)/25
z=-arb(.08)
p=2*q-pt
t=6*q-3*pt+dp
tau=T*(p.cos()+b6*t.cos())
t1=-T*(2*p.sin()+6*b6*t.sin())
t2=-T*(4*p.cos()+36*b6*t.cos())
r=4*q-pp;u=r-off
a=aa*(r.cos()+cc*(2*r+arb(.2)).cos())
b=bb*(u.cos()+cc*(2*u-arb(.2)).cos())
a1=-4*aa*(r.sin()+2*cc*(2*r+arb(.2)).sin())
b1=-4*bb*(u.sin()+2*cc*(2*u-arb(.2)).sin())
j=jit*(4*q-arb(.7)).cos()
j1=-4*jit*(4*q-arb(.7)).sin()
D=1+z*z*tau*tau
C0=arb(1.5309182463509257)
C1=arb(1.1908328472814598)
C2=arb(1.1512928393685051)
def val(h,c):
    sn=(PI*h).sin()
    k=c+(1-h)*a+h*b+sn*j
    kq=(1-h)*a1+h*b1+sn*j1
    f=k*D-z*t1
    fq=kq*D+2*z*z*k*tau*t1-z*t2
    return f,fq

loss=arb(0,ONE/400)
u0=val(Z,C0+loss)[0]
u1=val(3*ONE/4,C1+loss)[0]
u2=val(7*ONE/8,C2+loss)[0]
h=(3*ONE/4).union(7*ONE/8)
dq=val(h,(C2+loss).union(C1+loss))[1]
out={k:[str(v.lower()),str(v.upper())] for k,v in dict(tau=tau,t1=t1,t2=t2,initial=u0,left=u1,right=u2,slope=dq).items()}
b=json.dumps(out).encode()
Path("contact.json").write_bytes(b)
print("TANGENCY",json.dumps(out))
print("DIGEST","contact.json",len(b),hashlib.sha256(b).hexdigest())
assert tau>arb(".06") and u0>1 and u1>arb(".10") and u2<arb("-.04") and dq>arb(".20")
