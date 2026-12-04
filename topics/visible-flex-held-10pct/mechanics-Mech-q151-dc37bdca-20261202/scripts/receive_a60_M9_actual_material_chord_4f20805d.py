"""Read the augmented fixed-amplitude section at the signed 60-degree M9 parent."""
import argparse
import hashlib
import json
from pathlib import Path


def read(name, expected):
    raw = name.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f'Changed input {name}')
    return json.loads(raw)


def require(check, why):
    if not check:
        raise ValueError(why)


def receive(base, p):
    run, attempt, case, _, _ = p['producer'].split('/')
    folder = base/'results'/'runs'/run/f'extension-{attempt}-{case}'
    m = read(folder/'run.json', p['manifest_sha256'])
    require(m['source_sha'] == p['source_revision'] and str(m['run_id']) == run and m['case'] == case and
            m['script_sha256'] == p['entry_sha256'] and m['solver_step'] == 'success', 'Wrong true producer')
    members = m['outputs']
    d, s, state = [read(folder/'output'/n, members[n]['sha256']) for n in
                   ('section_result.json','source.json','progress.json')]
    require(d['status'] == 'stationary_assessed' and s['contract'] == d['contract'] == state['contract']
            and state == d['state'] and s['retained_old_directions'] == 3712 and s['new_allowed_directions'] == 3713
            and s['physical_coefficients'] == 3721 and d['G5_nodes_weights_material_rings_same'], 'Different section')
    x = state['x_sha256']
    payload = members[state['member']]
    require(payload['sha256'] == state['npz_sha256'] and payload['npy_raw_payload_sha256']['x.npy'] == x
            and state['physical_coordinates'] == s['physical_coordinates']
            and state['gradient_sha256'] == payload['npy_raw_payload_sha256']['g.npy'], 'Changed signed coefficients')
    original = d['actual_parent']
    require(original['K'] == 65 and original['M'] == 9 and original['degree'] == 60
            and original['C_mm'] == d['fixed_C_mm'] and d['fixed_S_mm'] == 0
            and original['h_mm'] == d['fixed_h_mm'], 'Different parent or controls')
    gradients = {}
    source_delta = {}
    for rule in ('G3','G5'):
        v = d[rule]
        path = 'sweeps/'+rule+'/'+state['physical_coordinates']+'/'+x+'.npz'
        att = members[path]
        require(att['npy_raw_payload_sha256']['gradient.npy'] == v['physical_gradient_sha256'] and
                v['fixed_section_gradient_inf'] <= s['G3_inner_target'] and v['min_area_ratio'] > 0
                and abs(v['C_mm']-d['fixed_C_mm']) <= 1e-8 and max(abs(v['S_mm']),v['gauge_inf']) <= 1e-8,
                'Different archived source field or stationarity')
        gradients[rule] = dict(member=path,sha256=att['sha256'],gradient_sha256=v['physical_gradient_sha256'])
    for name, recorded in d['source_G3_G5_adjacent'].items():
        lo, hi = d['G3'][name], d['G5'][name]
        delta = abs(lo-hi)
        rel = delta/abs(hi) if hi else None
        require(recorded['absolute'] == delta and recorded['relative_to_abs_fine'] == rel, 'Wrong source difference')
        source_delta[name] = rel
    changes = d['same_G5_F15_to_one_chord']
    for key,v in changes.items():
        after = d['G5'][key]
        difference = after-v['original']
        require(after == v['relaxed'] and difference == v['change'] and
                abs(difference)/abs(after) == v['relative_to_abs_relaxed'], 'Changed comparison '+key)
    return dict(producer=p,physical_parent=original,control=dict(C_mm=d['fixed_C_mm'],S_mm=0,h_mm=d['fixed_h_mm']),
                source_hashes={n:members[n]['sha256'] for n in ('source.json','section_result.json','progress.json')},
                dimension=3721,allowed_fixed_section=3713,state=dict(x_sha256=x,member=state['member'],npz_sha256=state['npz_sha256'],
                    accepted_steps=state['iteration'],chord_coordinate=d['final_true_phase_coordinate']),
                G3=d['G3'],G5=d['G5'],signed_gradient_members=gradients,
                source_relative_changes=source_delta,all_nine_source_observables_within_2pct=all(v is not None and v<=.02 for v in source_delta.values()),
                source_128_angular_grid=True,source_256_measured=d['angular_256_assessed'],
                same_rule_F15_to_augmented_section=changes,fold_force_gate_N=1e-7,
                relaxed_force_divided_by_original_fold_force_gate=d['G5']['C_reaction_N']/1e-7,
                energy_rises_for_small_increase_in_C=bool(d['G5']['C_reaction_N'] > 1e-7),complete_deformed_stability=d['deformed_hessian_measured'],
                new_critical_thickness_mm=None,registered_original_near_full_center_is_augmented_fold=False,
                new_solves_by_receiver=0,independent_NPZ_reopen_by_receiver=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base','plan','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    args = parser.parse_args()
    data = receive(args.base,json.loads(args.plan.read_bytes()))
    args.out.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
