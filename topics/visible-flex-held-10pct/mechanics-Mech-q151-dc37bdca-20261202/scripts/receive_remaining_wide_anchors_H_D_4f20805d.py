"""Receive the five measured H150/D150 L3-to-wide anchors from their own source archives."""
import argparse
import hashlib
import json
from pathlib import Path


def require(check, message):
    if not check:
        raise ValueError(message)


def signed(path, signature):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == signature, f'Changed signed field document {path.name}')
    return json.loads(raw)


def receive(base, spec):
    run, attempt, case, _, _ = spec['producer'].split('/')
    folder = base / 'results' / 'runs' / run / ('extension-' + attempt + '-' + case)
    manifest = signed(folder / 'run.json', spec['manifest_sha256'])
    require((str(manifest['run_id']), str(manifest['attempt']), manifest['case'], manifest['solver_step'],
             manifest['source_sha'], manifest['script_sha256']) ==
            (run, attempt, case, 'success', spec['source_commit'], spec['entry_sha256']), 'Wrong original source')
    entries = manifest['outputs']

    def output(name):
        return signed(folder / 'output' / name, entries[name]['sha256'])

    summary, metric, source = (output(name) for name in ('summary.json', 'physical_metric.json', 'source.json'))
    require(summary['all_requested_returned'] and summary['source_size'] == source['size'] == metric['size'] == spec['size']
            and set(spec['fields']) == set(summary['final']) == set(summary['G3_states'])
            and summary['contract'] == source['contract'] and source['fixed_phase_dictionary'] == 'original F15'
            and metric['natural_reference_only'] and source['space']['added_physical_coordinates'] == 264
            and source['space']['original_L3_coordinates'] == 3447 and source['space']['new_coordinates'] == 3711,
            'Different fields, natural reference or meridional space')
    fields = {}
    for label in spec['fields']:
        record = summary['final'][label]
        d = output(record['result'])
        field = d['actual_field']
        require((record['sha256'], d['case'], field) == (entries[record['result']]['sha256'], label, record['field'])
                and field == summary['G3_states'][label]['field'] and summary['G3_states'][label]['source_G3_qualified']
                and field['npz_sha256'] == entries[field['member']]['sha256']
                and field['x_sha256'] == entries[field['member']]['npy_raw_payload_sha256']['x.npy']
                and d['parent_point_sha256'] == source['parents'][label]['point']
                and d['parent'] == source['parents'][label]['parent'], 'Changed actual field or parent: ' + label)
        flags = d['complete_and_retained_stationarity']
        require(set(flags) == {'G3','G5_128','G5_256'} and all(flags.values()) and record['source_stationarity']
                and d['original_active_constraints_preserved'], 'Invalid source equilibrium: ' + label)
        space = d['L3_vs_wide_same_G5_256']
        source_checks = {}
        for key in ('G3_vs_G5_same_128', 'G5_128_vs_256'):
            values = d[key]
            require(len(values) == len(space) == 12 and set(values) == set(space), 'Incomplete quantity roster')
            source_checks[key] = {name:v['pass_2pct'] for name,v in values.items()}
        fields[label] = dict(h_mm=d['h_mm'], controls=d['control'], field=field, parent=d['parent'],
            parent_receipt_sha256=d['parent_point_sha256'], result_sha256=record['sha256'], result=record['result'],
            source_stationarity=flags, source_quantity_pass_2pct=source_checks,
            residuals={k:{f:d['source_'+k][f] for f in ('projected_inf','projected_l2','retained_L3_projected_inf')}
                       for k in ('G5_128','G5_256')}, original_L3_vs_wide_same_G5_256=space,
            quantities_G5_256={name:space[name]['fine'] for name in space},
            peak_scope='G5/256 whole domain plus equator and control-ring traces',
            deformation_stability_assessed=d['deformed_stability_assessed'])
    return dict(registration=spec,source_space=summary['space_axis'],fixed_phase_dictionary=source['fixed_phase_dictionary'],
                material_ring_q=source['material_rings'],natural_reference=metric['reference'],
                natural_component_signatures=metric['extended']['component_sha256'],fields=fields)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('registration',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    p=json.loads(args.registration.read_bytes())
    groups={s['size']:receive(args.project,s) for s in p['sources']}
    require(set(groups)=={'H150','D150'} and sum(len(v['fields']) for v in groups.values())==5,'Wrong roster')
    result=dict(scope='Five independently corrected H150/D150 meridional comparisons at fixed controls.',
                families=groups, relative_difference_denominator='Absolute value of the finer quantity',
                applied_scales='H150 and D150 use their own original material controls and sources.',
                new_source_integrations=0,new_equilibria=0,new_deformed_tangents=0)
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')
