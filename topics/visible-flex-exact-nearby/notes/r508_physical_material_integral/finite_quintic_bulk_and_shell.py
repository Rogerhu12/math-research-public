"""Finite signed-phase changes of the R536 trial on the whole middle and on its broad metric shell."""
import json,math,sys
from pathlib import Path
from broad_amplitude_chart import Ball,lo,hi
from r508_material_scalar import digest
f=Path(sys.argv[1])
assert digest(f)=='1d00a75586aacc966e2b68397de7844e396fc2ae42fffde61c4eb0488ab5d57f'
acc=Ball(0.);ratio=1e10;jcap=0;N=0
R=6.230920331077978
for line in f.open():
 r=json.loads(line);w=r['w'][1];wl=r['w'][0];u=max(map(abs,r['u']));q=-r['k'][1];qh=-r['k'][0];j=max(map(abs,r['kp']))
 assert q>4.50e-5 and wl>.998 and w<1.723
 if r['r']>R-.003439 and r['l']<R-.00001989:
    ratio=min(ratio,q/(R-r['l']+5e-15));jcap=max(jcap,j);N+=1
 W=.6309;rt=math.sqrt(W);wm=7.011;C=7.526;M=1.142;S=8.153;cm=.3879;P=1.513*w;A=.514*w
 Q=w*C/rt;Qlo=wl*cm/math.sqrt(wm);detW=qh/wl**2+5e-8/W
 dp=2.048e-11*w;da=2.437e-12*w;dz=9.246e-11;dhess=1.007e-9
 dw=2*dz+2*(P*dp+A*da)/wl**2;dd=(S+C+2*M)*dhess
 dq=w*dhess/rt+Q*dw/(2*W);gplus=2*P*detW/cm;g=u+gplus
 dg=2*(dp*detW/cm+P*dd/(W*cm))+gplus*(dw/W+dhess/cm)
 ell=2*(P*M+A*C)/W;de=2*(dp*M+da*C+(P+A)*dhess)/W+ell*dw/W
 wv=qh*dw/(2*wl**2*W*rt)+3*dd/(W*rt)+4.5*detW*dw/(W*rt)
 b=j/(2*q)+g
 vn=(dq*b*b+2*Q*b*dg)/(8*math.sqrt(q))+w**3*wv/(2*math.sqrt(q))+math.sqrt(qh)*(2*ell*de+ell**2*dq/Qlo)/(8*Qlo)
 acc=acc+Ball(vn*(1+1e-10))*(Ball(r['r'])-Ball(r['l']))
assert ratio>2.0043 and jcap<2.272
h=1/256;a=h;eps=1/1024;ell=7/32;t=h*a;T=h*(a+4*ell+eps)
c=1.952;j=2.275;start=[h*v for v in [a,a+ell,a+3*ell,a+4*ell]];jump=[1,2,2,1]
I=lambda p:t**(1-p)/((p-1)*c**p) if p>1 else 2*math.sqrt(T/c)
def J(p,l):
    return sum(v**l/(c*b)**p for b,v in zip(start,jump))*(5.91/(h*eps) if l==2 else 1)
out=[]
for m,x in [(3,4.346666e-7),(7,7.301401e-7),('entire rectangle',1e-6)]:
    c=1.933 if isinstance(m,str) else 1.952
    assert 2.-x/t>c
    # All of these bounds apply after the very small complete quintic perturbation, before the compact shell is switched on.
    wmin=1.59065;wmax=1.593;v0=2.319474*h*h*ell*ell*x;p0=2.319474*h*ell*x;aa0=.788363*h*h*ell*ell*x
    a20=3.131725*h*h*ell*ell*x;g0=h*h*ell*ell*x;g1=h*ell*x
    dc=(1+3*g0)*(a20+g1*2.10+.40*p0+g1*p0)/wmin**2+3*g0*2.09
    dw=2*v0+(1+3*g0)*(2*2.10*p0+p0*p0+2*.235*aa0+aa0*aa0)/wmin**2+3*g0*(2.10**2+.235**2)/wmin**2
    dq=wmax/math.sqrt(.6309)*(dc+1.09*(2*g0+dw/(2*.6309)))*(1+1e-9)
    assert dq/32<1e-8 and wmax*1.09/math.sqrt(.6309)<2.20
    # The endpoint curvature-slope change is supported at precisely the four disjoint smoothed boundary jumps.
    cross=2*j*x*J(2.5,1)+x*x*J(2.5,2)
    principal=1e-8*(j*j*I(2.5)+cross)+(2.20/32)*(cross+2.5*j*j*x*I(3.5))
    lower=2*(j*I(1.5)+x*J(1.5,1))+10*I(.5)+8*T*.1
    out.append(dict(m=m,absoluteParameter=x,maxCoefficientChange=dq/32,principal=principal/9.424777960769375,other=lower/9.424777960769375,broadFullChange=(principal+lower)/9.424777960769375*(1+2e-10)))
print(json.dumps(dict(gridCells=7594,wideIntersectedCells=N,broadLowerCurvaturePerInwardDistance=ratio*(1-1e-11),broadUpperSlope=jcap*(1+1e-11),fixedMetricFifthOrderTrialMiddle=hi(acc)/9.424777960769375*(1+1e-10),profiles=out),indent=2))
