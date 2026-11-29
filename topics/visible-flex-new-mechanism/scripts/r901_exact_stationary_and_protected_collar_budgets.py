"""Exact common stationary and forced-collar budget for the R901 physical input."""
from fractions import Fraction as Q
from math import isqrt
from r901_deeper_stationary_closure_and_actual_world_mesh import A,C,TAU,RB,RIM,ZTOP,BOTTOM,CLOSURE
from r851_marked_closed_shell import MARKS,MARK_HEIGHT


def sqrt_upper(x,bits=100):
    scale=1<<bits
    n=isqrt((x.numerator*scale*scale)//x.denominator)
    return Q(n+1,scale)


def proof():
    a,c,tau,rb,rim,zt,zf,h=map(Q.from_float,(A,C,TAU,RB,RIM,ZTOP,BOTTOM,MARK_HEIGHT))
    radial,down=Q(3,5),Q(4,5)
    collector=2*Q(355,113)*c
    vhi=zt-zf-2*a;vlo=vhi-collector
    retreat=radial/down*vhi
    edge=rim-retreat-collector
    if not (0<vlo<=vhi<Q(370001,1000000) and edge>Q(771,1000) and a>tau):
        raise ValueError('canonical stationary taper outside proved meridian bounds')
    radii=[Q.from_float(r) for x,y,r in MARKS]
    mark_outer=max(sqrt_upper(Q.from_float(x)**2+Q.from_float(y)**2)+Q.from_float(r) for x,y,r in MARKS)
    mark_second=20*h/min(radii)**2
    for i,(x,y,r) in enumerate(MARKS):
        for xx,yy,rr in MARKS[:i]:
            if ((Q.from_float(x)-Q.from_float(xx))**2+(Q.from_float(y)-Q.from_float(yy))**2
                    <=(Q.from_float(r)+Q.from_float(rr))**2):
                raise ValueError('overlapping stationary marks')
    T=Q(3,4);sqrtC=Q(57,64)
    ds=Q(3,25);upper=Q(1)+Q(1,10**6)
    forced=ds*sqrt_upper(upper)
    support=sqrtC*sqrt_upper(down**2+Q(3,4)*radial**2)
    side=down*rb-radial*zt-collector-support-forced
    floor=-zf-T*T-forced
    stationary=2*(rim+a+collector+h)
    def core_bound(v):
        rr=rim-radial/down*v;bb=-zt+a+v
        return sqrt_upper((sqrtC+rr)**2+bb**2+bb**2/(Q(1,3)+4*rr/(3*sqrtC)))+a+collector+h
    core=max(core_bound(0),core_bound(vhi))
    forced_diam=max(stationary,core+forced,2*sqrtC+2*forced)
    if not (mark_outer<Q(1,4) and tau*mark_second<1 and edge-mark_outer>2*tau and
            25*vhi/16<3*rim and side>2*tau and floor>4*tau and
            2*rb>Q(21,10) and forced_diam<Q(2246,1000) and forced_diam*Q(3,100)<tau and
            Q(169,640)>tau):
        raise ValueError('one of the exact R901 static or protected-band bounds failed')
    def rat(q):return [str(q.numerator),str(q.denominator)]
    return dict(stationary_identity=CLOSURE,wall_vertical_drop_interval=[rat(vlo),rat(vhi)],
                whole_static_diameter_upper=rat(stationary),unmarked_bottom_radius_lower=rat(edge),
                stationary_mark_radius_upper=rat(mark_outer),stationary_mark_hessian_upper=rat(mark_second),
                active_meridian_arclength=rat(ds),radial_relative_strain_budget=rat(upper-1),
                forced_reach_side_distance_lower=rat(side),forced_reach_bottom_distance_lower=rat(floor),
                forced_and_static_full_diameter_upper=rat(forced_diam),fixed_rim_chord=rat(2*rb),
                grip_lower=rat(Q(7,5)),ordered_core_core_lower_radius=rat(Q(169,640)),
                each_static_pair_and_both_orders_of_protected_to_static=True,
                conditional_on_meridian_strain_for_active_collar=True,
                unknown_active_solutions_and_whole_reach_remain_unqualified=True)
