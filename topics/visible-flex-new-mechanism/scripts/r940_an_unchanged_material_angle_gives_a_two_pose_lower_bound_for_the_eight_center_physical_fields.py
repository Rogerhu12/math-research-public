"""Outward arithmetic for the two exact forms left unchanged by the eight angular supports."""
import json
import sys
from pathlib import Path
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
    m,c,A,one,zero,panel,curves,report)


def metric(coefs,radial,fraction,angle):
    controls=m.derivs(coefs,radial,False)
    weights=[A(c.comb(5,i))*fraction**i*(one-fraction)**(5-i) for i in range(6)]
    entries=[sum(w*P(angle) for w,P in zip(weights,controls[j:j+6])) for j in range(0,36,6)]
    u=entries[:3];v=entries[3:]
    return sum(x*x for x in u),sum(x*y for x,y in zip(u,v)),sum(y*y for y in v)


def ratio_e(x,y):
    a,b,g=x;u,v,w=y;D=a*g-b*b
    assert D>0
    A0=u-a;B0=v-b;C0=w-g
    trace=(g*A0-2*b*B0+a*C0)/D
    det=(A0*C0-B0*B0)/D
    discr=trace**2-4*det
    assert discr>0
    root=discr.sqrt()
    dev=[(trace-root)/2,(trace+root)/2]
    assert 1+dev[0]>0
    values=[abs(z/(2+z))*1000000 for z in dev]
    return max(v.lower() for v in values),max(v.upper() for v in values)


def main():
    d.initialize(sys.argv[4])
    prior=json.loads(Path('historical-eight.json').read_text(),parse_float=str)
    assert len(prior['centers'])==8
    phi=A.pi()*2/13;other=A.pi()/2-phi
    distance=min(abs(w-a).lower() for w in (phi,other)
                 for _,angle in prior['centers'] for a in (A(angle),-A(angle),A.pi()-A(angle)))
    assert distance>A('.12267')
    # The diagonal data use the reflected original angle 9pi/26 at both clocks.
    # It belongs to panel 166, 2/13 of the way from its left edge.
    j=166;k=66;angle=-A(9)/13;radial=one/2
    prec=d.s.c.cfg['h']
    assert abs((2*j+1+angle)*prec-other)<A('1e-12')
    _,F,P,_=curves(panel(j),k,j)
    t=one/8
    T=[A(c.comb(3,i))*t**i*(one-t)**(3-i) for i in range(4)]
    X=[[sum(P[0][j][coord][l]*T[j] for j in range(4)) for l in range(6)] for coord in range(3)]
    lo,hi=ratio_e(metric(F[0],k,radial,angle),metric(X,k,radial,angle))
    ret=dict(radial_cell=k,radial='1/2',angle_panel=j,normalized_angle='-9/13',
             original_clocks=['first affine endpoint','first cubic link 1/8'],
             angular_margin=str(distance),lower_ppm=str(lo),upper_ppm=str(hi))
    report('UNMOVED_EIGHT_CENTER_TWO_POSE_METRIC',**ret)
    assert lo>A(75.)
    Path('eight-supports.json').write_text(json.dumps(ret))
if __name__=='__main__':main()
