"""Exact stationary input and diameter/clearance implications for the two R906 active materials."""
from fractions import Fraction as Q
from r871_enneper_interval_equations import val
from r906_equatorial_stationary_shell_and_all_hard_jets import STATIC_RADIUS,ROUNDING,RIM,RB,ZTOP,MARK_HEIGHT,BELT,DROP


def certify(active_length_upper):
    ell=Q(active_length_upper);S,c,ri,rb,zt,H,h,drop=map(Q,(STATIC_RADIUS,ROUNDING,RIM,RB,ZTOP,MARK_HEIGHT,BELT,DROP))
    rad=Q(3,25);M=Q(57,64);c0=Q(1000001,1000000)
    if (h,drop,S)!=(Q(1,16),Q(61,64),Q(1,8)) or not 0<ell<=Q(198,100):
        raise ValueError('different stationary body or central length hypothesis')
    def upper_root(x):
        return Q(val(x).sqrt().hi,1<<88)
    def lower_root(x):
        return Q(val(x).sqrt().lo,1<<88)
    pi_hi=Q(22,7);i_lo=Q(203,100)
    rmax=ri+S+2*c+drop*h/(2*lower_root(1-h*h))
    base_bottom_upper=zt-2*S-c*i_lo
    bottom_lo=zt-2*S-c*pi_hi-drop-H
    height=zt-bottom_lo;abz=-bottom_lo
    min_height=(-Q(9,16)+zt-c0*ell)/2
    all_bottom=min_height-(base_bottom_upper-drop)
    mixed=(c0*ell+M+upper_root(rmax*rmax+abz*abz)+upper_root((rb+rmax)**2+height*height))/2
    diameters=[2*M,c0*ell+2*M,c0*ell+M+rb,upper_root(4*rmax*rmax+height*height),
               M+upper_root(rmax*rmax+abz*abz),mixed]
    reach_case=Q(68,25)*rad-(-Q(9,16)-zt+2*S+c*pi_hi)
    slack=dict(old_hard_disk_fails_fixed_test=reach_case,all_bottom_distance_minus_two_tau=all_bottom-2*rad,
               entire_left_shoulder_height_above_three_tau=-Q(9,16)-c0*Q(43,100)-(base_bottom_upper-drop)-3*rad,
               static_rolling_radius_minus_tau=S-rad,diameter_below_390=Q(39,10)-max(diameters),
               diameter_ratio=rad-Q(3,100)*max(diameters),held_extent=Q(3,2)-max(diameters)/5,
               r902_extra_meridian_projection=lower_root(1-h*h)-h-Q(7,8))
    if any(v<=0 for v in slack.values()):raise ArithmeticError('failed directed stationary margin '+str(slack))
    return dict(static_density_extra='35*Delta/(32*h) times positive part of (1-x^2/h^2)^3',
                packed_inputs=[str(q) for q in (S,c,ri,rb,zt,H,h,drop,ell)],
                directed_slacks={k:str(v) for k,v in slack.items()},diameter_case_upper=list(map(str,diameters)),
                maximum_radius_upper=str(rmax),z_lower=str(bottom_lo),minimum_active_z_lower=str(min_height),
                minimum_active_to_whole_bottom=str(all_bottom),stationary_self_certified=True,
                whole_active_clearance_assumes_global_Gram_operator_error='1/1000000',
                general_active_side_and_self_pairs_still_required=True,whole_shell_qualified=False)
