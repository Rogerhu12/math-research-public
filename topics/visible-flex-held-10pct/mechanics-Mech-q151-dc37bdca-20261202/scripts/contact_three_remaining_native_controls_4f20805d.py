"""Bind three held fixtures' measured extrema to their own archived fields.

This is archive reception and selection, with no new shell calculations.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def raw(a):
    return sha(np.ascontiguousarray(a).tobytes())


def signature(value):
    return sha(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode())


def signed(base, rec):
    b = (base/rec['path']).read_bytes()
    check(sha(b) == rec['sha256'] and len(b) == rec['bytes'], 'Changed signed input '+rec['path'])
    return b


def receive(plan, base, archives):
    closure = json.loads(signed(base, plan['closure']))
    output = {}
    csv_rows = []
    for item in plan['cases']:
        key = item['fixture']
        formal = json.loads(signed(base, item['formal']))
        rows = list(csv.DictReader(io.StringIO(signed(base, item['loaded']).decode())))
        measured = {int(row['index']):row for row in rows}
        source = closure['cases'][key]['source']
        check(source == item['native_source'] and len(measured) == len(rows) == 145 and set(measured) == set(range(145)),
              'Different archived fixture or actual full loaded controls')
        manifest = json.loads(signed(base, item['native_receipt']))
        check(manifest['run_id'] == source['run'] and manifest['source_sha'] == source['source_sha'] and
              manifest['case'] == source['case'], 'Different native field producer')
        path = archives/(str(source['artifact_id'])+'.zip')
        check(path.stat().st_size == source['zip_bytes'] and sha(path.read_bytes()) == source['zip_sha256'],
              'Changed native field archive')
        with zipfile.ZipFile(path) as z:
            def member(name):
                b=z.read(name); rec=manifest['outputs'][name]
                check(len(b) == rec['bytes'] and sha(b) == rec['sha256'], 'Changed native member '+name)
                return b
            cycle = json.loads(member('cycle.json'))
            with np.load(io.BytesIO(member('states.npz')), allow_pickle=False) as arrays:
                for name in arrays.files:
                    check(raw(arrays[name]) == manifest['outputs']['states.npz']['npy_raw_payload_sha256'][name+'.npy'],
                          'Changed raw native array '+key+'/'+name)
                x, d, degrees = (arrays[name].copy() for name in ('x', 'd', 'theta_deg'))
                metadata = json.loads(arrays['metadata'].item())
        check(x.shape == (145, 627) and d.shape == (145, 2) and degrees.shape == (145,) and
              cycle['states'] == metadata['states'] and cycle['parameters'] == metadata['parameters'] and
              cycle['model_source_sha256'] == metadata['model_source_sha256'], 'Native metadata and field history differ')
        parameters = {k:v for k,v in cycle['parameters'].items() if k not in ('cache', 'grid_dir', 'out')}
        htag, gap, end = key.split('-')
        check(parameters['h'] == int(htag[1:])/100 and parameters['gap'] == gap and parameters['end'] == end and
              [parameters[k] for k in ('K','M','nr','nt','contact_radial','contact_angular','penalty','step')] ==
              [12,8,16,128,48,1536,128.,5.], 'Changed original native approximation or physical fixture')
        if gap == 'fixed':
            check(np.array_equal(d, np.zeros_like(d)), 'Fixed-spacing field has moving fingers')
        control = dict(parameters=parameters, short_axis_skin_width_mm=cycle['short_axis_skin_width_mm'],
            rest_centers_mm=cycle['rest_centers_mm'], n_shell_dofs=cycle['n_shell_dofs'],
            model_source_sha256=cycle['model_source_sha256'])
        control_sha = signature(control)
        check(cycle['n_shell_dofs'] == 627 and cycle['all_stationary'], 'Different native complete history')
        for index, state in enumerate(cycle['states']):
            row=measured[index]
            check(state['index'] == index and state['stationary'] and state['proper_pose'] and
                  raw(x[index]) == row['x_sha256'] and
                  abs(degrees[index]-state['theta_deg']) < 1.e-10 and
                  abs(degrees[index]-float(row['theta_deg'])) < 1.e-10 and
                  state['direction'] == row['control'] and
                  np.array_equal(d[index], [finger['center_travel_mm'] for finger in state['fingers']]),
                  'Native field, physical readback or control disagree at '+key+'/'+str(index))

        roles = {0:['natural_start'], 144:['first_cycle_held_return_to_zero']}
        for metric, rec in formal['sampled_whole_cycle_sensor_extrema'].items():
            index, degree, direction, value = rec[:4]
            state = cycle['states'][index]
            actual = {'max_abs_control_torque_Nm':state['drive_torque_Nm'],
                'plus_hand_force_N':state['fingers'][0]['outward_center_force_N'],
                'minus_hand_force_N':state['fingers'][1]['outward_center_force_N'],
                'max_total_potential_J':state['total_potential_J'],
                'min_true_two_component_amplitude_ratio':state['projected_amplitude_ratio'],
                'max_true_two_component_amplitude_ratio':state['projected_amplitude_ratio']}[metric]
            check(actual == value and abs(degrees[index]-degree)<1.e-10 and direction==state['direction'],
                  'Sensor extremum does not identify the original state '+key+'/'+metric)
            roles.setdefault(index, []).append(metric)
        for metric, rec in formal['independent_whole_loaded_cycle_peaks'].items():
            peak=rec['fine']; index=peak['index']; row=measured[index]
            actual=max(abs(float(row['fine_surface_min'])),abs(float(row['fine_surface_max']))) if metric=='surface_abs' else float(row['fine_'+metric])
            check(actual==peak['value'] and raw(x[index])==peak['x_sha256'] and
                  abs(degrees[index]-peak['theta_deg'])<1.e-10 and row['control']==peak['control'],
                  'Independent face/energy peak does not identify the original state '+key+'/'+metric)
            roles.setdefault(index, []).append(metric+'_fine_readback_peak')
        # Three physically different questions define the first targeted source read.
        sensors=formal['sampled_whole_cycle_sensor_extrema']
        force=max((sensors[k] for k in ('plus_hand_force_N','minus_hand_force_N')),key=lambda v:abs(v[3]))[0]
        surface=formal['independent_whole_loaded_cycle_peaks']['surface_abs']['fine']['index']
        amplitude=sensors['min_true_two_component_amplitude_ratio'][0]
        first=sorted({force,surface,amplitude})
        selected=[]
        for index in sorted(roles):
            state=cycle['states'][index]; row=measured[index]
            single_control=dict(fixture_signature_sha256=control_sha,index=index,
                theta_deg=state['theta_deg'],direction=state['direction'])
            record=dict(index=index,theta_deg=state['theta_deg'],direction=state['direction'],
                roles=sorted(roles[index]), first_targeted_read=index in first,
                x_sha256=raw(x[index]), d_sha256=raw(d[index]),
                finger_travel_mm=d[index].tolist(), control=single_control,
                control_sha256=signature(single_control),
                native=dict(projected_inf=state['grad_inf_scaled'],stationary=state['stationary'],
                    proper_pose=state['proper_pose'],stability_status=state['stability_status'],
                    drive_torque_Nm=state['drive_torque_Nm'],
                    fingers_N=[v['outward_center_force_N'] for v in state['fingers']],
                    total_potential_J=state['total_potential_J'],
                    amplitude_ratio=state['projected_amplitude_ratio']),
                same_field_readback={k:float(row['fine_'+k]) for k in
                    ('membrane_J','bending_J','shell_J','middle_abs','exterior_abs','interior_abs','surface_min','surface_max')},
                original_same_field_status=row['field_measurement'],
                true_phase_or_G5_stationarity_claimed=False)
            selected.append(record)
            csv_rows.append(dict(fixture=key,index=index,theta_deg=record['theta_deg'],direction=record['direction'],
                first_targeted_read=record['first_targeted_read'],roles=';'.join(record['roles']),
                x_sha256=record['x_sha256'],d_sha256=record['d_sha256'],
                control_sha256=record['control_sha256'],
                force_plus_N=record['native']['fingers_N'][0],force_minus_N=record['native']['fingers_N'][1],
                native_torque_Nm=record['native']['drive_torque_Nm'],native_amplitude_ratio=record['native']['amplitude_ratio']))
        output[key]=dict(native_source=source, source_receipt=item['native_receipt'],formal=item['formal'],loaded=item['loaded'],
            actual_npz_sha256=manifest['outputs']['states.npz']['sha256'],
            actual_cycle_sha256=manifest['outputs']['cycle.json']['sha256'],
            fixture=control,fixture_signature_sha256=control_sha,
            actual_loaded_fields_read=145, selected_indices=sorted(roles), first_targeted_read_indices=first,
            selected=selected)
    return dict(schema='q151-three-native-fixture-extrema-actual-controls-v1',
        source_commit=plan['source_commit'],inputs=plan,cases=output,
        all_actual_loaded_fields_read=435,
        selected_fields=sum(len(c['selected']) for c in output.values()),
        first_targeted_reads=sum(len(c['first_targeted_read_indices']) for c in output.values()),
        scope='Existing finite-space native extrema and endpoints only. Each point retains its own fixture, direction, x and two finger positions. This selection does not establish source, phase-space, spatial or angle-step convergence.',
        new_integrals=0,new_equilibria=0,new_spectra=0),csv_rows


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--plan',type=Path,required=True);p.add_argument('--plan-sha256',required=True)
    p.add_argument('--base',type=Path,required=True);p.add_argument('--archives',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    check(sha(a.plan.read_bytes())==a.plan_sha256,'Changed fixture source registration')
    result,rows=receive(json.loads(a.plan.read_bytes()),a.base,a.archives)
    result['receiver_sha256']=sha(Path(__file__).read_bytes());result['parameters_sha256']=a.plan_sha256
    a.out.mkdir(parents=True,exist_ok=True);name='contact_three_remaining_native_controls_4f20805d'
    (a.out/(name+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    with (a.out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    print(json.dumps({k:result[k] for k in ('all_actual_loaded_fields_read','selected_fields','first_targeted_reads')}))


if __name__=='__main__':
    main()
