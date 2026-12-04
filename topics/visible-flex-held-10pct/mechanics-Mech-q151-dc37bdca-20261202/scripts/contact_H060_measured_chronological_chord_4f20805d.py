"""Predict along the last two measured body shapes using their G5 gradients at the new hand angle."""
from math import isfinite

import numpy as np

from contact_F15_30deg_fine_4f20805d import check, raw


def scalar_prediction(directional_at_older, directional_at_last, control_step_ratio):
    """Use a positive measured secant curvature, or the ratio of two same-sense angle steps."""
    if not all(isfinite(v) for v in (directional_at_older, directional_at_last, control_step_ratio)):
        return None
    if directional_at_last >= 0. or control_step_ratio <= 0.:
        return None
    curvature = directional_at_last - directional_at_older
    scale = min(1., control_step_ratio)
    if curvature <= 0.:
        return scale, 'ratio of adjacent angle steps'
    return min(scale, -directional_at_last / curvature), 'measured secant at the next hand angle'


def previous_shell_gradient(rule, x):
    state = raw(x)
    stored = rule.history.doc.get('same_field_material', {}).get(rule.name, {})
    if state not in rule.values and state not in stored:
        return None
    before = rule.traversals
    _, gradient, _ = rule(x)
    check(rule.traversals == before and gradient.shape == x.shape, 'Different stored source derivative')
    return gradient


def predict(history, index, flags, previous, control, fine, x, d, save, guard):
    """Try only a fresh chronological step, retaining every earlier solution and the original released states."""
    audit = {'index': index, 'source_rule': fine.name, 'accepted': False, 'new_fine_reads': 0}
    def skip(reason):
        audit['reason'] = reason
        return x, d, audit

    if index < 2 or flags or control.soft or np.any(d):
        return skip('Initial step, requested event, or control outside the fixed-finger predictor')
    px, pd, latest = previous
    if not np.array_equal(x, px) or not np.array_equal(d, pd):
        return skip('A later candidate already exists at the requested hand angle')
    if (latest.get('selected_spectrum_classification') == 'resolved_negative'
            or latest.get('selected_seed') == 'same_control_native'):
        return skip('Preceding negative mode or restart from a different seed')
    if str(index-2) not in history.doc['nodes']:
        return skip('Earlier temporal node is unavailable')
    ox, od, older = history.restore(index-2)
    if latest['source_predecessor'] != older['endpoint'] or not np.array_equal(od, pd):
        return skip('The two completed states are not consecutive fixed-finger predecessors')
    if 'actual' in older and 'actual' in latest:
        old_contact = np.asarray(older['actual']['finger_area_mm2']) > 0.
        new_contact = np.asarray(latest['actual']['finger_area_mm2']) > 0.
        if not np.array_equal(old_contact, new_contact):
            return skip('A finger gained or lost unilateral contact on the previous step')
    theta = float(np.rad2deg(control.theta))
    prior_angle = latest['theta_deg'] - older['theta_deg']
    following_angle = theta - latest['theta_deg']
    if prior_angle == 0. or following_angle*prior_angle <= 0.:
        return skip('The hand stopped or reversed direction')
    v = px - ox
    if not np.any(v):
        return skip('Identical successive shapes')
    gs0, gs1 = previous_shell_gradient(fine, ox), previous_shell_gradient(fine, px)
    if gs0 is None or gs1 is None:
        return skip('A stored fine-rule shell gradient is unavailable')
    guard()
    gc0 = control.cp.value(ox, control.theta, od, control.p.penalty)[1]
    gc1 = control.cp.value(px, control.theta, pd, control.p.penalty)[1]
    D0, D1 = float((gs0+gc0) @ v), float((gs1+gc1) @ v)
    audit.update(older=older['endpoint'], latest=latest['endpoint'], source_predecessor_x=raw(px),
                 starting_gradients=[raw(gs0),raw(gs1)], control_angle_degrees=theta,
                 directional_at_older_Nmm=D0, directional_at_last_Nmm=D1)
    selected = scalar_prediction(D0, D1, following_angle/prior_angle)
    if selected is None:
        return skip('Forward extrapolation does not descend at the current hand control')
    fraction, kind = selected
    before = fine.traversals
    state = control.read(fine, px, pd)
    check(fine.traversals == before, 'Repeated the source evaluation at a signed predecessor')
    audit.update(seed_energy_J=state[0]/1000., proposal=kind, trials=[])
    if control.allowed(state[2]):
        return skip('Temporal seed already passes the fine stationarity gate')
    for step_fraction in (fraction, .5*fraction):
        guard()
        candidate = px + step_fraction*v
        if np.array_equal(candidate,px):
            return skip('Prediction is smaller than coefficient resolution')
        try:
            trial = control.read(fine, candidate, pd)
        except ValueError as exc:
            if str(exc) != 'Degenerate or nonfinite fine-rule field':
                raise
            audit['trials'].append({'fraction': step_fraction, 'degenerate': True})
            audit['new_fine_reads'] = fine.traversals - before
            continue
        E, g, obs = trial
        accepted = bool(np.isfinite(E) and np.isfinite(g).all() and obs['proper_pose']
                        and obs['constraint_residual'] < 1.e-7 and E < state[0]
                        and E <= state[0] + 1.e-4*step_fraction*D1)
        audit['trials'].append(dict(fraction=step_fraction,energy_J=E/1000.,
                                    projected_inf=obs['projected_inf'],accepted=accepted))
        audit['new_fine_reads'] = fine.traversals - before
        if accepted:
            save(candidate,pd,obs)
            audit.update(accepted=True,predicted_x=raw(candidate),predicted_d=raw(pd),
                         initial_observation=state[2])
            return candidate, pd, audit
    return skip('No tested prediction lowered the true fine-rule potential')


def advance(control, predictor, fine, previous, native, theta_deg, index, flags, known, save, guard,
            restored=None, finish=None, *, stability_events, gradient_trials=8):
    """Add the inexpensive trial within the existing per-node fine-rule gradient budget."""
    import contact_held_source_event_continuation_4f20805d as events
    history = save.__self__
    ordinary_gradient = events.gradient_first
    def with_chord(ctrl, rule, x, d, record, checked, budget):
        initial_evaluations = rule.traversals
        if budget >= 2 and not (restored and restored.get('source_predecessor')):
            tx, td, report = predict(history, index, flags, previous, ctrl, rule, x, d, record, checked)
        else:
            tx, td, report = x, d, {'accepted': False, 'reason': 'Continuing the retained candidate or preserving the trial budget'}
        used = rule.traversals - initial_evaluations
        check(0 <= used <= 2, 'Unexpected fine-rule predictor traversals')
        fx, fd, trace = ordinary_gradient(ctrl,rule,tx,td,record,checked,max(0,budget-used))
        if report['accepted']:
            initial = report.pop('initial_observation')
            trace['initial'] = initial
            trace['audit']['initial_gradient_inf'] = initial['projected_inf']
            trace['audit']['initial_potential_J'] = initial['total_potential_J']
            trace['audit']['accepted_steps'] += 1
        trace['audit']['chronological_chord'] = report
        trace['audit']['trial_source_evaluations'] += used
        trace['audit']['max_trial_reads'] = budget
        return fx, fd, trace
    # A fixture has one serial quasi-static continuation. Restore the original
    # selector in all cases so that other independent consumers retain its behavior.
    events.gradient_first = with_chord
    try:
        return events.advance(control,predictor,fine,previous,native,theta_deg,index,flags,known,save,guard,
                              restored,finish,stability_events=stability_events,gradient_trials=gradient_trials)
    finally:
        events.gradient_first = ordinary_gradient
