"""Reproduce the four measured outer-anchor L2 to L3 meridian summaries."""
import argparse
import hashlib
import json
from pathlib import Path


def read_signed(path, checksum):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != checksum:
        raise ValueError(f"Changed signed file {path.name}")
    return json.loads(data)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def receive(base, plan):
    root = base / plan['directory']
    run = read_signed(root / 'run.json', plan['manifest_sha256'])
    member = plan['member']
    distribution = read_signed(root / 'output' / member, plan['distribution_sha256'])
    require(int(run['run_id']) == plan['run_id'] and run['case'] == plan['case']
            and run['source_sha'] == plan['producer'] and run['solver_step'] == 'success'
            and run['outputs'][member]['sha256'] == plan['distribution_sha256'], 'Changed producer')
    archive = distribution['panel_archive']
    require(all(run['outputs'][archive['member']][key] == archive[key] for key in ('bytes','sha256'))
            and distribution['coverage_per_half'] == 556 and distribution['read_only']
            and distribution['new_equilibria'] == distribution['new_tangents'] == 0
            and archive['half_order'] == ['even128', 'odd128']
            and archive['energy_components'] == ['membrane', 'bending']
            and archive['field_order'] == sorted(distribution['cases']) == plan['cases'],
            'Incomplete or different source coverage')
    rows = {}
    for name, case in distribution['cases'].items():
        traces = case['exact_material_traces_256']
        require({(t['trace'], t['level'], t['side']) for t in traces}
                == {(t, level, side) for t in ('equator', 'control_ring')
                    for level in ('L2', 'L3') for side in (-1,1)}, 'Missing material trace')
        partitions = case['partition']
        replay = case['source_replays']
        require(set(replay) == {'L2_original_128', 'L3_original_128', 'L3_combined_256'},
                'Missing independent source replay')
        fields = {}
        for level in ('L2', 'L3'):
            fields[level] = {}
            for key, tkey in [('middle','mid'),('both_faces','surface'),('exterior','exterior'),('interior','interior')]:
                grid = case['sampled_peak_256'][level][key]
                peak = {**grid, 'location':'source_node'}
                for t in traces:
                    if t['level'] == level and t['peaks'][tkey]['value'] > peak['value']:
                        peak = {**t['peaks'][tkey], 'side':t['side'], 'q':t['q'], 'location':t['trace']}
                fields[level][key] = peak
        components = {}
        for comp in archive['energy_components']:
            per = {band: v[comp]['absolute_change_fraction'] for band, v in partitions.items()}
            require(abs(sum(per.values()) - 1) < 1e-10, 'Redistribution fractions do not sum to one')
            components[comp] = {'absolute_change_fraction': per,
                'shoulder_q_at_cumulative_fraction':case['shoulder_cumulative_fraction_to_q'][comp],
                'largest_panel':case['largest_pointwise_energy_redistribution_panels'][comp][0]}
        rows[name] = {'h_mm':case['h_mm'], 'control':case['control'],
            'actual_C_mm_L2_L3':case['actual_C_mm'], 'original_producers':case['original_producers'],
            'point_sha256':case['point_sha256'], 'x_sha256':case['x_sha256'],
            'G5_256_membrane_bending_J':case['integrated_256'], 'energy_change':components,
            'sampling_and_material_trace_peaks_256':fields,
            'largest_pointwise_difference_at_source_node':case['sampled_peak_256']['pointwise_absolute_difference'],
            'max_abs_replay_difference_per_source':{k:max(v['absolute_difference']) for k,v in replay.items()}}
    return {'producer':plan, 'rule_blocks_per_half':distribution['coverage_per_half'],
            'partition_edges_on_source_knots':distribution['partition_edges_on_source_knots'],
            'archived_panel_fields':archive, 'read_only':True, 'new_equilibria':0, 'new_tangents':0,
            'scope':distribution['scope'], 'cases':rows}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', type=Path, required=True)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    output = receive(args.base, json.loads(args.plan.read_text()))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, indent=2, sort_keys=True, allow_nan=False) + '\n')
