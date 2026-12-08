"""Propose a future free50 direction from recent measured total-gradient pairs.

This module performs small array algebra only. The accepted shell secant_y
arrays are not total gradients and are never substituted for endpoint forces.
"""
import math

SCHEMA = 'q151-H080-free50-recent-positive-total-gradient-lbfgs-policy-v1'
MODE = 'recent positive total-gradient L-BFGS'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def validate_policy(p):
    check(p['schema'] == SCHEMA and p['history_window'] == 4 and
          p['first_transition'] == 17 and p['positive_curvature_relative'] == 1.e-9 and
          p['maximum_unit_step'] == 1 and p['direction_mode'] == MODE and
          p['fallback_mode'] == 'new diagonal descent',
          'Different registered recent total-gradient direction policy')


def propose(np, raw, g, h, radius, samples, policy):
    """Return (delta, inputs, record) or (None, None, reason).

    Samples are the original last-four history_samples, with their independently
    measured endpoint total gradients. Missing endpoints have already been
    skipped by that signed reader. No material source is evaluated here.
    """
    validate_policy(policy)
    check(g.ndim == 1 and h.shape == (len(g), len(g)) and math.isfinite(radius) and
          radius > 0 and len(samples) <= policy['history_window'],
          'Different recent-gradient proposal dimensions')
    rows, chosen = [], []
    for s, y, source in samples:
        row = dict(source=source, s=raw(s), total_y=raw(y), selected=False)
        check(s.shape == y.shape == g.shape, 'Different measured secant coordinates')
        if source['i'] < policy['first_transition']:
            row['reason'] = 'outside the registered recent epoch'
        elif not np.isfinite(s).all() or not np.isfinite(y).all():
            row['reason'] = 'nonfinite pair'
        else:
            ns, ny = float(np.linalg.norm(s)), float(np.linalg.norm(y))
            sy = float(s @ y)
            bound = policy['positive_curvature_relative'] * ns * ny
            if not all(math.isfinite(v) for v in (ns, ny, sy, bound)):
                row['reason'] = 'nonfinite curvature selection'
            else:
                row.update(s_norm=ns, total_y_norm=ny, s_total_y=sy,
                           selection_bound=bound)
                if ns <= 0 or ny <= 0 or not sy > bound:
                    row['reason'] = 'pair does not pass the original positive-curvature filter'
                else:
                    row.update(selected=True, reason='positive measured total curvature')
                    chosen.append((s, y, sy, source))
        rows.append(row)
    description = dict(method=MODE, pair_checks=rows, selected_pairs=len(chosen),
                       stored_secant_y_used=False, new_integrations=0)
    if not chosen:
        return None, None, dict(description, outcome='original diagonal fallback',
                                reason='no available positive recent total-gradient pair')
    diagonal = abs(h.diagonal())
    den = np.maximum(diagonal, np.finfo(float).eps * max(1., float(np.max(diagonal))))
    if not np.isfinite(g).all() or not np.isfinite(den).all() or not (den > 0).all():
        return None, None, dict(description, outcome='original diagonal fallback',
                                reason='nonfinite or nonpositive diagonal seed')
    # The old positive diagonal is the inverse seed. Replay the selected pairs
    # in chronological order using the usual two-loop inverse-BFGS recursion.
    q = g.copy()
    alphas = []
    with np.errstate(over='ignore', invalid='ignore', divide='ignore'):
        for s, y, sy, source in reversed(chosen):
            alpha = float(s @ q) / sy
            alphas.append(alpha)
            q = q - alpha*y
        z = q / den
        for (s, y, sy, source), alpha in zip(chosen, reversed(alphas), strict=True):
            beta = float(y @ z) / sy
            z = z + s*(alpha-beta)
        p = -z
        length, slope = float(np.linalg.norm(p)), float(g @ p)
    if not np.isfinite(p).all() or not all(math.isfinite(v) for v in (length, slope)) or length <= 0 or slope >= 0:
        return None, None, dict(description, outcome='original diagonal fallback',
                                reason='the actual inverse-BFGS proposal is not finite nonzero descent')
    scale = min(float(policy['maximum_unit_step']), radius/length)
    delta = scale*p
    actual_slope = float(delta @ g)
    if not np.isfinite(delta).all() or not math.isfinite(actual_slope) or actual_slope >= 0 or not np.any(delta):
        return None, None, dict(description, outcome='original diagonal fallback',
                                reason='the actual radius-limited proposal is not finite nonzero descent')
    inputs = dict(seed_diagonal=den,
                  steps=np.stack([v[0] for v in chosen]),
                  total_differences=np.stack([v[1] for v in chosen]))
    description.update(outcome='recent positive total-gradient direction',
                       seed_diagonal=raw(den), selected_sources=[v[3] for v in chosen],
                       steps=raw(inputs['steps']), total_differences=raw(inputs['total_differences']),
                       unscaled_direction=raw(p), unscaled_norm=length,
                       unscaled_slope_Nmm=slope, scale=scale,
                       radius=radius, actual_slope_Nmm=actual_slope,
                       delta=raw(delta), gradient=raw(g))
    return delta, inputs, description
