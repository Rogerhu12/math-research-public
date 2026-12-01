"""Check an accepted affine step and re-examine a rejected point from its new parent."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def sha(values):
    return hashlib.sha256(np.asarray(values, dtype='<f8').tobytes()).hexdigest()


def recenter(parent, child, original, accepted_fraction, rejected_fraction, output, trial_log=None):
    if not 0 < accepted_fraction < rejected_fraction <= 1:
        raise ValueError('the rejected fraction must be beyond the accepted point')
    with np.load(parent, allow_pickle=False) as p, np.load(child, allow_pickle=False) as c:
        before, current = p['c'], c['c']
        if set(p.files) != set(c.files) or any(
            p[key].dtype != c[key].dtype or p[key].shape != c[key].shape
            or p[key].tobytes() != c[key].tobytes() for key in p.files if key != 'c'
        ):
            raise ValueError('native geometry, metric, or coefficient basis identity changed')
    with np.load(original, allow_pickle=False) as data:
        direction = data['direction']
        grid = str(data['grid_sha'])
        radius = float(data['radius'])
        if str(data['base']) != sha(before) or str(data['direction_sha']) != sha(direction):
            raise ValueError('the original parent or direction does not match its archive')
    if current.shape != before.shape or direction.shape != before.shape:
        raise ValueError('the state and direction must lie in the same physical space')
    reproduced = before + accepted_fraction * direction
    if not np.array_equal(reproduced, current):
        raise ValueError('the input child is not the confirmed actual affine step')

    log_sha = None
    if trial_log is not None:
        trace = trial_log.read_bytes()
        records = []
        for line in trace.splitlines():
            try:
                row = json.loads(line)
            except (ValueError, UnicodeDecodeError):
                continue
            if isinstance(row, dict):
                records.append(row)
        selected = [r for r in records if r.get('stage') == 'staged-physical-line-observed']
        if not (len(selected) == 1 and selected[0]['selected'] and selected[0]['field'] == sha(before)
                and selected[0]['direction'] == sha(direction) and selected[0]['radius'] == radius):
            raise ValueError('trial journal is not the authenticated physical direction')
        trials = [r for r in records if r.get('stage') == 'actual-near-metric-discovery-trial'
                  and r['radius'] == radius]
        if (not any(r['alpha'] == accepted_fraction and r['accepted'] for r in trials)
                or not any(r['alpha'] == rejected_fraction and not r['accepted']
                           and r['all_physical_guards'] and max(r['paired_peaks']) <= r['paired_budget']
                           and r['branch'][0] > r['old_branch'][0] for r in trials)):
            raise ValueError('the two physical outcomes disagree with their trial records')
        log_sha = hashlib.sha256(trace).hexdigest()

    original_target = before + rejected_fraction * direction
    # Move to the target using a displacement from the new literal parent. The
    # downstream observer evaluates this actual binary sum again on every grid.
    displacement = original_target - current
    reevaluated = current + displacement
    difference = float(np.max(np.abs(reevaluated - original_target), initial=0.))
    if not np.isfinite(difference):
        raise ArithmeticError('invalid recentered physical coefficients')
    temp = output.with_suffix('.partial')
    with temp.open('wb') as stream:
        np.savez(stream, base=sha(current), direction=displacement, direction_sha=sha(displacement),
                 grid_sha=grid, original_parent=sha(before), original_direction=sha(direction),
                 accepted_fraction=accepted_fraction, rejected_fraction=rejected_fraction,
                 original_target=sha(original_target), actual_target=sha(reevaluated))
    temp.replace(output)
    return dict(parent=sha(before), child=sha(current), accepted_fraction=accepted_fraction,
                rejected_fraction=rejected_fraction, original_target=sha(original_target),
                actual_target=sha(reevaluated), maximum_coefficient_difference=difference,
                exact_rejection_reconstructed=original_target.tobytes() == reevaluated.tobytes(),
                source_grid=grid, separation_fraction=1., trial_log_sha256=log_sha)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for name in ('parent', 'child', 'original'):
        parser.add_argument(name, type=Path)
    parser.add_argument('accepted_fraction', type=float)
    parser.add_argument('rejected_fraction', type=float)
    parser.add_argument('output', type=Path)
    parser.add_argument('--trial-log', type=Path)
    args = parser.parse_args()
    print(json.dumps(recenter(**vars(args)), sort_keys=True))
