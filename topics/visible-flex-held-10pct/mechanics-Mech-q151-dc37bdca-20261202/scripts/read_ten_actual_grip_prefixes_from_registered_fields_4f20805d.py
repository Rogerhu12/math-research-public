"""Read signed opening forces and drive moments on ten already accepted first-return prefixes."""
import argparse
from hashlib import sha256
import io
import json
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive


BASE = Path(__file__).resolve().parents[1]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def checksum(data):
    return sha256(data).hexdigest()


def signed(spec):
    data = (BASE / spec[0]).read_bytes()
    require(checksum(data) == spec[1], 'Different registered source ' + spec[0])
    return json.loads(data)


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + '\n')


def checked_object(z, name, suffix):
    require(re.fullmatch('[0-9a-f]{64}\\.' + suffix, name), 'Invalid physical object name')
    body = z.read('path_objects/' + name)
    require(checksum(body) == name.split('.')[0], 'Different physical object')
    return body


def accepted(z, pointer, i, previous, owner):
    node = pointer['nodes'][str(i)]
    selected = node['selected']
    trial = pointer['candidates'][str(i) + '/' + selected]
    summary = checked_object(z, node['summary'], 'json')
    checked_object(z, node['detail'], 'json')
    require(summary == z.read('source_step_%03d.json' % i), 'Different published stationary step')
    row = json.loads(summary)
    obs = row['actual']
    require(row['index'] == i and abs(row['theta_deg'] - 5*i) < 1e-10 and
            row['selected_seed'] == selected and trial['completed'] and
            row['stationary_on_fine_rule'] and row['sampled_stationary_chain_from_declared_anchor'] and
            obs['source_rule'] == trial['rule'] == 'g5t512' and obs['proper_pose'] and
            obs['projected_inf'] <= 2e-5 and obs['constraint_residual'] < 1e-7 and
            (obs['x_sha256'], obs['d_sha256']) == (trial['x_sha256'], trial['d_sha256']) and
            row['operator_identity'] == trial['operator_identity'] and
            row['endpoint'] == 'path_objects/' + trial['state'], 'Different stationary field or controls')
    if previous is not None:
        require(row['source_predecessor'] == previous['endpoint'], 'Different actual predecessor')
        if selected == 'source_predecessor':
            require((trial['seed_x'], trial['seed_d']) == (previous['x'],previous['d']), 'Different numerical seed')
    with np.load(io.BytesIO(checked_object(z, trial['state'], 'npz')), allow_pickle=False) as f:
        x, d = f['x'], f['d']
        require(x.shape == (639,) and d.shape == (2,) and all(np.isfinite(t).all() for t in (x,d)) and
                (checksum(x.tobytes(order='C')), checksum(d.tobytes(order='C'))) ==
                (trial['x_sha256'], trial['d_sha256']), 'Different Cartesian field or two finger displacements')
        if pointer['physical_model']['spring_coordinates'] == 0:
            require(not np.any(d), 'Fixed gap has nonzero travel')
    gfile = 'materials/saved_g5_' + trial['x_sha256'] + '.npz'
    with np.load(io.BytesIO(z.read(gfile)), allow_pickle=False) as f:
        g, m = f['gradient'], json.loads(f['metadata'].item())
        require(g.shape == (639,) and np.isfinite(g).all() and m['owner'] == owner and m['x'] == trial['x_sha256']
                and checksum(g.tobytes(order='C')) == m['g'], 'Different high-rule material gradient')
    observed = {k:obs[k] for k in ('finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')}
    require(len(observed['finger_N']) == 2 and np.isfinite([*observed['finger_N'],
            observed['upper_drive_torque_Nm'],observed['lower_drive_torque_Nm'],observed['drive_torque_Nm']]).all(),
            'Invalid signed force or moment')
    return dict(index=i, theta_deg=row['theta_deg'], source_predecessor=row.get('source_predecessor'),
                endpoint=row['endpoint'], x=trial['x_sha256'], d=trial['d_sha256'], operator=row['operator_identity'],
                selected=selected, material_gradient=m['g'], source_step_sha256=checksum(summary), observed=observed)


def inspect(a, item, old):
    registration = signed(item['registration'])
    r = registration.get('actual_archive', registration)
    model = r['physical_model']
    count = r['accepted_count']
    require(r['archive_bytes'] == r['zip_bytes'] and model['source_rule']=='g5t512' and
            model['W']==r['allowed_frame_sha256'] and model['A']==r['control_rows_sha256'] and
            count==item['accepted_count'] and old['accepted_controls'] < count and
            len(r['previous_nodes']) >= old['accepted_controls'], 'Different original path registration')
    file = a.grid_dir / (str(r['archive_id']) + '.zip')
    archive.archive_download(r,file)
    rows=[]
    with ZipFile(file) as z:
        require(len(set(z.namelist())) == len(z.namelist()), 'Duplicate source archive member')
        raw=z.read('source_path_progress.json')
        h=json.loads(raw)
        require(h['schema']=='q151-held-source-path-progress-v1' and h['physical_model']==model and
                h['request_sha256']==r['source_registration_sha256'] and sorted(map(int,h['nodes']))==list(range(count))
                and all(h['nodes'].get(k)==v for k,v in r['previous_nodes'].items()), 'Different measured pointer')
        # The producer signed its original JSON number types when it saved each material gradient.
        owner = checksum(json.dumps(h['physical_model'],sort_keys=True).encode())
        for i in range(count):
            rows.append(accepted(z,h,i,rows[-1] if i else None,owner))
    n=old['accepted_controls']
    ends={b['first_endpoint'] for b in old['absolute_load_bounds'].values() if b['first_index']==n-1}
    require(ends=={rows[n-1]['endpoint']} and rows[n]['source_predecessor']==rows[n-1]['endpoint'],
            'The new loads do not start at the published terminal field')
    result=dict(thickness_mm=old['thickness_mm'],waist=old['waist'],lower_pole=old['lower_pole'],
        archive_id=r['archive_id'],archive_sha256=r['archive_sha256'],run_id=r['run_id'],job_id=r['job_id'],
        physical_owner=owner,pointer_sha256=checksum(raw),physical_coordinates=639,allowed_shell=r['allowed_shell'],
        spring_coordinates=model['spring_coordinates'],previous_controls=n,accepted_count=count,
        previous_endpoint=rows[n-1]['endpoint'],current_endpoint=rows[-1]['endpoint'],accepted=rows[n:])
    name=item['label']+'.json'
    save(a.out/name,result)
    return dict(case=item['label'],member=name,sha256=checksum((a.out/name).read_bytes()),
                previous_controls=n,accepted_count=count,additional_controls=count-n,terminal=rows[-1]['endpoint'])


def main(a):
    plan=signed([a.plan,a.plan_sha256])
    require(checksum(Path(archive.__file__).read_bytes())==plan['download_source_sha256'],'Different original archive transport')
    earlier=signed(plan['earlier_bounds']); main_loop=signed(plan['latest_primary_loop'])
    whole=earlier['cases']; base={ (r['thickness_mm'],r['waist'],r['lower_pole']):r for r in whole}
    six=base[(.6,'fixed','free_yaw')]
    real=main_loop['accepted']
    require(len(base)==16 and sum(r['accepted_controls'] for r in whole)==148 and
            six['accepted_controls']==11 and len(real)==14 and [v['index'] for v in real]==list(range(14)) and
            all(v['source_predecessor']==real[i-1]['endpoint'] for i,v in enumerate(real) if i) and
            any(t['first_index']==10 and t['first_endpoint']==real[10]['endpoint'] for t in six['absolute_load_bounds'].values()),
            'Different 151-load starting table')
    seen=set(); outputs=[]; a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    for item in plan['cases']:
        key=tuple(item['case'])
        require(key in base and key not in seen and key!=(.6,'fixed','free_yaw'),'Duplicate or different grip')
        seen.add(key)
        outputs.append(inspect(a,item,base[key]))
    extra=sum(q['additional_controls'] for q in outputs)
    require(len(outputs)==10 and extra==49,'Different already accepted source coverage')
    summary=dict(previous_accepted_case_controls=151,additional_accepted_case_controls=extra,
        accepted_case_controls=151+extra,case_receipts=outputs,new_equilibria=0,new_source_integrations=0,
        units=dict(finger_N='signed opening force per finger in N',upper_lower_and_total='signed drive moments in N m'))
    save(a.out/'ten_actual_first_return_load_extensions.json',summary)
    print(json.dumps(summary,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plan',required=True)
    ap.add_argument('--plan-sha256',required=True)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--grid-dir',type=Path,required=True)
    main(ap.parse_args())
