"""Certified derivative of the R539 primitive nodal matching operator on the original grid."""
from pathlib import Path
from runpy import run_path
import json
_old=run_path(str(Path(__file__).with_name('2026-12-07-e68bc6c3-R536-recentered-radial-inverses.py')))
q,rt,up,price, Q=(_old[k] for k in ('q','rt','up','price','Q'))
def current(m):
 base=price(m,q('1e-6')); n=3*m;c=rt(q(2*m+1));H=1/q(1449);R=q(['6.063011e-7','8.546685e-7'][m==7]);Y=q(['3.547e-11','3.542e-11'][m==7])
 e=q('1.0014');p0=c*R*e*H/2;y0=c*R*e*H*H/8;w=q('1.724');P=q('1.514');A=q('.514');W=q('.6313');J=q(2);D=q('3.17');G=q('20');S=q('0.777');K=q('2.478')
 d0=w*w*y0;dP=w*p0;dA=w*n*y0;dW=2*d0+2*(P*dP+A*dA)+dP*dP+dA*dA;dJ=q('4.78')*dW;hss=c*R*(1+q('1.002')*e*H/2);hst=n*(p0+q('1.002')*y0);htt=n*n*y0+q('1.002')*p0
 dD=2*htt+q('7.527')*dJ;dM=2*hst+q('1.143')*dJ;dG=2*hss+q('8.155')*dJ
 # Compare FJ; highest Hessian coefficient is the correlated D.
 dN=D*hss+G*htt+2*S*hst+2*(hss*htt+hst*hst)+2*K*dW+q('2.81e-6')*dJ
 # Old x->raw local fee
 outer=base['exterior'];inner=base['interior']; t=q('1.000008'); L=q('11.97'); Ch=q('.003438'); qout=q('1.885e-9')+q(outer['F']);qin=q('1.885e-9')+q(inner['F']);cut=q('.3878')
 field0=q(base['field'])+2/cut*(qout+qin*Ch*t*t*n)
 eta0=q(base['eta'])+((rt(L)*qout+rt(Ch)*qin)*2/cut)*(q('13.261')*w*w*P+q('1.234')*2*q('2.973')*q('8.527'))/16
 kw=q(base['kappa'])
 # surface for corrected cap vs old raw, trace of angular Hessian costs n^1.5
 sl=q('4.5e-10'); wm=q('.0097'); surf=sl*(q('.112')/wm**2*(rt(q(21))+q('5.846'))+q('.57')+q('.00069')*rt(q(n))/wm**2+q('.11')*rt(q(n**3))/wm**2)*q('1.000016')
 angular=2*c*R*e*(1+n*H)**2
 # use full elliptic integration for combined variation of potential, including its surface measure
 h0=H/q('3.14');hy=rt(1+(1+n*n)*h0*h0)
 pot=2*q('9.55')*dJ+3*(q(22)*Y*hy*c*t*(2/W+q(50)/W**2)+q(46)*h0*Y*c*t/W)
 # delta of multiplier 1/W in FJ/W; use true full L2 of y' not point sup; w cancels using support bounds 
 pot+=3*q('2.973')*q('.000031')*2*c*t*Y*(h0+q('1.514')/wm+q('.514')*n*h0/wm)/W**2
 field=field0+surf+angular+max(rt(dD*dD+2*dM*dM+dG*dG),pot)
 # metric column
 c1=q('13.261')*w;g=q('1.234');dPraw=w*dP;dAraw=w*dA
 dDg=dD*w*P+D*dPraw+dM*w*A+S*dAraw
 dGg=q('2.973')*(2*(dG+dD+2*K*(2*d0+q('2.213')*dJ))+dN*(2+3*q('2.56')/W)+q('.000061')*3*((2*d0+dW)/W+q('2.56')*dW/W**2))
 metric=eta0+rt(L)*rt((c1*dW/(2*W*q('.7945')))**2+(c1*dDg+g*dGg)**2)/16+g*q('49.1')*e*R*(1+H)*e*q('3.157')/16+q('4e-9')
 den=rt(field**2+metric**2+kw**2);old=q(['4678.08','3086.18'][m==7]);new=old/(1-old*den)
 naturalRhs=q(['4.5140e-12','4.5177e-12'][m==7])+q('3.0e-16'); interp=1+rt(q(1+n*n))*H/q('3.14'); nodes=new*interp**2;step=new*interp*naturalRhs
 assert den*old<1
 return {k:up(v,17) for k,v in locals().items() if k in ['nodes','step','naturalRhs','surf','angular','pot','field0','eta0','field','metric','den','new','dN','dGg','dDg']}
print(json.dumps([current(m) for m in (3,7)],indent=2))
