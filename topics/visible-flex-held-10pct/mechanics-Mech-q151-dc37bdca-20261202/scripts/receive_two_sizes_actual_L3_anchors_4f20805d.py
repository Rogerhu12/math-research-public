"""Read returned free-shell anchors at their original size, thickness, and controls."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


FAMILIES = {
    'H150': dict(run=47274920796, job=144846302578, count=12,
        case='H150-actual-original48-three-anchors-source-L2-to-L3',
        source='5c4bf7bb5fa6b6139f602871a857d3fde86922b0',
        manifest='66be6d9e8b9bb9bb5ff5dafa73f3221f5ec0a46e52586e7ad6b6b39271378cea',
        publish='110050acb9e4fdee97944b26b62bd0490c701385', artifact=15816000151, artifact_bytes=75469706,
        archive='abf5279a50bc38f30d05bee2b177489a72498abdff086d3463758b30ce92f3fa',
        result='H150_four_thickness_twelve_actual_L2_L3_anchors_4f20805d'),
    'D150': dict(run=47280244657, job=144863862593, count=3,
        case='D150-three-real-anchors-L2-to-L3-D-direct-operator-axes',
        source='cf3d90ec3e9965621020002fb0f316d52f2ca229',
        manifest='588e4f4cc5994624f717e9b966741d089a2f3eddcc4936041f7c372d4926a428',
        publish='7cda26f9b4554122970b035bda06395ee8cffbbd', artifact=15816430404, artifact_bytes=37821624,
        archive='7c5499fd3de56ee8ac16da666c0cf7f2b1c911d3a7b09dcf0d8de25f04e0775b',
        result='D150_h060_three_actual_L2_L3_anchors_4f20805d'),
}
MEASURES = (
    'total_J', 'membrane_J', 'bending_J', 'C_mm', 'C_reaction_N', 'S_constraint_reaction_N',
    'torque_Nm', 'quadrature_mid_abs', 'quadrature_exterior_abs', 'quadrature_interior_abs',
    'maximum_surface_abs', 'B_registered_rms_mm',
)


def require(test, message):
    if not test:
        raise ValueError(message)


def read_json(path, expected):
    payload = path.read_bytes()
    require(hashlib.sha256(payload).hexdigest() == expected, f'Different signed file {path}')
    return json.loads(payload)


def read_pair(record):
    coarse, fine = record['coarse'], record['fine']
    if coarse is None or fine is None:
        require(coarse is None and fine is None and record['pass_2pct'] is None,
                'Undefined response has a numerical pass flag')
        return 'not applicable'
    difference = abs(fine - coarse)
    require(difference == record['absolute'], 'Incorrect absolute observable difference')
    if fine == 0.:
        require(record['fine_relative'] is None and record['pass_2pct'] is None,
                'Undefined fine denominator has a reported relative result')
        return 'zero denominator'
    relative = difference / abs(fine)
    require(relative == record['fine_relative'] and (relative <= .02) == record['pass_2pct'],
            'Difference or 2 percent flag does not reproduce')
    return 'pass' if relative <= .02 else 'fail'


def run(base, out, family):
    spec = FAMILIES[family]
    folder = base / 'results' / 'runs' / str(spec['run']) / ('extension-1-' + spec['case'])
    manifest = read_json(folder / 'run.json', spec['manifest'])
    require(manifest['source_sha'] == spec['source'] and int(manifest['run_id']) == spec['run'] and manifest['case'] == spec['case']
            and manifest['solver_step'] == 'success', 'Different calculation')
    members = manifest['outputs']

    def read(name):
        return read_json(folder / 'output' / name, members[name]['sha256'])

    summary, metric, source = (read(name) for name in ('anchor_results.json', 'physical_metric.json', 'source.json'))
    require(source['material_size'] == family, 'Different physical size')
    labels = sorted(source['actual_parents'])
    require(len(labels) == summary['requested'] == spec['count'] and set(labels) == set(summary['source_assessments'])
            == set(summary['G3_states']), 'Incomplete set of physical anchors')
    rows, values, field_ids = [], [], []
    measures = {axis: {key: {} for key in MEASURES} for axis in ('source', 'space')}
    for label in labels:
        reference = summary['source_assessments'][label]
        path = reference['path']
        require(reference['sha256'] == members[path]['sha256'], 'Different per-point receipt')
        point = read(path)
        parent = source['actual_parents'][label]
        state = summary['G3_states'][label]
        field = point['field']
        archive = members[field['member']]
        initial = point['initial_L3_G3']
        require(point['label'] == label and point['row'] == parent['row'] and point['actual_L2_parent'] == parent['source']
                and state['retained_L2_parent'] == parent['source']['previous_field']
                and state['field'] == field and archive['sha256'] == field['npz_sha256']
                and archive['npy_raw_payload_sha256']['x.npy'] == field['x_sha256'], 'Different physical state or parent')
        require(initial['sixjet']['embedded_x_sha256'] == parent['embedded']
                and initial['full_and_retained_pass'] == state['embedded_pass']
                and point['material_ring_q'] == source['material_ring_q'], 'Different field transfer or control rings')
        g3, g5 = point['L3_G3'], point['L3_G5']
        for reading in (g3, g5):
            require(reading['stationarity_gate'] == 2e-5 and reading['constraint_pose_pass']
                    and reading['stationarity_pass'] and
                    max(reading['projected_inf'], reading['retained_L2_reference_projected_inf']) <= 2e-5,
                    'Original constrained source qualification did not reproduce')
        require(state['source_G3_valid'] and reference['source_both'] and point['source_stationary_both'],
                'Incomplete source qualification')
        prefix = point['signed_G5_raw_prefix']
        require(members[prefix['directory'] + '/cursor.json']['sha256'] == prefix['cursor_sha256']
                and prefix['directory'] + '/source_block_556.npz' in members, 'Missing complete original G5 gradient')
        field_ids.append(dict(label=label, original_result=path, sha256=members[path]['sha256'],
                              x=field['x_sha256'], npz=field['npz_sha256'], parent_x=state['retained_L2_parent']['x_sha256']))
        values.append(dict(label=label, h_mm=point['h_mm'], control=parent['source']['role'],
                           updated_steps=point['post_recovery_steps'], embedded_pass=state['embedded_pass'],
                           embedded_gradient_inf=initial['actual']['projected_inf'],
                           maximum_full_or_retained_source_gradient=max(
                               r[k] for r in (g3, g5) for k in ('projected_inf', 'retained_L2_reference_projected_inf')),
                           G5=dict((k,g5[k]) for k in MEASURES)))
        for axis, name in (('source','material_axis_G3_G5'), ('space','space_axis_L2_L3_at_G5')):
            for key in MEASURES:
                sample = point[name][key]
                status = read_pair(sample)
                require(sample['fine'] == g5[key], 'Different fine reading')
                if axis == 'source':
                    require(sample['coarse'] == g3[key], 'Different coarse source reading')
                bucket = measures[axis][key]
                if status == 'pass':
                    bucket['passed_count'] = bucket.get('passed_count', 0) + 1
                else:
                    bucket.setdefault(status, []).append(label)
                rows.append(dict(label=label, axis=axis, observable=key, status=status, **sample))
    info = dict(run=spec['run'], job=spec['job'], artifact=spec['artifact'], artifact_bytes=spec['artifact_bytes'],
                archive_sha256=spec['archive'], source=spec['source'], manifest_sha256=spec['manifest'], published=spec['publish'],
                material=source['material_size'], original_rings=source['material_ring_q'], angular_nodes=128,
                displacement_dictionary='original F15, M5', source_orders=[3,5], old_dimension=2985, new_dimension=3447,
                natural_metric_component_sha256=metric['extended']['component_sha256'],
                maximum_source_metric_action_error=metric['extended']['complete_action_relative'],
                source_state_checked_in_original_manifest=True, field_npz_opened_by_this_reader=False,
                independent_angular_integration_checked=False, deformed_stability_checked=False,
                states=values, measurements=measures, identities=field_ids)
    out.mkdir(exist_ok=True, parents=True)
    (out / (spec['result']+'.json')).write_text(json.dumps(info, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    with (out / (spec['result']+'.csv')).open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--family', choices=FAMILIES, required=True)
    args = parser.parse_args()
    run(args.base, args.out, args.family)
