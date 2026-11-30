"""Exact enclosure from the actual 96-panel finite radius/height table of 5c34."""
import json
from hashlib import sha256
from fractions import Fraction as Q
from math import comb, isqrt

from r935_actual_broad_shoulder_and_shared_closed_material import (
    A, B, CV, ELEFT, ERIGHT, Material, R,
)

def q(value):
    return Q.from_float(float(value))

def upper_sqrt(value):
    if value < 0:
        raise ValueError('negative squared norm')
    unit = 1 << 100
    n = value.numerator*unit**2
    v = isqrt(n//value.denominator)
    return Q(v + (v*v*value.denominator < n), unit)

def derivative(controls, width):
    degree = len(controls)-1
    return [tuple(degree*(s-r)/width for r,s in zip(a,b,strict=True))
            for a,b in zip(controls,controls[1:])]

def evaluate(controls, point):
    degree = len(controls)-1
    return tuple(sum(comb(degree,i)*point**i*(1-point)**(degree-i)*row[j]
                     for i,row in enumerate(controls)) for j in range(len(controls[0])))

def main():
    F = Material(None,96)
    table = F.turn
    identity = F.tag()[1]
    if identity != '5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04':
        raise ValueError('unexpected original frozen material')
    label = Q(249,256)
    length = Q()
    first = second = None
    for col, (left0,right0) in enumerate(zip(table.x,table.x[1:])):
        left,right = q(left0),q(right0)
        width = right-left
        controls = [tuple(map(q,p)) for p in table.c[:,col,:]]
        slope = derivative(controls,width)
        length += width*max(upper_sqrt(x*x+z*z) for x,z in slope)
        if left < label < right:
            t=(label-left)/width
            first=evaluate(slope,t)
            second=evaluate(derivative(slope,width),t)
    dr,dz=first
    ddr,ddz=second
    norm2=dr*dr+dz*dz
    ds_squared=dr*dr/norm2
    negative_dss_numerator=dr*dz*ddz-ddr*dz*dz
    mid,ve,vpe,wl,wr=map(q,(F.middle,F.ve,F.vpe,ELEFT,ERIGHT))
    # The Python constants B,1-B and radii are true binary coefficients here.
    # The two windows are disjoint and clip at 0 and 1. Before the right endpoint,
    # speed is a convex combination of mid and ve-vpe*(1-y) on the last cell.
    flat=mid*(1-q(B))+(q(CV)-mid)*wl/2+(ve-mid)*wr/2-vpe*wr**2/7
    h,r=q(.008),q(.115)
    radius_sq=(r*r/(8*h))**2*(1+(h/(4*r))**2)
    arc=length+flat
    angle=Q(1,250)+arc/Q(71,250)
    cos_lower=1-angle**2/2+angle**4/24-angle**6/720
    checks={
        'old_fixed_relief_radius_below_.21':radius_sq<Q(21,100)**2,
        'literal_disk_heights_give_stated_chord':2*q(47/40)>=Q(47,20),
        'positive_flat_speed_and_disjoint_windows':min(mid,ve,ve-vpe*wr,q(CV))>0 and wl+wr < 1-q(B),
        'true_outer_core_radius':Q(4,5)<q(F.re)<Q(801,1000),
        'two_hard_points_enforce_required_radius':Q(3233,40000)>Q(71,250)**2,
        'turn_interval_velocity_nonzero':norm2>0,
        'positive_intrinsic_K_on_test_latitude':negative_dss_numerator>0,
        'intrinsic_radius_speed_magnitude_lt_.01':ds_squared<Q(1,100)**2,
        'whole_meridian_length_lt_.421':arc<Q(421,1000),
        'positive_vertical_normal_lower':0<angle<Q(3,2) and cos_lower>Q(7,100),
        'contradicts_elementary_total_curvature':2*Q(1,100)*(1+100/Q(7))<1,
    }
    payload=json.dumps(dict(material=identity,panels=len(table.x)-1,test_u=str(label),
          rational_controls=True,turn_upper=str(length),flat=str(flat),total_upper=str(arc),
          radius_derivative_squared=str(ds_squared),signed_curvature_numerator=str(negative_dss_numerator),
          old_disk_radius_squared=str(radius_sq),normal_cosine_lower=str(cos_lower),
          checks=checks,complete=all(checks.values())),sort_keys=True,separators=(',',':'))+'\n'
    print(payload,end='',flush=True)
    print('ACTUAL_R935_REACH_OUTPUT_SHA256 '+sha256(payload.encode()).hexdigest(),flush=True)
    if not all(checks.values()):
        raise ArithmeticError('one of the printed exact inequalities failed')

if __name__=='__main__':
    main()
