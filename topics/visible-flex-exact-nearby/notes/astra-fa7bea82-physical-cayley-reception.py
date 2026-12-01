"""Directed reassembly of the R279 normalization on the true R278 waist."""
from pathlib import Path
from hashlib import sha256
import json
import sys
from fractions import Fraction as F
from flint import arb
here=Path(__file__).resolve()
source=here.with_name('astra-fa7bea82-physical-cayley-shear.py')
raw=source.read_bytes()
assert sha256(raw).hexdigest()=='89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6'
# Reuse the short-shear coefficient formulas only. No former gap scan.
exec(compile(raw[:raw.index(b'cuts = [97,')],str(source),'exec'))
gap_raw=Path(sys.argv[2]).read_bytes()
assert sha256(gap_raw).hexdigest()=='2a457577aa77a29337659f693b7bd212293b07ff4a481653a45d82237c7ce4aa'
gap=json.loads(gap_raw)
def q(s): return exact(s)
def mx(*x): return arb(max(arb(v).upper() for v in x))
g=q('1.275676'); g2=q('.000593962'); gamma=q('.032955845')
n1gamma=q('93.262720')/arb(388)**q(F(1,3))
scale=(1+(nu/388)**2).sqrt()
ratio=mx(1+scale*n1gamma/32,1+scale*q('20073.512')/(4*2241)*g)
ratio_n=mx(arb(1)/388+scale*gamma/32,arb(1)/(4*2241)+scale*q('20073.512')/(4*2241)**2*g)
gamma_G=mx(n1gamma/32,q('20073.512')/(4*2241)*g)
for j in gap['above_1_over_32_to_2240']:
    n=arb(4*j)
    t=nu/n
    s,cx=(pi*j*rho+t.atan()-pi/4).sin_cos()
    shear=signed_shear(j)
    divisor=s+shear*cx
    assert abs(divisor)>0
    d=abs(s/divisor)
    ratio=mx(ratio,d)
    ratio_n=mx(ratio_n,d/n)
    gamma_G=mx(gamma_G,abs(shear)/((1+t*t).sqrt()*abs(divisor)))
L=2**20
ratio_H=1+(1+(nu/(4*L))**2).sqrt()*q('47.341')/(4*L)*g
ratio_inv=1+scale*n1gamma*q('1.28')
right=q('1.11')*g*(1+q('.839')/388)
r1=right/(1-q('.153033')/4096)
rm=q('.9749')
r2=(g2*(1/rm**q('1.5')+q('.162')/(388*rm**q('2.5')))+g*q('1.013')*q('.839')/388**2
    +g*q('.000053')/388*(1+q('.839')/4))/(1-(1+q(192)/1024)*q('.153033')/4096)
first=(q(1)/q('.96521').sqrt()*(q('47.675133')+q('166.360423'))+q('.000000004255'))*r2*(1+gamma**2).sqrt()/q('1.025')
third=q('1.007859')*(q('159.175153')/(2*q('1.025')))*r1*(1/(4*2**28*q('.96521').sqrt())+
            q('1.03604').sqrt()*q('40.081294')/(4*2**28)**2)
# R252's five individual coordinate bounds with the changed true input.
mm=(q('1.335')*ratio_n+q('.00024')*g+(q('1.08')/192+q('.008')/4)*q('.839')*g
    +37*q('1.08')*g2+q(37)/388*(90*g2+q('.023')*g/(4*arb(96).sqrt()))+q('.017710')*right)
hm=q('.00004')*ratio # old M -> H, right multiplication by the diagonal ratio
mh=q('.0018')*ratio_H
hh=q('.000052')*ratio_H
coordinate=(mm*mm+mh*mh+hm*hm+hh*hh).sqrt()
s,qci,xf=q('1.013'),q('1.08'),q('.153033')
# R281 Phi-density correction in true frequency order.
Fphys=mx(q('1.0251'),1/rm)*xf
prim=mx(0,n1gamma*r2)
tf=s*q('.000733252')*xf*r1
opposite=q('.022765')*prim
a_part=s*gamma*q('1.11')*q('.839')*g
Rwrong=q('1.11')*q('.08')*s
Zwrong=Rwrong*q('.431')*q('1.11')
wrong=2*s*gamma*Zwrong*g
pprime=q('.0251')
h=q('.081555')/(q('.984466')**3*388)
coeff=(qci+Fphys)*(s+pprime)*prim + h*q('40.081294')*prim
remainder=(1+q(37)/388)*(tf+opposite+a_part+wrong)+coeff
lift_factor=(1+q(37)/388)*s
print(json.dumps({k:upper(v) for k,v in dict(ratio=ratio,ratio_inv=ratio_inv,
 ratio_over_n=ratio_n,ratio_H=ratio_H,gamma_G=gamma_G,n_gamma=n1gamma,
 right_Hminus1=right,r1=r1,r2=r2,first=first,third=third,mm=mm,hm=hm,mh=mh,hh=hh,coordinate=coordinate,
 primitive_sheared=prim,tf=tf,opposite=opposite,a_part=a_part,wrong=wrong,coefficient_and_means=coeff,
 lift_remainder=remainder,lift_multiplier=lift_factor,
 total_except_commutator=coordinate+first+third+remainder).items()},
 sort_keys=True,separators=(',',':')))
