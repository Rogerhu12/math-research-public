"""Read the original 270-degree compliant/free terminal records at two thicknesses."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def signed(path, identity):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != identity:
        raise ValueError('Unexpected bytes in ' + str(path))
    return json.loads(raw)


def receive(base, registration):
    run_path = base / registration['registered_run']
    run = signed(run_path, registration['run_sha256'])
    name = registration['endpoint']
    if (str(run['run_id']), run['case'], run['source_sha'], run['outputs'][name]['sha256']) != (
        str(registration['run']), registration['case'], registration['source'], registration['terminal_sha256']
    ):
        raise ValueError('Terminal record does not belong to the registered production run')
    terminal = signed(run_path.parent / 'output' / name, registration['terminal_sha256'])
    final = terminal['final']
    if (terminal['stage'] != 'complete' or terminal['origin']['index'] != 54 or
        terminal['origin']['direction'] != 'increasing' or abs(terminal['origin']['theta_deg'] - 270) > 1e-10 or
        terminal['full_allowed'] != registration['dimension'] or terminal['face']['grid'] != [48, 512]):
        raise ValueError('Different physical endpoint or common face sampling')
    field = {k: final[k] for k in ('x_sha256', 'd_sha256', 'membrane_J', 'bending_J', 'shell_J', 'total_potential_J',
                                  'projected_inf', 'finger_N', 'finger_travel_mm', 'C_over_C0', 'amplitude_ratio',
                                  'drive_torque_Nm', 'upper_drive_torque_Nm', 'lower_drive_torque_Nm')}
    fingers = terminal['hand']['fingers']
    hand = [{k: row[k] for k in ('active_area_mm2', 'active_nodes', 'peak_material', 'pressure_normal_force_N',
                                  'outward_center_force_N', 'center_travel_mm', 'inward_from_fitted_family_mm')}
            for row in fingers]
    face = terminal['face']
    return dict(source=registration, endpoint=terminal['endpoint'], endpoint_sha256=terminal['endpoint_sha256'],
                final=field, fingers=hand, vector=terminal.get('per_finger_world_force'),
                independent_source={k: dict(stationary=v['stationary'], projected_inf=v['actual']['projected_inf'])
                                    for k, v in terminal['source_axes'].items()},
                face_grid=face['grid'], face_envelope=face['envelope'], face_coordinates=face['coordinates'],
                face_sampling={k: {'passes': face[k]['passes'], 'failed': face[k]['failed']}
                               for k in ('radial', 'angular')},
                full_spectrum=terminal['spectrum_head'], full_spectrum_sha256=terminal['spectrum_sha256'])


def comparison(a, b):
    rows = {}
    def add(name, coarse, fine, relative=True):
        change = abs(fine - coarse)
        ratio = change / abs(fine) if relative and fine != 0 else None
        rows[name] = dict(coarse=coarse, fine=fine, absolute_difference=change, relative_to_fine=ratio,
                          within_two_percent=ratio <= .02 if ratio is not None else None)
    for key in ('membrane_J','bending_J','shell_J','total_potential_J','amplitude_ratio'):
        add('G5_512_' + key, a['final'][key], b['final'][key])
    for key in ('drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm'):
        add('G5_512_' + key, a['final'][key], b['final'][key], relative=False)
    for j in range(2):
        for key in ('finger_N','finger_travel_mm'):
            add(key + '_' + str(j), a['final'][key][j], b['final'][key][j])
        for key in ('pressure_normal_force_N','active_area_mm2'):
            add(key + '_' + str(j), a['fingers'][j][key], b['fingers'][j][key])
    for key, value in b['face_envelope'].items():
        add('common_48x512_' + key, a['face_envelope'][key], value)
    return rows


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument('--registry', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    plan = json.loads(a.registry.read_bytes())
    fields = {r['label']: receive(a.base, r) for r in plan['fields']}
    rows = comparison(fields['H040_M12'], fields['H040_M16'])
    a.out.mkdir(parents=True, exist_ok=True)
    result = dict(registered_fields=fields, H040_M12_to_M16=rows,
                  comparison_scope='Compliant/free 270-degree loaded states; each point has its own shell field, finger travel, source checks, and full spectrum. Only the two H040 fields share thickness, control and 48x512 face sampling. The H060 result is a same-field source and stability readback. Near-zero drive torques give an absolute difference; no relative torque verdict is assigned.',
                  primary_failed_H040_face=[k for k in ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain')
                                           if not rows['common_48x512_' + k]['within_two_percent']])
    output = a.out / 'contact_compliant_free_270_returned_phase_fields_4f20805d.json'
    output.write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')
    with (a.out / 'contact_H040_soft270_M12_M16_common_face_4f20805d.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['quantity','coarse','fine','absolute_difference','relative_to_fine','within_two_percent'])
        writer.writeheader()
        writer.writerows(dict(quantity=k, **v) for k, v in rows.items())
