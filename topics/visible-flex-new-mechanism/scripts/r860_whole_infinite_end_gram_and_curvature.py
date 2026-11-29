"""Bound the entire unsampled R860 material tail of each finite spatial candidate."""
from fractions import Fraction as Q
from r860_full_cartesian_trial_and_material_forms import BASE,labels
from r860_all_angle_plane_meridians import RB
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0
from r860_whole_positive_outer_collar import CUT,SIM,OLD_R,pack

def full_tail(collar,degree,design,q,tail_u):
    # Source constants and coordinates denote their registered binary ratios.
    U=Q.from_float(float(tail_u))
    m0=SIM*CUT/(1-Q.from_float(T0))
    d=CUT*U/(1-Q.from_float(T0))
    if not 0<d<=collar.d0:
        raise ValueError('the complete end comparison must lie within the original positive mother')
    rp=Q.from_float(RB)-SIM*d
    w=8*d**3
    z=256/d**2
    upper_log=z.numerator.bit_length()-z.denominator.bit_length()+1
    wp=(40*d*d+15*OLD_R*d*upper_log)/SIM
    amp=64*Q.from_float(BASE)
    g_t=g_p=h_tt=h_tp=h_pp=Q(0)
    for lab,qi in zip(labels(degree,design),q,strict=True):
        if qi==0 or lab[0]=='design':continue
        _,kind,k,j,trig,c=lab
        if kind=='cheb':
            # Markov on [-1,1], followed by t -> 2t-1.
            r=U**5;dr=3*U**5+5*U**4+2*k*k*r
            ddr=(6*U**5+30*U**4+20*U**3
                 +4*k*k*(3*U**5+5*U**4)+4*k**4*r)
        else:
            # omega = 2*pi*k/log(2) < 16*k.
            K=5+16*k;r=U**5
            dr=3*U**5+K*U**4
            ddr=6*U**5+6*K*U**4+K*K*U**3
        v=amp*abs(Q.from_float(float(qi)))
        g_t+=v*dr/m0;g_p+=v*j*r/rp
        h_tt+=v*ddr/m0**2;h_tp+=v*j*dr/(m0*rp);h_pp+=v*j*j*r/rp**2
    e=g_t+g_p
    eta=2*e+e*e
    delta_normal=min(Q(2),2*eta)
    # Reference first form is exactly diag(m^2,R^2) on the whole end.
    # For arbitrary normalized test velocity, |reference D2F| is bounded by
    # the sum of the three entries of its symmetric bilinear array.
    k=None if e>=1 else (max(wp,w/rp)+delta_normal*(wp+3/rp)+h_tt+2*h_tp+h_pp)/(1-e)**2
    return dict(tail_material_distance=pack(U),raw_distance=pack(d),regular=e<1,
                normalized_metric_operator_upper=pack(eta),metric=float(eta),
                both_principal_absolute_upper=pack(k) if k is not None else None,
                curvature=float(k) if k is not None else None,ordinary_material_error=pack(e),
                comparison_coordinates='exact radial collar and complete raw Fourier directions')
