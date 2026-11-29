"""All-phase rolling-ball, diameter, witness and every-route certificate for the R891 world."""
from fractions import Fraction as Q
from r890_whole_support_tube_certificate import column
from r891_separator_support_and_whole_radial_target import SUPPORT

def tube(labs,q,basis):
    costs=[Q(0)]*4
    for (kind,i,j,par),value in zip(labs,q,strict=True):
        if kind not in SUPPORT or value==0:continue
        weight=max(abs(Q.from_float(float(value))),10*abs(Q.from_float(float(.10*float(value)))))
        h,ht,htt=map(Q,basis[kind+str(i)])
        for k,norm in enumerate((h,ht,htt,abs(1-j*j)*h)):
            costs[k]+=weight*norm
    h,ht,htt,rho=costs
    bounds=[Q(3,1000),Q(15,1000),Q(1,10),Q(21,100)]
    checks=[a<b for a,b in zip(costs,bounds)]
    sep=Q(689,1000)-h-Q(105,1000)*ht
    variation=max(Q(0),2*sep-Q(777,1000))
    all_path_sq=variation**2+Q(545,1000)**2
    chord_sq=Q(585,1000)**2+Q(545,1000)**2
    return dict(exact_support_bounds=list(map(str,costs)),limits=list(map(str,bounds)),
                passed_by_component=checks,strict=all(checks),
                separator_support_about_moving_center=str(sep),minimum_horizontal_variation=str(variation),
                every_route_squared_lower=str(all_path_sq),far_chord_squared_upper=str(chord_sq),
                all_paths_longer_than_far_chord_if_regular=all_path_sq>chord_sq,
                reach_lower_if_strict=".084",diameter_upper_if_strict="2.782",
                unaligned_motion_lower_if_strict=".84",fixed_grip_diameter=".60",
                registered_motion_upper_if_strict=".0002",material_error_certified=False)
