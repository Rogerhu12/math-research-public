"""Print source-fold continuation arguments from authenticated physical checkpoints without running a solve."""
import argparse
import json
import math
from pathlib import Path

from fold_source_center_4f20805d import PLANS, SCHEMA, require, trusted_parent
from fold_source_checkpoint_4f20805d import load_state
from amplitude_radial_equilibrium_4f20805d import sha


CENTER_METRICS = ('energy_J', 'membrane_J', 'bending_J', 'mid_abs', 'exterior_abs', 'interior_abs')
DRIVER = 'fold_source_center_4f20805d.py'


def read_parent(pair, solved=True):
    path, checksum = Path(pair[0]).resolve(), pair[1]
    require(path.is_file() and path.name == checksum + '.npz', 'Expected the immutable producer state and its exact SHA')
    _, m, _ = load_state(path, checksum, SCHEMA, PLANS[90][1])
    require(m['angle_deg'] == 90 and m['M'] == 5 and m['order'] in (3, 5) and m['K'] in (25, 33, 49),
            'Unexpected material angle, rule, or trial space')
    require(m['source_sha256'][DRIVER] == 'b01497553dac953e8d110e79e8a05e7f36099dc0ab5de1224d32d122743a9c4d',
            'Checkpoint was produced by a different fold solver')
    for name, checksum2 in m['source_sha256'].items():
        require(Path(name).name == name and sha(Path(__file__).with_name(name)) == checksum2,
                'Checkpoint source differs from the executable files')
    if solved:
        trusted_parent(m)
    return path, checksum, m


def require_mode(m, mode):
    require(m['mode'] == mode, 'This operation requires an actual ' + mode + ' parent')


def equivalent(a, b, check_order=True):
    keys = ['K', 'M', 'angle_deg', 'native_grid', 'source_sha256', 'plan_sha256', 'natural_C_mm']
    if check_order:
        keys.append('order')
    require(all(a[k] == b[k] for k in keys), 'Different physical parent identities')


def difference(lo, hi):
    absolute = abs(hi-lo)
    return dict(coarse=lo, fine=hi, absolute=absolute, relative_to_fine=absolute/abs(hi) if hi else None)


def connected(child, ancestor_sha, history):
    seen = set()
    while True:
        key = child.get('parent', {}).get('checkpoint_sha256')
        if key == ancestor_sha:
            return
        require(key in history and key not in seen,
                'Missing authenticated ancestry; supply the actual intervening field with --history NPZ SHA256')
        seen.add(key)
        child = history[key]


def rule_pair(parent, fine, history):
    _, sig, lo = parent
    _, _, hi = fine
    require_mode(lo, 'fold')
    require_mode(hi, 'fold')
    equivalent(lo, hi, False)
    require(lo['order'] == 3 and hi['order'] == 5, 'Expected the independently solved G3 and G5 centers')
    connected(hi, sig, history)
    result = {k:difference(lo[k], hi[k]) for k in ('h_mm', 'C_over_C0')}
    for k in CENTER_METRICS:
        result[k] = difference(lo['latest_observation'][k], hi['latest_observation'][k])
    return result


def four_corners(parent, peer, richer, finer, history):
    old_rule = rule_pair(parent, peer, history)
    new_rule = rule_pair(richer, finer, history)
    old, new = parent[2], richer[2]
    keys = ('M', 'angle_deg', 'native_grid', 'source_sha256', 'plan_sha256', 'natural_C_mm')
    require(all(old[k] == new[k] for k in keys) and (old['K'], new['K']) in ((25, 33), (33, 49)),
            'Different physical contracts or nonadjacent radial spaces')
    connected(new, parent[1], {**history, peer[1]:peer[2]})
    result = {}
    for name in old_rule:
        m00, m01 = old_rule[name]['coarse'], old_rule[name]['fine']
        m10, m11 = new_rule[name]['coarse'], new_rule[name]['fine']
        interaction = (m11-m10)-(m01-m00)
        result[name] = dict(rule_at_old_K=old_rule[name], rule_at_new_K=new_rule[name],
                            space_at_G3=difference(m00, m10), space_at_G5=difference(m01, m11),
                            signed_mixed_difference=interaction,
                            mixed_relative_to_rich_fine=abs(interaction)/abs(m11) if m11 else None)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('resume', 'next-rule', 'next-space', 'lower-min', 'upper-min',
                                              'lower-roots', 'upper-probe', 'center-axes'))
    parser.add_argument('--parent', nargs=2, required=True, metavar=('NPZ', 'SHA256'))
    parser.add_argument('--peer', nargs=2, metavar=('NPZ', 'SHA256'),
                        help='Solved G5 peer for next-space/center-axes, center for lower-roots, upper minimum for upper-probe')
    parser.add_argument('--rich', nargs=4, metavar=('G3_NPZ', 'G3_SHA', 'G5_NPZ', 'G5_SHA'),
                        help='Actual adjacent richer G3/G5 pair for center-axes')
    parser.add_argument('--center', nargs=2, metavar=('NPZ', 'SHA256'), help='Actual fold center for an upper-probe walk')
    parser.add_argument('--history', nargs=2, action='append', default=[], metavar=('NPZ', 'SHA256'),
                        help='An intervening actual field for a continued or restarted branch, repeat as needed')
    parser.add_argument('--bank', nargs=2, metavar=('JSON', 'SHA256'), help='Actual source-block bank for a partial resume')
    parser.add_argument('--probe', type=int, help='Signed original upper scan index -8..-1 or 1..8')
    a = parser.parse_args()
    op = a.operation
    require(bool(a.peer) == (op in ('next-space', 'lower-roots', 'upper-probe', 'center-axes'))
            and bool(a.rich) == (op == 'center-axes') and bool(a.center) == (op == 'upper-probe') and bool(a.bank) == (op == 'resume') and (a.probe is not None) == (op == 'upper-probe'),
            'Unexpected or missing auxiliary checkpoint, block bank, or probe index')
    parent = read_parent(a.parent, op != 'resume')
    path, sig, m = parent
    peer = read_parent(a.peer) if a.peer else None
    center = read_parent(a.center) if a.center else None
    history = {entry[1]:entry[2] for entry in (read_parent(pair, False) for pair in a.history)}
    order, K = m['order'], m['K']
    targets, audit = [], {}
    status = 'prepared'
    mode = m['mode']
    if op == 'center-axes':
        richer, finer = read_parent(a.rich[:2]), read_parent(a.rich[2:])
        status = 'compared_real_centers'
        audit['richer_fields_sha256'] = [richer[1], finer[1]]
        audit['matched_space_and_rule'] = four_corners(parent, peer, richer, finer, history)
    elif op == 'resume':
        require(m['status'] in ('assembling_source_section', 'assessed_source_section', 'outer_iteration_budget'),
                'Only a retryable partial field can resume under unchanged rules')
        bank, bs = Path(a.bank[0]).resolve(), a.bank[1]
        require(bank.is_file() and sha(bank) == bs, 'The supplied block bank differs')
        targets.append(('resume', ['--from-block-index', str(bank), '--from-block-sha', bs]))
    elif op == 'next-rule':
        require_mode(m, 'fold')
        require(order == 3, 'Expected the independently solved G3 center')
        order = 5
        targets.append(('G5-center', []))
    elif op == 'next-space':
        audit['same_space_G3_G5'] = rule_pair(parent, peer, history)
        delta = audit['same_space_G3_G5']['h_mm']['relative_to_fine']
        audit['same_space_h_within_2pct'] = delta is not None and delta <= .02
        require(K in (25, 33), 'No additional registered radial trial space')
        if audit['same_space_h_within_2pct']:
            K = {25:33, 33:49}[K]
            targets.append(('G3-next-space-center', []))
        else:
            status = 'same_space_radial_quadrature_unresolved'
    elif op in ('lower-min', 'upper-min'):
        require_mode(m, 'fold')
        mode = 'reaction_minimum'
        factor = .99 if op == 'lower-min' else 1.01
        targets.append((op, ['--h-mm', repr(factor*m['h_mm'])]))
    elif op == 'lower-roots':
        require_mode(m, 'reaction_minimum')
        require_mode(peer[2], 'fold')
        equivalent(m, peer[2])
        require(m['h_mm'] == .99*peer[2]['h_mm'], 'Lower extremum must be on this center minus 1%')
        connected(m, peer[1], history)
        rec = m['latest_observation']
        r, relaxed = rec['force_N'], rec['relaxed_radial_force_N']
        kc = rec['directional_hessian_derivatives']['richardson'][0]
        require(max(r, relaxed) < 0 and kc > 0, 'Lower reaction minimum sign is unresolved')
        # Local quadratic in material C, r + k_C (delta C)^2/2, only initializes each true reaction-root solve.
        dc = math.sqrt(-2*r/kc)/m['natural_C_mm']
        mode = 'reaction_root'
        for sign, limit in ((-1., .38), (1., 1.03)):
            c = m['C_over_C0']
            c += sign*min(dc, .5*abs(limit-c))
            require(.38 < c < 1.03 and c != m['C_over_C0'], 'Root starting offset cannot be represented')
            targets.append(('lower-left-root' if sign < 0 else 'lower-right-root', ['--c-fraction', repr(c)]))
    else:
        require(0 < abs(a.probe) <= 8, 'Upper outward scan index must lie in -8..-1 or 1..8')
        _, anchor_sig, minimum = peer
        require_mode(center[2], 'fold')
        equivalent(minimum, center[2])
        connected(minimum, center[1], history)
        require_mode(minimum, 'reaction_minimum')
        equivalent(m, minimum)
        obs = minimum['latest_observation']
        require(minimum['h_mm'] == 1.01*center[2]['h_mm'], 'Upper minimum is not at this actual center plus 1%')
        audit['upper_minimum_positive_both_forces'] = min(obs['force_N'], obs['relaxed_radial_force_N']) > 0
        c0 = minimum['C_over_C0']
        edge = .38 if a.probe < 0 else 1.03
        j = abs(a.probe)
        previous_c = c0+(edge-c0)*(j-1)/8
        require(m['h_mm'] == minimum['h_mm'] and abs(m['C_over_C0']-previous_c) < 1e-12 and
                (sig == anchor_sig if j == 1 else m['mode'] == 'section'),
                'Previous actual outward section is required; retain the complete side walk')
        if j > 1:
            connected(m, anchor_sig, history)
            previous = m['latest_observation']
            audit['previous_probe_positive_both_forces'] = min(previous['force_N'], previous['relaxed_radial_force_N']) > 0
        mode = 'section'
        c = edge if j == 8 else c0+(edge-c0)*j/8
        targets.append(('upper-probe-'+str(a.probe), ['--c-fraction', repr(c)]))
    tol = m['solver_tolerances']
    jobs = []
    for name, control in targets:
        args = ['--cache', '{cache}', '--grid-dir', '{grid}', '--out', '{out}/'+name, '--K', str(K),
                '--order', str(order), '--mode', mode, '--from-state', str(path), '--from-sha', sig,
                '--inner-target', str(tol['inner']), '--force-target-N', str(tol['force']),
                '--curvature-target', str(tol['curvature']), '--minutes', '255', *control]
        jobs.append(dict(label=name, script=DRIVER, args=args))
    print(json.dumps(dict(parent_sha256=sig, parent_x_sha256=m['x_sha256'], peer_sha256=peer[1] if peer else None,
                          parent_h_mm=m['h_mm'], parent_C_ratio=m['C_over_C0'], parent_status=m['status'],
                          center_sha256=center[1] if center else None, history_sha256=sorted(history),
                          operation=op, status=status, comparisons=audit, requests=jobs, submitted=False,
                          complete_physical_fold_certificate=False), indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
