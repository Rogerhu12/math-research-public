"""Represent an actual 60-degree single-chord field in the common five-degree material space.

The old chord contains true F60. The common frame's 60-degree label is the
retained seed, whose six jets must be measured at the actual coefficient.
A geometrically close transfer is only an initial candidate for source replay.
"""
import numpy as np

from fold_measured_24_material_space_4f20805d import SELECT, phase, require, radial


def transfer(chord_shell, common, x):
    parent = chord_shell.legacy_parent
    n = parent.size
    require(n == 3720 and chord_shell.size == n + 1 and common.size == n + len(SELECT)
            and common.phase_parent is parent and np.shape(x) == (n + 1,),
            'Different 60-degree M9 retained space')
    norm = float(chord_shell.chord_norm)
    require(np.isfinite(norm) and norm > 0., 'Missing signed native chord normalization')
    # The chord is [F55/2 + F65/2 - F60]/norm.  A and the common cap mark cancel.
    # The true F60 minus its retained seed is the only unevaluated direction.
    column = np.zeros(common.size)
    for angle, weight in ((55, .5), (65, .5), (60, -1.)):
        index = phase.DEGREES.index(angle)
        column[:n] += (weight / norm) * parent.phase_seed(angle)
        if angle != 60:
            k = int(np.flatnonzero(SELECT == index)[0])
            column[n+k] = (weight / norm) * common.phase_units[index]
    y = column * float(x[-1])
    y[:n] += x[:n]
    old_offset, old_rows = chord_shell.projected_equator(np.deg2rad(60.))
    new_offset, new_rows = common.projected_equator(np.deg2rad(60.))
    value_error = max(np.max(np.abs((new_offset + new_rows@y) - (old_offset + old_rows@x))),
                      np.max(np.abs(common.gauge@y - chord_shell.gauge@x)))
    require(np.isfinite(y).all() and value_error < 1.e-8, 'Transferred field changed C, S or the body frame')

    def read_views(original, candidate):
        def error(actual, reference):
            absolute = np.max(np.abs(actual - reference), axis=(1,2,3))
            return absolute, absolute / np.maximum(1., np.max(np.abs(reference), axis=(1,2,3)))
        cabs, crel = error(candidate.basis.apply(column), original.basis.extra[-1])
        xabs, xrel = error(candidate.jets(y), original.jets(x))
        require(np.isfinite([cabs,crel,xabs,xrel]).all(), 'Nonfinite material transfer witnesses')
        return dict(column_absolute=cabs.tolist(), column_relative=crel.tolist(),
                    actual_field_absolute=xabs.tolist(), actual_field_relative=xrel.tolist())

    jets = [{'chart':'native', **read_views(chord_shell,common)}]
    for chart, side, q, u, tag in phase.single.probe_sets(parent):
        old_view = chord_shell.sample(chart,q,u,side)
        new_view = common.sample(chart,q,u,side)
        jets.append(dict(chart=chart,side=side,sample=tag,**read_views(old_view,new_view)))
    measured = max(max(row['actual_field_relative']) for row in jets)
    require(measured < 1.e-7, 'Actual single-chord state did not transfer at the original six-jet tolerance')
    return y, column, dict(source_field=radial.digest(x), candidate_field=radial.digest(y),
        old_chord_coefficient=float(x[-1]), native_chord_norm=norm,
        candidate_column=radial.digest(column), material_control_gauge_absolute=float(value_error),
        column_relative_max=max(max(row['column_relative']) for row in jets),
        actual_field_relative_max=measured, tested_jets=jets,
        G3_G5_replay_still_required=True, stored_deformed_matrix_reused=False)


def gradient_on_original_coordinates(common_gradient, column):
    """Pull back one new physical gradient for comparison with the signed old one."""
    gradient = np.asarray(common_gradient)
    require(gradient.shape == column.shape == (3744,) and np.isfinite(gradient).all(),
            'Different complete common gradient')
    return np.r_[gradient[:3720], column @ gradient]
