"""Exact scalar comparisons for the double-sided hard window, plus reusable true six-jet fields."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from r940_evaluate_both_physical_two_jets_of_the_saddle_cap_and_broad_oblique_elliptic_cut_at_the_actual_static_spherical_waist import lower_angles,upper


def certified():
    q,H,r,b=map(F,('.86','1.71','.45','1.30'))
    a,cut,d,delta,r0=map(F,('.80','.59','3','.025','.50'))
    A=q*q;x0=q-q**3/3;f=2*q/(1+A);n=(1-A)/(1+A)
    zeta=2*d*cut+cut*cut-a*a
    inside=F('.58')
    exact={}
    def test(key,x):
        exact[key]=str(x)
        assert x>0,(key,x)
    test('upper_raw_ball_square',F('2.54')**2-x0**2-(H+A)**2)
    test('upper_inside_center_square',F('2.63')**2-(x0+r*f)**2-(H+A-r*n)**2)
    test('minimum_all_signed_z_minus_2r',H-A-r*n-2*r)
    test('within_upper_diameter_square',((F('4.35')-2*r)/2)**2-(q+q**3/3+r)**2-(A+r*n)**2)
    test('known_cross_hull_room',10*r-(F('2.63')+r+b))
    test('room_with_central_ball',10*r-(F('2.63')+r+F('1.4')))
    test('both_core_margins_first',a*a-inside**2-delta)
    test('both_core_margins_second',(d+cut)**2-(d+inside)**2-delta)
    test('north_hemisphere_literal',zeta-2*d*a*F('.6')-delta)
    test('turned_support_literal',zeta-2*d*a*F('.64')-delta)
    test('large_spherical_cap',a*a-cut**2-d*(d+cut)*F('.14')**2-delta)
    test('static_smooth_reach_reserve',r0-r)
    test('static_visible_bearing',b-cut-r0-F('.20'))
    mark2=4*A*A*(1-A*A/(H+inside+r0)**2)
    test('quarter_turn_rms_square',mark2-F('1.42')**2)
    test('whole_mark_angle_window',F('1.42')*(1-F('.20')**2/2)**2-3*r)
    return exact


def world_fields(out):
    u=2*np.pi*np.arange(193)/193
    p=np.linspace(np.pi/2,np.pi,67)
    low,n=lower_angles(p[:,None],u[None,:])
    np.savez_compressed(out/'lower-complete-six-jets.npz',data=np.asarray(low),normal=n,polar=p,angle=u)
    rho=np.linspace(0,.86,41)
    for i,t in enumerate((0.,.5,np.pi/2-.17,np.pi/2)):
        X,N=upper(rho[:,None],u[None,:],t)
        np.savez_compressed(out/f'upper-complete-six-jets-{i}.npz',data=np.asarray(X),normal=N,
                            material_radius=rho,material_angle=u,phase=t)
    a,theta=np.meshgrid(np.linspace(1.58,3.02,13),np.linspace(.02,6.22,49),indexing='ij')
    base,N=lower_angles(a,theta)
    h=1e-6
    plus,_=lower_angles(a+h,theta);minus,_=lower_angles(a-h,theta)
    upper_theta,_=lower_angles(a,theta+h);lower_theta,_=lower_angles(a,theta-h)
    errs=[np.max(np.abs((plus[0]-minus[0])/(2*h)-base[1])),
          np.max(np.abs((plus[1]-minus[1])/(2*h)-base[3])),
          np.max(np.abs((upper_theta[1]-lower_theta[1])/(2*h)-base[4])),
          np.max(np.abs((upper_theta[2]-lower_theta[2])/(2*h)-base[5]))]
    return [float(x) for x in errs]


if __name__=='__main__':
    out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    tests=certified()
    report={'exact_strict_margins':tests,'lower_jet_fd_max_errors':world_fields(out)}
    (out/'continuation.json').write_text(json.dumps(report,indent=2))
    print('EXACT_HARD_COMPONENTS',json.dumps(report),flush=True)
