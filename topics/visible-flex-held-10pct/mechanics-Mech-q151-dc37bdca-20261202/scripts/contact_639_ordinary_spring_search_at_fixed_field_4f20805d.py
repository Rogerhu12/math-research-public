"""Use the exact two fingertip travel derivatives at a fixed material field during ordinary history searches."""
from hashlib import sha256
from io import BytesIO
import inspect
from pathlib import Path
from textwrap import dedent

import numpy as np


def measured(history, rule, x, d, state):
    from contact_F15_30deg_fine_4f20805d import raw
    energy, gradient, obs = state
    buffer = BytesIO()
    np.savez_compressed(buffer, projected_gradient=gradient)
    name = history.obj(buffer.getvalue(), '.npz')
    return dict(x=raw(x), d=raw(d), travel_mm=d.tolist(), operator=obs['operator_identity'],
                source_rule=rule.name, material_traversals=rule.traversals,
                full_gradient_npz='path_objects/' + name, full_gradient_raw_sha256=raw(gradient),
                projected_inf=obs['projected_inf'], travel_gradient_N=gradient[-2:].tolist(),
                opening_reaction_N=obs['finger_N'], area_mm2=obs['finger_area_mm2'],
                contact_J=obs['contact_J'], spring_J=obs['finger_J'], total_Nmm=float(energy))


def spring_steps(control, rule, x, d, save, guard, history, emit, index, remaining):
    from contact_F15_30deg_fine_4f20805d import check, raw
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction

    record = dict(index=index, accepted_steps=0, attempts=[])
    if (not control.soft or rule.name != 'g5t512' or x.shape != (639,) or d.shape != (2,) or
            control.W.shape not in ((639, 632), (639, 633)) or remaining <= 0 or raw(x) not in rule.values):
        return d, None, record
    guard()
    traversals = rule.traversals
    current = control.read(rule, x, d)
    check(rule.traversals == traversals, 'Expected the actual cached same-field G5 material gradient')
    initial = current[2]
    for iteration in range(min(2, remaining)):
        guard()
        if control.allowed(current[2]) or np.max(abs(current[1][-2:])) <= control.p.gtol:
            break
        # Zero shell columns leave exactly the two physical travel coordinates in the original assembly.
        local_H, local_g, _, active = assemble_loaded(control.cp, x, control.theta, d, control.p.penalty,
                    control.W[:, :0], spring_stiffness=control.stiffness, guard=guard)
        before = measured(history, rule, x, d, current)
        item = dict(iteration=iteration, before=before, active_before=active['active_set_sha256'], trials=[])
        record['attempts'].append(item)
        if (local_H.shape != (2, 2) or not np.isfinite(local_H).all() or
                not np.allclose(local_g, current[1][-2:], rtol=2e-7, atol=2e-8)):
            item['fallback'] = 'original travel derivative did not replay'
            break
        try:
            step, shift = direction(local_H, local_g, 2.)
        except np.linalg.LinAlgError:
            item['fallback'] = 'travel search matrix singular'
            break
        except ValueError as exc:
            if str(exc) != 'Expected a finite descent direction':
                raise
            item['fallback'] = 'no finite travel descent'
            break
        slope = float(current[1][-2:] @ step)
        if not np.isfinite(slope) or slope >= 0.:
            item['fallback'] = 'no negative full-gradient work'
            break
        item.update(full_gradient_slope_Nmm=slope, regularization=float(shift))
        accepted = False
        for alpha in (1., .5, .25):
            guard()
            trial_d = d + alpha*step
            try:
                trial = control.read(rule, x, trial_d)
            except ValueError as exc:
                if str(exc) != 'Degenerate or nonfinite fine-rule field':
                    raise
                item['trials'].append(dict(alpha=alpha, accepted=False, invalid=True))
                continue
            if not np.isfinite(trial[0]) or not np.isfinite(trial[1]).all():
                item['trials'].append(dict(alpha=alpha, accepted=False, invalid=True))
                continue
            check(rule.traversals == traversals, 'A travel-only trial reintegrated the material shell')
            ok = bool(np.isfinite(trial[0]) and np.isfinite(trial[1]).all() and trial[2]['proper_pose'] and
                      trial[2]['constraint_residual'] < 1.e-7 and trial[0] < current[0] and
                      trial[0] <= current[0] + 1.e-4 * alpha * slope)
            audit = dict(alpha=alpha, accepted=ok, after=measured(history, rule, x, trial_d, trial))
            item['trials'].append(audit)
            emit(dict(kind='fixed_shell_travel_trial', index=index, iteration=iteration,
                      before=before, slope_Nmm=slope, trial=audit))
            if ok:
                d, current = trial_d, trial
                save(x, d, current[2])
                record['accepted_steps'] += 1
                accepted = True
                break
        if not accepted:
            break
    check(rule.traversals == traversals, 'A fixed-shell travel correction traversed the material source')
    record['extra_material_traversals'] = rule.traversals - traversals
    return d, initial, record


def install(stack):
    """Install after the caller restores the frozen numerical modules; restore the original search on exit."""
    import contact_639_chronological_chord_and_halfturn_4f20805d as chronology

    if sha256(Path(chronology.__file__).read_bytes()).hexdigest() != '0103ea71ddfa5fe64203ed480f4fa98e0b86305c3b91620d1f9e5749bbad4ada':
        raise ValueError('Different chronological source selector')
    original = chronology.ChronologicalSearch.advance
    code = dedent(inspect.getsource(original))
    old = 'fx,fd,trace=ordinary_gradient(ctrl,rule,tx,td,record,deadline,max(0,budget-used))'
    new = '''remaining=max(0,budget-used)
        travel=dict(accepted_steps=0)
        spring_initial=None
        if ordinary_node and ctrl.soft:
            td,spring_initial,travel=spring_steps(ctrl,rule,tx,td,record,deadline,history,self.emit,index,remaining)
        replaced=travel['accepted_steps']
        fx,fd,trace=ordinary_gradient(ctrl,rule,tx,td,record,deadline,remaining-replaced)
        if replaced:
            trace['initial']=spring_initial
            trace['audit'].update(initial_gradient_inf=spring_initial['projected_inf'],
                                  initial_potential_J=spring_initial['total_potential_J'])
            trace['audit']['accepted_steps']+=replaced
        trace['audit']['fixed_shell_finger_search']=travel'''
    # The replacement is inside the nested gradient(), in the dedented class method.
    if code.count(old) != 1:
        raise ValueError('Different fine-gradient search interface')
    namespace = dict(original.__globals__, spring_steps=spring_steps)
    exec(compile(code.replace(old, new), str(Path(__file__).resolve())+'::travel_search', 'exec'), namespace)
    stack.callback(setattr, chronology.ChronologicalSearch, 'advance', original)
    chronology.ChronologicalSearch.advance = namespace['advance']
