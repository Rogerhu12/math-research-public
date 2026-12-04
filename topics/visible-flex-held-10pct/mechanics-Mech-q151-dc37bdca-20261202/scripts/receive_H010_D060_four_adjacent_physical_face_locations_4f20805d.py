"""Receive extrema and pointwise field differences on four registered physical faces."""
import argparse
import hashlib
import json
from pathlib import Path


def check(test, message):
    if not test:
        raise ValueError(message)


def read(path, expected):
    data = path.read_bytes()
    check(hashlib.sha256(data).hexdigest() == expected, str(path))
    return json.loads(data)


def receive(base, archive, spec):
    run, attempt, case, _, _ = spec['producer'].split('/')
    folder = archive / 'results' / 'runs' / run / f'extension-{attempt}-{case}'
    manifest = read(folder/'run.json', spec['run_manifest_sha256'])
    check((manifest['run_id'], manifest['attempt'], manifest['case']) == (run, attempt, case)
          and manifest['source_sha'] == spec['source_sha'] and manifest['solver_step'] == 'success'
          and manifest['script_sha256'] == spec['physical_entry_sha256'], 'Changed physical producer')
    planfile, plansha = spec['physical_request']
    plan = read(base/planfile, plansha)
    check(planfile in manifest['job']['args'] and plansha in manifest['job']['args'], 'Different request')
    members = manifest['outputs']
    def get(name):
        return read(folder/'output'/name, members[name]['sha256'])
    summary = get('summary.json')
    check(len(summary['measured']) == summary['requested_families'] == len(plan['families']) == 2,
          'Incomplete location sweep')
    rows = []
    for requested in plan['families']:
        size = requested['size']
        source = spec['families'][size]
        check(source['producer'] == requested['producer'] and source['labels'] == requested['selected']
              and source['point_sha256'] == requested['point_sha256'], 'Changed field selection')
        item = summary['measured'][size]
        profiles = get(item['document'])
        check(item['sha256'] == members[item['document']]['sha256'] and
              item['contract'] == profiles['contract'] and profiles['source_blocks'] == 1110
              and profiles['profile_sha256'] == members[size+'/panel_profiles.npz']['sha256']
              and all(profiles[k] == 0 for k in ('new_matrices', 'new_solve_count', 'new_energy_or_gradient_integrals')),
              'Changed signed material profile')
        for field, faces in source['labels'].items():
            identity = profiles['fields'][field]
            check(identity['points'][1] == source['point_sha256'][field] and
                  set(faces) == set(profiles['actual_fields_and_faces'][field]), 'Different field or faces')
            for face in faces:
                data = profiles['actual_fields_and_faces'][field][face]
                peaks = data['adjacent_surface_peaks']
                change = data['pointwise_absolute_change_maximum']
                panels = data['twelve_largest_pointwise_change_panels']
                traces = data['checks_on_both_equator_and_material_ring_traces']
                for level, peak in enumerate([*peaks, change]):
                    selected = [r for r in traces if r['level'] == level]
                    check({(r['side'], r['trace']) for r in selected} ==
                          {(s,t) for s in (1,-1) for t in ('equator','material_ring')}
                          and peak['value'] == max(data['sampled_peaks'][level]['value'],
                                                  *(r['value'] for r in selected)),
                          'Missing trace or physical peak')
                check(len(panels) == 12 and max(p['value'] for p in panels) ==
                      data['sampled_peaks'][2]['value'], 'Different pointwise change')
                rows.append(dict(size=size,field=field,face=face,control=identity['held_control'],
                                 field_sha256=identity['x'],point_sha256=identity['points'],
                                 coarse_peak=peaks[0],fine_peak=peaks[1],
                                 fine_relative_peak_difference=abs(peaks[1]['value']-peaks[0]['value'])/peaks[1]['value'],
                                 peak_absolute_pointwise_difference=change,
                                 source_blocks=profiles['source_blocks'],profile=profiles['profile_sha256'],
                                 location_document=item['sha256']))
    check(len(rows) == 4, 'Incomplete face inventory')
    return dict(producer=spec['producer'],job_id=spec['job_id'],run_manifest_sha256=spec['run_manifest_sha256'],
                source_sha=spec['source_sha'],physical_request=spec['physical_request'],
                rules='Original G5 meridian rule, 256 azimuths, both hemispheres and material rings',
                rows=rows,new_equilibria=0)


if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--archive-root',type=Path,help='Optional directory containing the signed results/runs tree')
    ap.add_argument('--plan',type=Path,default=Path('parameters/receive_H010_D060_four_adjacent_physical_face_locations_4f20805d.json'))
    ap.add_argument('--out',type=Path)
    a=ap.parse_args()
    spec=json.loads((a.base/a.plan).read_bytes())
    result=receive(a.base,a.archive_root or a.base,spec)
    path=a.out or a.base/spec['result']
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
