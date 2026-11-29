#!/usr/bin/env python3
"""Conditional full E(3) bound from complete real third activity.

The complete declared time interval is retained. The witnesses are its
midpoint and final time, each compared with the original t=0 surface.
No y-reflection, zero imaginary activity, fixed pose or pose sampling is used.
The complete C3/z-reflection tensor and R67 cap hypotheses remain essential.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
R93_SOURCE = HERE.parent/'analytic/high_order_phase_witness.py'
R93_SHA = '7c0cac014311c4a615ba4c365649840b79d5c5160a2ff85154c7e3b57970d332'
SCHEMA = 'conditional-real-third-activity-two-time-full-E3-bound-v1'


def ref(path):
    path = Path(path).resolve()
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024), b''):
            digest.update(block)
    return dict(path=str(path),sha256=digest.hexdigest())


def exact(value,name):
    if isinstance(value,(bool,float)):
        raise TypeError(name+' must be an exact rational, not a display float or bool')
    return Q(value)


def encode(value):
    if isinstance(value,Q):
        return str(value)
    if isinstance(value,dict):
        return {key:encode(item) for key,item in value.items()}
    if isinstance(value,(tuple,list)):
        return [encode(item) for item in value]
    return value


def r93():
    if ref(R93_SOURCE)['sha256'] != R93_SHA:
        raise ValueError('The original full-pose Hausdorff bound needs an explicit new version')
    spec = importlib.util.spec_from_file_location('_third_activity_original_R93',R93_SOURCE)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def two_time_factor(phase_end):
    """An exact lower bound for (1-cos(theta))/(1+2*cos(theta))."""
    omega = exact(phase_end,'the true phase endpoint')
    if not 0 < omega <= 1:
        raise ValueError('This finite-rational witness branch requires 0<phase_end<=1')
    theta = 3*omega/2
    cosine_upper = 1-theta**2/2+theta**4/24
    if not 0 < cosine_upper < 1:
        raise ArithmeticError('The exact quartic cosine range changed')
    return (1-cosine_upper)/(1+2*cosine_upper),cosine_upper


def conditional_bound(*,activity_real_interval,cap_moment_over_pi,
                      radius_upper,support_lower,initial_diameter_upper,phase_end):
    """Rational theorem algebra only; source and complete coverage are external.

    Put theta=3*Omega/2, D1=I(Omega/2)-I(0), D2=I(Omega)-I(0).
    sin(2*theta)*D1-sin(theta)*D2
        = B*Re(A)*sin(theta)*(1-cos(theta)).
    The sum of the absolute weights is sin(theta)*(1+2*cos(theta)).
    The actual full tensor is I(alpha)=abs(A*exp(3i*alpha)+B)**2/4.
    """
    if len(activity_real_interval) != 2:
        raise ValueError('Require the complete ordered real activity interval')
    lo,hi = (exact(item,'activity endpoint') for item in activity_real_interval)
    b = exact(cap_moment_over_pi,'actual cap moment divided by pi')
    radius = exact(radius_upper,'whole radius upper bound')
    support = exact(support_lower,'whole support lower bound')
    diameter = exact(initial_diameter_upper,'complete initial diameter upper bound')
    omega = exact(phase_end,'actual same-family phase endpoint')
    if lo > hi or b <= 0 or diameter <= 0 or not 0 < support <= radius:
        raise ValueError('Require ordered activity, positive cap and complete positive geometry')
    factor,cosine_upper = two_time_factor(omega)
    a = lo if lo > 0 else (-hi if hi < 0 else Q(0))
    original = r93()
    constants = original.euclidean_constant(3,radius,support)
    # pi>3 is used only for the positive cap moment lower bound.
    gap = 3*factor*a*b
    distance = min(constants['small_distance_cutoff'],
                   gap/constants['invariant_difference_coefficient'])
    return dict(schema=SCHEMA,conclusion_is_conditional=True,
        status=('conditional_full_E3_positive_bound_proved' if a>0 else
                'conditional_real_activity_interval_does_not_separate_zero'),
        source=ref(__file__),unchanged_R93_full_pose_source=ref(R93_SOURCE),
        activity_real_interval=[lo,hi],absolute_activity_real_lower=a,
        cap_moment_divided_by_pi=b,cap_moment_lower=3*b,full_tensor_order=3,
        original_phase_interval=[Q(0),omega],original_time_interval=[Q(0),Q(1)],
        exact_witness_times=[Q(1,2),Q(1)],exact_witness_phases=[omega/2,omega],
        phase_midpoint_times_three=3*omega/2,cosine_quartic_upper=cosine_upper,
        rational_two_time_gap_coefficient=factor,baseline_tensor_gap_lower=gap,
        full_pose_Hausdorff_lower=distance,
        full_pose_Hausdorff_over_initial_diameter_lower=distance/diameter,
        whole_radius_upper=radius,whole_support_lower=support,
        initial_diameter_upper=diameter,R93_constants=constants,
        real_activity_interval_excludes_zero=a>0,
        all_orthogonal_rotations_reflections_and_translations_included=True,
        distances_are_between_complete_surface_sets=True,
        each_witness_compared_with_original_time_zero=True,
        witness_is_at_least_one_of_midpoint_or_final_time=True,
        which_individual_witness_is_nonzero_identified=False,
        declared_time_range_or_endpoints_changed=False,
        final_endpoint_alone_certified=False,
        same_time_witness_as_held_change_claimed=False,
        held_condition_paid=False,
        imaginary_activity_assumed_zero=False,y_reflection_assumed=False,
        C3_z_reflection_and_complete_cap_decomposition_required=True,
        even_linear_time_grid_retains_both_exact_witnesses=True,
        actual_field_or_new_geometry_certified=False,
        fixed_g_convergence_or_README_completion_claimed=False)


def source_contract():
    r93()
    return dict(schema=SCHEMA,source=ref(__file__),R93_source=ref(R93_SOURCE),
        finite_pose_sampling_or_pose_optimization_used=False,
        complete_surface_source_reader=False,
        exact_time_witnesses=['1/2','1'],original_time_domain_kept=True,
        supported_exact_phase_end_interval='0<phase_end<=1',
        actual_complex_modulus_or_imaginary_activity_not_assumed=True,
        new_actual_field_or_bound_produced=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe',action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe or the explicit conditional rational Python API')
    print(json.dumps(encode(source_contract()),indent=2,allow_nan=False),flush=True)


if __name__ == '__main__':
    main()

