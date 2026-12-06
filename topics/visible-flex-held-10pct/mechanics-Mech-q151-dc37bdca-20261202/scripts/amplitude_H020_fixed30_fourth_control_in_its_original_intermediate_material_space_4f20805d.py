"""Measure the H150/0.2 mm 30 degree i4 field in its intermediate 3009-coordinate space."""
from pathlib import Path

import numpy as np

import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as middle
import amplitude_H020_fixed30_measured_fourth_control_from_the_original_curve_sources_4f20805d as producer


shared, curve, radial, require = middle.shared, middle.curve, middle.radial, middle.require
IDS = (4,)


def inputs(a, p, tmp):
    source_plan = shared.document(a, p['measured_control_plan'])
    plan = shared.document(a, source_plan['original_plan'])
    require(source_plan['control'] == [30, 4] and
            all(radial.sha(a.base / name) == sig for name, sig in source_plan['operators'].items()) and
            (plan['body'], plan['h_mm'], plan['degree']) == ('H020', .2, 30),
            'Different material model or original sources for control 4')

    manifest = curve.inputs.document(a, p['fine_manifest'])
    archive = p['fine_archive']
    require(manifest['run_id'] == str(archive['run_id']) and manifest['source_sha'] == archive['source_commit'] and
            manifest['solver_step'] == manifest['source_recovery'] == 'success' and
            manifest['case'] == p['fine_case'] and manifest['script_sha256'] == radial.sha(Path(producer.__file__)) and
            p['measured_control_plan'][1] in manifest['job']['args'], 'Different finished control 4 calculation')
    def document(name):
        entry = p['fine_members'][name]
        require(all(manifest['outputs'][name][k] == entry[k] for k in ('bytes', 'sha256')),
                'Different measured source document ' + name)
        return curve.inputs.document(a, entry)
    record = document('curve_identity.json')
    summary = document('H020_fixed30_i04_measured_material_response_and_cursor.json')
    fine = document('fields/i04/material_midpoint_responses.json')
    field = fine['actual_field']
    array = manifest['outputs']['fields/i04/' + field['member']]
    require(fine['source_stationarity'] and all(fine['measured_sources'][k]['qualified'] for k in middle.TAGS)
            and fine['physical_coefficients'] == 3045 and fine['measured_fixed_directions'] == 3037 and
            summary['stationary'] and summary['selected_controls'] == [[30,4]] and
            summary['current'] == field == p['accepted_fine_field'] and
            array['sha256'] == field['sha256'] and array['npy_raw_payload_sha256']['x.npy'] == field['x_sha256']
            and array['npy_raw_payload_sha256']['g.npy'] == field['g_sha256'], 'Different relaxed 3045 endpoint')

    identity, row, point, x, full, observations, owners = producer.read_initial_state(a, source_plan, plan, tmp)
    contract = middle.archive.signature([identity['contract'], 4, row['x_sha256']])
    target = point['control']['target_mm']
    require(record['original_archive'] == source_plan['archive'] and record['plan'] == p['measured_control_plan'][1]
            and record['parent'] == row == fine['original_2985_parent'] and
            record['source_owners'] == owners and record['original_curve'] == summary['source_curve_contract'] == identity['contract']
            and record['contract'] == fine['contract'] == contract and record['reference'] == identity['inputs']['old_reference']
            and (record['body'], record['degree'], record['h_mm'], record['index']) == ('H020',30,.2,4)
            and record['target_C_mm'] == fine['target_C_mm'] == target
            and summary['original_x_sha256'] == radial.digest(x) == row['x_sha256'],
            'Different control, signed 24-row material sweep or original field')
    z = np.r_[x, np.zeros(24)]
    source, gradient, original = {}, {}, {}
    for tag in middle.TAGS:
        require(radial.digest(full[tag]) == owners[tag]['gradient_3045_sha256'],
                'Changed full source on the zero-extended original displacement ' + tag)
        gradient[tag] = full[tag][:3009].copy()
        obs = {k:fine['original_2985_to_3045'][tag][k]['first'] for k in curve.METRICS}
        obs.update(owners[tag]['measured_same_field_energies_J'])
        obs['min_area_ratio'] = observations[tag]['min_area_ratio']
        source[tag] = obs
        original[tag] = dict(original_published_field=row['x_sha256'], measured_original_source=owners[tag],
            embedded_3009_x=radial.digest(z), embedded_3045_x=radial.digest(np.r_[z,np.zeros(36)]),
            retained_3009_gradient_sha256=radial.digest(gradient[tag]))
    v = dict(x=z, g=gradient, origin=original, source=source, row=row, fine=fine, controls=dict(degree=30,target_mm=target))
    return {4:v}, identity['inputs'], plan


def run(a, p, tmp):
    solve = middle.translation.translated(middle.run, [
        ('curve.own_H010.owner.own_model(a,own,tmp)', 'shared.old_model(a,own,tmp)'),
        ('degree=30,h_mm=.1', 'degree=30,h_mm=.2'),
        ("'H010_fixed30_two_intermediate_material_responses.json'", "'H020_fixed30_i04_intermediate_material_response.json'")],
        IDS=IDS, inputs=inputs, restore=shared.held.native.bind(middle.restore, __file__=__file__))
    return solve(a,p,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main, run=run)()
