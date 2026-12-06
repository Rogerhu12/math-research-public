"""Directed material/material comparison at s=7.50 on both actual initial references.
No previous point cloud or numerical geodesic enters these inequalities.
"""
from pathlib import Path
import json,sys
from flint import arb,ctx
ctx.prec=160
q=lambda s:arb(str(s))
def error(x):return arb(0,x)
def record(x):return str(x)
def check(x): 
    if not x:raise ArithmeticError('undecided directed gate')
R=q('1.001');R0=q('1.003');R1=q('1.004');S=q('2.94');H=q('1.016')
d0=q('.004');d1=q('.003');gap=q('.010');B=q('3.42');a=q('.20');e=q('.0004');b=q('3.2198')
s=q('7.50');pi=arb.pi();lam=q('.02');theta=lam.asin();gamma=q('1.25')
# Replacing the first ramp by its ideal sharp clock affects a two-component integral
# on a set of length d0 only. Both actual and ideal integrands belong to [0,1].
rise=R0+S-R0*pi/2+error(d0);footx1=R0+error(d0);arc=R1*pi+d1
p1=gap/2;L=H+rise+arc+gap;z0=H+rise+p1-(s-S-p1-arc)
check(z0>q('1.98'));check(z0<q('2.00'))
# For the all-ramp-smoothed turn, its two small ramps contribute at most 2d;
# the omitted end intervals of the ideal circle contribute at most d.
xcore=footx1+2*R1+error(3*d1)-R
check(xcore>q('1.98'));check(xcore<q('2.027'))
D=gamma-theta;ep=q('.002')*D.sqrt();rpos=R1+ep/D;lp=R1*D+2*ep;lm=R1*(pi/2+gamma)+d1
dxp=rpos*(gamma.sin()-lam)+error(3*ep)
dzp=rpos*(theta.cos()-gamma.cos())+error(3*ep)
dxm=R1*(gamma.sin()+1)+error(3*d1)
dzm=-R1*gamma.cos()+error(3*d1)
straight=(L-lp-lm-H-lam*rise-dzp-dzm)/(1+gamma.sin())
ends=S+lp+straight+lm
check(s>S+lp+straight+d1);check(s<ends-d1)
rem=ends-s
# Between s and the end of its arc the omitted positive horizontal advance is at most rem.
foot=(S*(1-lam**2).sqrt()).union(S)
endx=foot+dxp+straight*gamma.cos()+dxm
chord=2*(endx-rem)
check(chord>q('11.80'))
# Both receiving stations are in open straight initial wall, right and left.
check(s>S+p1+arc+q('.50'));check(s<S+L-q('.50'))
hmin=(b*b-(z0-a-e/2)**2).sqrt()
check(hmin>q('2.5'));check((B*B-z0**2).sqrt()>q('2.5'))
# rho is arclength of the physical rounded upper profile, beginning at material z=0.
# For the smooth transition H on [.2,.2004], its own arclength is <.000401.
check(e*(1+(e/2)**2/(b*b-(e/2)**2)).sqrt()<q('.000401'))
vround=(B+R)*(z0/B).asin()
vcaps=a+q('.000401')+(b+R)*((z0-a-e/2)/b).asin()
# The old core projection has an increasing circular branch until x reaches 2.004.
# All remaining outer stations bound the stream above 3.38 until the vertical return.
pieces=[('1.8','1.2'),('1.5','.8'),('1.2','.4'),('.95','.2')]
domains=[]
for sx,sv in pieces:
    x=q(sx);v=q(sv);z=H+R0-((R0+R)**2-x*x).sqrt()
    vr=(B+R)*(z/B).asin()
    # As the core curve is convex, the outward parallel profile adds R times its angle.
    vc=z+R*((z-a-e/2)/b).asin() if z>a+e else z
    check(vr>v);check(vc>v);domains.append([sx,sv,record(vr),record(vc)])
def seg(x,y):return (x*x+y*y).sqrt()
tail=-q('1.2')+seg(q('2.027')-q('1.8'),q('.4'))+q('.5')+seg(q('.3'),q('.2'))+seg(q('.25'),q('.2'))+q('.95')
# Stay .02 inside the wall-to-fan edge so that an open flat strip can be preserved.
length_round=2*(q('.02')+pi*R/2+vround+tail)
length_caps=2*(q('.02')+pi*R/2+vcaps+tail)
check(length_round<q('11.55'));check(length_caps<q('11.45'))
out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
data={k:record(v) for k,v in dict(initial_station_height=z0,initial_station_core_x=xcore,initial_soft_straight=p1,
    terminal_soft_straight=straight,terminal_end_negative_arc=ends,terminal_chord_lower=chord,
    radius_b_capsule_min_h=hmin,rounded_profile_length=vround,capsule_profile_upper=vcaps,
    roof_polygon_extra_upper=tail,entire_round_initial_path_upper=length_round,entire_capsule_initial_path_upper=length_caps).items()}
data['domain_checks']=domains
print('TWO_PROPAGATED_RULINGS',json.dumps(data,separators=(',',':')),flush=True)
(out/'flat-return-ruling-path-enclosures.json').write_text(json.dumps(data,indent=2))
