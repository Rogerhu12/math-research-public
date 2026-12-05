"""Read a stopped M11 continuation from its original Actions archive; no shell evaluation."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source


def registered(pair):
    return source.original(source.BASE/pair[0],pair[1])


def read_case(reg,folder):
    job=json.loads(registered(reg['original_job']))
    plan=json.loads(registered(reg['producer_request']))
    registered(reg['producer_entry'])
    original=json.loads(registered(plan['observed_original']))
    source.require(job['name']==reg['case'] and job['script']==Path(reg['producer_entry'][0]).name and
                   reg['producer_request'][1] in job['args'] and plan['role']==reg['role'] and
                   original['physical_columns']==4524 and original['fixed_C_S_columns']==4516 and
                   original['shared_middle']['G5_state']==plan['shared_middle'],'Different original M11 problem')
    path=folder/'original.zip'
    source.archive_download(reg,path)
    report=dict(run_id=reg['run_id'],job_id=reg['job_id'],case=reg['case'],role=reg['role'],
                archive_id=reg['archive_id'],archive_sha256=reg['archive_sha256'],archive_bytes=reg['archive_bytes'],
                measured_origin=plan['observed_original'],original_role_request=reg['producer_request'],
                failure_records={},stages={},retained_source_indexes=[],retained_states=[],
                new_equilibrium_evaluations=0)
    known={v['member']:v['sha256'] for key in ('section_cursors','latest_states','reference_matrices') for v in original[key]}
    for v in original['coordinate_arrays'].values():
        if isinstance(v,dict):known[v['member']]=v['sha256']
    with ZipFile(path) as z:
        names=z.namelist()
        source.require(len(names)==len(set(names)),'Repeated ZIP member')
        report['original_members']=len(names)
        report['top_level_JSON']=[n for n in names if '/' not in n and n.endswith('.json')]
        for name in names:
            if not name.endswith('.json'):continue
            parts=Path(name).parts
            stop=(parts[-1] in ('incomplete.json','failure.json','failure_small.json','physical_stop.json')
                  or parts[-1].startswith('failure_'))
            stage=len(parts)==1 and name in ('identity.json','original_M11_blocks_recovery.json',
                    'M11_connected_minimum.json','M11_connected_saddle.json','material_registration.json')
            index=name.startswith(('reference_matrices/','points/')) and parts[-1] in ('index.json','M11_physical_coordinates.json')
            progress=name.startswith('points/') and parts[-1]=='progress.json'
            if not (stop or stage or index or progress):continue
            data=z.read(name);body=json.loads(data)
            row=dict(member=name,bytes=len(data),sha256=source.digest(data))
            if name in known:row['same_as_original_M11']=row['sha256']==known[name]
            if stop:
                row['record']=body
                report['failure_records'][name]=row
            elif stage:
                if name=='identity.json':
                    row['matches_original_contract_and_role']=bool(body.get('contract')==original['physical_contract'] and
                          body.get('request_sha256')==reg['producer_request'][1] and body.get('role')==reg['role'])
                if name.startswith('M11_connected_'):
                    row.update(status=body.get('status'),original_middle=body.get('from_same_M11_middle'),
                              step_count=len(body.get('branch',{}).get('steps',[])),
                              accepted_root_present=body.get('branch',{}).get('accepted_root') is not None)
                else:
                    row['fields']={k:body[k] for k in ('contract','request_sha256','original_request_sha256',
                        'role','artifact_id','archive_sha256','members','restored_record_sha256','reference_sha256',
                        'complete_natural_whitening_inf') if k in body}
                report['stages'][name]=row
            elif index:
                row.update({k:body[k] for k in ('phase','contract','contract_sha256','completed','total',
                        'natural_sha256','sha256') if k in body})
                if 'matrices' in body:
                    row['matrices']={k:len(v.get('upper_parts',[])) for k,v in body['matrices'].items()}
                if 'members' in body:row['source_parts']={k:len(v) for k,v in body['members'].items()}
                report['retained_source_indexes'].append(row)
            else:
                row.update({k:body[k] for k in ('status','C_mm','h_mm','order','x_sha256','checkpoint_sha256') if k in body})
                report['retained_states'].append(row)
    path.unlink()
    return report


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    p=json.loads(registered([a.registration,a.sha256]))
    registered(p['archive_reader'])
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    a.out.mkdir(exist_ok=True,parents=True)
    rows=[]
    for reg in p['cases']:
        with TemporaryDirectory(dir=a.grid_dir) as folder:
            row=read_case(reg,Path(folder))
        rows.append(row)
        source.save(a.out/'original_M11_continuation_diagnostics.json',rows)
        print(json.dumps(dict(role=row['role'],archive=row['archive_sha256'],failure=row['failure_records'],
                              stages=list(row['stages'])),separators=(',',':'),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
