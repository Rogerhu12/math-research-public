"""Read the measured thinner 45-degree wall and its connected flank sections at their original fields."""
import argparse
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a90_actual_positive_neighbor_wall_archive_4f20805d as wall
from receive_a60_measured_minimum_from_original_affine_sections_4f20805d import cursors


def check_frame(replay, parent):
    tangent = parent['full_tangent']
    current = replay['current_response']
    wall.require(replay['original_response'] == tangent and replay['actual_parent'] == parent['npz_sha256'] and
                 replay['physical_witness']['x_sha256'] == parent['x_sha256'] and
                 current['H_sha256'] == tangent['H_sha256'] and
                 not current['original_full_tangent_reassembled'] and
                 replay['original_relaxed_C_direction_sha256'] == tangent['radial_tangent_sha256'] and
                 replay['current_relaxed_C_direction_sha256'] == current['radial_tangent_sha256'] and
                 replay['current_wall_direction_sha256'] == current['wall_tangent_sha256'] and
                 replay['recorded_D'] == parent['fixed_section_D_sha256'] and
                 replay['recorded_L'] == parent['radial_lift_sha256'], 'Different measured 45-degree tangent or source rows')
    return True


def collect(z, reg, plan, center):
    parent = center['centers']['G5']
    data = inspect.getsource(wall.read)
    for old, new, count in [
        ("replay['same_full_cartesian_H']", "check_frame(replay,center['centers']['G5'])", 1),
        ("raw['source']['angle_deg']==90", "raw['source']['angle_deg']==45", 1),
        ('degree=90', 'degree=45', 2),
    ]:
        wall.require(data.count(old) == count, 'Different common wall-side observation reader')
        data = data.replace(old, new)
    scope = dict(wall.read.__globals__, check_frame=check_frame)
    exec(compile(data, wall.__file__ + '::source_45', 'exec'), scope)
    result = scope['read'](z, reg, plan, center, wall.observation_reader(reg))
    raw = json.loads(z.read('measured_wall_side.json'))
    frame_bytes = z.read('material_registration.json')
    frame = json.loads(frame_bytes)
    replay = json.loads(z.read('own_center_coordinate_replay.json'))
    wall.require(center['angle_deg'] == 45 and raw['parent_source'] == center['producer'] and
                 raw['original_reference_and_seed']['coordinate_replay'] == replay and
                 raw['original_reference_and_seed']['source_tangent'] == replay['current_response'] and
                 raw['finite_space_registration'] == frame['reference_sha256'] == replay['current_reference'] and
                 replay['recorded_reference'] == replay['current_reference'] and frame['natural_h_mm'] == .034 and
                 frame['retained'] == 3720 and len(frame['added_physical_labels']) == 24 and
                 parent['source_blocks'] == 556, 'Different original finite material space')
    result['original_documents']['material_registration.json'] = dict(bytes=len(frame_bytes), sha256=wall.digest(frame_bytes))
    result['field_registration'] = dict(original_natural_h_mm=frame['natural_h_mm'],
        reference_sha256=frame['reference_sha256'], recorded_D=replay['recorded_D'], current_D=replay['current_D'],
        recorded_L=replay['recorded_L'], current_L=replay['current_L'], same_original_physical_H=replay['current_response']['H_sha256'],
        actual_parent=parent['npz_sha256'], original_full_section_source_index=parent['source'])
    result['original_physical_cursors'] = cursors(z)
    return result


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--registration', required=True)
    args.add_argument('--sha256', required=True)
    args.add_argument('--grid-dir', type=Path, required=True)
    args.add_argument('--out', type=Path, required=True)
    a = args.parse_args()
    p = wall.registered([a.registration, a.sha256])
    for k, v in p['operators'].items():
        wall.archived.original(wall.BASE/k,v)
    plan = wall.registered(p['producer_request'])
    job = wall.registered(p['producer_job'])
    center = wall.registered(plan['measured_fold'])
    wall.require(job['name'] == p['case'] and job['script'] == p['producer_script'] and
                 p['producer_request'][1] in job['args'] and plan['side'] == 'thinner' and
                 center['centers']['G5']['h_mm']*.99 == plan['target_h_mm'] and
                 plan['relative_wall'] == .99, 'Different physical execution or wall')
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp)/'original.zip'
        wall.archived.archive_download(p,path)
        with ZipFile(path) as archive:
            result = collect(archive,p,plan,center)
    wall.archived.save(a.out/'actual_45_degree_thinner_wall_and_connected_flanks.json',result)
    print(json.dumps(dict(status=result['status'],minimum=result['measured_minimum'],flanks=list(result['flanks'])),
                     allow_nan=False,separators=(',',':')),flush=True)


if __name__ == '__main__':
    main()
