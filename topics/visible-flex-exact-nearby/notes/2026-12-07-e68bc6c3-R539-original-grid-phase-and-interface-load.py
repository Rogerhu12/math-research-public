"""Mean-action control of the unsplit nonlinear R539 nodal geometry and its signed interfaces."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json,runpy
q=lambda x:Q(str(x))
def rt(x):
 n=10**48
 return Q(isqrt((x.numerator*n*n+x.denominator-1)//x.denominator)+1,n)
def up(x,n=25):
 s=10**n;k=-((-x.numerator*s)//x.denominator)
 return f'{k//s}.{k%s:0{n}d}'
base=Path(__file__).parent
fee=runpy.run_path(str(base/'2026-12-07-e68bc6c3-R536-locked-particular-prices.py'))
roots=json.loads((base/'2026-12-07-e68bc6c3-R536-locked-particular-shell-receipt.json').read_text())
def evaluate(m):
 n=3*m;c=rt(q(2*m+1));T=q('1.561');H=1/q(1449);s0=H/q('3.14');st=n*s0
 un=q('.391');M=q('1.143');C=q('.3878');w=q('.9986');W=q('.6313');S=q('.7945');PP=q('1.514');wn=q('1.724')
 # Directed broad-window refinement table (the common coarse radius is below these numbers).
 R=q(['6.063011e-7','8.546685e-7'][m==7]);eu=q('1.0014');p=eu*H/2;v=eu*H*H/8
 y0=c*R*v;p0=c*R*p;dyc=c*R*(n*n*v+q('1.002')*p);dym=c*R*n*(p+q('1.002')*v)
 dP=wn*p0;dA=wn*n*y0;dW=2*(wn*wn*y0+q('1.513')*dP+q('.514')*dA)+dP*dP+dA*dA
 assert dW<q('6.1e-9') and dyc<q('1.24e-9') and dym<q('2.41e-8')
 # Whole homotopy relative to R512: phase-shell plus panel deformation.
 # Uniform-shell base: |Delta W|<4.1e-9; |Delta C|,|Delta M|<3e-9; |Delta X|<1e-6.
 # Full base |F_x|<2.8e-6; panel changes |F| by at most cofB:H+quadratic-KdeltaW.
 dWT=q('4.1e-9')+dW;dCT=q('3.1e-9')+dyc;dMT=q('3.1e-9')+dym; dXT=q('1.0e-6')+c*R*(1+q('1.002')*p)
 df=q('2.8e-6')+q('1.885e-9')+q('7.526')*c*R*(1+q('1.002')*p)+q('8.153')*dyc+2*q('1.142')*dym+c*R*(1+q('1.002')*p)*dyc+dym*dym+q('2.478')*dW
 dJ=q('4.78')*dWT;D=2*dCT+q('7.525')*dJ;mix=2*dMT+q('1.141')*dJ
 G=2*(dXT+q('1.885e-9')/q('.3879'))+q('8.153')*dJ
 V=2*(2*q('1e-6')+q('9.543')*dJ)+3*q('2.968')*df/(W*W*S)+q('1e-10')
 az=q('.1005324265')-D-2*(q('.776')+mix)*st-(20+G)*st*st-(45+V)*s0*s0
 hz=rt(1+(1+n*n)*s0*s0)
 old=q(fee['calc'](m,roots,q('1e-6'))['completeProjectedResidual'])
 yprime=hz*old/az
 b=q(['.065167','.085861'][m==7]);cross=rt(q('.01348')*b)+hz*(D+mix*(1+st)+G*st+V*s0)
 trace=1+rt(q(1+n*n))*s0
 # Reweight initial two cap surface multipliers; the extra slope primitive error is a separate quadratic.
 capShift=2*q('1.000008')*q('4.6e-9')*q('4.5e-10')
 capEnd=2*q('1.000008')*q(50000)*(q('.0184')**2*p0)**2/2
 total=trace*(old+capShift+cross*yprime+capEnd)
 # Formulas for the one-foot scalar first-jet source in Q-normalization.
 jlog=4057*(un/C+PP*wn/W)*(2*p0)
 assert jlog<q('.00009')
 Jratio=q('1.016')/((1-jlog)*q('.6902'))
 # Integrate sqrt{-k} in L2 using its true total mass u_N-u_S<.345.
 L=rt(T);mass=rt(q('.345'))
 cp=M/C+q('3.091')*q('2.105')/(w*C)
 pcoef=un*M/(w*S*C)*L+(un/(w*w*C)+PP/(w*W))*mass
 acoef=un*q('8.154')/(w*S*C)*L+PP*cp/(w*W)*mass
 zcoef=mass/W
 body=Jratio*c*yprime*(pcoef+st*acoef+s0*zcoef)
 endpoint=n*y0*(1/C+Jratio*wn/S)
 change=body+endpoint
 sx=change/q('.0064119753')
 xmax=sx+q(['4.346666e-7','7.301401e-7'][m==7])
 assert xmax<q('1e-6')
 return dict(m=m,scalarGradient=up(yprime),azLower=str((az*10**12).__floor__()),NZ=up(cross),rawFrozenCapEndError=up(capEnd),condensedResidual=up(total),jumpLog=up(jlog),oneFoot=up(change),endpoint=up(endpoint),relativeShell=up(sx),absoluteShell=up(xmax),coefficientChange=[up(x,16) for x in (D,mix,G,V)])
print(json.dumps([evaluate(3),evaluate(7)],indent=2))
