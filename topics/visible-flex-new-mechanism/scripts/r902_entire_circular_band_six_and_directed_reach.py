"""Six-jet enclosures on the complete R902 circular band in one physical cylindrical basis."""
from fractions import Fraction as Q
from r871_enneper_interval_equations import DEN,I,val,union
from r877_two_arc_and_long_negative_material import atan_small
from r879_registered_full_arclength_material import TC,RIGHT,restrict
from r879_positive_common_weight_Bernstein_clock import bound
from r902_registered_two_ramp_meridian_and_exact_primitive import (
    C,RB,SIGMA,ZT,ORIGIN,clamp,bounds,strict,span,point_trig)

PI=16*atan_small(Q(1,5))-4*atan_small(Q(1,239))
TAU=Q(3,25)
K=Q(331,50)
STATIC_CURV=Q(8)
STAT_RAD=Q(1,8)
EPS=Q.from_float(.003)


def hull_many(quantities):
    return I(min(z.lo for z in quantities),max(z.hi for z in quantities))


def speed_jet(law,t):
    old=law.old;ss=old.arc(t)
    derivatives=[]
    for a,b,row in zip(old.speed.knots[:-1],old.speed.knots[1:],old.speed.controls,strict=True):
        if a<=t<=b:
            y=(t-a)/(b-a)
            derivative=[(len(row)-1)*(v-u)/(b-a) for u,v in zip(row,row[1:])]
            derivatives.append(bound(derivative,y,y))
    mt=hull_many(derivatives)
    m=old.central_speed(t,t);v=clamp((ss-ORIGIN)/old.flat);a,b=bounds(v)
    first=bound([val(i) for i in (0,0,5,0,0)],a,b).meet(union(0,Q(15,8)))
    second=bound([val(i) for i in (0,20,-20,0)],a,b)
    # S5 is constant on the two complementary components. Its first and
    # second derivatives at either endpoint are zero, so clamping selects the same jets.
    g=val(1)+law.delta*first/old.flat
    return m*g,mt*g+law.delta*second*m.sq()/old.flat.sq()


def six(R,Z,rt,zt,rtt,ztt):
    z=val(0)
    return [[R,z,Z],[rt,z,zt],[z,R,z],[rtt,z,ztt],[z,rt,z],[-R,z,z]]


def arclength_six(law,deep,sbox):
    # Cover the intersection with the closed outgoing band. At its exact lower end,
    # the 88-bit enclosing lower bound for .43 itself is slightly smaller than .43.
    a,b=bounds(sbox)
    if a>bounds(law.length)[1] or b<ORIGIN:
        raise ValueError('circular reference is defined only on the outgoing part')
    cone_end=val(ORIGIN)+law.flat
    ce0,ce1=bounds(cone_end)
    zcut=ZT+SIGMA*deep.total
    results=[]
    if a<=ce1:
        v=union(max(a,ORIGIN),min(b,ce1));left=(cone_end-v).meet(union(0,bounds(law.flat)[1]))
        s7=val(7).sqrt()/4
        results.append(six(law.d0+Q(3,4)*left,zcut+law.J+s7*left,val(Q(-3,4)),-s7,val(0),val(0)))
    start=bounds(sbox-cone_end)
    for i,(l,r,p) in enumerate(zip(law.edges[:-1],law.edges[1:],law.pieces,strict=True)):
        lo,hi=max(l,start[0]),min(r,start[1])
        if lo>hi:continue
        u,v=(lo-l)/(r-l),(hi-l)/(r-l)
        mid=(lo+hi)/2
        R,Z,_,_,unused=law.turn_point(mid)
        pad=union(-(hi-lo)/2,(hi-lo)/2)
        theta=span(p.theta_at(v),p.theta_at(u))
        c,s=law_trig(theta)
        rate=restrict([j*p.theta[j]/(r-l) for j in range(1,len(p.theta))],u,v)
        results.append(six(R+pad,zcut+Z+pad,c,-s,-rate*s,-rate*c))
    if not results:raise ValueError('empty circular reference join enclosure')
    return [[hull_many([z[i][j] for z in results]) for j in range(3)] for i in range(6)]


def law_trig(theta):
    lo,hi=bounds(theta)
    # Monotonicity of cosine and the unique interior sine maximum over [0,pi].
    x=max(0,lo);y=min(PI.hi/Q(DEN),hi)
    cl,sl=point_trig(x);cr,sr=point_trig(y)
    ss=span(sl,sr)
    if x<=Q(PI.hi,2*DEN) and y>=Q(PI.lo,2*DEN):ss=span(ss,val(1))
    return span(cl,cr),ss


def material_six(law,deep,t):
    t=Q(t)
    if t>=TC:
        d=deep.material_jet(t);raw=six(d['radius'],d['height'],d['rt'],d['zt'],d['rtt'],d['ztt'])
        return raw,d['m'],d['radius']
    s=law.arc(t);m,mt=speed_jet(law,t)
    raw=arclength_six(law,deep,s)
    raw[3]=[m.sq()*v+mt*u for v,u in zip(raw[3],raw[1],strict=True)]
    for i in (1,4):raw[i]=[m*v for v in raw[i]]
    return raw,m,raw[0][0]


def bound_proof(law,deep):
    """Positive rational slack for each distance and curvature argument of R902."""
    pi_low=bounds(PI)[0];pi_hi=bounds(PI)[1]
    sqrt2=val(2).sqrt();sqrt7=val(7).sqrt()
    rho_min=bounds(law.cut)[0]-RIGHT
    slope_cap=bounds(deep.cap)[1]
    length_deep=SIGMA*C*bounds((val(1)+val(8*C**3).sq()).sqrt())[1]
    bturn=Q(107,200);branch=Q(57,200);aa=Q(129,50)
    c285,s285=point_trig(K*branch)
    ca,sa=point_trig(aa)
    # On [pi/2,2.58] sine decreases and cos+sin decreases.
    small=Q(875,1000)
    cpen=(Q(121,100)*EPS*(aa-pi_low/2)/bounds(sa.sqrt())[0])
    gain=(Q(915,1000)-small)*STAT_RAD*pi_low/2
    full_shell_diameter_upper=Q(390,100)
    margins={
        'moving_meridian_curvature_at_radius':1-TAU*K,
        'all_azimuth_nondecreasing_deficit':min(rho_min,RB)-TAU,
        'deep_meridian_curvature':K-slope_cap/SIGMA,
        'circumferential_curvature':K-1/rho_min,
        'covered_turn_and_all_infinite_exterior_length':Q(410,1000)-RIGHT-length_deep,
        'moving_long_distance_squared_slack':4/K**2-(bturn-pi_low/K)**2-(2*TAU)**2,
        'moving_cone_vertical_slope':bounds(sqrt7)[0]/4-Q(66,100),
        'moving_early_sine_lower':min(bounds(point_trig(bounds(law.start)[0]-K/4)[1])[0],bounds(sqrt7)[0]/4)-Q(66,100),
        'long_cross_meridian_vertical_gap':Q(66,100)*(bturn-Q(410,1000)+Q(1,4))-2*TAU,
        'all_cone_to_static':bounds(law.J)[0]-2*TAU,
        'all_moving_to_marked_bottom':2*STAT_RAD-2*TAU,
        'both_short_mixed_ordered_balls':1-STATIC_CURV*TAU,
        'far_rounded_shoulder':2*STAT_RAD*bounds(point_trig(aa/2)[1])[0]-2*TAU,
        'far_moving_endpoint':2*bounds(point_trig(K*branch/2)[1])[0]/K-2*TAU,
        'turn_length_shorter_than_pi_over_curvature':pi_low/K-RIGHT-length_deep,
        'moving_projection_minimum_integrand':bounds(c285+s285)[0]-Q(62,100),
        'moving_mean_projection':1-Q(38,100)*(1-pi_low/(2*K*branch))-Q(93,100),
        'fixed_first_turn_projection_at_upper_end':bounds(sa+1-ca)[0]-Q(915,1000)*aa,
        'fixed_sinus_lower':bounds(sa)[0]-Q(53,100),
        'fixed_last_integrand':bounds(sa+ca)[0]+Q(32,100),
        'fixed_positive_projection_after_c_rounding':gain-cpen,
        'mixed_long_meridian_distance':small*pi_low/(8*bounds(sqrt2)[1])-2*TAU,
        'total_material_length_below_1_98':Q(198,100)-bounds(law.length)[1]-length_deep,
        'conditional_three_percent_diameter':TAU-Q(3,100)*full_shell_diameter_upper,
        'incoming_trim_minimum_radial_projection':bounds(law.d0)[0]-Q(78,1000)+Q(1,8)*Q(62,100)-Q(57,64),
        'left_trim_registered_available_length':ORIGIN+bounds(law.flat)[0]-Q(1,8)-Q(1405,1000),
        'whole_cone_left_cut_strict_hard_chord_excess':bounds(law.left)[0]-Q(57,64)-ORIGIN}
    if any(v<=0 for v in margins.values()):
        raise ArithmeticError('nonpositive R902 proof slack: '+str({k:str(v) for k,v in margins.items() if v<=0}))
    return dict(strict_rational_slack={k:str(v) for k,v in margins.items()},
              whole_reference_including_all_moving_static_contacts=True,
              covered='complete circular cone, full turn, all infinite deep material and complete R893 marked static body',
              reachable_trim_uses_last_one_eighth=True,filled_inner_bridge_certified=False,
              conditional_whole_diameter_requires_uniform_relative_gram='1/1000000',
              whole_flexible_closed_shell_certified=False)
