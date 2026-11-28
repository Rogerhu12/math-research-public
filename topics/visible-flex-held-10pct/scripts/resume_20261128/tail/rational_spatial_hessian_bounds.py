#!/usr/bin/env python3
"""Full vector spatial two-jet bounds for the conditional R99 transfer.

Pure Fraction algebra only.  A genuine complete-field provider must establish
the literal polynomial source, whole background definition and actual chart.
The complete height zero mode is retained here: unlike a time derivative,
its spatial Hessian does not vanish.  No normal projection replaces D2X.
"""
from fractions import Fraction as Q

from rational_time_jet_bounds import exact, positive, sqrt_upper


def symmetric_norm(rr, rt, tt):
    rr,rt,tt = [positive(value,'full coordinate Hessian component',zero=True)
                for value in (rr,rt,tt)]
    return sqrt_upper(rr*rr+2*rt*rt+tt*tt)


def prefix_hessian(physical_jets, radius_lower):
    """True physical (s,theta) chart, g=ds^2+a(s)^2 dtheta^2."""
    a = positive(radius_lower,'same true target radius lower bound')
    required = ((2,0),(1,1),(0,2))
    if not all(key in physical_jets for key in required):
        raise ValueError('All three complete physical coordinate second jets are required')
    rr,rt,tt = [positive(physical_jets[key],'full vector two-jet',zero=True)
                for key in required]
    H2 = symmetric_norm(rr,rt,tt)
    gamma = max(Q(1),1/(a*a))
    B2 = symmetric_norm(rr,rt/a,tt/(a*a))
    if B2 > gamma*H2:
        # Independent dyadic root enclosures can differ by one dyadic unit;
        # the larger bound remains valid and the plain product is exact.
        B2 = gamma*H2
    return dict(coordinate_Hessian_Frobenius_upper=H2,
        inverse_metric_operator_upper=gamma,
        normalized_coordinate_second_upper=B2,
        full_coordinate_Hessian_not_only_normal_projection=True,
        physical_chart='s,theta',target_radius_lower=a)


def complete_tail_hessian(polynomials,spectrum,left,right,*,algebra,
                          background_slope_upper,background_curvature_upper,
                          background_only=False):
    """Actual full Fourier perturbation plus the true rotational background.

    Return bounds on physical R, common arclength, AND Cartesian annular
    charts.  The Cartesian disk is handled separately so no polar inverse
    metric bound is extended through R=0.  The background planar part has
    identically zero Cartesian Hessian, an exact cancellation used here.
    """
    left,right = map(exact,(left,right))
    w = positive(background_slope_upper,'true complete slope bound',zero=True)
    K = positive(background_curvature_upper,'true complete background curvature')
    if not 0 < left < right:
        raise ValueError('Use a positive-radius annulus, not a singular pole chart')
    keys = tuple(spectrum)
    if (len(set(keys)) != len(keys) or ('planar',1) not in keys or ('height',0) not in keys
            or any(kind not in ('planar','height') or type(m) is not int for kind,m in keys)):
        raise ValueError('The full original planar/height spectrum including its zero mode is required')
    if (background_only and polynomials) or (not background_only and set(polynomials) != set(keys)):
        raise ValueError('Only the verified inner rotational annulus has no perturbation coefficients')
    absolute = {}
    for key,poly in polynomials.items():
        value = list(map(exact,poly))
        if not value:
            raise ValueError('Every complete finite coefficient polynomial is nonempty')
        absolute[key] = []
        for radial in range(3):
            absolute[key].append(algebra.bernstein_abs(value))
            value = algebra.derivative(value,right-left)
    def jet(radial,angular):
        return sum((value[radial]*abs(m)**angular
                    for (kind,m),value in absolute.items()),Q(0))
    Vr,Vrr,Vt,Vrt,Vtt = (jet(r,j) for r,j in ((1,0),(2,0),(0,1),(1,1),(0,2)))
    G = 1+w*w
    # |Z_RR|=|w_R|<=K(1+w^2)^(3/2), while the planar background
    # contributes 1 to X_Rtheta and R to X_thetatheta.
    physical = (K*sqrt_upper(G**3)+Vrr,1+Vrt,right+Vtt)
    H2_R = symmetric_norm(*physical)
    B2_R = symmetric_norm(physical[0],physical[1]/left,physical[2]/(left*left))
    # The true background meridian is unit speed: |X_ss|<=K,
    # |X_stheta|<=1; |R_s|<=1 and |R_ss|<=K for the perturbation.
    arc = (K+Vrr+K*Vr,1+Vrt,right+Vtt)
    H2_s = symmetric_norm(*arc)
    B2_s = symmetric_norm(arc[0],arc[1]/left,arc[2]/(left*left))
    # Full polar-to-Cartesian connection terms; no Fourier mode is dropped.
    perturbation_cart = symmetric_norm(Vrr,Vrt/left+Vt/(left*left),
                                      Vtt/(left*left)+Vr/left)
    background_cart = K*sqrt_upper(G**3+G)
    H2_cart = background_cart+perturbation_cart
    gamma = max(Q(1),1/(left*left))
    H2 = max(H2_R,H2_s,H2_cart)
    B2 = min(max(B2_R,B2_s,H2_cart),gamma*H2)
    return dict(coordinate_Hessian_Frobenius_upper=H2,
        inverse_metric_operator_upper=gamma,
        normalized_coordinate_second_upper=B2,
        physical_R_Hessian_Frobenius_upper=H2_R,
        common_arclength_Hessian_Frobenius_upper=H2_s,
        Cartesian_Hessian_Frobenius_upper=H2_cart,
        Cartesian_inverse_metric_operator_upper=Q(1),
        physical_R_exact=[left,right],
        background_Cartesian_Hessian_upper=background_cart,
        perturbation_Cartesian_Hessian_upper=perturbation_cart,
        true_background_slope_upper=w,true_background_principal_curvature_upper=K,
        complete_height_zero_mode_retained_in_spatial_derivatives=True,
        full_coordinate_Hessian_not_only_normal_projection=True,
        complete_saved_Fourier_spectrum_retained=True,
        Cartesian_planar_background_Hessian_exactly_zero=True,
        physical_radius_reparameterization_must_be_identity=True)


def cylinder_hessian(core_curvature_upper):
    K = positive(core_curvature_upper,'true complete core curvature',zero=True)
    return dict(coordinate_Hessian_Frobenius_upper=K,
        inverse_metric_operator_upper=Q(1),normalized_coordinate_second_upper=K,
        physical_chart='z,unit_material_arclength',
        same_complete_core_required=True)


def canonical_disk_hessian(marker_metadata):
    """Existing R67 complete rational cap on the same fixed Cartesian disk."""
    r = positive(marker_metadata['radius_exact_binary'],'actual canonical marker radius')
    eps = positive(marker_metadata['amplitude_exact_binary'],'actual canonical marker amplitude')
    if (eps > min(Q(1,100000),r*r/10000)
            or marker_metadata.get('all_harmonics_retained_by_rational_function') is not True
            or marker_metadata.get('boundary_cartesian_two_jet_exactly_zero') is not True
            or Q(marker_metadata['hessian_operator_upper_exact']) != 252*eps/(r*r)):
        raise ValueError('The actual unchanged canonical R67 marker contract is required')
    H2 = sqrt_upper(Q(2))*(252*eps/(r*r))
    return dict(coordinate_Hessian_Frobenius_upper=H2,
        inverse_metric_operator_upper=Q(1),normalized_coordinate_second_upper=H2,
        physical_chart='x,y',actual_marker_radius=r,actual_marker_amplitude=eps,
        true_graph_target_lower_identity=True,
        complete_rational_marker_retained=True,
        flat_complement_in_same_disk_included=True)
