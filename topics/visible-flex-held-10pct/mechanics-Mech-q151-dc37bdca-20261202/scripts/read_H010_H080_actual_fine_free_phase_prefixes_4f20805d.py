"""Recover the two free-phase fine histories and compare only common accepted controls."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import amplitude_canonical_F5_recovered_history_4f20805d as history
import read_H080_measured_return135_through_last_original_control_4f20805d as source

BASE = source.archive.BASE
require = source.require
METRICS = source.VALUES


def signature(item):
    return history.nested.signature(item)


def pinned(path, ref, expected, length=None):
    local = BASE/path
    if local.is_file():
        raw = local.read_bytes()
    else:
        revision = ref + ':./' + path
        if subprocess.run(['git','cat-file','-e',revision],cwd=BASE,
                          stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode:
            from archive_restore_diagnostics_4f20805d import git_transfer
            git_transfer(BASE,'fetch','--depth=1','--no-tags','--filter=blob:none','origin',ref)
        raw = subprocess.check_output(['git','show',revision],cwd=BASE)
    require(source.archive.digest(raw) == expected and (length is None or len(raw) == length),
            'Different signed history input '+path)
    return raw


def check_plan(p):
    def read(spec):
        return json.loads(pinned(spec[0],p['source_commit'],spec[1]))
    plan,job = read(p['request']),read(p['job'])
    pinned(p['execution'][0],p['source_commit'],p['execution'][1])
    require(job['script'] == Path(p['execution'][0]).name and job['name'] in p['archive_name'] and
            p['request'][1] in job['args'] and plan['h_mm'] == p['h_mm'] and plan['size'] == 'H150' and
            plan['phase_step_degrees'] == 2.5 and plan['scheduled_controls'] == 145 and
            plan['source_stationarity_gate'] == 2.e-5 and plan['actual_complete_history'] == p['coarse_status'],
            'Wrong completed fine job or physical controls')
    coarse = read(plan['coarse_physical'])
    status = read(plan['actual_complete_history'])
    archive = read(plan['archive_registration'])
    require(coarse['size'] == 'H150' and coarse['h_mm'] == p['h_mm'] and coarse['degrees'] == schedule(5.) and
            status['accepted_rows'] == 73 and status['cycle_complete'] and status['producer'] == archive['archive_sha256'],
            'Different coarse history')
    key = p['coarse_csv']
    raw = pinned(key['path'],key['ref'],status['source_csv']['sha256'],key['bytes'])
    require(len(raw) == status['source_csv']['bytes'], 'Different coarse CSV length')
    rows = table(raw)
    check_rows(rows,schedule(5.),36)
    return plan, coarse, archive, rows


def schedule(step):
    turn = int(180/step)
    return [step*min(i,2*turn-i) for i in range(2*turn+1)]


def table(body):
    return list(csv.DictReader(io.StringIO(body.decode('utf8'),newline='')))


def check_rows(rows,degrees,turn):
    require(rows and len(rows) <= len(degrees) and all(
        int(r['index']) == i and float(r['degree']) == degrees[i] and
        r['leg'] == ('out' if i<=turn else 'return') and r['source_stationarity_both'] == 'True' and
        np.isfinite([float(r[k]) for k in METRICS]).all() for i,r in enumerate(rows)),
        'Unexpected actual control or response')


def write_rows(path, columns, rows):
    with path.open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def compare(directory, rows, coarse):
    buckets={}
    details=[]
    for i,left,right,kind in (
        [(i,coarse[i//2],r,'step5_to_step2p5') for i,r in enumerate(rows) if i%2==0]+
        [(i,rows[144-i],r,'outgoing_to_return') for i,r in enumerate(rows) if i>72]):
        require(float(left['degree']) == float(right['degree']),'Compared two different realized controls')
        for metric in METRICS:
            old, new = float(left[metric]), float(right[metric])
            delta = abs(new-old)
            denominator = abs(new if kind=='step5_to_step2p5' else old)
            relative = delta/denominator if denominator else None
            within = None if relative is None else relative<=.02
            row = dict(comparison=kind,index=i,degree=float(right['degree']),leg=right['leg'],
                       quantity=metric,first=old,second=new,absolute_difference=delta,
                       relative_difference=relative,within_two_percent=within)
            details.append(row)
            item=buckets.setdefault(kind,{}).setdefault(metric,
                dict(compared=0,nonzero_reference=0,within_two_percent=0,over_two_percent=0,
                     zero_reference=0,largest_absolute=0.,largest_relative=None))
            item['compared']+=1
            item['largest_absolute']=max(item['largest_absolute'],delta)
            if relative is None:
                item['zero_reference']+=1
            else:
                item['nonzero_reference']+=1
                item['within_two_percent' if within else 'over_two_percent']+=1
                item['largest_relative']=max(item['largest_relative'] or 0.,relative)
    for kind in buckets:
        selected=[r for r in details if r['comparison']==kind]
        write_rows(directory/(kind+'.csv'),list(selected[0]),selected)
    return buckets


def closed_work(rows):
    return float(sum(.5*(float(x['torque_Nm'])+float(y['torque_Nm']))*
                     np.deg2rad(float(y['degree'])-float(x['degree'])) for x,y in zip(rows,rows[1:])))


def accepted(archive, directory, row, actual, parent, hist, p, i, degree, coarse_archive):
    member = f'points/cycle_{i:03d}/point_result.json'
    require(member == row['document'] and row['document_sha256'] == actual['document_sha256'],
            'Different original accepted point')
    blob, descriptor = source.stored(archive,member,row['document_sha256'])
    point = json.loads(blob)
    control = dict(degree=degree,target_mm=None)
    node = signature(dict(task=hist,index=i,control=control,actual_parent=parent))
    require(point['actual_previous_parent'] == parent and point['node_contract'] == node == actual['node_contract']
            and point['contract'] == hist and point['control'] == control and point['field'] == actual['field'] and
            (point['index'],point['degree'],point['h_mm'],point['n_coeff'],point['size'],point['scale']) ==
            (i,degree,p['h_mm'],3009,'H150',1.) and point['source_stationarity_both'] and
            point['same_fixed_material_dictionary_for_every_control'] and not point['uncomputed_tail_reused'],
            'Different fine predecessor, material coordinates or control')
    data = source.numerical(archive,point,node)
    require(set(data['forces']) == {'G3','G5'} and all(
        point[tag]['stationarity_gate'] == 2.e-5 and point[tag]['stationarity_pass'] and
        point[tag]['constraint_pose_pass'] for tag in ('G3','G5')) and
        all(float(row[k]) == actual[k] == point['G5'][name] for k,name in METRICS.items()),
        'Different realized source equilibrium or response')
    candidate=point.get('coarse_candidate')
    if candidate:
        require(candidate['source_archive']==coarse_archive and candidate['fine_node']==node and
                candidate['actual_parent']==parent and candidate['fine_degree']==degree,
                'Wrong actual fine parent on a saved coarse candidate')
        if not candidate['identical_to_fine_parent'] and not candidate['identical_to_projected_start']:
            for tag in ('G3','G5'):
                m=candidate[tag]
                require(m['accepted'] and m['slope_Nmm']<0 and m['E_trial_Nmm']<m['E_start_Nmm'] and
                        m['E_trial_Nmm']<=m['E_start_Nmm']+1.e-4*m['slope_Nmm'],
                        'The original step did not satisfy the current-control descent')
    field=point['field']
    owner = dict(index=i,degree=degree,field=field,node_contract=node,document_sha256=descriptor['sha256'])
    signed = dict(index=i,degree=degree,parent=parent['document_sha256'],node=node,
                  document=descriptor['sha256'],x=field['x_sha256'],field_npz=field['npz_sha256'],
                  G3=data['forces']['G3']['payload'],G5=data['forces']['G5']['payload'],
                  G3_projected_inf=point['G3']['projected_inf'],G5_projected_inf=point['G5']['projected_inf'],
                  coarse_candidate=None if candidate is None else candidate['type'])
    return owner,signed


def inspect(archive, directory, p, plan, physical, coarse_archive, coarse_rows):
    names=set(archive.namelist())
    require(len(names)==len(archive.namelist()),'Duplicate fine archive member')
    evidence={}
    def read(member):
        body,record=source.stored(archive,member)
        evidence[member]=record
        return json.loads(body)
    degrees=schedule(2.5)
    out=dict(archive_id=p['archive_id'],archive_sha256=p['archive_sha256'],run_id=p['run_id'],
             job_id=p['original_job_id'],h_mm=p['h_mm'],required_points=145,
             coarse_archive_sha256=coarse_archive['archive_sha256'],evidence=evidence,accepted_points=0,
             cycle_complete=False,actual_terminal=None,next_control=None,loop_work_J=None)
    if 'incomplete.json' in names:
        out['original_stop']=read('incomplete.json')
    driver=read('cache_driver.json') if 'cache_driver.json' in names else None
    if driver:
        require(driver['execution_entry_sha256']==p['execution'][1] and
                driver['execution_parameter_sha256']==p['request'][1] and driver['coarse_source_archive']==coarse_archive['archive_sha256']
                and driver['actual_parent_per_control'],'Different fine driver')
    identity=read('history_identity.json') if 'history_identity.json' in names else None
    material=read('source.json') if 'source.json' in names else None
    if identity:
        require(identity['h_mm']==p['h_mm'] and identity['parameter_sha256']==p['request'][1] and
                identity['expected_degrees']==degrees and identity['natural_reference_producer']==physical['first_point'],
                'Different history identity')
    if material:
        require(identity is not None and driver is not None and
                material['contract']==identity['contract'] and material['h_mm']==p['h_mm'] and
                material['n_coeff']==3009 and material['size']=='H150' and material['scale']==1. and
                material['fine_history_has_own_actual_parents'] and not material['first_equilibrium_reused'] and
                material['degrees']==degrees and material['operators']==physical['operators'] and
                signature(dict(plan=p['request'][1],entry=identity['entry_sha256'],operators=physical['operators'],
                    natural_reference_producer=physical['first_point'],fixed_chart=material['fixed_dictionary_chart'],
                    degrees=degrees,physical_rules=material['physical_rules']))==identity['contract'],
                'Different physical material or source identity')
    if not {'path_summary.json','phase_history.csv'} <= names:
        out['status']='original_history_table_or_summary_unavailable'
        out['stored_history_documents']=sorted(n for n in names if n.endswith('/point_result.json') and n.startswith('points/'))
        return out
    require(identity is not None and material is not None,'Fine source identity missing')
    summary=read('path_summary.json')
    raw,csv_record=source.stored(archive,'phase_history.csv')
    evidence['phase_history.csv']=csv_record
    rows=table(raw)
    check_rows(rows,degrees,72)
    require(summary['contract']==identity['contract'] and summary['expected_degrees']==degrees and
            len(summary['actual_rows'])==summary['completed_points']==len(rows) and
            summary['full_control_history_complete']==(len(rows)==145),'Different original prefix length')
    (directory/'original_phase_history.csv').write_bytes(raw)
    initial=summary['actual_rows'][0]
    parent=dict(index=0,degree=0.,field=initial['field'],node_contract=initial['node_contract'],document_sha256=None)
    require(initial['field']==dict(analytic_undeformed_A=True,x_sha256=source.digest(np.zeros(3009))) and
            initial['node_contract']=='analytic_X_equals_A' and initial['document'] is None and
            initial['document_sha256'] is None and float(rows[0]['C_over_C0'])==1. and
            all(float(rows[0][k])==0 for k in METRICS if k!='C_mm'),'Different natural A')
    signed=[]
    for i,row in enumerate(rows[1:],1):
        parent,rec=accepted(archive,directory,row,summary['actual_rows'][i],parent,identity['contract'],p,i,degrees[i],
                            coarse_archive['archive_sha256'])
        signed.append(rec)
    if signed:
        write_rows(directory/'accepted_field_sources.csv',list(signed[0]),signed)
    out.update(status=summary['status'],original_history_contract=identity['contract'],accepted_points=len(rows),
               cycle_complete=len(rows)==145,actual_terminal=parent,comparisons=compare(directory,rows,coarse_rows),
               maximum_absolute={k:max(abs(float(row[k])) for row in rows) for k in METRICS},
               outgoing_work_J=closed_work(rows[:73]),return_work_J=closed_work(rows[72:]),
               coarse_candidate_reuse=sum(bool(item['coarse_candidate']) for item in signed))
    if len(rows)==145:
        out.update(loop_work_J=closed_work(rows),last_C_over_C0=float(rows[-1]['C_over_C0']),
                   terminal_minus_initial_U_J=float(rows[-1]['total_J'])-float(rows[0]['total_J']))
    else:
        i=len(rows)
        folder=f'points/cycle_{i:03d}'
        files=source.retained_state(archive,folder,parent,identity['contract'])
        out['next_control']=dict(index=i,degree=degrees[i],existing_state=files,source_summary_stop=summary.get('stop'))
        next_node=signature(dict(task=identity['contract'],index=i,
                                 control=dict(degree=degrees[i],target_mm=None),actual_parent=parent))
        for key in ('progress.json','point_result.json'):
            if key in files:
                require(files[key]['node']==next_node,'Different pending fine field')
        if 'corrector_resume_cache.json' in files:
            owner=files['corrector_resume_cache.json']['owner']
            require(owner['node_contract']==next_node and owner['actual_previous_parent']==parent and
                    owner['coefficient_count']==3009 and owner['energy_unit']=='N_mm',
                    'Different predecessor or control in the saved correction')
    return out


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--grid-dir',type=Path,required=True)
    a=ap.parse_args()
    reg=json.loads(source.archive.original(a.plan,a.plan_sha))
    require(all(hashlib.sha256((BASE/n).read_bytes()).hexdigest()==v for n,v in reg['source_programs'].items()) and
            [p['h_mm'] for p in reg['cases']]==[.8,.1],'Different physical sources')
    summaries={}
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        for p in reg['cases']:
            plan,physical,coarse,rows=check_plan(p)
            path=Path(tmp)/(p['label']+'.zip')
            source.archive.archive_download(p,path)
            dest=a.out/p['label']
            dest.mkdir(exist_ok=True)
            with ZipFile(path) as archive:
                result=inspect(archive,dest,p,plan,physical,coarse,rows)
            path.unlink()
            source.archive.save(dest/'actual_fine_history.json',result)
            summaries[p['label']]=dict(accepted_points=result['accepted_points'],complete=result['cycle_complete'],
                actual_terminal=result['actual_terminal'],next_control=result['next_control'] and
                result['next_control']['index'],source_sha256=hashlib.sha256((dest/'actual_fine_history.json').read_bytes()).hexdigest())
            source.archive.save(a.out/'actual_two_wall_fine_histories.json',summaries)
    print(json.dumps(summaries,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
