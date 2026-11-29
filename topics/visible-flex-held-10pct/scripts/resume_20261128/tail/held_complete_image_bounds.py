#!/usr/bin/env python3
"""Exact R3/R54 whole-image bounds and explicit numerical-query debts.

These are scalar consequences, not a complete-field source gate.  The caller
must establish the true unit-speed C3 core, its exact circular material arc,
the full C3 closed family, a positive central cylinder and the same initial D.
No finite Gauss position, sampled center or material-point displacement is
substituted for those hypotheses.  Floats are rejected in this algebra layer.
"""
from fractions import Fraction as Q

SCHEMA = 'exact-complete-image-held-and-finite-query-transfer-v1'
PI_LOWER = Q(3)
PI_UPPER = Q(22, 7)
SQRT_THREE_LOWER = Q(433, 250)


def exact(value, name):
    if isinstance(value, (bool, float)):
        raise TypeError(name+' requires an explicit rational, not a display float')
    return Q(value)


def nonnegative(value, name):
    value = exact(value, name)
    if value < 0:
        raise ValueError(name+' must be nonnegative')
    return value


def sine_lower(argument):
    argument = exact(argument, 'sine argument')
    if not 0 < argument <= 1:
        raise ValueError('This rational branch requires a sine argument in (0,1]')
    return argument-argument**3/6


def full_image_bounds(*, curvature, halfwidth, transition, phase_end,
                      held_width, cylinder_half_length, diameter_upper):
    k, S, b, omega, width, h, D = (exact(value, name) for value, name in (
        (curvature, 'literal circle curvature'), (halfwidth, 'literal halfwidth'),
        (transition, 'literal transition'), (phase_end, 'declared phase end'),
        (held_width, 'material grip width'), (cylinder_half_length, 'literal half cylinder'),
        (diameter_upper, 'same full initial diameter upper')))
    if min(k, S, b, omega, width, h, D) <= 0:
        raise ValueError('All actual geometry and grip quantities must be positive')
    # This simple sufficient test includes the entire actual R87 window.
    # A later wider window needs its own true-pi lower enclosure, not a float.
    if S+b >= PI_LOWER/3:
        raise ValueError('The complete material window must fit using the proved true-pi lower bound')
    low, high = (omega-width)/2, (omega+width)/2
    margin = S-high
    if margin <= 0:
        raise ValueError('The entire grip sweep must lie strictly inside the exact circle arc')
    x, y = k*width/2, k*omega/2
    grip = (2/k)*sine_lower(x)
    coefficient = SQRT_THREE_LOWER/k-2*PI_UPPER/3
    if coefficient <= 0:
        raise ValueError('The proved uniform circle-center lower bound is not positive')
    center = 1/k-2*PI_UPPER/(3*SQRT_THREE_LOWER)
    held = coefficient*sine_lower(y)
    margins = dict(grip_diameter=grip-D/5, whole_image_held=held-D/10)
    return dict(schema=SCHEMA, curvature=k, material_halfwidth=S,
        transition=b, phase_end=omega, held_width=width,
        cylinder_half_length=h, cylinder_total_length=2*h,
        original_time_interval=[Q(0), Q(1)], original_phase_interval=[Q(0), omega],
        grip_offsets_from_true_halfperiod=[low, high],
        complete_sweep_offsets=[-high, high], strict_window_margin=margin,
        true_halfperiod_definition='pi/3', true_core_period_definition='2*pi/3',
        complete_core_length= '2*pi', circle_center_lower=center,
        grip_chord_argument=x, terminal_held_argument=y,
        grip_diameter_strict_lower=grip, whole_image_held_strict_lower=held,
        initial_diameter_upper=D, exact_margins=margins,
        grip_diameter_over_initial_D_strict_lower=grip/D,
        held_over_initial_D_strict_lower=held/D,
        grip_diameter_gate_passed=margins['grip_diameter'] >= 0,
        whole_image_ten_percent_gate_passed=margins['whole_image_held'] >= 0,
        grip_has_two_dimensional_interior=True,
        held_witness_time=Q(1), held_witness_is_complete_image_Hausdorff=True,
        finite_pose_alignment_or_material_point_witness_used=False,
        exact_held_identity_requires_true_integral_circle=True,
        numerical_query_errors_assumed_zero=False)


def query_transfer(bounds, *, initial_unheld_position_error,
                   final_unheld_position_error, circle_center_error,
                   initial_rigid_evaluation_error=Q(0),
                   final_rigid_evaluation_error=Q(0)):
    """Conditional C0 transfer to a numerical evaluator of the same family.

    Each input is a *uniform proved* bound, not a sampled maximum.  The two
    unheld errors cover every component and every implementation error in G.
    The rigid errors additionally pay phase/trigonometric/linear-operation
    evaluation; no floating rotation is silently treated as exact.
    For the exact algebraic held frame with center error eO, its additional
    error is <= k*Omega*eO, since ||I-R_(k*Omega)|| <= k*Omega.
    """
    e0, e1, eo, r0, r1 = (nonnegative(value, name) for value, name in (
        (initial_unheld_position_error, 'whole initial unheld position error'),
        (final_unheld_position_error, 'whole final unheld position error'),
        (circle_center_error, 'same true circle-center error'),
        (initial_rigid_evaluation_error, 'initial rigid evaluation error'),
        (final_rigid_evaluation_error, 'final rigid evaluation error')))
    k, omega = bounds['curvature'], bounds['phase_end']
    E0, E1 = e0+r0, e1+k*omega*eo+r1
    D = bounds['initial_diameter_upper']+2*E0
    grip = bounds['grip_diameter_strict_lower']-2*E0
    held = bounds['whole_image_held_strict_lower']-E0-E1
    return dict(status='conditional_same_evaluator_C0_transfer_only',
        initial_held_position_error=E0, final_held_position_error=E1,
        numerical_initial_diameter_upper=D,
        numerical_grip_diameter_strict_lower=grip,
        numerical_whole_image_held_strict_lower=held,
        exact_margins=dict(grip_diameter=grip-D/5, whole_image_held=held-D/10),
        numerical_endpoint_grip_fixing_defect_upper=E0+E1,
        numerical_grip_exactly_fixed_proved=False,
        whole_uniform_error_inputs_actually_certified_here=False,
        derivative_metric_embedding_or_reach_transferred=False)


def center_query_error(*, true_core_position_error, literal_halfperiod_error,
                       curvature, arithmetic_error=Q(0)):
    """Debt for O~=Gamma~(Lhat)-e(Lhat)/k versus true O at L=pi/3.

    Unit material speed and |e'|=1 pay the literal-vs-true halfperiod.  The
    first argument must already bound Gamma~ at Lhat against the true core;
    beta/primitive/normalization errors cannot be omitted from that bound.
    """
    k = exact(curvature, 'same literal curvature')
    if k <= 0:
        raise ValueError('The circle curvature must be positive')
    values = [nonnegative(value, name) for value, name in (
        (true_core_position_error, 'complete true core position error'),
        (literal_halfperiod_error, 'true halfperiod argument error'),
        (arithmetic_error, 'center arithmetic/trigonometric error'))]
    return values[0]+(1+1/k)*values[1]+values[2]


def encode(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {key:encode(item) for key,item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value
