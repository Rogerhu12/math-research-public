"""Read the original 60-degree finite-space minimum trace and its numerical source states."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as history

BASE = history.BASE
require = history.require


def registered(spec):
    path, expected = spec
    return history.original(BASE / path, expected)


def verify_state(archive, row, order, expected_parent, target, plan, chord, contract):
    field_path = Path(row['state'])
    state = history.read_state(archive, row, order, target, plan)
    require(state['parent'] == expected_parent and state['profile_contract'] == contract
            and state['status'] == 'solved' and state['K'] == 65 and state['M'] == 9,
            'Different solved section or incoming branch')
    with np.load(io.BytesIO(archive.read(str(field_path))), allow_pickle=False) as stored:
        require(stored['x'][-1] == chord, 'The original affine chord coordinate changed')
    index_path = field_path.parent / 'blocks/full_section/index.json'
    raw = archive.read(str(index_path))
    index = json.loads(raw)
    coverage = state['source_block_coverage']['full_section']
    require(history.digest(raw) == coverage['index_sha256']
            and index['phase'] == 'full_section'
            and index['contract_sha256'] == coverage['contract_sha256']
            and index['completed'] == index['total'] == coverage['completed_blocks'] == row['source_blocks']
            and state['latest_observation']['x_sha256'] == row['x_sha256'],
            'The source tangent does not identify this completed field')
    return dict(state=row['state'], state_sha256=row['state_sha256'], x_sha256=row['x_sha256'],
                source_index_sha256=coverage['index_sha256'], completed_blocks=index['completed'])


def cursors(archive):
    out = {}
    for name in sorted(archive.namelist()):
        if not name.startswith('points/section-') or not name.endswith(
                ('/progress.json', '/states/blocks/full_section/index.json', '/physical_stop.json')):
            continue
        raw = archive.read(name)
        record = json.loads(raw)
        keys = ('status', 'C_mm', 'h_mm', 'x_sha256', 'checkpoint_sha256', 'completed',
                'total', 'contract_sha256', 'reason')
        out[name] = dict(sha256=history.digest(raw), **{k: record[k] for k in keys if k in record})
    return out


def collect(archive, p, wall):
    identity = json.loads(archive.read('identity.json'))
    require(identity['request_sha256'] == p['producer_request'][1], 'Different active source request')
    report = dict(run_id=p['run_id'], job_id=p['job_id'], original_artifact_id=p['archive_id'],
                  archive_bytes=p['archive_bytes'], archive_sha256=p['archive_sha256'],
                  source_commit=p['source_commit'], original_wall_receipt=p['original_wall_receipt'],
                  angle_deg=60, wall_mm=p['h_mm'], physical_dimension=3745, free_fixed_section_dimension=3736,
                  original_affine_chord=wall['coordinates']['preserved_chord_coordinate'],
                  original_wall_source=wall['source'], qualified_root=None, paired_barrier=None, steps=[])
    if 'connected_root.json' not in archive.namelist():
        report.update(source_status='no_connected_root_report', latest_source_records=cursors(archive))
        return report
    raw = archive.read('connected_root.json')
    root = json.loads(raw)
    center = wall['sections']['same_amplitude']
    right = wall['sections']['force_flank']
    center_id = center['field_and_force']['G5']['state_sha256']
    require(wall['angle_deg'] == 60 and wall['h_mm'] == root['actual_wall_mm'] == p['h_mm']
            and root['contract'] == identity['contract'] and root['role'] == 'minimum'
            and root['physical_coefficients'] == 3745 and root['allowed_fixed_section'] == 3736
            and root['preserved_chord_coordinate'] == report['original_affine_chord']
            and root['original_middle'] == right['parent'] == center_id
            and center['force_sign'] < 0 < right['force_sign'], 'Different common middle or positive wall')
    states = {}
    for key, entry in [('same_amplitude', center), ('force_flank', right)]:
        point = entry['field_and_force']['G5']
        require(root['original_parent_tangents'][key]['state_sha256'] == point['state_sha256'],
                'Different measured initial tangent')
        states[point['state_sha256']] = (point['x_sha256'], entry['C_mm'])
    report.update(source_status=root['status'], original_root_member_sha256=history.digest(raw),
                  original_root_member_bytes=len(raw), common_middle_state_sha256=center_id,
                  common_middle_x_sha256=center['field_and_force']['G5']['x_sha256'],
                  source_contract=identity['contract'], initial_positive_state_sha256=right['field_and_force']['G5']['state_sha256'],
                  common_middle_C_mm=center['C_mm'], measured_force_bracket_mm=root['positive_negative_C_mm'],
                  raw_additional_chord_info=root['unresolved_additional_chord'],
                  all_35_target_labels_reproduced=root['all35_target_phases_reproduced'])
    for i, step in enumerate(root['steps'], 1):
        detail = dict(index=i, status=step['status'], continuation_accepted=bool(step.get('continuation_accepted')))
        if 'measurement' in step:
            ob, link = step['measurement'], step['local_continuation']
            parent = link['literal_G3_parent']
            require(link['parent_checkpoint'] == parent['state_sha256'] and
                    states[parent['state_sha256']] == (link['parent_x'], link['parent_C_mm']) ==
                    (parent['x_sha256'], parent['C_mm']), 'Different actual predecessor')
            g3, g5 = (ob['by_rule'][k] for k in ('G3','G5'))
            target = ob['C_mm']
            next_parent = link['literal_G5_parent']
            require((next_parent['state_sha256'], next_parent['x_sha256'], next_parent['C_mm']) ==
                    (g3['state_sha256'], g3['x_sha256'], target), 'Different G3-to-G5 field transfer')
            stages = {}
            for order, row, prior in ((3, g3, parent), (5, g5, next_parent)):
                stages['G'+str(order)] = verify_state(archive, row, order, prior, target, p,
                                                       report['original_affine_chord'], identity['contract'])
            detail.update(C_mm=target, parent_state_sha256=parent['state_sha256'], sources=stages,
                          predictor_ratio=link['correction_to_predictor_ratio'],
                          oriented_increment=link['oriented_actual_increment'], reaction_N=ob['measured_force_interval_N'])
            if detail['continuation_accepted']:
                require(detail['oriented_increment'] > 0 and detail['predictor_ratio'] <= 1,
                        'Different physical continuation criterion')
                states[g5['state_sha256']] = (g5['x_sha256'], target)
        report['steps'].append(detail)
    qr = root['qualified_root']
    if qr is None:
        report['latest_source_records'] = cursors(archive)
        return report
    measurement = qr['measurement']
    g5 = measurement['by_rule']['G5']
    require(root['status'] == 'solved_on_measured_finite_material_branch'
            and qr['candidate_class'] == 'minimum' and qr['fixed_section_positive'] and qr['radial_inertia_sign'] == 1
            and measurement['measured_slope_interval_N_per_mm'][0] > 0
            and qr['actual_G5_checkpoint'] == g5['state_sha256']
            and states[g5['state_sha256']] == (g5['x_sha256'], measurement['C_mm'])
            and all(r['fixed_section_positive'] and r['k_N_per_mm'] > 0 for r in measurement['by_rule'].values()),
            'The archived result does not identify a measured positive-curvature minimum')
    report['qualified_root'] = dict(C_mm=measurement['C_mm'], by_rule=measurement['by_rule'],
                                    accuracy=qr['resolution'], force_interval_N=measurement['measured_force_interval_N'],
                                    stiffness_interval=measurement['measured_slope_interval_N_per_mm'],
                                    source_checkpoint=g5['state_sha256'])
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--registration', required=True)
    parser.add_argument('--sha256', required=True)
    a = parser.parse_args()
    p = json.loads(history.original(BASE / a.registration, a.sha256))
    registered(p['producer_entry'])
    registered(p['archive_reader'])
    req = json.loads(registered(p['producer_request']))
    require(req['role'] == 'minimum' and req['receipt'] == p['original_wall_receipt']
            and req['parent_plan'] == p['original_wall_plan'] and req['registration'] == p['original_wall_registration'],
            'Different 60-degree physical lineage')
    registered(p['original_wall_plan'])
    registered(p['original_wall_registration'])
    wall = json.loads(registered(p['original_wall_receipt']))
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        path = Path(temp)/'numerical.zip'
        history.archive_download(p, path)
        with ZipFile(path) as archive:
            report = collect(archive, p, wall)
    history.save(a.out/'actual_60deg_connected_minimum.json', report)
    print(json.dumps({k: report.get(k) for k in ('source_status','archive_sha256','common_middle_state_sha256',
                       'original_root_member_sha256','measured_force_bracket_mm','qualified_root')}, allow_nan=False),
          flush=True)


if __name__ == '__main__':
    main()
