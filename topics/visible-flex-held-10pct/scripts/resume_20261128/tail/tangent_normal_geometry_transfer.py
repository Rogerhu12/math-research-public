#!/usr/bin/env python3
"""Conditional full-C2 geometry transfer using the actual tangent projection.

This strengthens R99 without a new field or an additional derivative bound.
The same complete common atlas and target metric are required. B2/b2 are the
full vector coordinate second jets evaluated on g-unit vectors, not only II.
The exact normal equation bounds its old tangential component by mu. No
actual source, sampled maximum, low-lambda geometry or numerical field is
silently substituted for the rational theorem inputs.
"""
from fractions import Fraction as Q
import argparse
import hashlib
import json
from math import isqrt
from pathlib import Path
from types import FunctionType

import linear_time_geometry_transfer as original
import rational_time_jet_bounds as rational

SCHEMA = 'conditional-complete-C2-tangent-normal-geometry-transfer-v1'
EXPECTED_ORIGINAL = 'b8e2f64f0a09d2d0629b98e9d8350d160807474919f17350f8b54933949607b5'
EXPECTED_RATIONAL = '2fe82629e52bc916e2624403b111ca021290c8f57aa55791b9a2ff8511b3e3af'


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


for _module, _expected in ((original, EXPECTED_ORIGINAL), (rational, EXPECTED_RATIONAL)):
    if ref(_module.__file__)['sha256'] != _expected:
        raise ValueError('The frozen R99 algebra or directed rational roots changed')

positive, sqrt_upper = rational.positive, rational.sqrt_upper


def sqrt_lower(value):
    value = positive(value, 'squared lower root', zero=True)
    return Q(0) if value == 0 else value/sqrt_upper(value)


def cosine_lower_from_mu(mu, bits=80):
    """Monotone rational lower bound that tends exactly to one as mu->0.

    A direct q/sqrt_upper(q) can have tiny downward jumps when the dyadic
    ceiling changes, which is unsuitable for a minimal-integer search.
    Use the monotone floor L<=sqrt(1-mu^2), then
    sqrt(1-mu^2)=1-mu^2/(1+sqrt(1-mu^2))>=1-mu^2/(1+L).
    The final expression has no fixed precision floor in its zero-error limit.
    """
    mu = positive(mu, 'relative first error', zero=True)
    if mu >= 1 or type(bits) is not int or bits < 1:
        raise ValueError('Require 0<=mu<1 and positive dyadic precision')
    q = 1-mu*mu
    root = isqrt((q.numerator << (2*bits))//q.denominator)
    lower = Q(root, 1 << bits)
    if lower*lower > q:
        raise ArithmeticError('The exact root-floor lower inequality failed')
    return 1-mu*mu/(1+lower)


def geometry_at_errors(*, radius, support, curvature, eta,
                       normalized_coordinate_second_upper,
                       position_error, normalized_first_error,
                       normalized_coordinate_second_error):
    """Bound every Y+uE, 0<=u<=1, with one complete fixed g/atlas.

    A=DY g^(-1/2), B=DE g^(-1/2), 0<s<=sqrt(1-eta), mu=e1/s.
    From (A+uB)^T n_u=0, the old tangent projection of n_u has norm
    <=u mu. Continuity and immersion give a positive normal cosine.
    This pays the tangential coordinate-Hessian term with mu, not the
    larger full-normal-difference majorant used in the original R99.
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
        raise ValueError('Require 0<=eta<1 and 0<support<=radius')
    s = sqrt_lower(1-eta)
    mu = e1/s
    result = dict(schema=SCHEMA, conclusion_is_conditional=True,
        actual_complete_field_accepted=False, full_atlas_input_required=True,
        coordinate_second_jets_are_not_covariant_Hessians=True,
        true_radius=R, true_support=sigma, true_curvature=K, true_metric_error=eta,
        normalized_coordinate_second_upper=B2, position_error=e0,
        normalized_first_error=e1, normalized_coordinate_second_error=b2,
        true_normalized_singular_value_lower=s,
        relative_first_error_upper=mu,
        entire_straight_map_homotopy_immersed=mu < 1,
        same_target_metric_and_complete_atlas_required=True,
        sampled_quantities_used_as_proof=False,
        new_derivative_or_field_input_required=False,
        normal_equation_tangent_projection_used=True)
    if mu >= 1:
        result.update(status='conditional_immersion_margin_unresolved',
            positive_support_proved_under_hypotheses=False,
            embedding_and_reach_proved_under_hypotheses=False)
        return result

    cosine = cosine_lower_from_mu(mu)
    # The old position tangent component is at most sqrt(R^2-sigma^2).
    # min(R,...) retains a useful scale-correct upper bound even for very
    # small exact inputs compared with the dyadic root precision.
    position_tangent = min(R, sqrt_upper(R*R-sigma*sigma))
    normal_difference = mu*sqrt_upper(2/(1+cosine))
    new_radius = R+e0
    new_support = sigma*cosine-position_tangent*mu-e0
    new_curvature = (K+(mu*B2+b2)/(1-eta))/(1-mu)**2
    result.update(normal_tangent_component_upper=mu,
        normal_positive_cosine_lower=cosine,
        true_position_tangent_component_upper=position_tangent,
        normal_difference_upper=normal_difference,
        full_second_jet_tangent_cost_upper=mu*B2,
        same_orientation_proved_under_hypotheses=True,
        radius_upper=new_radius, support_lower=new_support,
        absolute_principal_curvature_upper=new_curvature,
        diameter_upper=2*new_radius,
        positive_support_proved_under_hypotheses=new_support > 0)
    if new_support <= 0:
        result.update(status='conditional_positive_support_margin_unresolved',
            embedding_and_reach_proved_under_hypotheses=False)
        return result
    reach = min(new_support, 1/new_curvature)
    result.update(status='conditional_complete_geometry_transfer_proved',
        embedding_and_reach_proved_under_hypotheses=True,
        reach_lower=reach, reach_over_diameter_lower=reach/(2*new_radius),
        theorem_used='Existing R23 positive-support normal-offset theorem on a closed C2 sphere')
    return result


def reuse(function, replacements):
    namespace = dict(function.__globals__)
    namespace.update(replacements)
    result = FunctionType(function.__code__, namespace, function.__name__,
                          function.__defaults__, function.__closure__)
    result.__kwdefaults__ = dict(function.__kwdefaults__ or {})
    result.__doc__ = function.__doc__
    return result


# The actual R98 error conversion, full Hessian gamma factor, endpoint Gram
# identity and integer sufficient-bound search are the frozen R99 code.
# Only its geometry function is explicitly this new proved bound.
at_time_grid = reuse(original.at_time_grid, {'geometry_at_errors': geometry_at_errors})
minimal_time_grid = reuse(original.minimal_time_grid, {'at_time_grid': at_time_grid})


def source_contract():
    return dict(schema=SCHEMA, source=ref(__file__), original_R99_source=ref(original.__file__),
        directed_rational_roots=ref(rational.__file__),
        original_at_time_grid_code_object_preserved=(at_time_grid.__code__ is original.at_time_grid.__code__),
        original_sufficient_integer_search_code_object_preserved=(
            minimal_time_grid.__code__ is original.minimal_time_grid.__code__),
        original_endpoint_Gram_metric_bound_and_Hessian_gamma_factor_preserved=True,
        independent_new_geometry_formula_explicitly_selected=True,
        exact_rational_inputs_only=True, accepted_field_reader=False,
        current_complete_geometry_or_time_collector_changed=False,
        actual_new_complete_field_or_constant_certified=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Use --describe or the explicit rational Python theorem API')
    print(json.dumps(source_contract(), indent=2, allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
