"""Compare already measured free-shell states without evaluating new equilibria."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEM = 'free_section_stiffness_and_local_barrier_rates_4f20805d'
SOURCE = ROOT / 'parameters' / (STEM + '.json')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(pair):
    path, sha = pair
    b = (ROOT / path).read_bytes()
    require(hashlib.sha256(b).hexdigest() == sha, path)
    return json.loads(b)


def rel(a, b):
    return abs(a-b) / abs(b) if b else None


def boundary(pair):
    d = read(pair)
    require(d['both_source_sections_positive'], 'No positive fixed section')
    row = dict(size=d['body_size'], h_mm=d['h_mm'])
    for rule in ('G3', 'G5'):
        y = d['tangents'][rule]['released_C']
        row[rule] = dict(k_N_per_mm=y['relaxed_stiffness_N_per_mm'],
                         r_N=y['relaxed_force_N'], allowance_N=y['fixed_face_residual_force_allowance_N'],
                         offset_mm=y['estimated_minimum_positive_C_mm'],
                         S_reaction_N=d['source'][rule]['fixed']['S_constraint_reaction_N'])
        z = row[rule]
        require(z['k_N_per_mm'] > 0 and z['allowance_N'] > 0, 'Unresolved section stiffness')
        z['residual_to_allowance'] = abs(z['r_N']) / z['allowance_N']
    row['relative_k'] = rel(row['G3']['k_N_per_mm'], row['G5']['k_N_per_mm'])
    row['relative_S_reaction'] = rel(row['G3']['S_reaction_N'], row['G5']['S_reaction_N'])
    return row


def rates(pair, angle, levels):
    """All compared extrema are at a common fixed thickness for each angle."""
    d = read(pair)
    require(d['degree'] == angle and d['h_mm'] == {30: .00365, 90: .00218}[angle]
            and d['accepted_minimum'] and d['accepted_saddle'], 'Different fold branch')
    src = d['accepted_pair']['by_rule']
    rows = dict(h_mm=d['h_mm'], degree=angle)
    for rule in ('G3', 'G5'):
        g = src[rule]
        pts = []
        for i, level in enumerate(levels):
            if angle == 30:
                change = g['signed_changes_M13_to_M15']
                reference = g['saddle_minus_minimum_J']['energy_J'] / g['whole_family_R']

                def delta(k):
                    return change[k][('first', 'second')[i]]
            else:
                c = g['endpoint_comparisons']
                reference = g['whole_family_reference_J']

                def delta(k):
                    return c['saddle'][k][level] - c['well'][k][level]
            total, membrane, bending = (delta(k) for k in ('energy_J', 'membrane_J', 'bending_J'))
            require(reference > 0 and total > 0 and abs(total-membrane-bending) < 1e-12*reference,
                    'Inconsistent well and saddle signs or units')
            pts.append(dict(level=level, U_iso_J=reference, dU_J=total, dUm_J=membrane, dUb_J=bending,
                            R=total/reference, dR_dlnh=-2*membrane/reference))
        rows[rule] = dict(points=pts, relative_to_fine={k: rel(pts[0][k], pts[1][k]) for k in
            ('dU_J', 'dUm_J', 'dUb_J', 'R', 'dR_dlnh')})
    rows['fine_G3_vs_G5'] = {k: rel(rows['G3']['points'][1][k], rows['G5']['points'][1][k])
                              for k in rows['G5']['relative_to_fine']}
    return rows


def angle_checks(pair):
    d = read(pair)
    steps = d['coarse_fine_same_leg_and_angle']
    peak = d['angular_peak_comparisons']
    require(set(steps) == set(peak) and len(steps) == 9 and d['controls']['full_first_return'],
            'Missing comparison or incomplete angular history')
    counts = {k: sum(g[k] for g in steps.values()) for k in ('passed', 'above', 'zero_reference')}
    require(sum(counts.values()) == 73 * len(steps), 'Missing paired controls')
    return dict(run=d['source']['run'], job=d['source']['job'], counts=counts,
                by_quantity=steps, peak_relative={k: v['relative_to_abs_fine'] for k, v in peak.items()},
                maximum_delta_C_mm=d['fine_return_and_own_outgoing']['C_mm']['worst_absolute'])


if __name__ == '__main__':
    config = json.loads(SOURCE.read_bytes())
    data = dict(section_45=[boundary(p) for p in config['fixed45']],
                barrier_30=rates(config['angle30'], 30, ['M13', 'M15']),
                barrier_90=rates(config['angle90'], 90, ['M15', 'M17']),
                H060_steps=angle_checks(config['angular060']))
    target = ROOT / 'results' / (STEM + '.json')
    target.write_text(json.dumps(data, allow_nan=False, separators=(',', ':')) + '\n', encoding='utf-8')
