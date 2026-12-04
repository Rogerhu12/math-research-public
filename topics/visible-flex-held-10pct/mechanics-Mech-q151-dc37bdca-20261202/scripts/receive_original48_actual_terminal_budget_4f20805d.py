"""Register a measured terminal-connection budget and the exact physical resume job."""
import argparse
import hashlib
import json
from pathlib import Path


def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def require(ok, note):
    if not ok:
        raise ValueError(note)


def write(file, data):
    file.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('base','registration','out','job-out'):
        parser.add_argument('--'+k,type=Path,required=True)
    a=parser.parse_args()
    r=json.loads(a.registration.read_bytes())
    run,attempt,case,artifact,zip_sha=r['producer'].split('/')
    folder=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'
    mf=folder/'run.json'
    require(sha(mf)==r['manifest_sha256'] and len(zip_sha)==64 and artifact.isdigit(),'Different original producer')
    m=json.loads(mf.read_bytes())
    require(str(m['run_id'])==run and str(m['attempt'])==attempt and m['case']==case
            and m['source_sha']==r['revision'] and m['solver_step']=='success'
            and m['script_sha256']==r['script_sha256'],'Wrong original request or worker')
    def read(n):
        f=folder/'output'/n
        require(sha(f)==m['outputs'][n]['sha256'] and f.stat().st_size==m['outputs'][n]['bytes'],'Changed output '+n)
        return json.loads(f.read_bytes())
    src=read('source.json')
    stop=read('incomplete.json')
    require(stop['status']=='time_budget' and 'terminal_connections.json' not in m['outputs']
            and not any(n.startswith('G5/') or n.endswith('/connection.json') for n in m['outputs'])
            and src['size']==r['size'] and src['h_mm']==r['h_mm'] and src['new_accepted_common_zero_equilibrium_solves']==0,
            'Different family, terminal coverage or budget stage')
    fields={}
    for name,p in src['incoming'].items():
        angle=int(name.split('-a')[-1].split('-')[0])
        pp=f'points/a{angle}/progress.json'
        if pp not in m['outputs']:
            fields[str(angle)]=dict(status='unstarted',signed_arrival=p['field'])
            continue
        doc=read(pp)
        field=doc['field']
        witness=doc['sample_witness']
        row=doc['history'][-1]
        payload=m['outputs'][field['member']]
        require(doc['actual_history_angle_deg']==angle and doc['original']==doc['actual_previous_parent']==p['field']
                and field['npz_sha256']==payload['sha256'] and payload['npy_raw_payload_sha256']['x.npy']==field['x_sha256']
                and witness['x_sha256']==field['x_sha256'] and witness['sha256']==m['outputs'][witness['file']]['sha256']
                and field['iteration']==row['iteration'],'Different true terminal checkpoint')
        done=doc['status']=='G3_assessed' and doc.get('G3_valid',False)
        if done:
            require(max(row['full_inf'],row['retained_L1_inf'])<=2e-5 and doc['G3']['stationarity_pass']
                    and doc['G3']['constraint_pose_pass'] and doc['G3']['min_area_ratio']>0
                    and f'points/a{angle}/G3_force.npz' in m['outputs'],'Different assessed G3 result')
        fields[str(angle)]=dict(status=doc['status'],G3_qualified=bool(done),actual_progress_sha256=m['outputs'][pp]['sha256'],
            signed_arrival=p['field'],signed_state=field,signed_material_witness=witness,last_actual_iteration=row)
    require(sorted(map(int,fields))==[0,30,45,60,90] and sum(v.get('G3_qualified',False) for v in fields.values())
            ==r['completed_G3_states'],'Different original point coverage')
    require(len(src['actual_common']['original_G5_gradient_sha256'])==64 and
            src['actual_common']['complete_G5_source_blocks']==556,'Missing separately measured common zero')
    job=dict(m['job'])
    require(job['name']==case and job['args'].count('--resume')==0 and job['script']==r['script'] and
            job['args'][job['args'].index('--plan-sha')+1]==r['scientific_plan_sha256'],'Different physics job')
    job['name']=r['continuation_name']
    job['args']=[*job['args'],'--resume',r['producer']]
    write(a.job_out,dict(jobs=[job]))
    write(a.out,dict(producer=r,physical_budget=stop,source_contract=src['contract'],source_sha256=m['outputs']['source.json']['sha256'],
        signed_common_zero=src['actual_common'],actual_terminal_fields=fields,new_terminal_G5_fields=0,
        signed_terminal_connections=0,accepted_positive_path_reoptimized=False,independent_NPZ_open_by_this_receiver=False,
        unchanged_physics_resume_job_sha256=sha(a.job_out)))


if __name__=='__main__':
    main()
