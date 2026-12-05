"""Reuse a measured G5 material tangent for search within one H080 fixed-gap control."""
from hashlib import sha256
from pathlib import Path
from time import monotonic

import numpy as np

from contact_F15_30deg_fine_4f20805d import check, raw


class _GradientFallback:
    """Run the original relaxer's L-BFGS-B stage after its four search slots."""
    def __init__(self, control, reason):
        self.control = control
        self.reason = reason

    def __getattr__(self, name):
        return getattr(self.control, name)

    def local_matrix(self, predictor, x, d, guard, validated):
        return None, dict(search_slots_finished=True, reason=self.reason)


def _contact_matrix(control, x, d, guard, validated):
    from contact_loaded_tangent_4f20805d import assemble_loaded, validate_loaded

    p = control.p
    hc, gc, active, meta = assemble_loaded(control.cp, x, control.theta, d, p.penalty, control.W,
                                           spring_stiffness=control.stiffness, guard=guard)
    key = meta['active_set_sha256']
    if key not in validated:
        tests = validate_loaded(control.cp, x, control.theta, d, p.penalty, control.W, hc, gc, active, meta,
                                p.hessian_step, spring_stiffness=control.stiffness, guard=guard)
        if not (tests['all_probed_HVPs_consistent'] and tests['all_probed_active_sets_unchanged']):
            return None, key
        validated.add(key)
    return hc, key


def _step(matrix, gradient):
    lam, modes = np.linalg.eigh(matrix)
    floor = max(1.e-7, 1.e-8 * max(abs(lam)))
    step = -(modes @ ((modes.T @ gradient) / np.maximum(lam, floor)))
    slope = float(gradient @ step)
    return step, slope, float(lam[0])


def _relax(original, control, objective, predictor, x, d, first, save, guard, events):
    """Use the original fixed-gap solver's target, line search and unconverged fallback."""
    W = control.W
    if (objective is not predictor or objective.name != 'g5t512' or W.shape != (639, 633) or
            control.p.h != .8 or control.p.gap != 'fixed' or control.p.end != 'free'):
        return original(control, objective, predictor, x, d, first, save, guard, events)
    check(objective.stream.old is control.shell and control.A.shape == (6, 639) and not control.soft and
          control.stiffness is None and np.array_equal(d, np.zeros(2)) and first[1].shape == (633,) and
          first[2]['x_sha256'] == raw(x) and first[2]['d_sha256'] == raw(d) and
          first[2]['source_rule'] == objective.name and first[2]['operator_identity'] == control.operator_identity,
          'Expected this actual G5 field, fixed gap, six polar rows and current drive')
    current = first
    if control.allowed(current[2]):
        return x, d, current

    validated = set()
    material = None
    origin = None
    calibration = None
    stop = 'four accepted search slots'
    # All memory is local to this call and this angle. The next control begins with its own material matrix.
    for slot in range(4):
        guard()
        hc, activity = _contact_matrix(control, x, d, guard, validated)
        if hc is None:
            stop = 'original active-set derivative probes did not resolve the current contact'
            break
        accepted = False
        # If a carried direction fails its full-step test, retry at the same x with a new G5 material H.
        for attempt in range(2):
            guard()
            carried = material is not None
            started = monotonic()
            if not carried:
                material, calibration = objective.stream.tangent(x, W)
                origin = raw(x)
                check(material.shape == (633, 633) and np.isfinite(material).all(),
                      'Nonfinite or incomplete current G5 material tangent')
            assembled = hc + material
            matrix = (assembled + assembled.T) / 2.
            event = dict(stage='within_control_material_search', slot=slot, attempt=attempt, measure=objective.name,
                         control=control.operator_identity, x_sha256=raw(x), d_sha256=raw(d),
                         material_linearization_x=origin, carried_material=carried,
                         material_HVP_error_at_linearization=calibration, current_active_set=activity,
                         material_and_assembly_s=monotonic()-started, trials=[])
            events.append(event)
            try:
                step, slope, smallest = _step(matrix, current[1])
            except np.linalg.LinAlgError:
                event['failed_direction'] = 'eigendecomposition'
                material = None
                if carried:
                    continue
                break
            event.update(slope_Nmm=slope if np.isfinite(slope) else None, smallest_search_eigenvalue=smallest)
            if not np.isfinite(step).all() or not np.isfinite(slope) or slope >= 0.:
                event['failed_direction'] = 'non-descent'
                material = None
                if carried:
                    continue
                break
            for power in range(1 if carried else 20):
                guard()
                alpha = 2.**(-power)
                change = alpha * step
                tx, td = control.trial(x, d, change)
                try:
                    trial = control.read(objective, tx, td)
                except ValueError as exc:
                    if str(exc) != 'Degenerate or nonfinite fine-rule field':
                        raise
                    event['trials'].append(dict(alpha=alpha, degenerate=True))
                    continue
                energy, g, obs = trial
                check(obs['source_rule'] == objective.name and obs['operator_identity'] == control.operator_identity,
                      'Changed high-source control during its search')
                ok = bool(obs['proper_pose'] and obs['constraint_residual'] < 1.e-7 and
                          np.isfinite(energy) and np.isfinite(g).all() and energy <= current[0] + 1.e-4*alpha*slope)
                event['trials'].append(dict(alpha=alpha, energy_J=energy/1000., projected_inf=obs['projected_inf'],
                                            accepted=ok, proper_pose=obs['proper_pose'], constraint=obs['constraint_residual']))
                if not ok:
                    continue
                predicted = -(alpha*slope + .5*float(change @ matrix @ change))
                ratio = float((current[0] - energy)/predicted) if predicted > 0. else None
                if ratio is not None and not np.isfinite(ratio):
                    ratio = None
                # These thresholds only determine whether the next direction rebuilds H.
                refresh = alpha < .5 or ratio is None or not .15 <= ratio <= 2.
                event.update(accepted=True, gain_ratio=ratio, refresh_at_next_field=refresh, x_after=obs['x_sha256'])
                x, d, current = tx, td, trial
                save(x, d, obs)
                accepted = True
                if refresh:
                    material = None
                break
            if accepted:
                break
            material = None
            event['accepted'] = False
            if not carried:
                break
        if not accepted:
            stop = 'current material and true G5 line search exhausted'
            break
        if control.allowed(current[2]):
            return x, d, current
    # The original routine has already spent its matrix slots. Giving it no matrix invokes the
    # original L-BFGS-B code, including its actual objective, restart policy and proper-pose storage.
    fallback = _GradientFallback(control, stop)
    return original(fallback, objective, objective, x, d, current, save, guard, events)


def install(source_module, stack):
    """Install after the frozen shell loads and before the owner's local import of relax."""
    source = Path(source_module.__file__)
    check(source.name == 'contact_source_predict_correct_4f20805d.py' and
          sha256(source.read_bytes()).hexdigest() == '63fde1f4b2b64c24c1277cbde94dffcaf826dcf879f5e51b9025087ae676ce63',
          'Different original local matrix, line search or fallback implementation')
    original = source_module.relax
    check(original.__module__ == source_module.__name__ and original.__name__ == 'relax',
          'The source solver already has another integration')

    def select(control, objective, predictor, x, d, first, save, guard, events):
        return _relax(original, control, objective, predictor, x, d, first, save, guard, events)

    stack.callback(setattr, source_module, 'relax', original)
    source_module.relax = select
