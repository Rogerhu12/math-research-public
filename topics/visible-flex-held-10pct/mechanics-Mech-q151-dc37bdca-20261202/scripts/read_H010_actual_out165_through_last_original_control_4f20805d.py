"""Read the H.1 phase history following its measured 160-degree point and real 165-degree iterate."""
from read_H080_measured_return135_through_last_original_control_4f20805d import (
    archive, registered, stored, numerical, retained_state, require, VALUES)
import argparse
import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import numpy as np

def collect(z,p,previous,src,out):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Duplicate numerical archive member')
    raw,ident=stored(z,'history_identity.json',p['history_identity_sha256'])
    identity=json.loads(raw)
    degrees=[5*min(i,72-i) for i in range(73)]
    require(identity['expected_degrees']==degrees and identity['contract']==p['history_contract'] and
            identity['h_mm']==.1 and src['h_mm']==.1 and src['stationarity_gate']==2e-5 and
            src['degrees']==degrees,'Different F5 control schedule')
    raw,table=stored(z,'phase_history.csv')
    require(raw.startswith(previous),'The 33 previously accepted controls changed')
    rows=list(csv.DictReader(io.StringIO(raw.decode('utf8'),newline='')))
    require(33<=len(rows)<=73,'Unexpected history length')
    (out/'H010_original_measured_phase_history.csv').write_bytes(raw)
    summary_raw,summary_source=stored(z,'path_summary.json')
    summary=json.loads(summary_raw)
    require(summary['contract']==identity['contract'] and summary['expected_degrees']==degrees and
            summary['completed_points']==len(summary['actual_rows'])==len(rows) and
            summary['full_control_history_complete']==(len(rows)==73),'Inconsistent original history summary')
    parent=None
    added=[]
    comparisons=[]
    exceptions=[]
    for i,row in enumerate(rows):
        require(float(row['degree'])==degrees[i] and int(row['index'])==i and row['leg']==('out' if i<=36 else 'return')
                and row['source_stationarity_both']=='True','Different control, history leg or source qualification')
        if i<32:
            continue
        key=row['document']
        require(key==f'points/cycle_{i:03d}/point_result.json','Changed physical point path')
        body,entry=stored(z,key,row['document_sha256'])
        d=json.loads(body)
        require(d['contract']==identity['contract'] and d['index']==i and d['degree']==degrees[i]
                and d['h_mm']==.1 and d['size']=='H150' and d['n_coeff']==3009 and d['source_stationarity_both']
                and d['same_fixed_material_dictionary_for_every_control'],'Different source-stationary field')
        if i==32:
            require(entry['sha256']==p['last_original_sha256'],'Different incoming outgoing 160-degree field')
        else:
            require(d['actual_previous_parent']==parent,'Return field has a different chronological predecessor')
        require(all(float(row[metric])==d['G5'][source_key] for metric,source_key in VALUES.items()),
                'Published observables and original G5 disagree')
        owner=dict(index=i,degree=d['degree'],field=d['field'],node_contract=d['node_contract'],document_sha256=entry['sha256'])
        if i==32:
            parent=owner
            continue
        field=numerical(z,d,d['node_contract'])
        require(set(field['forces'])=={'G3','G5'} and
                all(d[tag]['stationarity_gate']==2e-5 and d[tag]['stationarity_pass'] and d[tag]['constraint_pose_pass']
                    for tag in ('G3','G5')),'Incomplete field gradients or source stationarity')
        point=dict(index=i,degree=d['degree'],node_contract=d['node_contract'],source=entry,parent=parent['document_sha256'],
                   G3_inf=d['G3']['projected_inf'],G5_inf=d['G5']['projected_inf'],**field)
        if i==33:
            point['original_165_iteration65']=p['original_stopped_sha256']
            point['source_iteration_now']=d['field']['iteration']
        added.append(point)
        for metric,trial in d['source_quadrature']['all_observables'].items():
            if not trial['passes_fine_2pct']:
                exceptions.append(dict(index=i,degree=d['degree'],observable=metric,**trial))
        parent=owner

    for r in rows[37:]:
        i=int(r['index'])
        former=rows[72-i]
        require(former['degree']==r['degree'],'Different return comparison angles')
        for key in VALUES:
            u,v=float(former[key]),float(r[key])
            delta=abs(v-u)
            relative=delta/abs(u) if u else None
            comparisons.append(dict(index=i,degree=degrees[i],quantity=key,outgoing=u,returning=v,absolute_difference=delta,
                                    relative_to_abs_outgoing=relative,within_2pct=relative<=.02 if u else delta==0))
    with (out/'H010_actual_outgoing_return_comparisons.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=('index','degree','quantity','outgoing','returning','absolute_difference','relative_to_abs_outgoing','within_2pct'))
        writer.writeheader()
        writer.writerows(comparisons)
    def work(segment):
        return sum(.5*(float(x['torque_Nm'])+float(y['torque_Nm']))*np.deg2rad(float(y['degree'])-float(x['degree']))
                   for x,y in zip(segment,segment[1:]))
    completed=len(rows)==73
    result=dict(status=summary['status'],accepted_rows=len(rows),originally_received=33,planned_rows=73,
                cycle_complete=completed,actual_last_control=parent,source_stationarity_gate=2e-5,
                source_identity=ident,source_csv=table,source_summary=summary_source,producer=p['archive_sha256'],
                exceptions_on_new_sources=exceptions,compared_out_return=len(comparisons),within_2pct=sum(r['within_2pct'] for r in comparisons),
                outgoing_work_J=work(rows[:37]),actual_return_work_J=work(rows[36:]),cycle_work_J=None,
                measured_maximum_absolute={metric:max(abs(float(r[metric])) for r in rows) for metric in VALUES},
                terminal=None,next_control=None)
    if completed:
        result.update(cycle_work_J=work(rows),terminal=dict(angle=degrees[-1],C_mm=float(rows[-1]['C_mm']),
            C_over_C0=float(rows[-1]['C_over_C0']),total_J=float(rows[-1]['total_J']),
            terminal_minus_initial_total_J=float(rows[-1]['total_J'])-float(rows[0]['total_J'])))
    else:
        i=len(rows)
        result['next_control']=dict(index=i,degree=degrees[i],original_stop=summary.get('stop'),
                                   files=retained_state(z,f'points/cycle_{i:03d}',parent,identity['contract']))
    archive.save(out/'H010_new_return_field_sources.json',added)
    for filename in ('incomplete.json','points/cycle_033/corrector_resume_cache_use.json','resume.json'):
        if filename in names:
            _,descriptor=stored(z,filename)
            result.setdefault('other_originals',[]).append(descriptor)
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=json.loads(registered([a.registration,a.sha256]))
    src=json.loads(registered(p['producer_request']))
    for k in ('producer_entry','base_reader','archive_reader'):
        registered(p[k])
    reg=json.loads(registered(p['incoming_registration']))
    base=json.loads(registered(p['incoming_result']))
    previous=registered(p['incoming_history'])
    require(base['accepted_prefix']==33 and base['requested_controls']==73 and base['h_mm']==.1 and
            p['incoming_history'][1]==reg['files']['phase_history.csv'] and
            p['original_stopped_sha256']==reg['files']['points/cycle_033/point_result.json'] and
            p['last_original_sha256']==reg['files']['points/cycle_032/point_result.json'] and
            reg['producer']==base['producer'],'Different actual incoming field or history')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        file=Path(tmp)/'original_H010.zip'
        archive.archive_download(p,file)
        with ZipFile(file) as z:
            result=collect(z,p,previous,src,a.out)
    archive.save(a.out/'H010_actual_160_to_last_control.json',result)
    print(json.dumps({k:result[k] for k in ('status','accepted_rows','cycle_complete','cycle_work_J','terminal')},
                     allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':main()
