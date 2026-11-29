"""Directed checks of the R910 held disk, complete cone, exterior and wider marked shell."""
from fractions import Fraction as Q
from r871_enneper_interval_equations import val,DEN
from r902_registered_two_ramp_meridian_and_exact_primitive import SIGMA,ZT,C,point_trig,bounds
from r906_equatorial_stationary_shell_and_all_hard_jets import RB,RIM,ROUNDING,STATIC_RADIUS,MARK_HEIGHT,DROP,BELT
from r910_fixed_short_cone_and_complete_active_metric import SHIFT,WIDTH,T,INNER,TOTAL

TAU=Q(3,25)


def lo(x):return Q(val(x).lo,DEN)
def hi(x):return Q(val(x).hi,DEN)
def lower_root(x):return lo(val(x).sqrt())
def upper_root(x):return hi(val(x).sqrt())


def certify(law):
    source=law.turn
    z=val(ZT)+SIGMA*law.deep.total+source.J
    d0=law.d0
    if not Q(898,1000)<lo(source.d0)<=hi(source.d0)<Q(913,1000):
        raise ValueError('changed turn')
    if not Q(-342,1000)<lo(z)<=hi(z)<Q(-31399,100000):
        raise ValueError('changed physical placement')
    pi=Q(22,7)
    err=Q(108,1000)
    vl,vh=Q(537,1000),Q(769,1000)
    old_rlo=lo(source.d0)-Q(78,1000)-TAU*vh
    old_rhi=hi(source.d0)+Q(78,1000)-TAU*vl+TAU*vh*err
    old_zlo=lo(z)+TAU*lower_root(1-vh*vh)
    old_zhi=hi(z)+TAU*upper_root(1-vl*vl)
    if old_zhi>=0:raise ValueError('the old test requires negative center heights')
    rho=Q(37,50)
    rho0=lower_root((rho+rho**3/3)**2-Q(4,3)*old_zlo**2)
    rho1=upper_root((rho+rho**3/3)**2-Q(4,3)*old_zhi**2)
    old_violation=TAU-max(old_rhi-rho0,rho1-old_rlo)
    er=Q(96,100);ez=Q(28,100)
    support=Q(897,1000)*upper_root(er**2+Q(3,4)*ez**2)
    gain=lower_root(1-vh**2)*lo(point_trig(Q(32,1000))[0])*lo(point_trig(Q(152,1000))[0])-Q(32,1000)
    cone_support=er*lo(d0)*(1-pi*err/4)-ez*hi(z)-support
    turn_support=er*(lo(d0)-Q(68,1000))-ez*hi(z)-support
    c_floor=min(lo(d0)-Q(5,100)*Q(739,1000),lo(d0)-Q(3,10)*Q(2157,1000))
    kmax=Q(904,1000)*(1+Q(4,10)**2)/c_floor
    graph_hessian=kmax*(1+Q(1205,1000)**2)*upper_root(1+Q(1205,1000)**2)
    maxr=hi(law.r)
    disk_chord=1-(2*maxr)**2/12
    # Only true disks with smaller rho occur in the interior. Their cubic
    # coefficient 2*rho/(3*(1+rho**2)) increases for 0<=rho<=maxr<1.
    disk_normal=1+Q(4,3)*maxr**2/(1+maxr**2)
    horizontal=hi(d0)-T+maxr**3/3+hi(d0)*pi*err/4+Q(846,1000)*WIDTH
    vertical=maxr**2-lo(z)-vl*WIDTH/upper_root(1+Q(4,10)**2)
    upper_rim=Q(RB)+SHIFT
    outer_h=upper_rim-lo(d0)+hi(d0)*pi*err/4
    outer_v=hi(z)-Q(ZT)
    ell=TOTAL+Q(1,100)
    ri=Q(RIM)+SHIFT
    S,c,h,drop=map(Q,(STATIC_RADIUS,ROUNDING,BELT,DROP))
    max_static_r=ri+S+2*c+drop*h/(2*lower_root(1-h*h))
    bottom_lo=Q(ZT)-2*S-c*pi-drop-Q(MARK_HEIGHT)
    height=Q(ZT)-bottom_lo
    M=Q(57,64)
    c0=Q(1000001,1000000)
    core_static=upper_root(max_static_r**2+bottom_lo**2+M**2+
                2*M*upper_root(max_static_r**2+Q(3,4)*bottom_lo**2))
    rim_static=upper_root((upper_rim+max_static_r)**2+height**2)
    D=max(2*M,c0*ell+M+upper_rim,upper_root(4*max_static_r**2+height**2),
          core_static,(c0*ell+core_static+rim_static)/2)
    floor_z=(-Q(9,16)+Q(ZT)-c0*ell)/2
    margins=dict(
        old_placed_circle_penetration=old_violation,angular_homotopy=old_rlo,
        true_core_and_log_cone=cone_support-2*TAU,true_core_and_circular_outgoing=turn_support-2*TAU,
        support_radial_gain=gain-Q(59,100),
        support_nondecreasing=er*gain-ez*vh,actual_cone_and_stationary=lo(z)-Q(ZT)-2*TAU,
        graph_extension=Q(3,10)*Q(83,100)-2*TAU,normal_curvature_graph=1-TAU*graph_hessian,
        actual_Enneper_self=disk_chord**2-2*TAU*disk_normal,
        hard_disk_and_all_static_side=upper_rim-Q(897,1000)-2*TAU,
        inner_registered_length=INNER-upper_root(horizontal**2+vertical**2),
        outer_registered_length=Q(2,5)-upper_root(outer_h**2+outer_v**2),
        all_marked_bottom_under_uniform_Gram=floor_z-(Q(ZT)-2*S-c*Q(203,100)-drop)-2*TAU,
        complete_conditional_diameter=Q(3987,1000)-D,conditional_radius_to_diameter=TAU-Q(3,100)*D)
    if any(x<=0 for x in margins.values()):
        raise ArithmeticError('nonpositive R910 margin '+str({k:str(v) for k,v in margins.items() if v<=0}))
    return dict(physical_source_cut_radius=d0.pack(),physical_source_height=z.pack(),
        all_strict_slacks={k:str(x) for k,x in margins.items()},
        true_inner_chord_upper=str(upper_root(horizontal**2+vertical**2)),
        true_outer_chord_upper=str(upper_root(outer_h**2+outer_v**2)),
        old_circle_center_radial_interval=list(map(str,(old_rlo,old_rhi))),
        old_circle_center_vertical_interval=list(map(str,(old_zlo,old_zhi))),
        true_graph_Hessian_upper=str(graph_hessian),conditional_diameter_upper=str(D),
        diameter_premise='all moving points satisfy the true relative Gram bound 1e-6',
        eligible_pieces='held core, full log cone and its stated partners; full circular outgoing and stationary reference',
        both_completed_connectors_and_family_still_required=True,complete_closed_shell=False)
