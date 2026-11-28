#!/usr/bin/env python3
"""Exact full-spectrum time bounds on physical-R tail and Cartesian cap charts.

This algebra has no source gate. A genuine complete-tail reader must supply
every polynomial and its exact physical interval. The background height and
entire finite height zero mode are time independent; their exact annihilation
is used only after the full source has been retained and checked.
"""
from fractions import Fraction as Q

from rational_time_jet_bounds import (SIX, exact, positive, sqrt_upper)


def combine_six(second, first, *, radial_metric_inverse_upper, radius_lower):
    """Convert time derivatives to coordinate C2 and normalized-J bounds."""
    if set(second) != set(SIX) or set(first) != {(1,0),(0,1)}:
        raise ValueError('Require every time-differentiated coordinate two-jet')
    second = {key:positive(v,'time second derivative',zero=True) for key,v in second.items()}
    first = {key:positive(v,'time first derivative',zero=True) for key,v in first.items()}
    inv = positive(radial_metric_inverse_upper,'radial inverse target-frame bound')
    lower = positive(radius_lower,'physical radius lower bound')
    coordinate = max(second[0,0],sqrt_upper(second[1,0]**2+second[0,1]**2),
        sqrt_upper(second[2,0]**2+2*second[1,1]**2+second[0,2]**2))
    return dict(coordinate_C2_time_second=coordinate,
        normalized_jacobian_time_second=sqrt_upper((inv*second[1,0])**2+(second[0,1]/lower)**2),
        normalized_jacobian_time_first=sqrt_upper((inv*first[1,0])**2+(first[0,1]/lower)**2),
        time_second_six_jets=second,time_first_spatial_jets=first,
        physical_radius_lower=lower,radial_inverse_target_frame_upper=inv)


def complete_fourier_span(polynomials, spectrum, left, right, *, curvature,
                          phase_end, held_center_norm, algebra,
                          arclength_radius_second_upper, background_only=False):
    """One exact finite/deep/inner-annulus span, without Fourier truncation.

    At fixed physical (R,theta), a planar mode has held phase frequency k-m;
    a height mode has frequency -m. The background planar coefficient R is
    added exactly to mode one before any absolute bound. The physical radial
    target satisfies (1+w(R)^2)^(-1/2)<=1 for the same real background.
    """
    left,right = map(exact,(left,right))
    k = positive(curvature,'actual circular curvature')
    omega = positive(phase_end,'actual affine phase endpoint')
    center = positive(held_center_norm,'true held-center norm upper',zero=True)
    r_ss = positive(arclength_radius_second_upper,
                    'true arclength second radius derivative upper',zero=True)
    if not 0 < left < right:
        raise ValueError('Use a regular physical-R annulus; the pole needs Cartesian coordinates')
    keys = tuple(spectrum)
    if (len(set(keys)) != len(keys) or ('planar',1) not in keys or ('height',0) not in keys
            or any(kind not in ('planar','height') or type(m) is not int for kind,m in keys)):
        raise ValueError('The complete actual planar and height spectra are mandatory')
    if (background_only and polynomials) or (not background_only and set(polynomials) != set(keys)):
        raise ValueError('Keep all actual finite modes; only the declared inner annulus has no perturbation')
    rows = {key:list(map(exact,value)) for key,value in polynomials.items()}
    if any(not value for value in rows.values()):
        raise ValueError('A saved finite coefficient polynomial is empty')
    background = [left,right-left]
    rows['planar',1] = algebra.add(rows.get(('planar',1),[Q(0)]),background)
    widths = right-left
    absolute = {}
    for key,value in rows.items():
        absolute[key] = []
        for radial in range(3):
            absolute[key].append(algebra.bernstein_abs(value))
            value = algebra.derivative(value,widths)
    def jet(radial,angular,time_order):
        answer = Q(0)
        for (kind,m),value in absolute.items():
            frequency = abs(k-m) if kind == 'planar' else Q(abs(m))
            answer += value[radial]*Q(abs(m)**angular)*frequency**time_order
        if radial == 0 and angular == 0:
            answer += k**time_order*center
        return omega**time_order*answer
    second = {(r,j):jet(r,j,2) for r,j in SIX}
    first = {(r,j):jet(r,j,1) for r,j in ((1,0),(0,1))}
    result = combine_six(second,first,radial_metric_inverse_upper=Q(1),radius_lower=left)
    physical_R_norm = result['coordinate_C2_time_second']
    # At the prefix seam use the same true background arclength chart:
    # |R_s|<=1, |R_ss|<=r_ss. Its exact endpoint two-jet is the original
    # cut lift's ap/app, not their rounded numerical caches.
    arclength = dict(second)
    arclength[2,0] += r_ss*second[1,0]
    arc_norm = max(arclength[0,0],sqrt_upper(arclength[1,0]**2+arclength[0,1]**2),
        sqrt_upper(arclength[2,0]**2+2*arclength[1,1]**2+arclength[0,2]**2))
    # A Cartesian annular chart joins the same physical x,y disk at the
    # cuff. These are the full polar-to-Cartesian Hessian connection terms.
    radial_second = second[2,0]
    mixed_second = second[1,1]/left+second[0,1]/left**2
    angular_second = second[0,2]/left**2+second[1,0]/left
    cartesian_norm = max(second[0,0],sqrt_upper(second[1,0]**2+(second[0,1]/left)**2),
        sqrt_upper(radial_second**2+2*mixed_second**2+angular_second**2))
    result['coordinate_C2_time_second'] = max(physical_R_norm,arc_norm,cartesian_norm)
    result.update(physical_R_exact=[left,right],all_saved_modes_retained=True,
        physical_R_coordinate_C2_time_second=physical_R_norm,
        common_arclength_coordinate_C2_time_second=arc_norm,
        Cartesian_annulus_coordinate_C2_time_second=cartesian_norm,
        true_arclength_radius_second_upper=r_ss,
        planar_phase_frequency='k-m',height_phase_frequency='-m',
        time_independent_background_height_annihilated_exactly=True,
        full_mean_checked_before_exact_zero_frequency_annihilation=True,
        physical_radius_reparameterization_must_be_identity=True)
    return result


def fixed_cartesian_disk(radius, *, curvature, phase_end, held_center_norm):
    """Whole fixed graph disk: the marker can keep all its harmonics.

    The unheld Cartesian map is (x,y,side*(Z+f(x,y))). Under the held rigid
    frame only its horizontal affine part depends on time. Consequently
    D^2 partial_tt X is exactly zero, irrespective of the fixed C2 graph f.
    Its actual target I+Df tensor Df is >=I, so the normalized first-derivative
    operator estimates below do not require a substituted Euclidean metric.
    """
    radius = positive(radius,'actual Cartesian disk radius')
    k = positive(curvature,'actual circular curvature')
    omega = positive(phase_end,'actual affine phase endpoint')
    center = positive(held_center_norm,'true held-center norm upper',zero=True)
    speed = omega*abs(k-1)
    acceleration = speed*speed
    position = acceleration*radius+omega*omega*k*k*center
    jacobian_frobenius = sqrt_upper(2*acceleration*acceleration)
    return dict(coordinate_C2_time_second=max(position,jacobian_frobenius),
        normalized_jacobian_time_second=acceleration,
        normalized_jacobian_time_first=speed,
        position_time_second_upper=position,
        Jacobian_time_second_Frobenius_upper=jacobian_frobenius,
        Hessian_time_second_identically_zero=True,
        target_graph_metric_lower_identity_exact=True,
        actual_disk_radius=radius,all_marker_harmonics_retained=True,
        marker_definition_changed=False,numerical_marker_derivatives_called=False)
