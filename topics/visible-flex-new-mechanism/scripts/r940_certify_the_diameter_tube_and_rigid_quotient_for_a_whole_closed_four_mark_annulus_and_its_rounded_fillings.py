"""Directed scalar bounds for the complete four-mark ring and for its rounded closed geometric seed."""
import json
from pathlib import Path
from flint import arb,ctx

ctx.prec=160
a=arb
r0,r1,r,w=a("1.003"),a("1.004"),a("1.001"),a(".15")
d0,d1,space,S,H,L=a(".004"),a(".003"),a(".010"),a("2.94"),a("1.016"),a(".02")
pi=a.pi()
loz=r0+S-r0*pi/2-2*d0
hiz=r0+S-r0*pi/2+2*d0
hix=r0+2*d0
X=S*(1-L*L).sqrt()
delta=((X-hix)**2+((1-L)*loz)**2).sqrt()
center=((hix+r1)**2+(H+hiz+space/2)**2).sqrt()
curve_d=2*(r1+3*d1+center)
annulus_d=(curve_d**2+4*w**2).sqrt()
body_d=((curve_d-2*r)**2+4*w**2).sqrt()+2*r
lmin=H+loz+pi*r1+d1+space
c=(1-L*L).sqrt()
arc=r1*(pi/2+L.asin())+d1
u=(lmin-arc-H-L*hiz+r1*c-3*d1)/(1+L)
endwidth=2*(X+u*c+r1*(1+L)-3*d1)
literal_initial=2*w+pi*r+2*(hix+2*r1+3*d1-r)
claims=[
    ("terminal_material_four",delta,">",a("3.00")),
    ("planar_initial_diameter",curve_d,"<",a("9.94")),
    ("annulus_initial_diameter",annulus_d,"<",a("9.96")),
    ("complete_initial_diameter",body_d,"<",a("9.96")),
    ("complete_marked_margin",delta-a(".3")*body_d,">",a(".02")),
    ("complete_tube_minus_tenth_D",r-a(".1")*body_d,">",a(".005")),
    ("terminal_full_physical_width",endwidth,">",a("17.4")),
    ("literal_rounded_initial_crosscap_path",literal_initial,"<",a("7.55")),
    ("minimum_vertical_return_greater_than_zero",H-r1-3*d1,">",a("0")),
]
out={}
for key,val,op,target in claims:
    if not val.is_finite() or not (val>target if op==">" else val<target):
        raise ArithmeticError((key,val,op,target))
    out[key]=str(val)
out["closed_shape_unmarked_margin"]=str((endwidth-body_d)/2)
out["input_metric_defect_lower_for_literal_caps"]=str((endwidth/literal_initial)**2-1)
out["closure_note"]="Euclidean-g annulus is exact. The two rounded physical caps have time-dependent metrics."
Path("result").mkdir(exist_ok=True)
Path("result/directed-bounds.json").write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
