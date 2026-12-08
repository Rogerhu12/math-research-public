"""Rational prices for the genuine d1 source relative to the signed material reference."""
from fractions import Fraction as F
q=lambda s:F(str(s))
A,A1,A2=map(q,('2.32','.789','3.132'));d1=q(7)/2048;d=d1*d1
T=q('.12');xi=q('1.7e-7');t=q('2.431e-11');s=q('1.346e-13');gamma=q('3.1e-12');gu=q('6.1e-10');g2=q('1.84e-7')
v,p,a,u,w,iw=map(q,('2.22','2.2','.20','.391','1.62','.637'))
C,M,X,K=map(q,('1.20','.21','.06','.0182'));W=q('1.1');Wmax=q('4.45');J=q('.87');R=q('2.60')
dk=q('1.000001')*iw**2*g2+q('2.000001')*gamma*K
dw=2*q('1.000001')*gamma
dv=t+s+xi*d*A*T
dp=t+s+xi*d1*A*T
da=t+s+xi*d*A1*T
d2a=138*t+1062*s+xi*d*A2*T
dma=138*t+1062*s+xi*d1*A1*T
dW=2*dv+iw**2*(2*p*dp+2*a*da)+dw*iw**2*(p*p+a*a)*T
dC=dw*(1+C)*T+iw**2*(d2a+u*dp+gu*p*T)
dM=dw*M*T+iw**2*(dma+u*da+gu*a*T)
dJ=q('1.5')*J*dW/W
dZ=J*dW/2
dD=J*dC+C*dJ;dS=J*dM+M*dJ
Y=(M*M+K*Wmax)*R
dy=R*(2*M*dM+Wmax*dk*T+K*dW)+Y*R*dC
dG=J*dy+Y*dJ
dI=J*(p*dC+C*dp+a*dM+M*da)+(p*C+a*M)*dJ
dQ0=(w*w)*(J*(dy+dC+2*v*dk*T+2*K*dv)+(Y+C+2*K*v)*(dJ+J*dw*T))
dKV=w*w*(J*dk*T+K*dJ+J*K*dw*T)
w2=iw*iw
m=d*(3+6*v/W+3*A/W)+d1*p*w2*R
# The complex bound for M is 1.6 on width .005 in physical theta.
r_tau=(q('1.6')/q('.005')+u*(X+C)+K*p)*R*R
p_tau=w*w*(X+1)+u*p
a_tau=w*w*M+u*a
W_tau=2*p+2*iw**2*(p*p_tau+a*a_tau+u*(p*p+a*a))
dWang=q('7.28')/q('.005')
p_ang=a_tau
# Bounds on the complex strip, independent of the better real reciprocal.
Rang=q('4.14')/q('.005')
E=3+(6*v+3*A)/W
mt=d1*E+d*(6*p/W+(6*v+3*A)*W_tau/W**2)+p*w2*R+d1*w2*((p_tau+2*u*p)*R+p*r_tau)
ma=d*((6*a+3*A1)/W+(6*v+3*A)*dWang/W**2)+d1*w2*(p_ang*R+p*Rang)
refF=q('5.023091e-11')
P=d1*(dZ+A*dD)+d*A1*dS
B=d1*A*dS+d*A1*dG+d*A1*R*iw**2*refF
Q=d1*dI+2*d*dQ0+2*d*A*dKV+2*d*R*refF
ord=q('1.220e-15')*(m+mt+ma)
assert P<q('1.54279e-11') and B<q('1.16370e-11') and Q<q('2.47259e-11')
assert m<q('.008184') and ord<q('1.47e-14')
print('R607 pulse radial, angular, value, residual', *(float(j) for j in (P,B,Q,ord)))
