"""Use current G3 material or the preceding accepted angle’s G3 matrix as a search preconditioner."""

from time import monotonic


def install(control, emit, previous, remember):
    """Attach after creating the ordinary solver for this control, before its first advance."""
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import check, raw
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction

    ordinary = control.solve_candidate

    def solve(low, fine, x, d, keep, guard):
        # Leave other rules and spaces with their own original solver.
        W = control.W
        if (low.name, fine.name) != ('g3t256', 'g5t512') or W.shape not in ((639, 632), (639, 633)):
            return ordinary(low, fine, x, d, keep, guard)
        check(low.stream.old is control.shell and fine.stream.old is control.shell,
              'Different physical charts for material search and acceptance')
        current = control.read(fine, x, d)
        if control.allowed(current[2]):
            return ordinary(low, fine, x, d, keep, guard)
        guard()
        n = W.shape[1]
        expected = n + (2 if control.soft else 0)
        check(current[1].shape == (expected,) and current[2]['operator_identity'] == control.operator_identity,
              'Changed held derivative or controls')
        origin = raw(x)
        t = monotonic()
        supplied = previous is not None
        if supplied:
            parent, material = previous
            check(parent['source_rule']==low.name and parent['matrix_raw_sha256']==raw(material),
                  'Previous search block changed')
            origin = parent['linearization_x']
            calibration = parent['calibration']
        else:
            material, calibration = low.stream.tangent(x, W)
        check(material.shape == (n, n), 'Changed material search dimensions')
        event = dict(kind='previous_low_rule_material_search' if supplied else 'current_low_rule_material_search',
                     x_sha256=raw(x), linearization_x=origin, previous_material_control=parent['control'] if supplied else None,
                     previous_material_terminal_x=parent['terminal_x'] if supplied else None,
                     d_sha256=raw(d), operator=control.operator_identity,
                     search_rule=low.name, target_rule=fine.name, elapsed_s=monotonic()-t,
                     source_tangent_calibration=calibration)
        emit(event)
        rows = []
        if np.isfinite(material).all():
            radius = 2.
            for iteration in range(6):
                guard()
                contact, _, _, active = assemble_loaded(
                    control.cp, x, control.theta, d, control.p.penalty, W,
                    spring_stiffness=control.stiffness, guard=guard)
                check(contact.shape == (expected, expected), 'Changed fingertip search dimensions')
                contact[:n, :n] += material
                try:
                    step, shift = direction(contact, current[1], radius)
                except np.linalg.LinAlgError:
                    break
                except ValueError as exc:
                    if str(exc) != 'Expected a finite descent direction':
                        raise
                    break
                slope = float(current[1] @ step)
                if not np.isfinite(slope) or slope >= 0.:
                    break
                row = dict(iteration=iteration, x_sha256=raw(x), d_sha256=raw(d),
                           angle_rad=float(control.theta), slope_Nmm=slope, radius=radius,
                           regularization=shift, linearization=origin,
                           contact_activity=active['active_set_sha256'],
                           old_projected_inf=current[2]['projected_inf'], trials=[])
                gain = None
                accepted = False
                for alpha in (1., .5, .25):
                    guard()
                    v = alpha*step
                    tx, td = control.trial(x, d, v)
                    try:
                        trial = control.read(fine, tx, td)
                    except ValueError as exc:
                        if str(exc) != 'Degenerate or nonfinite fine-rule field':
                            raise
                        row['trials'].append(dict(alpha=alpha, degenerate=True))
                        continue
                    energy, gradient, observation = trial
                    ok = bool(observation['proper_pose'] and observation['constraint_residual'] < 1.e-7
                              and np.isfinite(gradient).all() and np.isfinite(energy)
                              and energy < current[0] and energy <= current[0]+1.e-4*alpha*slope)
                    row['trials'].append(dict(alpha=alpha, accepted=ok, potential_J=energy/1000.,
                                              projected_inf=observation['projected_inf']))
                    if not ok:
                        continue
                    predicted = -float(alpha*slope+.5*v@(contact@v))
                    gain = float((current[0]-energy)/predicted) if predicted > 0. else None
                    x, d, current = tx, td, trial
                    keep(x, d, observation)
                    accepted = True
                    row.update(x_after=raw(x), d_after=raw(d), gain_ratio=gain)
                    if gain is not None and gain > .7 and alpha == 1. and np.linalg.norm(v) > .65*radius:
                        radius = min(100., 2.*radius)
                    break
                rows.append(row)
                emit(dict(kind='previous_low_rule_direction' if supplied else 'current_low_rule_direction', **row))
                if not accepted or control.allowed(current[2]) or alpha < .5 or gain is None or gain < .15:
                    break
        # The ordinary solver returns immediately at a fine-rule stationary point.
        # Otherwise it starts its own true current tangent at the last accepted x and d.
        fx, fd, trace = ordinary(low, fine, x, d, keep, guard)
        trace['low_rule_material_search'] = dict(event=event, steps=rows,
                fine_projected_inf_before_ordinary=current[2]['projected_inf'])
        if not supplied and np.isfinite(material).all():
            # Only the selected stationary result can survive the enclosing history step.
            preserved=np.array(material,copy=True)
            preserved.setflags(write=False)
            remember(fx,fd,origin,control.operator_identity,calibration,preserved,low.name)
        return fx, fd, trace

    control.solve_candidate = solve
