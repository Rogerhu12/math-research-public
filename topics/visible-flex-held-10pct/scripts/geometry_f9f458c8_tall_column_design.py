"""Exact long-column budgets and actual material-core compensation at fixed k=.5."""
from fractions import Fraction as Q
from hashlib import sha256
import json
from mpmath import iv
import geometry_f9f458c8_circle_chord as circle
import geometry_f9f458c8_reflected_column as column
from geometry_f9f458c8_time_chord import sqrt_enclosure, safe_decimal


def main():
    iv.dps=50
    seed=column.SEED.read_bytes()
    if sha256(seed).hexdigest()!='bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7':
        raise ValueError('Unexpected accepted source coefficients')
    src=json.loads(seed)
    coeff=list(map(Q.from_float,src['seed_normal_support_coefficients']))
    mat=circle.normal_grid(coeff,2048)
    ell=Q(71,125)
    D=Q(141,50)
    omega=Q(7,10)
    rows=[]
    for S,w in ((.36,Q(1,100)),(.405,Q(1,10)),(.455,Q(1,5))):
        r=column.design(mat,Q.from_float(S),Q.from_float(.3),omega,w,ell,D)
        rows.append(dict(S_exact_binary=str(Q.from_float(S)),w=str(w),**r))
    # These are bounds on the complete actual source-dependent spatial region
    # if its relative metric passes and its bridge inlet radius is at most 1.03.
    boxes=column.first_cycle_boxes(column.PROFILE,48)
    tau=Q(1000001,1000000)
    unit=10**9
    s_end=Q(boxes[-1][1],unit)
    r_bound=Q(0)
    for lo,hi,_,r in boxes:
        rho=min(tau*Q(r,unit),Q(103,100)+tau*(s_end-Q(lo,unit)))
        zz=tau*Q(hi,unit)+ell/2
        r_bound=max(r_bound,rho*rho+zz*zz)
    r=3*D/100
    protected_K_squared=Q(129600,931)
    if not (4*r_bound<D*D and protected_K_squared*r*r<1 and Q(87,1000)>r):
        raise ArithmeticError('First cycle or original protected-sector margin failed')
    tail_radius2=Q(3,10)**2+(Q(1022,1000)+Q(259,10000)+ell/2)**2
    tail= sqrt_enclosure(tail_radius2)[1]+Q(4,100)+Q(2,100000)
    if 2*tail>=D:
        raise ArithmeticError('R58 tail/marker radius margin failed')
    print(json.dumps(dict(source_run_sha256=src['source_run_sha256'],core_nodes=2048,
        height_full=str(ell),phase=str(omega),target_D=str(D),required_reach=str(r),
        permissible_curvature_exact=str(1/r),
        protected_K_upper=safe_decimal(sqrt_enclosure(protected_K_squared)[1],True),
        unlengthened_support_gate='87/1000',designs=rows,
        S036_fixed_material_H_area=str(ell*Q(1,100)),
        first_cycle_twice_radius_if_entrance_horizontal_radius_le_1p03=safe_decimal(2*sqrt_enclosure(r_bound)[1],True),
        tail_twice_radius_if_cut_z_le_1p022_true_h_le_p0259_perturbation_le_p04=safe_decimal(2*tail,True),
        accepted_new_prefix=False,complete_new_geometry=False),indent=2))


if __name__=='__main__':
    main()

