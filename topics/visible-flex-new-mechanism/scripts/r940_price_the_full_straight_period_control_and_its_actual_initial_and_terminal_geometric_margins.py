"""Scalar directed bounds for the new genuine periodic-cylinder family."""
import json
from pathlib import Path
from flint import arb,ctx
ctx.prec=128
a=arb
tree=json.loads(Path('real-straight-period-control.json').read_text())
assert tree['unresolved']==0 and tree['passed']>0
S=tree['dyadic_unit']
assert tree['upper_conductivity_coefficient']*100<=275*S
assert -3*S<=tree['lower_area_coefficient']<=tree['upper_area_coefficient']<=3*S
pi=a.pi();R=a(1003)/1000;beta=a(48)/1000;q=beta.sin();L=2*pi*(a(3035)/1000)
B=a(2148)/1000;side=a(36)/100;end=a(1)/10000;dip=a(1)/10000;eps=a(3)/100000
r0=a(1012)/1000;mor=a(1);I=a(1)
for i in range(1,385):mor*=a(2*i-1)/(2*i)
for i in range(3,770,2):I*=a(i-1)/i
amplitude=(a(3035)/1000-r0)/mor;X=r0+amplitude/769;Y=r0+amplitude*I
slope=4*pi*eps/side
seglo=2*(side+B*pi+end+dip);seghi=2*(side*(1+slope**2).sqrt()+B*pi+end+dip)
Alow=L*seglo;Aup=L*seghi;energy0=seghi/L
f=1+a(275)/100*q**2;gap=a(1)/10000
Pmax=(L-2*pi*R)*(1+q).sqrt()+2*pi*R
l0=L/2*((f-1)*energy0+gap)
lall=Pmax/2*((f-1/f)*energy0+gap)
# At matched tangent angle, each extra bend length dip is within dip/(2B) of the y axis.
Dbase=a(9903370)/1000000+dip+2*dip**2/B
Dupper=Dbase+l0
inner=a(21201)/10000;outer=a(40);core=(inner-(X-R))*beta.cos()**2
assert (outer-(X-R))*beta.cos()**2>core and core>2*R
den=1+3*q**2+2*Pmax*lall/Alow
smin=1/den.sqrt();smax=((1+2*L*l0/Alow)/(1-3*q**2)).sqrt()
gaps=[R*((1+2*L*z/Aup)/den).sqrt()-(Dbase+z)/10 for z in (0,l0)]
marked=Y-smax*X
xc=B+side/2-a(3)/10000
terminal=2*smin*(R+((xc+(Y-R)*q)**2+((Y-R)*beta.cos())**2).sqrt())
assert all(v>a(1)/1000 for v in gaps)
assert marked>3*Dupper/10 and terminal>Dupper
report={k:str(v) for k,v in dict(initial_area_lower=Alow,initial_area_upper=Aup,
    initial_period_resistance_upper=energy0,Pmax=Pmax,initial_insert_upper=l0,whole_insert_upper=lall,
    core_exterior_radius=core,scale_lower=smin,scale_upper=smax,initial_diameter_upper=Dupper,
    reach_minus_initial_diameter_over_ten_lower=min(v.lower() for v in gaps),marked_lower=marked,
    marked_margin_lower=marked-3*Dupper/10,terminal_diameter_lower=terminal,image_distance_lower=(terminal-Dupper)/2).items()}
print('DIRECTED_EXACTLY_CONFORMAL_WHOLE_TORUS',json.dumps(report),flush=True)
Path('physical-cylinders-global-margins.json').write_text(json.dumps(report,indent=2)+'\n')
