"""Receive the registered held paths from their batch 244 numerical archives."""
import argparse
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np

import read_H080_soft_sync_actual_246_outgoing_and_returning_held_states_4f20805d as previous
import read_compact_H080_and_H060_completed_path_receipts_from_256_4f20805d as compact

source, checked, require = previous.held, compact.received, previous.require
CASES = {
    'H020_soft_sync':(.2,'compliant','synchronous','compliant-sync',632,2,128,13),
    'H060_soft_sync':(.6,'compliant','synchronous','H060-compliant-sync',632,2,128,16),
    'H080_fixed_free':(.8,'fixed','free_yaw','H080-fixed-free',633,0,256,12),
}


def originals(z, cfg, jobs, baseline, folder):
    key = cfg['key']
    h, waist, lower, fixture, allowed, springs, penalty, first = CASES[key]
    require(len(z.namelist())==len(set(z.namelist())), 'Duplicate numerical archive member')
    reg = previous.signed(cfg['registration'])
    resume = previous.signed(cfg['producer_request'])
    job, = [item for item in jobs if item['name']==cfg['job']]
    args = job['args']
    require(job['script']==Path(cfg['producer'][0]).name and
            args[args.index('--registration')+1]=='{task}/'+cfg['registration'][0] and
            args[args.index('--registration-sha256')+1]==cfg['registration'][1] and
            args[args.index('--resume')+1]=='{task}/'+cfg['producer_request'][0] and
            args[args.index('--resume-sha256')+1]==cfg['producer_request'][1] and
            args[args.index('--through-index')+1]=='144' and
            source.checksum((previous.BASE/cfg['producer'][0]).read_bytes())==cfg['producer'][1] and
            resume['source_registration_sha256']==cfg['registration'][1],
            'Different original controls or source continuation')
    if 'source_path_progress.json' not in z.namelist():
        stops=checked.preserve_stops(z,set(z.namelist()),folder)
        return dict(status='chronological_pointer_absent',accepted=None,first_return=None,original_stops=stops,
                    new_source_integrations=0,new_equilibria=0)
    history, pointer = checked.recorded(z,'source_path_progress.json')
    nodes, model = history['nodes'], history['physical_model']
    count = len(nodes)
    prior, = [r for r in baseline['cases'] if (r['thickness_mm'],r['waist'],r['lower_pole'])==(h,waist,lower)]
    require(history['schema']=='q151-held-source-path-progress-v1' and history['request_sha256']==cfg['registration'][1]
            and model==resume['physical_model'] and model['fixture']==fixture and model['source_rule']=='g5t512'
            and model['spring_coordinates']==springs and resume['allowed_shell']==allowed
            and model['W']==resume['allowed_frame_sha256'] and model['A']==resume['control_rows_sha256']
            and sorted(map(int,nodes))==list(range(count)) and prior['accepted_controls']==first
            and first<=count<=145 and all(nodes.get(k)==r for k,r in resume['previous_nodes'].items()),
            'Different original model or predecessor history')
    if key=='H020_soft_sync':
        require(model['h_mm']==h and model['shell']==639 and model['contact']==[96,3072,penalty]
                and reg['initial_finger_travel_mm']==[0,0] and reg['target_index']==144,
                'Different original thin spring-held fixture')
        incoming_count=resume['accepted_count']
        incoming_reference=dict(stored_request=cfg['producer_request'],pointer_sha256=resume['pointer_sha256'])
    else:
        require(model['shape_dimension']==639 and model['allowed_shell']==allowed and model['pad']==[96,3072,penalty,1]
                and reg.get('initial_fixed_gap_travels_mm',reg.get('initial_spring_travel_mm'))==[0,0],
                'Different original grip or allowed shell space')
        incoming, incoming_reference=checked.recorded(z,'resolved_229_original_archive.json')
        require(incoming['original_archive_request_sha256']==cfg['producer_request'][1] and
                incoming['physical_model']==model and incoming['archive_id']==resume['archive_id'] and
                incoming['archive_sha256']==resume['archive_sha256'] and incoming['previous_nodes']==resume['previous_nodes'],
                'Different original archive used by the physical producer')
        incoming_count=incoming['accepted_count']
    require(first<=incoming_count<=count,'Different accepted numerical starting point')
    owner=source.checksum(json.dumps(model,sort_keys=True).encode())
    read=previous.full_schedule_reader()
    rows=[]
    first_x=None
    for i in range(count):
        row=read(z,history,i,rows[-1] if rows else None,owner)
        step,_=checked.recorded(z,'source_step_%03d.json'%i)
        obs=step['actual']
        row.update(amplitude_ratio=obs['amplitude_ratio'],projected_inf=obs['projected_inf'],
                   membrane_J=obs['membrane_J'],bending_J=obs['bending_J'],total_potential_J=obs['total_potential_J'],
                   C_mm=obs['projected_C_mm'],S_mm=obs['projected_S_mm'],source_quadrature_peaks=obs['quadrature_strain_extrema'],
                   spectrum_classification=step.get('selected_spectrum_classification'))
        if i==first-1:
            require(row['endpoint']==prior['current_endpoint'],'Different last previously published numerical state')
        if i in (0,36,72,108,144,count-1):
            with np.load(BytesIO(z.read(row['endpoint'])),allow_pickle=False) as data:
                x,d=data['x'].copy(),data['d'].copy()
            if i==0:
                first_x=x
            row['comparison_to_first_coefficients']=dict(identical=np.array_equal(x,first_x),
                max_abs_coefficient_change=float(np.max(abs(x-first_x))),finger_travel_mm=d.tolist())
        rows.append(row)
    stats=checked.extrema(rows)
    selected={r['index'] for r in stats.values()}|{i for i in (0,36,72,108,144,count-1) if i<count}
    names=set(z.namelist())
    measured={}
    additional={}
    for i in sorted(selected):
        member='physical_%03d.json'%i
        if member not in names:
            continue
        document,ref=checked.recorded(z,member)
        require(document['index']==i and document['endpoint']==rows[i]['endpoint'] and
                document['actual']['x_sha256']==rows[i]['x'] and document['actual']['d_sha256']==rows[i]['d'],
                'Different same-control physical response')
        dest=folder/'original_physical'/member
        dest.parent.mkdir(exist_ok=True,parents=True)
        dest.write_bytes(z.read(member))
        if all(k in document for k in ('source_axes','shape','face')) and 'fine_envelope' in document['face']:
            measured[str(i)]=ref
        else:
            additional[str(i)]=ref
    pending={k:{n:v[n] for n in ('index','name','rule','seed_x','seed_d','completed','state',
             'x_sha256','d_sha256','operator_identity') if n in v} for k,v in history['candidates'].items() if v['index']==count}
    fragments=checked.parts(rows,folder)
    stops=checked.preserve_stops(z,names,folder)
    header=dict(archive=cfg['archive'],physical_archive=cfg['archive'],original_pointer=pointer,
        physical_model=model,previously_published_controls=first,received_input_controls=incoming_count,
        accepted_count=count,first_return_reached=count==145 and rows[-1]['theta_deg']==0,
        last_accepted=rows[-1],interval_extrema=stats,accepted_parts=fragments,next_candidates=pending,
        observed_stops=stops,measured_physical_members=measured,additional_physical_members=additional,
        incoming_registration=incoming_reference,new_equilibria=0,new_source_integrations=0)
    checked.save(folder/'chronological_readback.json',header)
    return dict(physical_model_sha256=owner,chronological_pointer=pointer,incoming_registration=incoming_reference,
                additional_physical_members=additional)


def receive(cfg,jobs,baseline,a,tmp):
    key=cfg['key']
    body=tmp/'held.zip'
    source.archive.archive_download(cfg['archive'],body)
    with ZipFile(body) as z:
        folder=tmp/key
        folder.mkdir()
        note=originals(z,cfg,jobs,baseline,folder)
        diagnostics={}
        for name in ('native65_fixed_shell_travel.json','G5_material_reference_geometry_time.json'):
            if name in z.namelist():
                event,ref=checked.recorded(z,name)
                diagnostics[name]=dict(original=ref,document=event)
        if diagnostics:
            compact.compact(a.out/(key+'_original_search_diagnostics.json'),diagnostics)
    archive=a.out/(key+'_checked_sources.zip')
    with ZipFile(archive,'w',compression=ZIP_DEFLATED) as audit:
        for f in sorted(folder.rglob('*')):
            if f.is_file():
                audit.write(f,f.relative_to(tmp).as_posix())
    provenance=dict(member=archive.name,bytes=archive.stat().st_size,sha256=source.checksum(archive.read_bytes()))
    if note.get('status')=='chronological_pointer_absent':
        return dict(note,compact_audit=provenance)
    with ZipFile(archive) as audit:
        brief=compact.one(audit,set(audit.namelist()),key,{key:{'archive':cfg['archive']}},a.out)
    return dict(note,**brief,compact_audit=provenance)


def main(a):
    p=previous.signed([str(a.plan),a.plan_sha256])
    require(all(source.checksum((previous.BASE/k).read_bytes())==v for k,v in p['operators'].items()),
            'Different chronological source reader')
    jobs=[previous.signed(case['producer_job']) for case in p['cases']]
    baseline=previous.signed(p['published_loads'])
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    result={}
    for case in p['cases']:
        key=case['key']
        require(key in CASES and key not in result and case['archive']['source_commit']==p['source_commit']
                and case['archive']['archive_name']=='q151-extension-'+str(case['archive']['run_id'])+'-1-'+case['job'],
                'Different source archive or duplicate case')
        with TemporaryDirectory(dir=a.grid_dir) as tmp:
            result[key]=receive(case,jobs,baseline,a,Path(tmp))
        compact.compact(a.out/'measured_grip_counts_and_stops.json',result)
        print(key,json.dumps(result[key],separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
