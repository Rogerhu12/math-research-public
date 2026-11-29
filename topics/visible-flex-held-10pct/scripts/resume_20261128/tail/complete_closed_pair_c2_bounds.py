"""Exact assembly of a complete finite-pair C2 bound in a common atlas.

This algebra has no accepted-field gate.  Its caller must provide complete
same-physical-coordinate prefix/cut and Cartesian-tail bounds, the complete
true-core difference, and identical physical background/cap/cylinder data.
No numerical position, supplied jet, phase sample or chosen alignment is
used.  The proof and source-binding responsibilities are in the paired entry.
"""
from fractions import Fraction as Q
from math import isqrt

SIX = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def nonnegative(value, name):
    if isinstance(value, (float, bool)):
        raise TypeError(name+' must be an explicit rational, not a rounded scalar')
    value = Q(value)
    if value < 0:
        raise ValueError(name+' must be nonnegative')
    return value


def positive(value, name):
    value = nonnegative(value, name)
    if not value:
        raise ValueError(name+' must be positive')
    return value


def sqrt_upper(value):
    """Exact decimal upper bound, with the original tail's 100-digit scale."""
    value = nonnegative(value, 'squared norm')
    scale = 10**100
    numerator = value.numerator*scale*scale
    root = isqrt(numerator//value.denominator)
    if root*root*value.denominator < numerator:
        root += 1
    answer = Q(root, scale)
    if answer*answer < value:
        raise ArithmeticError('The exact square-root upper inequality failed')
    return answer


def six(value):
    if set(value) != set(SIX):
        raise ValueError('Require all six spatial multi-indices')
    return {key:nonnegative(value[key], 'complete two-jet bound') for key in SIX}


def norms(value):
    value = six(value)
    first = value[1, 0]**2+value[0, 1]**2
    second = value[2, 0]**2+2*value[1, 1]**2+value[0, 2]**2
    return dict(position=value[0, 0], gradient_Frobenius_squared=first,
        Hessian_Frobenius_squared=second,
        gradient_Frobenius_upper=sqrt_upper(first),
        Hessian_Frobenius_upper=sqrt_upper(second),
        coordinate_C2_upper=max(value[0, 0], sqrt_upper(first), sqrt_upper(second)))


def assemble(prefix, core, tail, *, cap_height_difference, cut_radius,
             cuff_radius, curvature, phase_end, arclength_radius_second_upper):
    """Complete common-atlas comparison, uniformly for alpha in [0,Omega].

    The signed common (s,theta) chart covers the cylinder, both prefix/cut
    pieces, and both tails down to R=a/2.  It joins two regular Cartesian
    pole charts R<=a.  Tail-internal deep/collar knots need not coincide.
    Their complete common-R certificate already compares both definitions.
    """
    prefix = six(prefix)
    core = [nonnegative(x, 'true core derivative difference') for x in core]
    if len(core) != 3 or set(tail) != {'position', 'first', 'second'}:
        raise ValueError('Require core orders 0..2 and the entire Cartesian tail bound')
    b0, b1, b2 = (nonnegative(tail[key], 'complete Cartesian tail bound')
                  for key in ('position', 'first', 'second'))
    Rc, a, k, omega = (positive(value, name) for value, name in (
        (cut_radius, 'fixed physical cut radius'), (cuff_radius, 'fixed cuff radius'),
        (curvature, 'fixed circle curvature'), (phase_end, 'common exact phase end')))
    rss = nonnegative(arclength_radius_second_upper, 'true background R_ss bound')
    if isinstance(cap_height_difference, (float, bool)):
        raise TypeError('The signed cap height difference must be an explicit rational')
    height = nonnegative(abs(Q(cap_height_difference)), 'absolute cap height difference')
    if not a < Rc or height > b0:
        raise ValueError('The common pole chart or inherited complete height bound changed')
    cylinder = {(0, 0):core[0], (1, 0):Q(0), (0, 1):core[1],
                (2, 0):Q(0), (1, 1):Q(0), (0, 2):core[2]}
    # D(E o x)=DE Dx; D2(E o x)=D2E[Dx,Dx]+DE D2x.
    # x=R(s)e_theta, |R_s|<=1, |R_ss|<=rss, and R<=Rc.
    tail_arc = {(0, 0):b0, (1, 0):b1, (0, 1):Rc*b1,
                (2, 0):b2+rss*b1, (1, 1):b1+Rc*b2,
                (0, 2):Rc*b1+Rc*Rc*b2}
    # The two complete fixed graph functions coincide, including every
    # rational-marker harmonic. Only the absolute pole height can differ.
    disk = {key:(height if key == (0, 0) else Q(0)) for key in SIX}
    common = {key:max(prefix[key], cylinder[key], tail_arc[key]) for key in SIX}
    # O_R-O_L = Gamma_R(pi/3)-Gamma_L(pi/3): k and true pi/3 are identical.
    # ||I-R_(k alpha)|| <= |k alpha|.  No center/rigid alignment is chosen.
    translation = k*omega*core[0]
    held_common, held_disk = dict(common), dict(disk)
    held_common[0, 0] += translation
    held_disk[0, 0] += translation
    common_norm, disk_norm = norms(held_common), norms(held_disk)
    return dict(prefix_cut_six=prefix, cylinder_six=cylinder,
        complete_tail_common_arclength_six=tail_arc,
        complete_marker_disk_six=disk,
        unheld_common_arclength_six=common,
        held_common_arclength_six=held_common, held_Cartesian_disk_six=held_disk,
        held_common_arclength_norms=common_norm, held_Cartesian_disk_norms=disk_norm,
        all_phase_coordinate_C2_upper=max(common_norm['coordinate_C2_upper'],
                                          disk_norm['coordinate_C2_upper']),
        all_phase_position_upper=max(held_common[0, 0], held_disk[0, 0]),
        held_center_difference_upper=core[0],
        held_frame_translation_difference_upper=translation,
        exact_cap_height_difference=Q(cap_height_difference),
        fixed_cut_radius=Rc, fixed_cuff_radius=a,
        common_arclength_tail_radius_interval=[a/2, Rc],
        Cartesian_pole_radius_interval=[Q(0), a],
        positive_chart_overlap_radius_interval=[a/2, a],
        common_curvature=k, common_phase_end=omega,
        true_arclength_radius_second_upper=rss,
        derivative_rotation_changes_norm=False,
        marker_spatial_derivatives_cancel_exactly=True)


def encode(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {str(key):encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value
