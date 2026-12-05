"""Offer a stationary field from this measured history to the existing chronological corrector."""
import numpy as np

from contact_F15_30deg_fine_4f20805d import check, raw
from contact_loaded_tangent_4f20805d import signature, visit


def source_indices(index):
    if not 36 <= index <= 144:
        return []
    if index <= 72:
        return [(index - 36, True)]
    # At reversal, also consider the recorded outbound field at exactly this angle.
    # Once half the return exists, its measured decreasing predecessor has priority.
    candidates = [(144 - index, False)]
    if index >= 108:
        candidates.insert(0, (index - 36, True))
    return candidates


def offer(history, index, control, fine, bind, operator_at_index, record, event, guard):
    """Call before advance() reads history.candidates(index); bind uses the original material owner.

    record is the existing six-argument path callback plus its final observation. It saves the
    candidate under the actual predecessor's hashes; advance handles the mixed rule, event spectrum,
    native alternative and selected endpoint. Returning False leaves the ordinary corrector in charge.
    """
    choices = source_indices(index)
    if not choices or 'source_predecessor' in history.candidates(index):
        return False
    if str(index) in history.doc['nodes'] or str(index - 1) not in history.doc['nodes']:
        return False
    px, pd, previous = history.restore(index - 1)
    if not previous['stationary_on_fine_rule'] or not previous['sampled_stationary_chain_from_declared_anchor']:
        return False
    target = float(np.rad2deg(control.theta))
    expected = 5 * (index if index <= 72 else 144 - index)
    check(abs(target - expected) < 1.e-9, 'Changed actual chronological control')
    check(operator_at_index(index - 1) == previous['operator_identity'] and
          operator_at_index(index) == control.operator_identity, 'Different chronological operator')

    def cached(x):
        # The caller binds only an already saved derivative from the same rule and material owner.
        bind(x)
        return raw(x) in fine.values

    if not cached(px):
        return False
    guard()
    before = fine.traversals
    current = control.read(fine, px, pd)
    check(fine.traversals == before, 'Changed source for stored predecessor')
    if control.allowed(current[2]):
        return False
    _, shell_g, _ = fine(px)
    _, contact_g, finger_g, _, _ = control.cp.value(px, control.theta, pd, control.p.penalty)
    physical_g = shell_g + contact_g
    travel_g = finger_g + control.stiffness * pd if control.soft else np.zeros(2)
    for donor_index, swap in choices:
        if str(donor_index) not in history.doc['nodes']:
            continue
        x, d, donor = history.restore(donor_index)
        old = donor['actual']
        audit = dict(kind='same_history_field', index=index, donor_index=donor_index, swapped_fingers=swap,
                     actual_predecessor=previous['endpoint'], donor=donor['endpoint'], source_rule=fine.name,
                     target_operator=control.operator_identity, donor_operator=donor['operator_identity'])
        if not donor['stationary_on_fine_rule'] or not donor['sampled_stationary_chain_from_declared_anchor']:
            continue
        check(operator_at_index(donor_index) == donor['operator_identity'],
              'Different donor operator for its original control angle')
        check((old['x_sha256'], old['d_sha256'], old['source_rule']) == (raw(x), raw(d), fine.name),
              'Different stored physical donor')
        shift = abs(target - float(donor['theta_deg']))
        check(abs(shift - (180. if swap else 0.)) < 1.e-9, 'Changed angle for the stored donor')
        if not cached(x):
            audit['result'] = 'same-rule shell derivative unavailable'
            event(audit)
            continue
        mapped_d = d[::-1].copy() if swap else d.copy()
        slope = float(physical_g @ (x - px) + travel_g @ (mapped_d - pd))
        audit.update(x=raw(x), mapped_d=raw(mapped_d), slope_Nmm=slope, predecessor_energy_Nmm=current[0])
        if not np.isfinite(slope) or slope >= 0.:
            audit['result'] = 'no descending direction from actual predecessor'
            event(audit)
            continue
        trial = control.read(fine, x, mapped_d)
        check(fine.traversals == before, 'Shell was reintegrated for the stored candidate')
        limit = current[0] + 1.e-4 * slope
        audit.update(candidate_energy_Nmm=trial[0], armijo_limit_Nmm=limit, full_residual=trial[2]['projected_inf'],
                     proper_pose=trial[2]['proper_pose'], constraint_residual=trial[2]['constraint_residual'],
                     opening_N=trial[2]['finger_N'], upper_moment_Nm=trial[2]['upper_drive_torque_Nm'],
                     lower_moment_Nm=trial[2]['lower_drive_torque_Nm'])
        if not (np.isfinite(trial[0]) and np.isfinite(trial[1]).all() and control.allowed(trial[2])
                and trial[0] < current[0] and trial[0] <= limit):
            audit['result'] = 'candidate did not satisfy the current fine rule and descending step'
            event(audit)
            continue
        guard()
        cp = control.cp
        old_set, _ = visit(cp, x, np.deg2rad(donor['theta_deg']), d, control.p.penalty, 0., None, guard=guard)
        new_set, _ = visit(cp, x, control.theta, mapped_d, control.p.penalty, 0., None, guard=guard)
        mapped = {(1 - k[0], *k[1:]) for k in old_set} if swap else old_set
        radii = cp.rest_centers.copy()
        half = np.diag([-1., -1., 1.])
        center_error = float(np.max(np.abs(radii @ half.T - radii[::-1]))) if swap else 0.
        audit.update(half_turn_rest_center_max_error_mm=center_error,
                     source_active=signature(old_set), exchanged_active=signature(mapped),
                     actual_active=signature(new_set), active_symmetric_difference=len(mapped ^ new_set))
        if mapped != new_set:
            audit['result'] = 'material contact sets differ; ordinary corrector takes this step'
            event(audit)
            continue
        audit['result'] = 'accepted Armijo trial for ordinary chronological selection'
        event(audit)
        record(index, 'source_predecessor', raw(px), raw(pd), x, mapped_d, trial[2])
        return True
    return False
