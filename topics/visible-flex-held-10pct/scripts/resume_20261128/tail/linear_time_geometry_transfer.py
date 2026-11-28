#!/usr/bin/env python3
"""Exact conditional geometry transfer for an ideal linear time interpolant.

This is rational theorem algebra, not an accepted-field reader.  Every input
bound must refer to one actual complete C2 atlas and its same fixed metric.
In particular coordinate_Hessian_upper is the FULL vector coordinate second
jet; a bound on its normal projection/second fundamental form is insufficient.
No old geometry numbers or sampled maxima are imported by this module.
"""
from fractions import Fraction as Q

from rational_time_jet_bounds import exact, positive, sqrt_upper

SCHEMA = 'conditional-exact-linear-time-geometry-transfer-v1'


def geometry_at_errors(*, radius, support, curvature, eta,
                       normalized_coordinate_second_upper,
                       position_error, normalized_first_error,
                       normalized_coordinate_second_error):
    """Transfer true whole-map bounds through a common-atlas C2 perturbation.

    For every fixed atlas chart, B2 bounds |D2Y[v,v]| and b2 bounds
    |D2E[v,v]| for g-unit v at that point.  These are coordinate second jets,
    evaluated on vectors, not derivatives of a changing orthonormal frame.
    The normal projections defining II are nevertheless coordinate invariant.
    A moving support center c(t) is allowed and is kept identical for Y+E.
    """
    R = positive(radius, 'true radius')
    sigma = positive(support, 'true support')
    K = positive(curvature, 'true absolute principal curvature')
    eta = positive(eta, 'true metric operator error', zero=True)
    B2 = positive(normalized_coordinate_second_upper, 'full coordinate second jet', zero=True)
    e0 = positive(position_error, 'position error', zero=True)
    e1 = positive(normalized_first_error, 'normalized first error', zero=True)
    b2 = positive(normalized_coordinate_second_error, 'normalized coordinate second error', zero=True)
    if eta >= 1 or sigma > R:
        raise ValueError('Require 0<=eta<1 and a compatible positive support/radius pair')
    # Exact dyadic root inequalities, with no floating comparison or rounding
    # toward a claimed lower singular-value bound.
    singular_low = (1-eta)/sqrt_upper(1-eta)
    singular_high = sqrt_upper(1+eta)
    mu = e1/singular_low
    report = dict(schema=SCHEMA, conclusion_is_conditional=True,
        actual_complete_field_accepted=False, full_atlas_input_required=True,
        coordinate_second_jets_are_not_covariant_Hessians=True,
        true_radius=R, true_support=sigma, true_curvature=K, true_metric_error=eta,
        normalized_coordinate_second_upper=B2, position_error=e0,
        normalized_first_error=e1, normalized_coordinate_second_error=b2,
        true_normalized_singular_value_lower=singular_low,
        true_normalized_singular_value_upper=singular_high,
        relative_first_error_upper=mu,
        entire_straight_map_homotopy_immersed=mu < 1,
        sampled_quantities_used_as_proof=False,
        same_target_metric_and_complete_atlas_required=True)
    if mu >= 1:
        report.update(status='conditional_immersion_margin_unresolved',
            positive_support_proved_under_hypotheses=False,
            embedding_and_reach_proved_under_hypotheses=False)
        return report
    cross = 2*singular_high*e1+e1*e1
    normal = min(Q(2), 2*cross/(1-eta))
    new_radius = R+e0
    new_support = sigma-R*normal-e0
    new_curvature = (K+(normal*B2+b2)/(1-eta))/(1-mu)**2
    report.update(cross_product_error_upper=cross, normal_difference_upper=normal,
        same_orientation_proved_under_hypotheses=True,
        radius_upper=new_radius, support_lower=new_support,
        absolute_principal_curvature_upper=new_curvature,
        diameter_upper=2*new_radius,
        positive_support_proved_under_hypotheses=new_support > 0)
    if new_support <= 0:
        report.update(status='conditional_positive_support_margin_unresolved',
            embedding_and_reach_proved_under_hypotheses=False)
        return report
    reach = min(new_support,1/new_curvature)
    report.update(status='conditional_complete_geometry_transfer_proved',
        embedding_and_reach_proved_under_hypotheses=True,
        reach_lower=reach, reach_over_diameter_lower=reach/(2*new_radius),
        theorem_used='Existing R23 positive-support normal-offset theorem on a closed C2 sphere')
    return report


def at_time_grid(intervals, *, radius, support, curvature, eta,
                 coordinate_Hessian_upper, inverse_metric_operator_upper,
                 M2, Mg2, Vg1):
    """R98 errors at h=1/n plus an explicitly normalized second-jet bound.

    H2 is a common-chart vector Hessian Frobenius bound for the TRUE family.
    gamma bounds ||g^{-1}|| in those exact coordinate charts.  Hence
    B2<=gamma H2 and b2<=gamma M2/(8n^2).  On tail/disk Cartesian charts
    the true graph target is >=I, so gamma=1 is available there; polar charts
    extending to R=0 cannot be used with a finite gamma.
    """
    if type(intervals) is not int or intervals < 1:
        raise ValueError('Use a positive integer number of uniform time intervals')
    H2 = positive(coordinate_Hessian_upper, 'true full coordinate Hessian', zero=True)
    gamma = positive(inverse_metric_operator_upper, 'inverse target metric operator')
    M2 = positive(M2, 'true coordinate C2 time-second bound', zero=True)
    Mg2 = positive(Mg2, 'true normalized first-space time-second bound', zero=True)
    Vg1 = positive(Vg1, 'true normalized first-space time-first bound', zero=True)
    factor = Q(1,8*intervals*intervals)
    result = geometry_at_errors(radius=radius,support=support,curvature=curvature,eta=eta,
        normalized_coordinate_second_upper=gamma*H2,
        position_error=factor*M2,normalized_first_error=factor*Mg2,
        normalized_coordinate_second_error=factor*gamma*M2)
    result.update(time_intervals=intervals,maximum_time_step=Q(1,intervals),
        true_coordinate_Hessian_upper=H2,inverse_metric_operator_upper=gamma,
        R98_constants=dict(M2=M2,Mg2=Mg2,Vg1=Vg1),
        metric_operator_error_upper=exact(eta)+Vg1*Vg1/(4*intervals*intervals),
        metric_bound_uses_R98_complete_endpoint_Gram_identity=True,
        original_time_endpoints_retained_exactly=True,
        common_held_region_retained_exactly=True,
        finite_GL_query_jets_substituted_for_true_derivatives=False)
    return result


def minimal_time_grid(*, metric_tolerance=Q(1,1000000),
                      reach_ratio=Q(3,100), **parameters):
    """Smallest n passing THESE rational sufficient bounds, not an optimum.

    The reach hypothesis needs a strict geometric margin.  The actual
    interpolated field may pass sooner than this coarse global majorant.
    There is no promotion of caller-supplied numbers to a source certificate.
    """
    tolerance = positive(metric_tolerance, 'metric tolerance')
    ratio = positive(reach_ratio, 'required reach/diameter')
    eta = positive(parameters['eta'], 'true metric operator error', zero=True)
    R = positive(parameters['radius'], 'true radius')
    sigma = positive(parameters['support'], 'true support')
    K = positive(parameters['curvature'], 'true curvature')
    speed = positive(parameters['Vg1'], 'time-first bound', zero=True)
    if eta > tolerance or (eta == tolerance and speed != 0):
        raise ValueError('These endpoint error bounds leave no finite positive time-metric margin')
    if min(sigma,1/K)/(2*R) <= ratio:
        raise ValueError('This sufficient-bound search requires a strict true geometric margin')
    def evaluate(n):
        value = at_time_grid(n,**parameters)
        passes = (value['embedding_and_reach_proved_under_hypotheses']
            and value['reach_over_diameter_lower'] >= ratio
            and value['metric_operator_error_upper'] <= tolerance)
        return value,bool(passes)
    high = 1
    while True:
        value,passed = evaluate(high)
        if passed:
            break
        high *= 2
        if high.bit_length() > 4096:
            raise ArithmeticError('The exact sufficient-bound search exceeded its declared integer budget')
    low = 0
    while high-low > 1:
        middle = (low+high)//2
        candidate,passed = evaluate(middle)
        if passed:
            high,value = middle,candidate
        else:
            low = middle
    before = None if high == 1 else evaluate(high-1)
    if before is not None and before[1]:
        raise ArithmeticError('The claimed minimal sufficient integer failed its predecessor check')
    value.update(minimal_integer_for_these_sufficient_bounds=high,
        previous_integer_passed=False if before is not None else None,
        required_metric_tolerance=tolerance,required_reach_ratio=ratio,
        no_actual_minimum_or_best_possible_geometry_claimed=True)
    return value
