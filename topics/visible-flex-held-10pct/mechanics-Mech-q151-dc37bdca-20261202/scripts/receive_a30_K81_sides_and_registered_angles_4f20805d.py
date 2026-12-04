"""Receive registered fixed-amplitude angle checks and the two 30-degree fold sides."""
import argparse
import json
from pathlib import Path

from receive_M13_D60_orbits_K81_pair_4f20805d import close, read, relative, require


def angles(mf, docs, spec):
    summary = docs['angular_path_summary.json']
    rows = docs['angular_path_fields.csv']
    require(summary['fields_csv_sha256'] == mf['outputs']['angular_path_fields.csv']['sha256'],
            'Different measured field table')
    require(set(spec['points']) == {r['point'] for r in rows} and
            len(rows) == summary['points'] == len(set(r['x_sha256'] for r in rows)),
            'Different actual field set')
    comparison = {}
    for key, old in summary['numerical_comparisons'].items():
        differences = []
        failed = []
        for row in rows:
            lo, hi = [float(row[key + suffix]) for suffix in ('_128', '_256')]
            ratio = relative(lo, hi)
            if ratio is not None:
                differences.append(ratio)
                require(close(ratio, float(row[key + '_relative_to_256'])), 'Wrong fine denominator')
            if ratio is None or ratio > .02:
                failed.append(dict(point=row['point'], original=lo, fine=hi,
                                   absolute_difference=abs(hi-lo), relative=ratio))
        require(len(differences) == old['fine_nonzero'] and len(rows)-len(failed) == old['passed_2pct']
                and close(max(differences), old['maximum_relative_to_abs_256']), 'Wrong aggregate ' + key)
        comparison[key] = dict(passed=len(rows)-len(failed), maximum_relative=max(differences), failed=failed)
    flags = sum(row['combined_stationary'] == 'True' for row in rows)
    require(flags == summary['passing_combined_stationarity'] and summary['new_equilibria'] == 0 and
            summary['new_deformed_hessians'] == 0, 'Different computation type or stationarity count')
    output = dict(fields=len(rows), points=spec['points'], passing_full_256_stationarity=flags,
                  maximum_full_gradient_inf_256=max(float(r['combined_full_grad_inf']) for r in rows),
                  maximum_retained_gradient_inf_256=max(float(r['combined_retained_grad_inf']) for r in rows),
                  signed_field_csv_sha256=summary['fields_csv_sha256'], metrics=comparison,
                  displacement_space_or_deformed_stability_verified=False)
    if 'prior_angular_reuse.json' in docs:
        prior = docs['prior_angular_reuse.json']
        require(prior['original_fields'] == 40 and prior['reused_identical_source_orbits'] == 32 and
                sorted(prior['new_labels']) == sorted(spec['points']), 'Wrong earlier 32 fields')
        output['reused_identical_previously_integrated_fields'] = 32
    return output


def sides(mf, docs, spec):
    result = {}
    center = docs['lower_wall_results.json']['center_h_mm']
    for name, factor in [('lower', .99), ('upper', 1.01)]:
        d = docs[name + '_wall_results.json']
        require(d['native_grid'] == [48,128,21,5] and d['target_K'] == 81 and d['M'] == 5 and
                d['angle_deg'] == 30 and d['center_h_mm'] == center and close(d['actual_h_mm'], factor*center)
                and d['side'] == name and not d['new_center_computed'], 'Different physical side')
        cond = d['conditional_side']
        stages = {}
        for stage, order in [('G3', 3), ('G5', 5)]:
            points = {}
            for role, states in d['points'].items():
                item = states[stage]
                s = mf['outputs'][item['state']]
                obs = item['observation']
                require(item['status'] == 'solved' and item['order'] == order and item['h_mm'] == d['actual_h_mm']
                        and s['sha256'] == item['npz_sha256'] and s['npy_raw_payload_sha256']['x.npy'] == item['x_sha256']
                        and obs['all_fixed_coefficients'] == 2680 and obs['negative'] == obs['near_zero'] == 0
                        and obs['fixed_section_minimum_resolved'], 'Different actual solved side stage')
                points[role] = dict(x_sha256=item['x_sha256'], npz_sha256=item['npz_sha256'], C_mm=item['C_mm'],
                                    **{k:obs[k] for k in ('energy_J','force_N','relaxed_radial_force_N','k_N_per_mm',
                                       'direct_schur_N_per_mm','projected_inf','fixed_section_lambda_min')})
            reaction = points['force_minimum']['force_N']
            if name == 'lower':
                a, b = points['saddle'], points['minimum']
                delta = a['energy_J']-b['energy_J']
                require(a['C_mm'] < points['force_minimum']['C_mm'] < b['C_mm'] and reaction < 0 and delta > 0
                        and max(a['k_N_per_mm'], a['direct_schur_N_per_mm']) < 0
                        and min(b['k_N_per_mm'], b['direct_schur_N_per_mm']) > 0
                        and close(delta,cond[stage]['lower_saddle_to_well_barrier_J']), 'Different lower branch or barrier')
            else:
                left, right = points['left_probe'], points['right_probe']
                require(left['C_mm'] < points['force_minimum']['C_mm'] < right['C_mm']
                        and min(left['force_N'], reaction, right['force_N']) > 0 and left['k_N_per_mm'] < 0 < right['k_N_per_mm'],
                        'Unresolved upper reaction bracket')
            require(cond[stage]['sign_and_inertia_conditions_met'], 'Unresolved source side')
            stages[stage] = points
        result[name] = dict(h_mm=d['actual_h_mm'], stages=stages, side_qualified=cond['both_rules_side_qualified'],
                            minimum_force_margin_N=cond['minimum_observed_side_margin_N'],
                            between_rules_force_difference_N=cond['source_rule_force_difference_N'])
        if name == 'lower':
            comp = cond['lower_barrier_adjacent_rule_check']
            require(close(relative(comp['G3_J'],comp['G5_J']),comp['relative_to_abs_G5']), 'Wrong barrier percentage')
            result[name]['barrier_source_comparison'] = comp
    return dict(angle_deg=30, reference_material_ring='48-ring', K=81, M=5, h_center_mm=center,
                sides=result, near_full_local_branch=True, new_hc_solved=False,
                independent_angular_mode_space_verified=False, global_basin_uniqueness_claimed=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('base','plan','out'):
        parser.add_argument('--'+arg, type=Path, required=True)
    a = parser.parse_args()
    plan = json.loads(a.plan.read_bytes())
    a.out.mkdir(exist_ok=True,parents=True)
    for key, spec in plan.items():
        mf, data = read(a.base, spec)
        observation = (sides if key == 'sides' else angles)(mf,data,spec)
        (a.out/spec['filename']).write_text(json.dumps(dict(source=spec,observation=observation),indent=2)+'\n')


if __name__ == '__main__':
    main()
