"""Outward reprice of the original R618 response on physical element 2032."""
from decimal import Decimal as D, ROUND_CEILING, getcontext
import json

getcontext().prec=65
getcontext().rounding=ROUND_CEILING

# Directed bounds from the two-sided physical-element and radial-flux receipts.
H0,H1,H2=map(D,['2.172776e-11','5.256119e-9','3.895098e-6'])
left0,left1=map(D,['8.526424e-12','1.697671e-9'])
hlo,hhi=map(D,['.00087443495','.00087443496'])
E,B,V=map(D,['.128871','.370971','.835902'])
dA,dE=map(D,['.009505','.002036'])
e0,e1,e2,a1=map(D,['.205690','3.487990','105.110','19.156700'])
amin,gate0,gate1=map(D,['.3273962','.9390512','.9419386'])
w,iw,u,K,J,W=map(D,['1.117817','.912030','.29210','.454847','.7354','1.22'])
eta,aux=map(D,['1.85154e-12','1.826560000073e-12'])
fpeak,fintegral=map(D,['3.462970e-7','4.410227e-12'])
N=1062
fp=D('1.934144')*16*eta
fv=D('188.511489')*16*eta+66*aux
iv=w*w*J*fintegral+hhi*fv

g0=fp+E*H1+e0*H1+e1*H0
r0=N*B*H1+V*H0
U0=((left0+H0)/hlo+(2*g0+iv+hhi*r0/2)/amin)/gate0
g1=(200*fp+E*H2+(e1+2*N*dE)*H1+e0*H2+2*e1*H1+
    e2*H0+(a1+2*N*dA)*U0)
r1=N*(B*H1+dE*U0)+V*H0
U1=((left1+H1)/hlo+(2*g1+N*(iv+hhi*r1/2))/amin)/gate1

st=iw*iw*(U1+u*H1)
tt=iw*iw*(H2+u*U0)
L=2*K+3*fpeak/W
ft=eta*(2501*w*w/D('1.1')+D('.5')*D('24.2')*J*2*w*(D('1.54')*D('8.217')+D('.72')*D('1.476')))
terms=[2*E*st,B*tt,J*L*(D('1.54')*iw*U0+D('.72')*iw*H1+H0),
       iw*iw*ft,J*fpeak+iw*iw*fv,N*J*fpeak/D('.242')*iw*iw*H1]
ss=sum(terms)/amin

angles=[
    ['0','2.172776e-11','5.256119e-9','3.895098e-6'],
    ['.0009','2.209813e-11','6.614198e-9','5.237213e-6'],
    ['.00225','2.695476e-11','1.703209e-8','1.541697e-5'],
    ['.005','2.358351e-10','2.273488e-7','.000223227'],
]
rows=[]
for band in angles:
    b,h,a,aa=map(D,band)
    R=D(355)
    for j in range(1,355):
        x=6*j*b
        R+=(x.exp().next_plus()+(-x).exp().next_plus())/2
    R=R.sqrt().next_plus()
    # Bernstein also transports the two independently normalized real bounds.
    v1=min(R*iw*U0,D('1.479738e-7')*(N*b).exp().next_plus())
    v6=min(R*iw*iw*U0,D('1.349565e-7')*(N*b).exp().next_plus())
    slots=[h,v1,iw*a,R*ss,R*st,min(R*tt,iw*iw*aa+u*v6),v6,iw*iw*a]
    rows.append(dict(b=str(b),eight=list(map(str,slots)),maximum=str(max(slots))))
assert D(rows[0]['maximum'])<D('.000756')
assert D(rows[1]['maximum'])<D('.000884')
print(json.dumps(dict(U0=str(U0),U1=str(U1),physicalL2=list(map(str,[ss,st,tt])),
                      terms=list(map(str,terms)),rows=rows)))
