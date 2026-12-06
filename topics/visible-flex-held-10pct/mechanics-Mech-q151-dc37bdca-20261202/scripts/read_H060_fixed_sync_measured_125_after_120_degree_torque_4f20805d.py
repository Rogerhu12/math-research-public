"""Receive the final control reached in the 0.6 mm fixed-gap synchronous torque window."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H060_fixed_sync_actual_torque_window_from_110_through_125_4f20805d as original

reader = original.reader
require = original.require


def read_window(z, cfg, plan, source, physical):
    names = set(z.namelist())
    require(len(names) == len(z.namelist()), 'Duplicate original numerical member')
    if 'source_path_progress.json' not in names:
        return dict(status='original chronological pointer absent', original_stops={
            k:reader.checked.recorded(z,k) for k in sorted(names) if Path(k).name.startswith('failure_') and k.endswith('.json')})
    hist, pointer = reader.checked.recorded(z, 'source_path_progress.json')
    incoming, incoming_ref = reader.checked.recorded(z, 'resolved_chronological_registration_from_two_measured_archives.json')
    counts, counts_ref = reader.checked.recorded(z, 'same_control_original_archive_stop_and_counts.json')
    r, model, nodes = incoming['actual_archive'], hist['physical_model'], hist['nodes']
    window = source['requested_window']
    previous = window['last_independently_read']
    require(hist['schema']=='q151-held-source-path-progress-v1' and hist['request_sha256']==cfg['registration'][1]
            and incoming['physical_sha256']==plan['physical_sha256'] and source['physical_model']==r['physical_model']==model
            and (model['fixture'],model['shape_dimension'],model['allowed_shell'],model['spring_coordinates'])==
                ('H060-fixed-sync',639,632,0) and model['pad']==[96,3072,128,1] and model['source_rule']=='g5t512'
            and model['W']==source['allowed_frame_sha256'] and model['A']==source['control_rows_sha256']
            and physical['initial_spring_travel_mm']==[0,0], 'Different fixed synchronous model or material frame')
    require(r['requested_window']==window and (window['first_index'],window['last_index'])==(22,25)
            and r['archive_id']==counts['archive_id']==source['archive_id']
            and r['archive_sha256']==counts['archive_sha256']==source['archive_sha256']
            and r['pointer_sha256']==counts['current_pointer_sha256']==source['pointer_sha256']
            and incoming['parent']['last_accepted_index']==previous['index']==24
            and r['accepted_count']==counts['current_count']==source['accepted_count']==25
            and len(r['previous_nodes'])==counts['prior_count']==23
            and all(nodes.get(k)==v for k,v in r['previous_nodes'].items())
            and 25<=len(nodes)<=26 and sorted(map(int,nodes))==list(range(len(nodes))),
            'Different measured 120-degree parent or control range')
    owner = sha256(json.dumps(model,sort_keys=True).encode()).hexdigest()
    read = reader.previous.full_schedule_reader()
    rows, window_rows, physical_records = [], [], {}
    for i in range(len(nodes)):
        row = read(z,hist,i,rows[-1] if rows else None,owner)
        step, ref = reader.checked.recorded(z,'source_step_%03d.json'%i)
        obs = step['actual']
        row.update(source_quadrature_peaks=obs['quadrature_strain_extrema'],amplitude_ratio=obs['amplitude_ratio'])
        rows.append(row)
        if i==22:
            require(row['endpoint']==window['endpoint'] and row['x']==window['x_sha256'] and row['d']==window['d_sha256'],
                    'Different original 110-degree field')
        if i==24:
            require(all(row[k]==previous[k] for k in ('endpoint','x','d'))
                    and row['material_gradient']==previous['source_gradient'], 'Different measured 120-degree source')
        if i>=22:
            require(abs(row['theta_deg']-5*i)<1e-10 and obs['projected_inf']<=2e-5,
                    'Different held angle or source stationarity')
            window_rows.append(dict(row, source_step=ref, amplitude_ratio=obs['amplitude_ratio'],
                projected_inf=obs['projected_inf'], membrane_J=obs['membrane_J'], bending_J=obs['bending_J'],
                total_potential_J=obs['total_potential_J'], C_mm=obs['projected_C_mm'], S_mm=obs['projected_S_mm'],
                source_quadrature_peaks=obs['quadrature_strain_extrema']))
            name='physical_%03d.json'%i
            if name in names:
                detail, dref=reader.checked.recorded(z,name)
                require(detail['index']==i and detail['endpoint']==row['endpoint']
                        and detail['actual']['x_sha256']==row['x'] and detail['actual']['d_sha256']==row['d'],
                        'Different original physical readback')
                physical_records[str(i)] = dict(member=dref, actual=detail['actual'],
                    shape=detail.get('shape'), face=detail.get('face'), source_axes=detail.get('source_axes'))
    pending = {k:v for k,v in hist['candidates'].items() if v['index']==len(nodes)}
    stops = {k:reader.checked.recorded(z,k) for k in sorted(names) if Path(k).name.startswith('failure_') and k.endswith('.json')}
    return dict(status='actual window received',previously_accepted=25,accepted_count=len(nodes),added_count=len(nodes)-25,
                actual_window=window_rows,interval_extrema=reader.checked.extrema(rows),physical_readbacks=physical_records,
                material_model=owner,original_pointer=pointer,original_input=incoming_ref,original_counts=counts_ref,
                next_candidates=pending,original_stops=stops,completed_requested_window=len(nodes)==26)


def main(a):
    cfg = reader.previous.signed([str(a.plan),a.plan_sha256])
    plan = reader.previous.signed(cfg['producer_request'])
    job = reader.previous.signed(cfg['producer_job'])
    archive = cfg['archive']
    require(sha256(Path(original.__file__).read_bytes()).hexdigest()==cfg['original_reader'][1]
            and archive['archive_name']=='q151-extension-'+str(archive['run_id'])+'-1-'+job['name'],
            'Different physical archive or original numerical reader')
    physical, source = original.request(dict(cfg,job=job['name'],producer=cfg['worker']),[job])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        file = Path(tmp)/'original.zip'
        reader.source.archive.archive_download(archive,file)
        with ZipFile(file) as z:
            data = read_window(z,cfg,plan,source,physical)
    data.update(archive=archive, new_equilibria=0, new_source_integrations=0)
    reader.compact.compact(a.out/'actual_H060_fixed_sync_125_and_preceding_torque_window.json',data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
