"""Outward four-foot obstruction for globally bounded ambient derivatives on the 40-span sphere."""
from pathlib import Path
import json,sys
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
    s,c,q,A,one,zero,panel,curves,report)


def dotv(x,y):
    return sum(i*j for i,j in zip(x,y))


def dist(x,y):
    diff=[a-b for a,b in zip(x,y)]
    return dotv(diff,diff).sqrt()


def foot(k,j):
    _,poses,_,_=curves(panel(j),k,j)
    out=[]
    for i in (0,35):
        jets=s.jets(poses[i],k)
        # Left angular and radial endpoints of the exact material boxes.
        xyz=[p[0](-one)*q.scale for p in jets[:3]]
        radial=[p[0](-one) for p in jets[3:6]]
        if i==0:scale=dotv(radial,radial).sqrt()
        out.append((xyz,[v/scale for v in radial]))
    return out


def moment(pair):
    (p,u),(qpt,v)=pair
    ru=dotv(u,u);rv=dotv(v,v)
    cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
    nuclear=((ru-rv)**2+4*dotv(cross,cross)).sqrt()
    return ru-rv,nuclear,dist(p,qpt)*min(ru.upper(),rv.upper()),ru+rv


def main():
    d.initialize(sys.argv[4])
    assert abs(c.cfg['mesh'][2]-A('.002'))<A('1e-12')
    assert abs(c.cfg['mesh'][4]-A('.0045'))<A('1e-12')
    zero_pose,later=list(zip(foot(2,46),foot(4,36)))
    low,nl,dl,vl=moment(zero_pose);high,nh,dh,vh=moment(later)
    contrast=high-low;nuclear=nl+nh;length=dl+dh;speed=vl+vh
    grad=A(70)/1000000;hess=A(3).sqrt()*grad
    def floor(sv,kv):
        return (contrast-(2*sv+sv**2)*nuclear-2*(one+sv)*kv*length)/((one+sv)**2*speed)
    ppm=floor(grad,hess)*1000000
    needed=(contrast-(2*grad+grad**2)*nuclear-(one+grad)**2*speed/1000000)/(2*(one+grad)*length)
    record=dict(radial_cells=[2,4],angular_panels=[46,36],true_times=[0,35],
                original_contrast=str(contrast),sum_nuclear=str(nuclear),sum_weighted_distance=str(length),
                sum_squared_speeds=str(speed),uniform_budget_floor_ppm=str(ppm),
                necessary_hessian_at_one_ppm=str(needed))
    report('FOUR_REAL_FEET_UNIFORM_HESSIAN_FLOOR',**record)
    assert ppm>A(65) and needed>hess
    Path('hessian-budget-proof.json').write_text(json.dumps(record))
if __name__=='__main__':main()
