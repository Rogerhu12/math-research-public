"""Independent scalar-free upper bound on the direct amplitude integral."""
import argparse,json,math
from pathlib import Path
from broad_amplitude_chart import Ball,lo,hi
p=argparse.ArgumentParser();p.add_argument('grid',type=Path);a=p.parse_args()
x=Ball(0.)
for line in a.grid.open():
 r=json.loads(line);q=-r['k'][1];Qmax=-r['k'][0];j=max(abs(i) for i in r['kp'])
 w=r['w'][1];wl=r['w'][0];u=max(abs(i) for i in r['u'])
 if q<=0 or wl<=.998 or w>=1.723:raise ArithmeticError('complete negative collar')
 c0,c1,c2=[max(abs(i) for i in pair) for pair in r['eta']]
 # Same locked state, global real strong-field enclosures from R496, R517, R520.
 W=.631;rt=math.sqrt(W);cm=.388;C=7.55;S=8.16;M=1.15;P=1.512*w;A=.513*w;Q=w*C/rt;Qlo=wl*cm/math.sqrt(7.01)
 gamma=1.235
 g=u+2*P*(Qmax/wl**2+2.34e-9/W)/cm
 ell=2*(P*M+A*C)/W;det=Qmax*7.01/wl**2+2.34e-9
 ca=Q/32;cb=Q*g/8;cc=Q*g*g/8+3*w**3*det/(2*W*rt);cd=w/(2*rt)+ell*ell/(8*Qlo)
 bq=2.5*ca*j*j/q**3.5+1.5*cb*j/q**2.5+.5*cc/q**1.5+.5*cd/math.sqrt(q)
 bkp=2*ca*j/q**2.5+cb/q**1.5
 dc=2*gamma*(C+1)+P*c0/wl**2;ds=2*gamma*(S+1)+P*c0/wl**2;dm=2*gamma*M+A*c0/wl**2
 ddet=C*ds+S*dc+2*M*dm
 dw=2*gamma*(P*P+A*A)/wl**2
 dq=Q*(gamma+dc/cm+dw/(2*W))
 dg=c0+2*P*ddet/(W*cm)+(g+u)*(dw/W+dc/cm)
 dell=2*(P*dm+A*dc)/W+ell*dw/W
 dca=dq/32;dcb=(dq*g+Q*dg)/8
 dcc=(dq*g*g+2*Q*g*dg)/8+3*w**3/(2*W*rt)*(ddet+det*(3*gamma+1.5*dw/W))
 dcd=w/(2*rt)*(gamma+.5*dw/W)+ell*dell/(4*Qlo)+ell*ell*dq/(8*Qlo**2)
 val=bq*c1+bkp*c2+dca*j*j/q**2.5+dcb*j/q**1.5+dcc/math.sqrt(q)+dcd*math.sqrt(Qmax)
 x=x+Ball((1+2e-12)*val)*(Ball(r['r'])-Ball(r['l']))
print(json.dumps({'absoluteBulkDirectAmplitudeMeanUpper':hi(x)/9.42477796076937,'panels':sum(1 for r in a.grid.open())}))
