#!/usr/bin/env python3
"""Conditional high-order full E(3) witness without an activity y-reflection.

All arithmetic below is rational. The complete real tensor invariant keeps
every lower cosine and sine frequency. Exact Lagrange weights recover its
highest complex frequency from values inside the original phase interval.
This module neither supplies a moment of an actual field nor certifies its
eleven-domain source/geometry coverage.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
R93_SOURCE = HERE.parent/'analytic/high_order_phase_witness.py'
R93_SHA = '7c0cac014311c4a615ba4c365649840b79d5c5160a2ff85154c7e3b57970d332'
SCHEMA = 'conditional-complex-high-order-rational-phase-full-E3-bound-v1'


def ref(path):
    path = Path(path).resolve()
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''):
            digest.update(block)
    return dict(path=str(path), sha256=digest.hexdigest())


def exact(value, name):
    if isinstance(value, (bool, float)):
        raise TypeError(name+' must be an exact rational, not a display float or bool')
    return Q(value)


def encode(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def cmul(left, right):
    a, b = left
    c, d = right
    return a*c-b*d, a*d+b*c


def cpower(value, order):
    result = (Q(1), Q(0))
    while order:
        if order & 1:
            result = cmul(result, value)
        value = cmul(value, value)
        order //= 2
    return result


def positive_order(j):
    if isinstance(j, bool) or not isinstance(j, int) or j < 1:
        raise ValueError('The harmonic index J must be a positive integer')
    return j


def phase_system(j, phase_end):
    """Return all exact nodes and complex weights, not angle approximations.

    alpha_j=(2/3)*atan(x_j), x_j=3*Omega*j/(4*J), j=0,...,2*J.
    The mathematical angles satisfy 0<=alpha_j<Omega for every Omega>0.
    Weights omit j=0 because the invariant difference there is exactly zero.
    """
    j = positive_order(j)
    omega = exact(phase_end, 'the complete same-family phase endpoint')
    if omega <= 0:
        raise ValueError('The complete phase endpoint must be positive')
    xs = [3*omega*k/(4*j) for k in range(2*j+1)]
    weights = []
    for k in range(1, 2*j+1):
        numerator = (Q(1), Q(0))
        denominator = Q(1)
        for other in range(2*j+1):
            if other != k:
                numerator = cmul(numerator, (-xs[other], Q(1)))
                denominator *= xs[k]-xs[other]
        scale = Q(2)**(1-2*j)*(1+xs[k]**2)**j/denominator
        weights.append((scale*numerator[0], scale*numerator[1]))
    real_cost = sum(abs(value[0]) for value in weights)
    imaginary_cost = sum(abs(value[1]) for value in weights)
    # A rational upper bound for sum |w_j|; no irrational norm is rounded down.
    complex_cost = real_cost+imaginary_cost
    if min(real_cost, imaginary_cost, complex_cost) <= 0:
        raise ArithmeticError('An exact recovery functional unexpectedly vanished')
    return dict(harmonic_index=j, full_tensor_order=3*j,
        complete_phase_interval=[Q(0), omega],
        complete_time_interval=[Q(0), Q(1)],
        phase_definition='alpha_k=(2/3)*atan(3*phase_end*k/(4*J))',
        time_definition='t_k=alpha_k/phase_end',
        rational_tangent_half_angle_nodes=xs,
        complex_recovery_weights=weights,
        real_recovery_l1=real_cost, imaginary_recovery_l1=imaginary_cost,
        complex_recovery_l1_upper=complex_cost,
        weight_identity='sum w_k*(I(alpha_k)-I(0))=a_J+i*b_J',
        top_coefficient_identity='a_J+i*b_J=2^(2-3J)*B_(3J)*conjugate(A_(3J))',
        all_phases_strictly_before_declared_endpoint=True,
        declared_time_interval_changed=False,
        baseline_node_zero_omitted_only_because_difference_is_exactly_zero=True,
        angle_approximations_or_pose_samples_used=False)


def interval_absolute_lower(interval, label):
    if len(interval) != 2:
        raise ValueError(label+' requires two ordered exact endpoints')
    lo, hi = (exact(value, label+' endpoint') for value in interval)
    if lo > hi:
        raise ValueError(label+' endpoints are not ordered')
    lower = lo if lo > 0 else (-hi if hi < 0 else Q(0))
    return (lo, hi), lower


def r93():
    if ref(R93_SOURCE)['sha256'] != R93_SHA:
        raise ValueError('The original all-pose Hausdorff source requires an explicit version')
    spec = importlib.util.spec_from_file_location('_complex_high_order_original_R93', R93_SOURCE)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def conditional_bound(*, harmonic_index, phase_end, activity_real_interval,
                      activity_imaginary_interval, cap_moment_over_pi,
                      radius_upper, support_lower, initial_diameter_upper,
                      absolute_activity_lower=0):
    """Pure conditional theorem algebra, with no fabricated field/source gate.

    Rectangular complex moment enclosures or an independently proved modulus
    lower bound can be used. A modulus lower bound is a separate hypothesis;
    it is never inferred from an interval containing the origin.
    """
    system = phase_system(harmonic_index, phase_end)
    j, n = system['harmonic_index'], system['full_tensor_order']
    real, ar = interval_absolute_lower(activity_real_interval, 'complete real activity')
    imaginary, ai = interval_absolute_lower(activity_imaginary_interval, 'complete imaginary activity')
    modulus = exact(absolute_activity_lower, 'independently certified absolute activity lower')
    cap = exact(cap_moment_over_pi, 'same complete cap moment divided by pi')
    radius = exact(radius_upper, 'whole-surface radius upper')
    support = exact(support_lower, 'whole-surface support lower')
    diameter = exact(initial_diameter_upper, 'complete initial diameter upper')
    if modulus < 0 or cap <= 0 or diameter <= 0 or not 0 < support <= radius:
        raise ValueError('Require a nonnegative activity modulus bound and complete positive geometry')
    # Reject contradictory hypotheses without manufacturing a tighter enclosure.
    rectangular_modulus_upper_squared = max(abs(real[0]), abs(real[1]))**2 + max(abs(imaginary[0]), abs(imaginary[1]))**2
    if modulus**2 > rectangular_modulus_upper_squared:
        raise ValueError('The separate modulus lower bound contradicts the supplied rectangle')
    candidates = dict(real=ar/system['real_recovery_l1'],
        imaginary=ai/system['imaginary_recovery_l1'],
        independent_modulus=modulus/system['complex_recovery_l1_upper'])
    activity_weighted_lower = max(candidates.values())
    constants = r93().euclidean_constant(n, radius, support)
    gap = Q(3)*Q(2)**(2-n)*cap*activity_weighted_lower
    distance = min(constants['small_distance_cutoff'],
                   gap/constants['invariant_difference_coefficient'])
    return dict(schema=SCHEMA, conclusion_is_conditional=True,
        status=('conditional_full_E3_positive_bound_proved' if gap > 0 else
                'conditional_complete_complex_activity_not_separated_from_zero'),
        source=ref(__file__), unchanged_R93_full_pose_source=ref(R93_SOURCE),
        harmonic_index=j, full_tensor_order=n, phase_recovery=system,
        activity_real_interval=real, activity_imaginary_interval=imaginary,
        absolute_real_activity_lower=ar, absolute_imaginary_activity_lower=ai,
        independent_absolute_activity_lower=modulus,
        weighted_activity_candidates=candidates,
        weighted_activity_lower=activity_weighted_lower,
        cap_moment_divided_by_pi=cap, cap_moment_lower=3*cap,
        baseline_tensor_gap_lower=gap, full_pose_Hausdorff_lower=distance,
        full_pose_Hausdorff_over_initial_diameter_lower=distance/diameter,
        whole_radius_upper=radius, whole_support_lower=support,
        initial_diameter_upper=diameter, R93_constants=constants,
        complete_lower_tensor_weights_and_all_sine_terms_retained=True,
        y_reflection_or_real_activity_assumed=False,
        C3_z_reflection_complete_tensor_and_real_positive_cap_required=True,
        each_witness_compared_with_original_time_zero=True,
        full_translations_rotations_and_reflections_included=True,
        distances_are_between_complete_surface_sets=True,
        a_specific_single_phase_or_final_endpoint_certified=False,
        same_time_as_held_change_claimed=False,
        held_condition_paid=False,
        generic_uniform_time_grid_contains_witnesses=False,
        actual_field_moment_or_new_geometry_certified=False,
        fixed_g_refinement_or_README_completion_claimed=False)


def source_contract():
    r93()
    return dict(schema=SCHEMA, source=ref(__file__), R93_source=ref(R93_SOURCE),
        supported_harmonic_indices='all positive integer J; full tensor rank N=3J',
        supported_phase_end='any positive exact rational Omega',
        all_lower_cosine_and_sine_frequencies_kept=True,
        exact_recovery_uses_2J_interior_phases_compared_with_time_zero=True,
        source_of_phase_gap='complete polynomial interpolation at x=i',
        prior_R93_cosine_only_finite_difference_replaced=False,
        prior_R93_full_pose_distance_formula_reused_unchanged=True,
        actual_complete_field_source_reader=False,
        actual_high_order_activity_coverage_not_supplied=True,
        original_complete_time_range_retained=True,
        y_reflection_not_required=True,
        numerical_arctangent_or_pose_search_executed=False,
        new_BVP_native_matrix_integral_or_surface_called=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe or the explicit conditional rational Python API')
    print(json.dumps(encode(source_contract()), indent=2, allow_nan=False), flush=True)


if __name__ == '__main__':
    main()

