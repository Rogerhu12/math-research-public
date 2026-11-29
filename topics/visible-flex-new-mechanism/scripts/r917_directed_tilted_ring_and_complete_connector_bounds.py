"""Directed bounds on the two Enneper components and their partners for the R917 material."""
from fractions import Fraction as Q
from r871_enneper_interval_equations import DEN,val
from r902_registered_two_ramp_meridian_and_exact_primitive import SIGMA,ZT
from r906_equatorial_stationary_shell_and_all_hard_jets import RB,RIM,ROUNDING,STATIC_RADIUS,MARK_HEIGHT,DROP,BELT
from r910_directed_core_cone_and_stationary_clearance import lo,hi,upper_root,lower_root,TAU
from r917_tilted_annulus_and_exact_three_connector_material import (
    T,RM,RP,SCALE,HEIGHT,COS,SIN,ELL,L1,L2,SHIFT,WIDTH,ID)


def angle_comparison(angle):
    # The cosine series decreases from its quadratic term on this interval.
    term = Q(1)
    even_sum = term
    for j in range(1,11):
        term *= -angle*angle / ((2*j-1)*(2*j))
        even_sum += term
    return even_sum + term*(-angle*angle)/(21*22), even_sum


def tangent_budget(radius):
    r0,r1=lo(radius),hi(radius)
    def hard_y(r):return r-r**3/3
    def inner_heading(r):return (5*(1-r*r)-24*r)/(13*(1+r*r))
    far_y=SCALE*hard_y(RM)
    far_z=HEIGHT-COS*SCALE*RM**2
    # Each hard expression is monotone on the bracket, with r<1.
    dy=(far_y-hard_y(r1),far_y-hard_y(r0))
    dz=(far_z+r0*r0,far_z+r1*r1)
    heading=(inner_heading(r1),inner_heading(r0))
    far_heading=(5*(1-RM**2)-24*COS*RM)/(13*(1+RM**2))
    proj=[(5*y+12*z)/13 for y,z in zip(dy,dz,strict=True)]
    angles=[(Q(244,100),Q(250,100)),(Q(120,100),Q(126,100))]
    sine=[]
    for (a,b),(l,h) in zip(angles,[heading,(far_heading,far_heading)],strict=True):
        if not angle_comparison(a)[0]>h or not angle_comparison(b)[1]<l or l*h<0:
            raise ArithmeticError('endpoint tangent angle interval is unresolved')
        sine.append([lower_root(1-max(l*l,h*h)),upper_root(1-min(l*l,h*h))])
    lower=proj[0]+TAU*sum(a-h for (a,b),(l,h) in zip(angles,sine,strict=True))
    upper=proj[1]+TAU*sum(b-l for (a,b),(l,h) in zip(angles,sine,strict=True))
    prior=Q(43,40)
    near_lower=lower-2*Q(375,10**6)-4*TAU*Q(15,1000)
    allowed_middle=upper_root(1+Q(1,10**6))*(prior+Q(1,25))-Q(1,25)
    if not (2*TAU*Q(22,7)<prior and lower>Q(109,100) and near_lower>allowed_middle and upper<Q(115,100)<L1):
        raise ArithmeticError('unresolved endpoint test for the two registered materials')
    def interval(pair):return list(map(str,pair))
    return dict(material=ID,marked_angle='pi/2',direction=['0','5/13','12/13'],
                radius=str(TAU),delta_y=interval(dy),delta_z=interval(dz),projection=interval(proj),
                start_tangent=interval(heading),end_tangent=str(far_heading),
                angle_brackets=[interval(box) for box in angles],sine_brackets=[interval(box) for box in sine],
                necessary_length=interval((lower,upper)),old_arclength=str(prior),new_arclength=str(L1),
                old_near_metric_middle_lower=str(near_lower),old_near_metric_middle_upper=str(allowed_middle),
                near_metric_requires='the two specified open Enneper patches and uniform relative Gram tolerance 1e-6',
                new_direction_test='this necessity is consistent with the longer endpoint data',
                proves_connector=False)


def certify(law):
    d0=law.d0
    cut=val(ZT)+SIGMA*law.deep.total+law.turn.J
    e=Q(108,1000);pi=Q(22,7)
    if not Q(1198,1000)<lo(d0)<=hi(d0)<Q(1213,1000) or not Q(-342,1000)<lo(cut)<=hi(cut)<Q(-31399,100000):
        raise ArithmeticError('unexpected original turn placement')
    rot_err=SCALE*(RP**3/3+(1-COS)*(RP+RP**3/3)+SIN*RP**2)
    vert_err=SCALE*(SIN*(RP+RP**3/3)+COS*RP**2)
    rmin=SCALE*RM-rot_err;rmax=SCALE*RP+rot_err;zmin=HEIGHT-vert_err;zmax=HEIGHT+vert_err
    rc=hi(law.r);core_radius=Q(897,1000)
    chord1=upper_root((SCALE*RM-T+rc**3/3+rot_err)**2+(zmax+rc**2)**2)
    vmin,vmax=Q(537,1000),Q(769,1000)
    shift_xy=hi(d0)*pi*e/4
    theta_diff=max(abs(SCALE*RP-lo(d0)),abs(SCALE*RP-hi(d0)))
    chord2=upper_root((theta_diff+rot_err+shift_xy+Q(846,1000)*WIDTH)**2+
                     (zmax-lo(cut)-vmin*WIDTH/upper_root(1+Q(4,10)**2))**2)
    rim=Q(RB)+SHIFT
    chord3=upper_root((rim-lo(d0)+shift_xy)**2+(hi(cut)-Q(ZT))**2)
    S,c,h,drop=map(Q,(STATIC_RADIUS,ROUNDING,BELT,DROP))
    sr=Q(RIM)+SHIFT+S+2*c+drop*h/(2*lower_root(1-h*h))
    zbot=Q(ZT)-2*S-c*pi-drop-Q(MARK_HEIGHT)
    zr=Q(ZT)-zbot
    cnr=hi(d0)+shift_xy+Q(846,1000)*WIDTH
    cnz=hi(cut)+vmax*WIDTH
    c0=Q(1000001,1000000)
    n1=upper_root(rmax**2+zmax**2);n2=upper_root(cnr**2+lo(cut)**2)
    nr=upper_root(rim**2+Q(ZT)**2);n3=upper_root((hi(d0)+shift_xy)**2+lo(cut)**2)
    L3=Q(41,100)
    active_norm=max(core_radius,n1,n2,nr,(core_radius+n1+c0*L1)/2,
                    (n1+n2+c0*L2)/2,(n3+nr+c0*L3)/2)
    d1=upper_root((sr+core_radius)**2+(rc**2-zbot)**2)
    d2=upper_root((sr+rmax)**2+(zmax-zbot)**2)
    d3=upper_root((sr+cnr)**2+(cnz-zbot)**2)
    d4=upper_root((sr+rim)**2+zr**2)
    diameter=max(2*active_norm,upper_root(4*sr**2+zr**2),d1,d2,d3,d4,
                 (d1+d2+c0*L1)/2,(d2+d3+c0*L2)/2,(d3+d4+c0*L3)/2)
    low=min(-rc**2,zmin,lo(cut),Q(ZT),(-rc**2+zmin-c0*L1)/2,
            (zmin+lo(cut)-c0*L2)/2,(lo(cut)+Q(ZT)-c0*L3)/2)
    bottom_high=Q(ZT)-2*S-c*Q(203,100)-drop
    slacks=dict(first_chord=L1-chord1,second_chord=L2-chord2,outgoing_chord=Q(2,5)-chord3,
          core_ring=rmin-core_radius-2*TAU,ring_cone=zmin-cnz-2*TAU,
          ring_static=zmin-Q(ZT)-2*TAU,ring_circular_turn=zmin-hi(cut)-2*TAU,
          ring_self=SCALE*(1-RP**2)**2-2*TAU*(1+4*RP**2/3),
          ring_radial_heading=Q(7,1000)-(RP**2+(1-COS)*(1+RP**2)+2*SIN*RP),
          early_radius_controls=min(Q(v.lo,DEN) for piece in law.bridges for v in piece[0])-Q(708,1000),
          diameter=Q(399,100)-diameter,relative_reach=TAU-Q(3,100)*diameter,
          bottom_above_point94=low-bottom_high-Q(94,100))
    if min(slacks.values())<=0:raise ArithmeticError(str({k:str(v) for k,v in slacks.items() if v<=0}))
    return dict(material=ID,physical_cut_height=cut.pack(),physical_cut_radius=d0.pack(),
          endpoint_tangent_budget=tangent_budget(law.r),actual_ring_arclength=str(ELL),radii=list(map(str,(rmin,rmax))),heights=list(map(str,(zmin,zmax))),
          required_connector_chord_upper=list(map(str,(chord1,chord2,chord3))),
          two_positive_endpoint_amplitude_intervals=[['3/40','9/100'],['11/100','1/8']],
          strict_slacks={k:str(v) for k,v in slacks.items()},
          conditional_diameter_upper=str(diameter),conditional_active_floor=str(low),
          diameter_premise='the complete moving material satisfies the 1e-6 uniform relative Gram bound',
          registered_Euclidean_image_distinction='conditional on exact embedded full-insertion worlds with both distinct endpoint amplitudes',
          geometric_scope='two complete Enneper components, their named partners, prescribed log cone and circular outgoing reference',
          missing='three complete connector Gram fields and their unspecified mixed normal pairs',complete_closed_shell=False)
